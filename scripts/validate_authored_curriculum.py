"""Audit substantive authored material separately from planning and human review."""
import argparse
from collections import Counter
import hashlib
import json
import math
import re
from pathlib import Path
from validate import ROOT, parse_lesson, require, validate_media, unique_json


def english_words(value): return re.findall(r"[A-Za-z]+(?:['’-][A-Za-z]+)*", value)


def validate_bar_data(diagram):
    """Keep the original chart's labels, values and zero-based scale honest."""
    maximum, step = diagram.get('yMaximum'), diagram.get('yStep')
    require(type(maximum) in {int, float} and type(step) in {int, float} and
            math.isfinite(maximum) and math.isfinite(step) and maximum > 0 and step > 0,
            'chart axis must be finite and positive')
    ticks = maximum / step
    require(2 <= ticks <= 10 and abs(round(ticks) - ticks) < 0.000001,
            'chart axis needs two to ten equal intervals')
    rows = diagram.get('rows', [])
    require(len(diagram.get('columns', [])) == 2 and 2 <= len(rows) <= 5 and
            isinstance(diagram.get('unit'), str) and diagram['unit'].strip(), 'chart unit and two-column data required')
    labels = set()
    for row in rows:
        require(isinstance(row, list) and len(row) == 2 and all(isinstance(x, str) for x in row), 'chart row requires label and value strings')
        require(1 <= len(row[0]) <= 16 and row[0] not in labels, 'chart labels must be short and unique')
        labels.add(row[0])
        try: value = float(row[1])
        except ValueError: raise ValueError('chart value must be numeric')
        require(math.isfinite(value) and 0 <= value <= maximum, 'chart value outside zero-based scale')


def reject_reused_input(materials):
    """Reject exact reuse and near-identical prose even after small name swaps."""
    previous = []
    for identity, value in materials:
        words = english_words(value.lower())
        normalized = ' '.join(words)
        shingles = set(zip(words, words[1:], words[2:]))
        for other, other_text, other_shingles in previous:
            union = shingles | other_shingles
            similarity = len(shingles & other_shingles) / len(union) if union else 0
            require(normalized != other_text and similarity < 0.70,
                    'reused or near-identical input material: '+other+' / '+identity)
        previous.append((identity, normalized, shingles))


def validate_coverage(ids, plan, require_complete=False):
    """Check identities and category coverage without reading or grading content."""
    ids = list(ids)
    require(len(set(ids))==len(ids), 'duplicate authored identity')
    require(set(ids)<=set(plan), 'unknown authored ID')
    counts=Counter(plan[identity]['categoryId'] for identity in ids)
    if require_complete:
        require(set(ids)==set(plan), 'all400 planned IDs must have real authored files')
        require(len(counts)>=20 and all(n>=20 for n in counts.values()), 'each category needs20 complete lessons')
    return counts


def audit(rows, plan, require_complete=False):
    ids = [r['id'] for r in rows]
    counts=validate_coverage(ids,plan,require_complete)
    materials=[];presentations=Counter();levels=Counter();statuses=Counter()
    for row in rows:
        p=plan[row['id']];levels[p['targetLevel']]+=1;presentations[row['presentation']]+=1
        source=row['input'];spoken=' '.join(t[1] for t in source['turns']) if source['type']=='dialogue' else source['english']
        materials.append((row['id'],spoken))
        require(len(english_words(spoken)) >= {'A1':45,'A2':75,'B1':105,'B2':140}[p['targetLevel']], 'input too short for a complete situation: '+row['id'])
        require(len(row['language']['examples'])>=3 and len(row['language']['explanation'])>=70, 'language point lacks explanation/examples: '+row['id'])
        require(len(row['review'])>=110 and row['review'].count('?')+row['review'].count('？')>=2, 'retrieval review lacks questions: '+row['id'])
        require(len(row['questions'])>=2, 'missing applications')
        for q in row['questions']:
            require(len(q['choices'])>=3 and len(set(q['choices']))==len(q['choices']) and
                    type(q['answer']) is int and 0<=q['answer']<len(q['choices']) and
                    len(q['explanation'])>=35, 'ambiguous options or missing rationale')
        for name in ['guided','transfer']:
            t=row[name];n=len(english_words(t['model']))
            require(t['words'][0]<=n<=t['words'][1], 'model outside suggested range: '+row['id']+'/'+name)
            require(len(t['criteria'])>=3 and len(t['prompt'])>=40, 'productive task missing meaningful criteria')
        require(row['guided']['model']!=row['transfer']['model'] and row['guided']['prompt']!=row['transfer']['prompt'], 'transfer repeats guided task')
        text=(ROOT/'lessons'/(row['id']+'.md')).read_text(encoding='utf-8');m,blocks=parse_lesson(text)
        require(m['categoryId']==p['categoryId'] and m['targetLevel']==p['targetLevel'] and m['title']==p['title'], 'catalog mismatch')
        require(m['status'] in {'draft','published'} and not m.get('reviewedBy'), 'do not fabricate approval')
        require(isinstance(m.get('extensions'),dict) and m['extensions'].get('humanReview')=='pending',
                'authored corpus must preserve its pending human review status')
        statuses[m['status']]+=1
        if p['categoryId'] == 'pronunciation-listening':
            require('pronunciation' in m['skills'] and 'listening' in m['skills'] and source['type']=='dialogue',
                    'pronunciation lessons need declared skills and playable dialogue input')
        if p['categoryId'] == 'reading-information':
            require('reading' in m['skills'] and all(b.get('skill')=='reading' for b in blocks if b['type']=='choice'),
                    'reading lessons need declared reading skills and text-grounded reading checks')
        require(sum(b['type']=='writing' for b in blocks)>=2 and any(b['type']=='speaking' for b in blocks), 'missing guided/transfer or oral practice')
        if row['presentation']=='illustrated':
            if row['diagram'].get('type') == 'bars': validate_bar_data(row['diagram'])
            validate_media(ROOT, blocks)
            asset=next(b['asset'] for b in blocks if b['type']=='illustration')
            provenance=json.loads((ROOT/asset).with_suffix('.provenance.json').read_text())
            brief=(ROOT/provenance['prompt']).read_text(encoding='utf-8')
            require(brief.startswith('Original teaching diagram brief\n') and
                    json.loads(brief.partition('\n')[2])==row['diagram'],
                    'media brief differs from authored diagram; regenerate media: '+row['id'])
    reject_reused_input(materials)
    if require_complete:
        require(set(presentations)=={'dialogue','paged','illustrated'}, 'missing a native presentation')
    return {'scope':'authored-content-automatic-check',
            'plannedLessons':len(plan),'missingPlannedLessons':len(set(plan)-set(ids)),
            'authoredLessons':len(rows),'selfCheckedForPersonalPreview':len(rows),'humanReviewedLessons':0,
            'declaredPublishedLessons':statuses['published'],'draftLessons':statuses['draft'],
            'categoryCounts':dict(sorted(counts.items())),'levelCounts':dict(sorted(levels.items())),
            'presentations':dict(sorted(presentations.items())),'all400Complete':set(ids)==set(plan),
            'publicationVerification':'Metadata publication status is counted; remote publication, signed-channel activation and App installation are not assessed here.'}


def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--require-complete',action='store_true');args=ap.parse_args()
    plan={x['id']:x for x in json.loads((ROOT/'planning/curriculum-v1.json').read_text())['lessons']}
    rows=[r for p in sorted((ROOT/'authoring').glob('*.json')) for r in json.loads(p.read_text(encoding='utf-8'),object_pairs_hook=unique_json)]
    print(json.dumps(audit(rows,plan,args.require_complete),ensure_ascii=False))


if __name__=='__main__': main()
