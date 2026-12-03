import copy
import json
from pathlib import Path
import sys
import unittest

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from validate_authored_curriculum import audit, reject_reused_input


class AuthoredCurriculumTests(unittest.TestCase):
    def setUp(self):
        self.plan={x['id']:x for x in json.loads((ROOT/'planning/curriculum-v1.json').read_text())['lessons']}
        self.row=copy.deepcopy(json.loads((ROOT/'authoring/daily-connections.json').read_text())[0])

    def test_partial_corpus_cannot_claim_all400_delivery(self):
        self.assertFalse(audit([self.row],self.plan)['all400Complete'])
        with self.assertRaisesRegex(ValueError,'all400'):
            audit([self.row],self.plan,True)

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


if __name__=='__main__': unittest.main()
