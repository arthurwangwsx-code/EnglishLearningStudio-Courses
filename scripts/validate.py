"""Content-contract validator. Not an App parser, installer or security qualification."""
import json
import hashlib
import re
import stat
import struct
from collections import Counter
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
ID = re.compile(r"[a-z][a-z0-9-]{0,95}\Z")
TYPES = {
    'text': {'markdown'}, 'dialogue': {'roles', 'turns'},
    'grammar': {'explanation', 'examples'},
    'choice': {'prompt', 'choices', 'correctChoiceId', 'explanation'},
    'speaking': {'prompt', 'successCriteria', 'referenceTurnIds'},
    'writing': {'prompt', 'successCriteria', 'referenceActivityIds', 'referenceAnswer', 'minimumWords', 'maximumWords'},
    'illustration': {'asset', 'alt', 'brief'},
}
META = {'schemaVersion', 'minRendererVersion', 'id', 'revision', 'categoryId', 'title',
        'titleEnglish', 'targetLevel', 'minutes', 'presentation', 'objectives', 'skills', 'status', 'rights'}

def require(test, message):
    if not test:
        raise ValueError(message)

def unique_json(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, 'duplicate JSON key: ' + key)
        result[key] = value
    return result

def text(value):
    return isinstance(value, str) and bool(value.strip())

def unique_ids(rows):
    ids = [x.get('id') for x in rows]
    require(all(isinstance(x, str) and ID.fullmatch(x) for x in ids), 'invalid stable ID')
    require(len(set(ids)) == len(ids), 'duplicate stable ID')
    return set(ids)

def asset_path(value):
    require(text(value) and not any(c in value for c in ['\\', '%', ':', '?', '#']), 'invalid asset path')
    p = PurePosixPath(value)
    require(not p.is_absolute() and '..' not in p.parts and p.parts[0] == 'assets' and all(part not in {'', '.', '..'} for part in value.split('/')), 'asset outside package')
    require(p.suffix.lower() in {'.png', '.jpg', '.jpeg', '.webp'}, 'unsupported image format')
    return p

def parse_lesson(source, for_release=False):
    require(len(source.encode('utf-8')) <= 1_048_576, 'lesson exceeds 1 MiB')
    fences = re.findall(r'^```([^\n]*)\n(.*?)\n```[ \t]*$', source, re.M | re.S)
    require(fences and fences[0][0] == 'els-meta', 'metadata fence must be first')
    require(all(name in {'els-meta', 'els-block'} for name, _ in fences), 'unknown fenced contract')
    require(sum(name == 'els-meta' for name, _ in fences) == 1, 'one metadata object required')
    values = [json.loads(body, object_pairs_hook=unique_json) for _, body in fences]
    require(all(isinstance(x, dict) for x in values), 'contract objects required')
    m, blocks = values[0], values[1:]
    require(META <= set(m) <= META | {'extensions', 'license', 'reviewedBy'}, 'metadata fields differ from v1')
    require(type(m['schemaVersion']) is int and m['schemaVersion'] == 1, 'unsupported schema')
    require(type(m['minRendererVersion']) is int and m['minRendererVersion'] in {1, 2, 3}, 'unsupported renderer')
    require(type(m['revision']) is int and m['revision'] > 0, 'invalid revision')
    require(type(m['minutes']) is int and 1 <= m['minutes'] <= 30, 'invalid duration')
    require(m['targetLevel'] in {'A1','A2','B1','B2'}, 'invalid level')
    require(m['presentation'] in {'dialogue','paged','illustrated'}, 'unknown presentation')
    require(m['status'] in {'draft','published','reviewed'}, 'unknown editorial state')
    require(m['rights'] in {'original','licensed'}, 'rights declaration required')
    if m['status'] == 'published':
        require(m['minRendererVersion'] >= 3, 'published content requires renderer3')
        require(text(m.get('license')) and m['license'] != 'NOASSERTION',
                'published content requires explicit distribution rights')
    if m['status'] == 'reviewed':
        require(text(m.get('reviewedBy')) and text(m.get('license')) and m['license'] != 'NOASSERTION', 'editorial review and license required')
    for key in ['title','titleEnglish']:
        require(text(m[key]), 'missing title')
    for key in ['objectives','skills']:
        require(isinstance(m[key], list) and 1 <= len(m[key]) <= 10 and all(text(x) for x in m[key]), 'missing objectives/skills')
    require(1 <= len(blocks) <= 64, 'block count out of range')
    unique_ids([m]); unique_ids([{'id':m['categoryId']}]); unique_ids(blocks)
    turns = set(); references = []; pages = set()
    for b in blocks:
        kind = b.get('type')
        require(kind in TYPES, 'unknown required block; never silently remove a task')
        required = TYPES[kind] - {'referenceTurnIds','brief'}
        optional = {'skill'} if kind == 'choice' and m['minRendererVersion'] >= 2 else set()
        require({'id','type','page','required'} | required <= set(b) <= {'id','type','page','required','extensions'} | TYPES[kind] | optional, 'invalid block fields')
        require(type(b['required']) is bool and type(b['page']) is int and 1 <= b['page'] <= 20, 'invalid page/required')
        pages.add(b['page'])
        if kind == 'dialogue':
            require(1 <= len(b['roles']) <= 8 and 1 <= len(b['turns']) <= 80, 'invalid role/turn count')
            roles = unique_ids(b['roles']); ids = unique_ids(b['turns'])
            require(not (turns & ids), 'duplicate turn ID across blocks'); turns |= ids
            require(all(text(x.get('name')) for x in b['roles']), 'role name required')
            require(all(t.get('roleId') in roles and text(t.get('english')) and len(t['english']) <= 1200 and text(t.get('chinese')) for t in b['turns']), 'invalid dialogue turn')
        elif kind == 'choice':
            if 'skill' in b:
                require(isinstance(b['skill'], str) and b['skill'] in {'reading', 'listening', 'vocabulary', 'grammar'} and b['skill'] in m['skills'], 'invalid activity skill')
            require(2 <= len(b['choices']) <= 8, 'invalid choices')
            ids = unique_ids(b['choices'])
            require(b['correctChoiceId'] in ids and all(text(x.get('text')) for x in b['choices']) and text(b['explanation']) and text(b['prompt']), 'invalid answer/rationale')
        elif kind == 'speaking':
            require(text(b['prompt']) and 1 <= len(b['successCriteria']) <= 8 and all(text(x) for x in b['successCriteria']), 'speaking task needs criteria')
            references.extend(b.get('referenceTurnIds', []))
        elif kind == 'writing':
            require(m['minRendererVersion'] >= 2 and 'writing' in m['skills'], 'writing requires renderer2 or later and declared skill')
            require(text(b['prompt']) and len(b['prompt']) <= 20000, 'writing prompt required')
            require(isinstance(b['successCriteria'], list) and 1 <= len(b['successCriteria']) <= 8 and all(text(x) and len(x) <= 20000 for x in b['successCriteria']), 'writing criteria required')
            require(text(b['referenceAnswer']) and len(b['referenceAnswer']) <= 6000, 'writing reference answer required')
            require(type(b['minimumWords']) is int and type(b['maximumWords']) is int and 1 <= b['minimumWords'] <= b['maximumWords'] <= 2000, 'invalid suggested word range')
            ids = b['referenceActivityIds']
            require(isinstance(ids, list) and 1 <= len(ids) <= 20 and all(text(x) for x in ids) and len(set(ids)) == len(ids), 'invalid writing references')
            require(all(any(other['id'] == ref and other['id'] != b['id'] and other['type'] not in {'choice', 'speaking', 'writing'} and other['page'] <= b['page'] for other in blocks) for ref in ids), 'dangling or task/forward writing reference')
        elif kind == 'grammar':
            require(text(b['explanation']) and 2 <= len(b['examples']) <= 10 and all(text(x.get('english')) and text(x.get('chinese')) for x in b['examples']), 'grammar needs explanation/examples')
        elif kind == 'text':
            require(text(b['markdown']), 'empty text block')
        elif kind == 'illustration':
            require(text(b['alt']), 'image needs accessible description')
            if b['asset'] is None:
                require(not for_release and m['status'] == 'draft' and text(b.get('brief')), 'missing final art')
            else:
                asset_path(b['asset'])
    require(pages == set(range(1, max(pages)+1)), 'pages must be contiguous')
    require(set(references) <= turns, 'dangling turn reference')
    if for_release:
        require(m['status'] in {'published','reviewed'} and text(m.get('license')) and m['license'] != 'NOASSERTION',
                'published status or editorial review and license required')
    return m, blocks

def validate_plan(plan):
    require(plan['schemaVersion'] == 1 and plan['status'] == 'planned', 'invalid plan')
    cats, lessons = plan['categories'], plan['lessons']
    unique_ids(cats); unique_ids(lessons)
    require(len(cats) >= 20, 'at least 20 categories required')
    counts = Counter(x['categoryId'] for x in lessons)
    require(set(counts) == {x['id'] for x in cats}, 'unknown or empty category')
    require(all(counts[x['id']] >= 20 and counts[x['id']] == x['plannedLessons'] for x in cats), 'each category needs at least 20 planned lessons')
    require(all(x['status'] == 'planned' and text(x['title']) for x in lessons), 'plans are not published content')
    for cat in cats:
        rows = [x for x in lessons if x['categoryId'] == cat['id']]
        require(len({x['title'] for x in rows}) == len(rows), 'duplicate topic in category')
        require({x['order'] for x in rows} == set(range(1,len(rows)+1)), 'invalid lesson order')
        require(Counter(x['targetLevel'] for x in rows) == {'A1':5,'A2':5,'B1':5,'B2':5}, 'v1 progression must cover four levels')
    return len(cats), len(lessons)

def validate_media(root, blocks):
    """Repository preflight only; the App must still decode authenticated bytes."""
    count = 0
    for block in blocks:
        if block['type'] != 'illustration' or block['asset'] is None:
            continue
        relative = asset_path(block['asset'])
        path = root / relative
        for parent in [path, *path.parents]:
            require(not parent.is_symlink(), 'symlink media forbidden')
            if parent == root:
                break
        require(path.is_file() and stat.S_ISREG(path.stat().st_mode), 'missing media')
        require(0 < path.stat().st_size <= 8 * 1024 * 1024, 'media byte limit')
        with path.open('rb') as handle:
            data = handle.read(8 * 1024 * 1024 + 1)
        require(len(data) <= 8 * 1024 * 1024, 'media byte limit')
        record_path = path.with_suffix('.provenance.json')
        require(not record_path.is_symlink() and record_path.is_file() and record_path.stat().st_size <= 131072, 'missing media provenance')
        record = json.loads(record_path.read_text(encoding='utf-8'), object_pairs_hook=unique_json)
        require(record.get('format') == 1 and record.get('asset') == str(relative), 'media identity mismatch')
        require(record.get('byteCount') == len(data) and record.get('sha256') == hashlib.sha256(data).hexdigest(), 'media digest mismatch')
        require(data[:8] == b'\x89PNG\r\n\x1a\n' and data[12:16] == b'IHDR' and len(data) >= 33, 'preview requires PNG header')
        width, height = struct.unpack('>II', data[16:24])
        require(0 < width <= 4096 and 0 < height <= 4096 and width * height <= 16000000, 'media pixel limit')
        require((record.get('width'), record.get('height')) == (width, height), 'media dimensions mismatch')
        prompt = record.get('prompt', '')
        require(isinstance(prompt, str) and re.fullmatch(r'docs/media/[a-z0-9-]+-prompt\.txt', prompt), 'invalid prompt path')
        require((root / prompt).is_file() and not (root / prompt).is_symlink(), 'missing original prompt')
        require(text(record.get('origin')) and text(record.get('distributionScope')) and record.get('editorialStatus', '').startswith('draft;'), 'missing media origin or review boundary')
        count += 1
    return count

def main():
    plan = json.loads((ROOT/'planning/curriculum-v1.json').read_text(encoding='utf-8'))
    categories, lessons = validate_plan(plan)
    planned = {x['id']:x for x in plan['lessons']}
    parsed = [parse_lesson(p.read_text(encoding='utf-8')) for p in sorted((ROOT/'examples').glob('*.md'))]
    samples = [metadata for metadata, _ in parsed]
    media = sum(validate_media(ROOT, blocks) for _, blocks in parsed)
    unique_ids(samples)
    for sample in samples:
        require(sample['id'] in planned and sample['categoryId'] == planned[sample['id']]['categoryId'] and sample['targetLevel'] == planned[sample['id']]['targetLevel'], 'sample differs from plan')
    require(len(samples) >= 3 and {x['presentation'] for x in samples} == {'dialogue','paged','illustrated'}, 'examples must cover all three presentations')
    print(json.dumps({
        'scope':'planning-and-format-examples',
        'categories':categories,'plannedLessons':lessons,
        'formatDraftExamples':len(samples),'reviewedLessons':0,'publishedLessons':0,
        'localMediaPreflight':media,'appIntegrationVerified':False,
        'summaryNotes':{
            'formatDraftExamples':'Counts examples/ only, not the substantive courses in lessons/.',
            'publishedLessons':'Legacy format-example release count only; published authored courses and remote channels are not counted or assessed here.',
            'appIntegrationVerified':'Not checked by this repository-only command; false does not mean the App has no courses.'
        },
        'authoredContentAuditCommand':'python3 -B scripts/validate_authored_curriculum.py --require-complete'
    }))

if __name__ == '__main__':
    main()
