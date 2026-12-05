"""Build an unsigned immutable course payload; never signs or publishes it.

Input must be an explicitly prepared original/licensed content directory, with
published or reviewed metadata. These structural checks do not perform editorial review.
"""
import argparse
import hashlib
import io
import json
import os
from pathlib import Path
import re
import stat
import tempfile
import unicodedata
import zipfile
from validate import parse_lesson, require, asset_path

REPOSITORY_ID = 1479453367
CAPABILITIES = {'text':'course.text.v1', 'dialogue':'course.dialogue.v1', 'grammar':'course.grammar.v1',
                'choice':'course.choice.v1', 'speaking':'course.speaking.v1', 'writing':'course.writing.v1',
                'illustration':'course.illustration.v1'}

def digest(data):
    return hashlib.sha256(data).hexdigest()

def safe_path(name):
    require(isinstance(name, str) and len(name.encode('utf-8')) <= 512
            and name == unicodedata.normalize('NFC', name)
            and not any(ord(c) < 32 or 127 <= ord(c) <= 159 for c in name)
            and not any(c in name for c in ['\\', ':', '%', '?', '#']), 'unsafe package path')
    require(all(p and p not in {'.','..'} and not p.endswith(('.', ' ')) for p in name.split('/')), 'unsafe package path')

def read_regular(root, name, limit):
    safe_path(name)
    fd = os.open(root, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        parts = name.split('/')
        for component in parts[:-1]:
            next_fd = os.open(component, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=fd)
            os.close(fd); fd = next_fd
        file = os.open(parts[-1], os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=fd)
        try:
            info = os.fstat(file)
            require(stat.S_ISREG(info.st_mode) and 0 < info.st_size <= limit, 'invalid file type or byte limit')
            chunks = []
            remaining = limit + 1
            while remaining:
                chunk = os.read(file, min(65536, remaining))
                if not chunk: break
                chunks.append(chunk); remaining -= len(chunk)
            data = b''.join(chunks)
            require(len(data) == info.st_size and len(data) <= limit, 'file changed or exceeded byte limit')
            return data
        finally: os.close(file)
    finally: os.close(fd)

def build(root, output, content_version, sequence, media_licenses=None, *, channel='stable', allow_drafts=False):
    require(channel in {'stable', 'pilot'} and type(allow_drafts) is bool, 'invalid package channel or draft option')
    require(not allow_drafts or channel == 'pilot', 'draft preview requires explicit pilot channel')
    root, output = Path(root).absolute(), Path(output).absolute()
    require(root.is_dir() and root == root.resolve(), 'input root must be a real canonical directory')
    require(not output.exists() and not output.is_symlink(), 'output is immutable and must not exist')
    require(output.parent.is_dir() and output.parent == output.parent.resolve(), 'output parent must be canonical')
    require(isinstance(content_version, str) and re.fullmatch(r'[0-9]{1,4}\.[0-9]{1,4}\.[0-9]{1,4}', content_version), 'invalid content version')
    require(type(sequence) is int and sequence > 0, 'positive release sequence required')
    require(not (root/'lessons').is_symlink(), 'lesson directory must not be a symlink')
    paths = sorted((root/'lessons').glob('*.md'))
    require(1 <= len(paths) <= 4000, 'need 1–4000 published or reviewed lessons')
    licenses = media_licenses or {}
    files, lessons, assets, capabilities, refs = {}, [], [], set(), set()
    renderer = 1
    for path in paths:
        name = 'lessons/' + path.name
        data = read_regular(root, name, 1048576)
        meta, blocks = parse_lesson(data.decode('utf-8'), for_release=not allow_drafts)
        if meta['status'] == 'draft':
            require(allow_drafts and channel == 'pilot', 'draft preview requires explicit pilot channel')
            require(meta['rights'] == 'original' or (isinstance(meta.get('license'), str)
                    and meta['license'].strip() and meta['license'] != 'NOASSERTION'), 'licensed draft requires explicit rights')
            capabilities.add('course.pilot-draft.v1')
            renderer = max(renderer, 2)
        elif meta['status'] == 'published':
            capabilities.add('course.published.v1')
            renderer = max(renderer, 3)
        require(path.name == meta['id'] + '.md', 'lesson filename must match stable ID')
        files[name] = data
        renderer = max(renderer, meta['minRendererVersion'])
        lessons.append(dict(id=meta['id'],revision=meta['revision'],path=name,sha256=digest(data),bytes=len(data)))
        for block in blocks:
            capabilities.add(CAPABILITIES[block['type']])
            if block['type'] == 'choice' and 'skill' in block: capabilities.add('course.reading-choice.v1')
            if block['type'] == 'illustration': refs.add(str(asset_path(block['asset'])))
    require(len({x['id'] for x in lessons}) == len(lessons), 'duplicate course identity')
    for name in sorted(refs):
        data = read_regular(root, name, 8*1048576)
        license = licenses.get(name)
        require(isinstance(license, str) and license.strip() and license != 'NOASSERTION' and len(license) <= 512, 'explicit media license required')
        extension = Path(name).suffix.lower()
        media_type = {'.png':'image/png','.jpg':'image/jpeg','.jpeg':'image/jpeg','.webp':'image/webp'}[extension]
        files[name] = data; assets.append(dict(path=name,sha256=digest(data),bytes=len(data),mediaType=media_type,license=license))
    require(len(assets) <= 10000 and len({unicodedata.normalize('NFC', p).lower() for p in files}) == len(files), 'duplicate paths or too many assets')
    total = sum(map(len, files.values())); require(total <= 256*1048576, 'unpacked payload exceeds limit')
    archive = io.BytesIO()
    with zipfile.ZipFile(archive, 'w', compression=zipfile.ZIP_DEFLATED, compresslevel=9, allowZip64=False) as out:
        for name, data in sorted(files.items()):
            safe_path(name)
            entry = zipfile.ZipInfo(name, date_time=(1980,1,1,0,0,0));entry.create_system=3
            entry.external_attr=(stat.S_IFREG|0o644)<<16;entry.compress_type=zipfile.ZIP_DEFLATED
            out.writestr(entry, data, compresslevel=9)
    payload = archive.getvalue();require(len(payload) <= 100*1048576, 'compressed payload exceeds limit')
    manifest = dict(formatVersion=2,repositoryID=REPOSITORY_ID,contentVersion=content_version,sequence=sequence,
                    schemaVersion=1,minRendererVersion=renderer,requiredCapabilities=sorted(capabilities),
                    packageSHA256=digest(payload),packageBytes=len(payload),maximumUnpackedBytes=total,
                    lessons=lessons,assets=assets)
    encoded = json.dumps(manifest, ensure_ascii=False, sort_keys=True, separators=(',',':')).encode('utf-8')
    require(len(encoded) <= 2*1048576, 'manifest exceeds limit')
    # Claim the output atomically. Existing directories, including a path
    # created after the initial check, are never replaced by rename().
    os.mkdir(output, mode=0o700)
    fd = os.open(output, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        for name, data in [('courses.zip', payload), ('manifest.json', encoded)]:
            file = os.open(name, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600, dir_fd=fd)
            with os.fdopen(file, 'wb') as handle:
                handle.write(data);handle.flush();os.fsync(handle.fileno())
    except BaseException:
        # Only this invocation's newly claimed output is eligible for cleanup.
        import shutil
        shutil.rmtree(output)
        raise
    finally: os.close(fd)
    return manifest

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source',required=True,type=Path);parser.add_argument('--output',required=True,type=Path)
    parser.add_argument('--content-version',required=True);parser.add_argument('--sequence',required=True,type=int)
    parser.add_argument('--media-licenses',type=Path)
    parser.add_argument('--channel', choices=['stable', 'pilot'], default='stable')
    parser.add_argument('--allow-drafts', action='store_true')
    args=parser.parse_args()
    licenses=json.loads(args.media_licenses.read_text()) if args.media_licenses else None
    result=build(args.source,args.output,args.content_version,args.sequence,licenses,channel=args.channel,allow_drafts=args.allow_drafts)
    print(json.dumps({'state':'unsigned-not-published','lessons':len(result['lessons']),'assets':len(result['assets']),
                      'packageSHA256':result['packageSHA256'],'output':str(args.output)}))
if __name__ == '__main__': main()
