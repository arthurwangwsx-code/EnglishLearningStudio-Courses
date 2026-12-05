import copy
import json
from pathlib import Path
import sys
import unittest

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from validate_authored_curriculum import audit, reject_reused_input, validate_bar_data, validate_coverage
from compile_authored_lessons import material
from validate import parse_lesson


class AuthoredCurriculumTests(unittest.TestCase):
    def setUp(self):
        self.plan={x['id']:x for x in json.loads((ROOT/'planning/curriculum-v1.json').read_text())['lessons']}
        self.row=copy.deepcopy(json.loads((ROOT/'authoring/daily-connections.json').read_text())[0])

    def test_partial_corpus_cannot_claim_all400_delivery(self):
        result=audit([self.row],self.plan)
        self.assertFalse(result['all400Complete'])
        self.assertEqual(result['plannedLessons'],400)
        self.assertEqual(result['missingPlannedLessons'],399)
        with self.assertRaisesRegex(ValueError,'all400'):
            audit([self.row],self.plan,True)

    def test_complete_coverage_accepts_every_planned_identity(self):
        counts=validate_coverage(list(self.plan),self.plan,True)
        self.assertEqual(len(counts),20)
        self.assertEqual(sum(counts.values()),400)
        self.assertEqual(set(counts.values()),{20})

    def test_missing_category_fails_before_content_is_read(self):
        ids=[identity for identity,item in self.plan.items()
             if item['categoryId']!='reading-information']
        self.assertEqual(len(ids),380)
        # Coverage loss must fail before reading any lesson bodies or media.
        with self.assertRaisesRegex(ValueError,'all400'):
            audit([{'id':identity} for identity in ids],self.plan,True)

    def test_same_total_cannot_hide_a_missing_identity_with_a_duplicate(self):
        ids=list(self.plan)
        ids[-1]=ids[0]
        self.assertEqual(len(ids),400)
        with self.assertRaisesRegex(ValueError,'duplicate authored identity'):
            validate_coverage(ids,self.plan,True)

    def test_same_total_cannot_replace_a_planned_identity_with_an_unknown_one(self):
        ids=list(self.plan)
        ids[-1]='unplanned-replacement-001'
        self.assertEqual(len(ids),400)
        with self.assertRaisesRegex(ValueError,'unknown authored ID'):
            validate_coverage(ids,self.plan,True)

    def test_pronunciation_lessons_are_discoverable_by_declared_skill(self):
        self.row['id']='pronunciation-listening-001'
        meta,blocks=parse_lesson(material(self.row,self.plan))
        self.assertIn('pronunciation',meta['skills'])
        self.assertIn('listening',meta['skills'])
        self.assertTrue(any(b['type']=='dialogue' for b in blocks))

    def test_other_categories_are_not_all_relabelled_as_pronunciation(self):
        meta,_=parse_lesson(material(self.row,self.plan))
        self.assertNotIn('pronunciation',meta['skills'])

    def test_readable_dialogue_keeps_reading_discovery_and_assessment(self):
        self.row['id']='reading-information-003'
        meta,blocks=parse_lesson(material(self.row,self.plan))
        self.assertIn('reading',meta['skills'])
        self.assertIn('listening',meta['skills'])
        self.assertTrue(all(b['skill']=='reading' for b in blocks if b['type']=='choice'))

    def test_ordinary_listening_lesson_keeps_listening_checks(self):
        _,blocks=parse_lesson(material(self.row,self.plan))
        self.assertTrue(all(b['skill']=='listening' for b in blocks if b['type']=='choice'))

    def test_authored_demo_selection_survives_the_renderer_contract(self):
        for chosen in [['turn-01','turn-03'], []]:
            with self.subTest(chosen=chosen):
                self.row['speaking']['referenceTurns']=chosen
                _,blocks=parse_lesson(material(self.row,self.plan))
                self.assertEqual(next(b for b in blocks if b['type']=='speaking')['referenceTurnIds'],chosen)

    def test_authored_demo_cannot_reference_a_missing_turn(self):
        self.row['speaking']['referenceTurns']=['turn-99']
        with self.assertRaisesRegex(ValueError,'authored speaking references'):
            material(self.row,self.plan)

    def test_name_changes_do_not_hide_reused_teaching_input(self):
        a='Maya takes the morning train to the museum. She buys a ticket at the desk, checks the map, and asks where the afternoon workshop begins. The assistant explains that the room is upstairs, beside the reading area.'
        with self.assertRaisesRegex(ValueError,'near-identical'):
            reject_reused_input([('one',a),('two',a.replace('Maya','Rosa'))])

    def test_different_situations_with_common_language_are_allowed(self):
        reject_reused_input([('one','Could you tell me when the train leaves? I need to arrive before lunch.'),('two','Could you tell me where to put the chairs? The floor must stay clear for our visitors.')])

    def test_empty_input_does_not_count_as_authored(self):
        self.row['input']['turns']=[]
        with self.assertRaisesRegex(ValueError,'input too short'):
            audit([self.row],self.plan)

    def test_invalid_answer_is_rejected(self):
        self.row['questions'][0]['answer']=99
        with self.assertRaisesRegex(ValueError,'ambiguous options'):
            audit([self.row],self.plan)

    def test_word_limit_and_fake_human_review_are_not_relaxed(self):
        self.row['guided']['words']=[1000,1200]
        with self.assertRaisesRegex(ValueError,'model outside'):
            audit([self.row],self.plan)

    def test_changed_diagram_cannot_silently_reuse_old_rendered_material(self):
        row=copy.deepcopy(json.loads((ROOT/'authoring/daily-connections.json').read_text())[-1])
        row['diagram']['rows'][0][1]='A different event time that the image does not show'
        with self.assertRaisesRegex(ValueError,'authored diagram'):
            audit([row],self.plan)

    def test_chart_accepts_a_true_zero_count_with_a_consistent_unit(self):
        validate_bar_data(dict(columns=['Month','Participants'], rows=[['Jan','0'],['Feb','20']],
                               unit='Participants', yMaximum=40, yStep=10))

    def test_chart_rejects_misleading_out_of_scale_or_nonfinite_values(self):
        for invalid in ['-1', '41', 'nan', 'inf', 'twenty']:
            with self.subTest(invalid=invalid), self.assertRaisesRegex(ValueError,'chart value'):
                validate_bar_data(dict(columns=['Month','Participants'], rows=[['Jan',invalid],['Feb','20']],
                                       unit='Participants', yMaximum=40, yStep=10))

    def test_chart_rejects_invalid_axis_and_duplicate_categories(self):
        for maximum,step,rows in [(float('inf'),10,[['Jan','10'],['Feb','20']]),
                                   (40,0,[['Jan','10'],['Feb','20']]),
                                   (40,15,[['Jan','10'],['Feb','20']]),
                                   (40,10,[['Jan','10'],['Jan','20']])]:
            with self.subTest(maximum=maximum,step=step,rows=rows), self.assertRaisesRegex(ValueError,'chart'):
                validate_bar_data(dict(columns=['Month','Participants'], rows=rows,unit='Participants',yMaximum=maximum,yStep=step))


if __name__=='__main__': unittest.main()
