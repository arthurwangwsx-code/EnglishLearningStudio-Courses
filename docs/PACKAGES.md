# Building immutable unsigned course packages

The build command creates an unsigned ZIP payload and its exact format2 manifest. It does not sign, create a GitHub release, configure a key, upload files or activate content in an App. Only explicitly prepared original/licensed material with reviewed metadata is eligible; structural validation does not perform human editorial review. The repository still has 400 planned titles, 4 draft examples and zero reviewed/published courses.

Prepare a canonical directory with `lessons/<stable-id>.md` and the image files referenced under `assets/`. Keep private learner data, App source, recordings and credentials outside it. Every included lesson needs its real review/rights metadata. Use a separate, explicit JSON map of image path to license when illustrations are included. No automatic draft-to-reviewed conversion exists.

```sh
python3 -B scripts/build_package.py --source /absolute/prepared-content --output /absolute/new-output --content-version 0.2.0 --sequence 8 --media-licenses /absolute/media-licenses.json
```

The output directory must not exist. The command claims a new private directory exclusively; it never replaces an existing version. It emits `courses.zip` and `manifest.json`, reports `unsigned-not-published`, and does not alter the source. Signing must cover the unchanged manifest bytes according to [SIGNED_MANIFEST.md](SIGNED_MANIFEST.md). A successful build is not permission to publish or proof of teaching quality.

## ZIP profile and native admission

- ZIP32, methods stored or deflate; at most 100 MiB compressed, 256 MiB declared unpacked. No ZIP64, encryption, split archives, executable entries, symlinks, devices or FIFOs. The builder writes regular files with fixed timestamps, fixed permissions and sorted paths for repeatable bytes.
- Only declared `lessons/<id>.md` and `assets/...` files; no source directory dump or arbitrary extra entries. The builder emits no explicit directory entries. The native reader can accept declared parent directories with zero stored data.
- Paths must be valid UTF-8, NFC, at most 512 bytes, with no control/NUL characters, absolute paths, backslashes, percent escapes, `..`, empty components or trailing dots/spaces. Case/Unicode aliases and duplicates fail. Manifest paths and archive paths must match exactly.
- Native preflight validates the complete ZIP central directory, local names/flags/methods/sizes and physical layout. It rejects unlisted, overlapping, hidden or trailing local payloads and mismatched data descriptors. Standard data descriptors are supported. ZIPFoundation handles bounded decompression into a consumer; no archive path is passed to an extraction-to-filesystem API.
- Each file must match the signed size and SHA-256. The native consumer limits every decompressed chunk and compares CRC32 explicitly. It decodes lesson IDs/revisions, publication metadata, actual renderer/capabilities and illustration references. PNG/JPEG/WebP must decode to a single frame within the size/pixel limits and match declared type. Builder-side checks do not replace native decoding.
- The client writes only new private files below a random task-owned staging directory, using no-follow directory/file descriptors. Cancellation, insufficient space or failed validation removes that task's incomplete stage, not prior versions or learner data. A staged result is not an installation receipt or active version. Revalidate bytes and required files immediately before the future Store installation commit.

The builder checks original Markdown bytes and declared media licenses; it does not independently certify rights, editorial quality or every image codec. The App must perform its own full content/media validation. A crash can leave a transient staging directory; persistent recovery, highest-sequence storage, active-version transactions and explicit local rollback are separate installer work.
