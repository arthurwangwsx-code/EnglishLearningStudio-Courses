"""Serialize individually authored lesson material into renderer3 owner releases.

This does not generate teaching content from titles or claim human approval.
Every input, example, answer, model and transfer task comes from authoring/*.json.
"""
import argparse
import json
from pathlib import Path
from validate import ROOT, parse_lesson, require, unique_json


PILOT4_REVISIONS = {'food-dining-002': 2, 'grammar-patterns-001': 2,
                   'workplace-collaboration-003': 3, 'email-messaging-008': 3}
# Immutable mapping for 0.3.0: repeated compilation must not increment revisions.
PUBLISHED_REVISIONS = {identity: revision + 1 for identity, revision in PILOT4_REVISIONS.items()}
PUBLISHED_DEFAULT_REVISION = 2
PUBLISHED_LICENSE = (
    'Owner-authorized original educational content for official EnglishLearningStudio '
    'distribution and personal App use; independent teaching review pending.'
)


def material(row, plan):
    expected = plan[row['id']]
    level = expected['targetLevel']
    require(row['presentation'] in {'dialogue', 'paged', 'illustrated'}, 'invalid presentation')
    require(len(row['objectives']) >= 2 and len(row['questions']) >= 2, 'missing lesson goals or checks')
    require(row['context'].strip() and row['review'].strip(), 'missing context or retrieval review')
    source = row['input']
    require(source['type'] in {'dialogue', 'reading'}, 'authored input required')
    skills = ['grammar', 'vocabulary', 'writing', 'speaking']
    if expected['categoryId'] == 'pronunciation-listening': skills.append('pronunciation')
    if expected['categoryId'] == 'reading-information': skills.append('reading')
    blocks = [dict(id='context', type='text', page=1, required=True, markdown=row['context'])]
    if source['type'] == 'dialogue':
        skills.append('listening')
        roles = [dict(id=k, name=v) for k, v in source['roles'].items()]
        require(len(source['turns']) >= 6, 'dialogue needs a complete multi-turn situation')
        turns = [dict(id=f'turn-{i:02d}', roleId=t[0], english=t[1], chinese=t[2])
                 for i, t in enumerate(source['turns'], 1)]
        blocks.append(dict(id='lesson-input', type='dialogue', page=1, required=True, roles=roles, turns=turns))
        refs = [t['id'] for t in turns[-2:]]
    else:
        if 'reading' not in skills: skills.append('reading')
        require(source['english'].strip() and source['chinese'].strip(), 'bilingual reading material required')
        blocks.append(dict(id='lesson-input', type='text', page=1, required=True,
                           markdown='## ' + source['title'] + '\n\n' + source['english'] + '\n\n' + source['chinese']))
        refs = []
    if 'referenceTurns' in row['speaking']:
        chosen = row['speaking']['referenceTurns']
        require(source['type']=='dialogue' and isinstance(chosen,list) and len(chosen)<=80 and
                all(isinstance(x,str) for x in chosen) and len(set(chosen))==len(chosen) and
                all(x in {t['id'] for t in turns} for x in chosen), 'invalid authored speaking references')
        refs = chosen
    if row['presentation'] == 'illustrated':
        diagram = row['diagram']
        require(diagram['alt'].strip() and diagram['rows'], 'meaningful diagram and alt required')
        blocks.append(dict(id='scene-visual', type='illustration', page=1, required=True,
                           asset='assets/diagrams/' + row['id'] + '.png', alt=diagram['alt']))
    focus = row['language']
    blocks.append(dict(id='language-focus', type='grammar', page=2, required=True,
                       explanation=focus['explanation'],
                       examples=[dict(english=x[0], chinese=x[1]) for x in focus['examples']]))
    for i, q in enumerate(row['questions'], 1):
        require(len(q['choices']) >= 3 and 0 <= q['answer'] < len(q['choices']), 'three grounded options and valid answer required')
        blocks.append(dict(id=f'check-{i:02d}', type='choice', page=2, required=True,
                           prompt=q['prompt'], choices=[dict(id=f'option-{j+1}', text=v) for j,v in enumerate(q['choices'])],
                           correctChoiceId=f"option-{q['answer']+1}", explanation=q['explanation'],
                           skill='reading' if expected['categoryId']=='reading-information' or source['type']=='reading' else 'listening'))
    for key, page, name in [('guided', 3, 'guided-response'), ('transfer', 4, 'transfer-response')]:
        task = row[key]
        blocks.append(dict(id=name, type='writing', page=page, required=True, prompt=task['prompt'],
                           successCriteria=task['criteria'], referenceActivityIds=['lesson-input', 'language-focus'],
                           referenceAnswer=task['model'], minimumWords=task['words'][0], maximumWords=task['words'][1]))
    blocks.insert(-1, dict(id='say-it', type='speaking', page=3, required=True,
                          prompt=row['speaking']['prompt'], successCriteria=row['speaking']['criteria'], referenceTurnIds=refs))
    blocks.append(dict(id='retrieval-review', type='text', page=4, required=True, markdown=row['review']))
    meta = dict(schemaVersion=1, minRendererVersion=3, id=row['id'],
                revision=PUBLISHED_REVISIONS.get(row['id'], PUBLISHED_DEFAULT_REVISION), categoryId=expected['categoryId'],
                title=expected['title'], titleEnglish=row['titleEnglish'], targetLevel=level,
                minutes={'A1':10,'A2':12,'B1':15,'B2':18}[level], presentation=row['presentation'],
                objectives=row['objectives'], skills=skills, status='published', rights='original',
                license=PUBLISHED_LICENSE,
                extensions={'authoring':'individually-authored-owner-release', 'humanReview':'pending',
                            'publicationAuthorization':'owner-20261205', 'audience':'adult'})
    chunks = ['# ' + meta['title'] + ' · ' + meta['titleEnglish'],
              '> Published original lesson. Independent teaching review remains pending; feedback may lead to future revisions.']
    for kind, obj in [('els-meta',meta), *[('els-block',b) for b in blocks]]:
        chunks.append('```' + kind + '\n' + json.dumps(obj, ensure_ascii=False, indent=2) + '\n```')
    result = '\n\n'.join(chunks) + '\n'
    parse_lesson(result, for_release=True)
    return result


def main():
    ap = argparse.ArgumentParser(description=__doc__);ap.add_argument('--check', action='store_true');args=ap.parse_args()
    plan = {x['id']:x for x in json.loads((ROOT/'planning/curriculum-v1.json').read_text())['lessons']}
    authored = []
    for path in sorted((ROOT/'authoring').glob('*.json')):
        rows = json.loads(path.read_text(encoding='utf-8'), object_pairs_hook=unique_json)
        require(isinstance(rows,list), 'authoring file must contain individually written records')
        authored.extend(rows)
    require(len({x['id'] for x in authored})==len(authored), 'duplicate authored course identity')
    for row in authored:
        require(row['id'] in plan, 'unplanned course ID')
        output = ROOT/'lessons'/(row['id']+'.md');content=material(row, plan)
        if args.check: require(output.exists() and output.read_text(encoding='utf-8')==content, 'authored Markdown drift: '+row['id'])
        else: output.parent.mkdir(exist_ok=True);output.write_text(content, encoding='utf-8')
    print(json.dumps({'individuallyAuthored':len(authored),'declaredPublishedLessons':len(authored),
                      'humanReviewed':0,'mode':'check' if args.check else 'serialize'}))


if __name__=='__main__': main()
