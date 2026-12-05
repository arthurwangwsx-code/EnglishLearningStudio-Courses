// Independent macOS publisher tool. Private key files belong in Git-ignored storage.
import CryptoKit
import Darwin
import Foundation

private let repositoryID = 1_479_453_367
private enum SigningFailure: Error { case usage, identity, storage, unfinishedKey, corruptKey, input, output, selfTest }
private struct Identity: Equatable {
    let keyID: String
    let channel: String
    init(keyID: String, channel: String) throws {
        let bytes = Array(keyID.utf8)
        guard (1...96).contains(bytes.count), let first = bytes.first, (97...122).contains(first),
              bytes.allSatisfy({ (97...122).contains($0) || (48...57).contains($0) || $0 == 45 }),
              ["pilot", "stable"].contains(channel) else { throw SigningFailure.identity }
        self.keyID = keyID; self.channel = channel
    }
    var filename: String { "\(repositoryID)-\(channel)-\(keyID).private.json" }
}
// Encoded only into a private, Git-ignored file. Never pass this record to emit().
private struct StoredKey: Codable {
    let formatVersion: Int
    let repositoryID: Int
    let keyID: String
    let channel: String
    let privateBytes: Data
    let createdAt: Date
    func key(for identity: Identity) throws -> Curve25519.Signing.PrivateKey {
        guard formatVersion == 1, repositoryID == 1_479_453_367,
              keyID == identity.keyID, channel == identity.channel, privateBytes.count == 32 else { throw SigningFailure.corruptKey }
        return try Curve25519.Signing.PrivateKey(rawRepresentation: privateBytes)
    }
}
private func hash(_ bytes: Data) -> String { SHA256.hash(data: bytes).map { String(format: "%02x", $0) }.joined() }
private func writeAll(_ bytes: Data, descriptor: Int32) throws {
    try bytes.withUnsafeBytes { raw in
        var cursor = 0
        while cursor < bytes.count {
            let count = write(descriptor, raw.baseAddress!.advanced(by: cursor), bytes.count - cursor)
            if count < 0 && errno == EINTR { continue }
            guard count > 0 else { throw SigningFailure.storage }; cursor += count
        }
    }
    guard fsync(descriptor) == 0 else { throw SigningFailure.storage }
}
private func readAll(_ descriptor: Int32, maximum: Int, privateFile: Bool) throws -> Data {
    var before = stat()
    guard fstat(descriptor, &before) == 0, before.st_mode & S_IFMT == S_IFREG,
          before.st_size > 0, before.st_size <= maximum else { throw SigningFailure.input }
    if privateFile {
        guard before.st_uid == getuid(), before.st_mode & 0o077 == 0, before.st_nlink == 1 else { throw SigningFailure.storage }
    }
    var bytes = Data(), buffer = [UInt8](repeating: 0, count: 65536)
    while true {
        let count = buffer.withUnsafeMutableBytes { read(descriptor, $0.baseAddress, $0.count) }
        if count < 0 && errno == EINTR { continue }
        guard count >= 0 else { throw SigningFailure.input }
        if count == 0 { break }
        guard bytes.count + count <= maximum else { throw SigningFailure.input }
        bytes.append(contentsOf: buffer.prefix(count))
    }
    var after = stat()
    guard fstat(descriptor, &after) == 0, bytes.count == before.st_size,
          before.st_ino == after.st_ino, before.st_size == after.st_size,
          before.st_mtimespec.tv_sec == after.st_mtimespec.tv_sec, before.st_mtimespec.tv_nsec == after.st_mtimespec.tv_nsec,
          before.st_ctimespec.tv_sec == after.st_ctimespec.tv_sec, before.st_ctimespec.tv_nsec == after.st_ctimespec.tv_nsec else { throw SigningFailure.input }
    return bytes
}
private final class PrivateDirectory {
    let url: URL
    let descriptor: Int32
    init(_ path: String, create: Bool) throws {
        url = URL(fileURLWithPath: path).standardizedFileURL
        var current = open("/", O_RDONLY | O_DIRECTORY | O_CLOEXEC)
        guard current >= 0 else { throw SigningFailure.storage }
        do {
            for part in url.path.split(separator: "/") {
                let component = String(part)
                var next = openat(current, component, O_RDONLY | O_DIRECTORY | O_NOFOLLOW | O_CLOEXEC)
                if next < 0 && errno == ENOENT && create {
                    guard mkdirat(current, component, 0o700) == 0 || errno == EEXIST else { throw SigningFailure.storage }
                    next = openat(current, component, O_RDONLY | O_DIRECTORY | O_NOFOLLOW | O_CLOEXEC)
                }
                guard next >= 0 else { throw SigningFailure.storage }
                close(current); current = next
            }
            var info = stat()
            guard fstat(current, &info) == 0, info.st_uid == getuid(), info.st_mode & 0o077 == 0 else { throw SigningFailure.storage }
            descriptor = current
        } catch { close(current); throw error }
    }
    deinit { close(descriptor) }
    func hasPending(for identity: Identity) throws -> Bool {
        // A new open-file description avoids sharing a directory stream's
        // offset with earlier scans of this private directory.
        let duplicate = openat(descriptor, ".", O_RDONLY | O_DIRECTORY | O_NOFOLLOW | O_CLOEXEC)
        guard duplicate >= 0 else { throw SigningFailure.storage }
        guard let directory = fdopendir(duplicate) else { close(duplicate); throw SigningFailure.storage }
        defer { closedir(directory) }
        let prefix = "." + identity.filename + ".pending-"
        while true {
            errno = 0
            guard let row = readdir(directory) else {
                guard errno == 0 else { throw SigningFailure.storage }
                return false
            }
            let name = withUnsafePointer(to: &row.pointee.d_name) { ptr in
                ptr.withMemoryRebound(to: CChar.self, capacity: Int(MAXNAMLEN) + 1) { String(cString: $0) }
            }
            if name.hasPrefix(prefix) { return true }
        }
    }
}
private struct KeyStore {
    let root: PrivateDirectory
    let testing: Bool
    func load(_ identity: Identity) throws -> StoredKey? {
        let descriptor = openat(root.descriptor, identity.filename, O_RDONLY | O_NOFOLLOW | O_NONBLOCK | O_CLOEXEC)
        if descriptor < 0 && errno == ENOENT { return nil }
        guard descriptor >= 0 else { throw SigningFailure.storage }; defer { close(descriptor) }
        let record = try JSONDecoder().decode(StoredKey.self, from: readAll(descriptor, maximum: 4096, privateFile: true))
        _ = try record.key(for: identity); return record
    }
    func create(_ identity: Identity) throws -> StoredKey {
        if let saved = try load(identity) { return saved }
        guard try !root.hasPending(for: identity) else { throw SigningFailure.unfinishedKey }
        let generated = Curve25519.Signing.PrivateKey()
        let record = StoredKey(formatVersion: 1, repositoryID: repositoryID,
            keyID: identity.keyID, channel: identity.channel, privateBytes: generated.rawRepresentation, createdAt: Date())
        let temporary = "." + identity.filename + ".pending-" + UUID().uuidString.lowercased()
        let descriptor = openat(root.descriptor, temporary, O_WRONLY | O_CREAT | O_EXCL | O_NOFOLLOW | O_CLOEXEC, 0o600)
        guard descriptor >= 0 else { throw SigningFailure.storage }; defer { close(descriptor) }
        try writeAll(JSONEncoder().encode(record), descriptor: descriptor)
        let result = renameatx_np(root.descriptor, temporary, root.descriptor, identity.filename, UInt32(RENAME_EXCL))
        if result < 0 && errno == EEXIST {
            guard unlinkat(root.descriptor, temporary, 0) == 0, let saved = try load(identity) else { throw SigningFailure.storage }
            return saved
        }
        // Keep any private pending/target file if the filesystem result is
        // uncertain. A later create refuses unfinished material; no key swap.
        guard result == 0, fsync(root.descriptor) == 0,
              let saved = try load(identity), saved.privateBytes == record.privateBytes else { throw SigningFailure.storage }
        return saved
    }
    func removeOwnedSelfTest(_ identity: Identity) throws {
        guard testing, root.url.lastPathComponent.hasPrefix("qa-"), identity.keyID.hasPrefix("qa-") else { throw SigningFailure.identity }
        if try load(identity) != nil {
            guard unlinkat(root.descriptor, identity.filename, 0) == 0, fsync(root.descriptor) == 0 else { throw SigningFailure.storage }
        }
    }
}
private func publicInfo(_ record: StoredKey, identity: Identity) throws -> [String: Any] {
    let bytes = try record.key(for: identity).publicKey.rawRepresentation
    return ["formatVersion": 1, "algorithm": "Ed25519", "repositoryID": repositoryID,
        "channel": identity.channel, "keyID": identity.keyID, "publicKeyBase64": bytes.base64EncodedString(),
        "publicKeySHA256": hash(bytes), "storage": "project-git-ignored-private-file",
        "independentRecoveryVerified": false]
}
private func message(_ bytes: Data, identity: Identity) throws -> Data {
    guard !bytes.isEmpty, bytes.count <= 2 * 1_048_576 else { throw SigningFailure.input }
    var result = Data("ELS-COURSE-MANIFEST-SIGNATURE-V1\nrepositoryID:\(repositoryID)\nchannel:\(identity.channel)\nkeyID:\(identity.keyID)\nmanifestBytes:\(bytes.count)\n".utf8)
    result.append(bytes); return result
}
private func envelope(_ bytes: Data, record: StoredKey, identity: Identity) throws -> Data {
    let key = try record.key(for: identity), signedMessage = try message(bytes, identity: identity)
    let signature = try key.signature(for: signedMessage)
    guard key.publicKey.isValidSignature(signature, for: signedMessage) else { throw SigningFailure.corruptKey }
    let fields: [String: Any] = ["formatVersion": 1, "algorithm": "Ed25519", "repositoryID": repositoryID,
        "channel": identity.channel, "keyID": identity.keyID, "manifestBase64": bytes.base64EncodedString(),
        "signatureBase64": signature.base64EncodedString()]
    return try JSONSerialization.data(withJSONObject: fields, options: [.sortedKeys]) + Data([10])
}
private func readManifest(_ path: String, channel: String) throws -> Data {
    let location = URL(fileURLWithPath: path).standardizedFileURL
    guard location.deletingLastPathComponent().resolvingSymlinksInPath() == location.deletingLastPathComponent() else { throw SigningFailure.input }
    let descriptor = open(path, O_RDONLY | O_NOFOLLOW | O_NONBLOCK | O_CLOEXEC)
    guard descriptor >= 0 else { throw SigningFailure.input }; defer { close(descriptor) }
    let bytes = try readAll(descriptor, maximum: 2 * 1_048_576, privateFile: false)
    // Refuse arbitrary input, in particular an accidentally selected private
    // key record. Preserve the admitted manifest bytes without re-encoding.
    struct Header: Decodable {
        let formatVersion: Int, repositoryID: Int, sequence: Int, schemaVersion: Int, minRendererVersion: Int
        let packageBytes: Int, maximumUnpackedBytes: Int
        let contentVersion: String, packageSHA256: String
        let requiredCapabilities: [String]?
    }
    let header = try JSONDecoder().decode(Header.self, from: bytes)
    let object = try JSONSerialization.jsonObject(with: bytes) as? [String: Any]
    let required: Set<String> = ["formatVersion", "repositoryID", "contentVersion", "sequence", "schemaVersion", "minRendererVersion", "packageSHA256", "packageBytes", "maximumUnpackedBytes", "lessons", "assets"]
    guard let object, header.repositoryID == repositoryID, (1...2).contains(header.formatVersion),
          header.schemaVersion == 1, (1...3).contains(header.minRendererVersion), header.sequence > 0,
          (1...100 * 1_048_576).contains(header.packageBytes),
          (1...256 * 1_048_576).contains(header.maximumUnpackedBytes),
          header.contentVersion.range(of: "^[0-9]{1,4}\\.[0-9]{1,4}\\.[0-9]{1,4}\\z", options: .regularExpression) != nil,
          header.packageSHA256.utf8.count == 64, header.packageSHA256.utf8.allSatisfy({ (48...57).contains($0) || (97...102).contains($0) }),
          Set(object.keys) == required.union(header.formatVersion == 2 ? ["requiredCapabilities"] : []),
          let lessons = object["lessons"] as? [[String: Any]], (1...4000).contains(lessons.count),
          let assets = object["assets"] as? [[String: Any]], assets.count <= 10000 else { throw SigningFailure.input }
    if header.formatVersion == 2 {
        guard let capabilities = header.requiredCapabilities, (1...32).contains(capabilities.count),
              Set(capabilities).count == capabilities.count else { throw SigningFailure.input }
        if capabilities.contains("course.pilot-draft.v1") {
            guard channel == "pilot", header.minRendererVersion >= 2 else { throw SigningFailure.input }
        }
        if capabilities.contains("course.published.v1") {
            guard header.minRendererVersion >= 3 else { throw SigningFailure.input }
        }
    }
    return bytes
}
private func verifyEnvelope(_ path: String, manifest: Data, record: StoredKey, identity: Identity) throws -> Data {
    let location = URL(fileURLWithPath: path).standardizedFileURL
    guard location.deletingLastPathComponent().resolvingSymlinksInPath() == location.deletingLastPathComponent() else { throw SigningFailure.input }
    let descriptor = open(path, O_RDONLY | O_NOFOLLOW | O_NONBLOCK | O_CLOEXEC)
    guard descriptor >= 0 else { throw SigningFailure.input }; defer { close(descriptor) }
    let bytes = try readAll(descriptor, maximum: 3 * 1_048_576, privateFile: false)
    struct Seal: Decodable {
        let formatVersion: Int, repositoryID: Int
        let algorithm: String, channel: String, keyID: String, manifestBase64: String, signatureBase64: String
    }
    let seal = try JSONDecoder().decode(Seal.self, from: bytes)
    guard let object = try JSONSerialization.jsonObject(with: bytes) as? [String: Any],
          Set(object.keys) == ["formatVersion", "algorithm", "repositoryID", "channel", "keyID", "manifestBase64", "signatureBase64"],
          seal.formatVersion == 1, seal.algorithm == "Ed25519", seal.repositoryID == repositoryID,
          seal.channel == identity.channel, seal.keyID == identity.keyID,
          let original = Data(base64Encoded: seal.manifestBase64), original == manifest,
          original.base64EncodedString() == seal.manifestBase64,
          let signature = Data(base64Encoded: seal.signatureBase64), signature.count == 64,
          signature.base64EncodedString() == seal.signatureBase64,
          try record.key(for: identity).publicKey.isValidSignature(signature, for: message(manifest, identity: identity)) else { throw SigningFailure.input }
    return bytes
}
private func writeNew(_ bytes: Data, path: String) throws {
    let target = URL(fileURLWithPath: path).standardizedFileURL, parent = target.deletingLastPathComponent()
    guard parent.resolvingSymlinksInPath() == parent else { throw SigningFailure.output }
    let directory = open(parent.path, O_RDONLY | O_DIRECTORY | O_NOFOLLOW | O_CLOEXEC)
    guard directory >= 0 else { throw SigningFailure.output }; defer { close(directory) }
    let descriptor = openat(directory, target.lastPathComponent, O_WRONLY | O_CREAT | O_EXCL | O_NOFOLLOW | O_CLOEXEC, 0o600)
    guard descriptor >= 0 else { throw SigningFailure.output }; defer { close(descriptor) }
    try writeAll(bytes, descriptor: descriptor)
    guard fsync(directory) == 0 else { throw SigningFailure.output }
}
private func emit(_ info: [String: Any]) throws {
    FileHandle.standardOutput.write(try JSONSerialization.data(withJSONObject: info, options: [.sortedKeys]) + Data([10]))
}
private func selfTest(directory: String) throws {
    let parent = try PrivateDirectory(directory, create: true)
    let folder = "qa-" + UUID().uuidString.lowercased()
    let root = try PrivateDirectory(parent.url.appendingPathComponent(folder).path, create: true)
    let identity = try Identity(keyID: "qa-" + UUID().uuidString.lowercased(), channel: "pilot")
    let store = KeyStore(root: root, testing: true)
    do {
        let one = try store.create(identity), two = try store.create(identity)
        guard one.privateBytes == two.privateBytes, let loaded = try store.load(identity), loaded.privateBytes == one.privateBytes else { throw SigningFailure.selfTest }
        let bytes = Data("{\"original\":true}\n".utf8), encoded = try envelope(bytes, record: loaded, identity: identity)
        guard let object = try JSONSerialization.jsonObject(with: encoded) as? [String: Any],
              object.count == 7, object["manifestBase64"] as? String == bytes.base64EncodedString(), object["privateBytes"] == nil else { throw SigningFailure.selfTest }
        let signature = Data(base64Encoded: object["signatureBase64"] as! String)!, key = try loaded.key(for: identity).publicKey
        let wrong = try Identity(keyID: identity.keyID, channel: "stable")
        guard !key.isValidSignature(signature, for: try message(bytes + Data([10]), identity: identity)),
              try store.load(wrong) == nil, !key.isValidSignature(signature, for: try message(bytes, identity: wrong)) else { throw SigningFailure.selfTest }
        try store.removeOwnedSelfTest(identity)
        guard try store.load(identity) == nil, unlinkat(parent.descriptor, folder, AT_REMOVEDIR) == 0 else { throw SigningFailure.selfTest }
        try emit(["state": "self-test-passed", "privateFileCreateReadAndDuplicateCreate": true,
            "exactBytesAndChannelTamperingRejected": true, "ownedSyntheticKeyRemoved": true, "productionKeysTouched": false])
    } catch { try? store.removeOwnedSelfTest(identity); throw error }
}
do {
    let arguments = Array(CommandLine.arguments.dropFirst())
    guard let command = arguments.first, ["create", "public", "sign", "verify", "self-test"].contains(command), arguments.count % 2 == 1 else { throw SigningFailure.usage }
    var options: [String: String] = [:]
    for index in stride(from: 1, to: arguments.count, by: 2) {
        guard options.updateValue(arguments[index + 1], forKey: arguments[index]) == nil else { throw SigningFailure.usage }
    }
    if command == "self-test" {
        guard Set(options.keys) == ["--key-directory"] else { throw SigningFailure.usage }
        try selfTest(directory: options["--key-directory"]!)
    } else {
        let expected: Set<String> = Set(["--key-id", "--channel", "--key-directory"])
            .union(command == "sign" ? ["--manifest", "--output"] : command == "verify" ? ["--manifest", "--envelope"] : [])
        guard Set(options.keys) == expected else { throw SigningFailure.usage }
        let identity = try Identity(keyID: options["--key-id"]!, channel: options["--channel"]!)
        let store = KeyStore(root: try PrivateDirectory(options["--key-directory"]!, create: command == "create"), testing: false)
        let record: StoredKey
        if command == "create" { record = try store.create(identity) }
        else { guard let saved = try store.load(identity) else { throw SigningFailure.storage }; record = saved }
        var info = try publicInfo(record, identity: identity)
        if command == "sign" {
            let bytes = try readManifest(options["--manifest"]!, channel: identity.channel), signed = try envelope(bytes, record: record, identity: identity)
            try writeNew(signed, path: options["--output"]!)
            info["state"] = "signed-not-published"; info["manifestSHA256"] = hash(bytes); info["envelopeSHA256"] = hash(signed)
        } else if command == "verify" {
            let bytes = try readManifest(options["--manifest"]!, channel: identity.channel)
            let sealed = try verifyEnvelope(options["--envelope"]!, manifest: bytes, record: record, identity: identity)
            info["state"] = "verified-not-published"; info["manifestSHA256"] = hash(bytes); info["envelopeSHA256"] = hash(sealed)
        } else { info["state"] = "key-available-not-published" }
        try emit(info)
    }
} catch {
    let summary: String
    switch error {
    case SigningFailure.usage: summary = "Use create/public --key-id ID --channel pilot|stable --key-directory PRIVATE_DIR; sign also requires --manifest FILE --output NEW_FILE; self-test requires only --key-directory."
    case SigningFailure.identity: summary = "Invalid or mismatched signing identity."
    case SigningFailure.unfinishedKey: summary = "Unfinished private key material exists. Preserve and inspect it; no replacement key was generated."
    case SigningFailure.input: summary = "Manifest input must be an unchanged regular file of1byte to2MiB; symlinks are refused."
    case SigningFailure.output: summary = "Signature output was not confirmed. Never overwrite it; inspect any existing public file."
    default: summary = "Signing failed. Check the private directory,0600 file permissions and identity; no key data is included in this error."
    }
    FileHandle.standardError.write(Data((summary + "\n").utf8)); exit(1)
}
