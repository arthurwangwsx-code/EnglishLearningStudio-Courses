import AppKit
import CryptoKit
import Foundation

// Original code-drawn teaching tables. Data comes from each authored lesson;
// these are instructional diagrams, not photographs or edits of user images.
let root = URL(fileURLWithPath: FileManager.default.currentDirectoryPath, isDirectory: true)
let files = try FileManager.default.contentsOfDirectory(at: root.appendingPathComponent("authoring"), includingPropertiesForKeys: nil).filter { $0.pathExtension == "json" }
let output = root.appendingPathComponent("assets/diagrams", isDirectory: true)
let briefs = root.appendingPathComponent("docs/media", isDirectory: true)
try FileManager.default.createDirectory(at: output, withIntermediateDirectories: true)
try FileManager.default.createDirectory(at: briefs, withIntermediateDirectories: true)
var licenses: [String:String] = [:]
var count = 0
for file in files.sorted(by: { $0.lastPathComponent < $1.lastPathComponent }) {
    guard let rows = try JSONSerialization.jsonObject(with: Data(contentsOf: file)) as? [[String:Any]] else { fatalError("Authored records required") }
    for lesson in rows where lesson["presentation"] as? String == "illustrated" {
        guard let id = lesson["id"] as? String, id.range(of: "^[a-z][a-z0-9-]{0,95}$", options: .regularExpression) != nil,
              let diagram = lesson["diagram"] as? [String:Any], let title = diagram["title"] as? String,
              let columns = diagram["columns"] as? [String], let cells = diagram["rows"] as? [[String]],
              (2...4).contains(columns.count), (1...6).contains(cells.count), cells.allSatisfy({ $0.count == columns.count }) else { fatalError("Invalid diagram data") }
        let width = 900, height = 165 + (cells.count + 1) * 160
        guard let bitmap = NSBitmapImageRep(bitmapDataPlanes: nil, pixelsWide: width, pixelsHigh: height, bitsPerSample: 8,
            samplesPerPixel: 4, hasAlpha: true, isPlanar: false, colorSpaceName: .deviceRGB, bytesPerRow: 0, bitsPerPixel: 0),
              let context = NSGraphicsContext(bitmapImageRep: bitmap) else { fatalError("Bitmap context unavailable") }
        NSGraphicsContext.saveGraphicsState()
        context.cgContext.translateBy(x: 0, y: CGFloat(height)); context.cgContext.scaleBy(x: 1, y: -1)
        NSGraphicsContext.current = NSGraphicsContext(cgContext: context.cgContext, flipped: true)
        func rectangle(_ rect: CGRect, _ color: NSColor) { color.setFill(); NSBezierPath(rect: rect).fill() }
        func label(_ value: String, _ rect: CGRect, size: CGFloat = 36, bold: Bool = false, white: Bool = false) {
            let paragraph = NSMutableParagraphStyle(); paragraph.lineBreakMode = .byWordWrapping
            var attributes: [NSAttributedString.Key:Any] = [.font:NSFont.systemFont(ofSize: size, weight: bold ? .semibold : .regular),
                .foregroundColor:white ? NSColor.white : NSColor(calibratedRed: 0.08, green: 0.17, blue: 0.18, alpha: 1), .paragraphStyle:paragraph]
            var fitted = size
            while fitted > 28 && (value as NSString).boundingRect(with: rect.size, options: [.usesLineFragmentOrigin], attributes: attributes).height > rect.height {
                fitted -= 1
                attributes[.font] = NSFont.systemFont(ofSize: fitted, weight: bold ? .semibold : .regular)
            }
            (value as NSString).draw(in: rect, withAttributes: attributes)
        }
        rectangle(CGRect(x: 0, y: 0, width: width, height: height), NSColor(calibratedRed: 0.95, green: 0.98, blue: 0.97, alpha: 1))
        label(title, CGRect(x: 32, y: 24, width: 836, height: 58), size: 32, bold: true)
        label("Practice information / original fictional scenario", CGRect(x: 32, y: 88, width: 836, height: 30), size: 18)
        let cellWidth = 836.0 / Double(columns.count)
        for (index, name) in columns.enumerated() {
            rectangle(CGRect(x: 32+Double(index)*cellWidth, y: 135, width: cellWidth-2, height: 152), NSColor(calibratedRed: 0.07, green: 0.39, blue: 0.36, alpha: 1))
            label(name, CGRect(x: 44+Double(index)*cellWidth, y: 151, width: cellWidth-26, height: 132), size: 32, bold: true, white: true)
        }
        for (rowIndex, values) in cells.enumerated() {
            for (index, value) in values.enumerated() {
                let y = 295 + rowIndex*160
                rectangle(CGRect(x: 32+Double(index)*cellWidth, y: Double(y), width: cellWidth-2, height: 152), rowIndex%2 == 0 ? .white : NSColor(calibratedRed: 0.87, green: 0.94, blue: 0.92, alpha: 1))
                label(value, CGRect(x: 44+Double(index)*cellWidth, y: Double(y+11), width: cellWidth-26, height: 136))
            }
        }
        NSGraphicsContext.restoreGraphicsState()
        guard let data = bitmap.representation(using: .png, properties: [:]) else { fatalError("PNG encoding failed") }
        let relative = "assets/diagrams/\(id).png", brief = "docs/media/\(id)-prompt.txt"
        try data.write(to: root.appendingPathComponent(relative), options: .atomic)
        let record: [String:Any] = ["format":1,"asset":relative,"byteCount":data.count,
            "sha256":SHA256.hash(data: data).map { String(format:"%02x",$0) }.joined(),"width":width,"height":height,
            "origin":"Original code-drawn educational diagram from individually authored fictional lesson data; no third-party or user image input",
            "distributionScope":"Owner-authorized original course distribution in the official repository and personal App preview; no general redistribution license asserted",
            "editorialStatus":"draft; owner authorized personal preview before human teaching review","prompt":brief,
            "sourceData":file.lastPathComponent,"generator":"scripts/render_course_diagrams.swift"]
        try JSONSerialization.data(withJSONObject: record, options: [.sortedKeys,.prettyPrinted]).write(to: root.appendingPathComponent(relative).deletingPathExtension().appendingPathExtension("provenance.json"))
        try ("Original teaching diagram brief\n" + String(data: JSONSerialization.data(withJSONObject: diagram, options: [.sortedKeys,.prettyPrinted]), encoding:.utf8)!).write(to: root.appendingPathComponent(brief), atomically:true, encoding:.utf8)
        licenses[relative] = "Owner-authorized original educational diagram for official course distribution and personal App use; teaching review pending"
        count += 1
    }
}
try FileManager.default.createDirectory(at: root.appendingPathComponent("publisher"), withIntermediateDirectories: true)
try JSONSerialization.data(withJSONObject: licenses, options: [.sortedKeys,.prettyPrinted]).write(to: root.appendingPathComponent("publisher/authored-media-licenses.json"))
print("Rendered \(count) individually specified teaching diagrams; no learner media used.")
