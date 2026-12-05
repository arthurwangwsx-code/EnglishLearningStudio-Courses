import importlib.util
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('contract', ROOT / 'scripts/validate.py')
contract = importlib.util.module_from_spec(spec)
spec.loader.exec_module(contract)


class ReadingWritingContractTests(unittest.TestCase):
    def test_planned_email_pilot_has_real_tasks_but_is_not_a_release(self):
        source = (ROOT / 'examples/email-messaging-008.md').read_text()
        meta, blocks = contract.parse_lesson(source)
        self.assertEqual((meta['id'], meta['categoryId'], meta['targetLevel']), ('email-messaging-008', 'email-messaging', 'A2'))
        reading = next(b for b in blocks if b['id'] == 'reply-day')
        writing = next(b for b in blocks if b['id'] == 'write-reply')
        self.assertEqual(reading['skill'], 'reading')
        self.assertEqual((meta['revision'], meta['status']), (2, 'draft'))
        self.assertEqual(reading['correctChoiceId'], 'thursday')
        notice = next(b for b in blocks if b['id'] == 'notice')['markdown']
        self.assertIn('by Thursday', notice)
        self.assertIn('at eleven in Room C', notice)
        self.assertEqual(writing['referenceActivityIds'], ['notice', 'deadline-language'])
        self.assertIn('Room C at eleven', writing['referenceAnswer'])
        self.assertTrue(any(b['id'] == 'reply-checklist' for b in blocks))
        with self.assertRaises(ValueError):
            contract.parse_lesson(source, for_release=True)

    def source(self):
        return (ROOT / 'tests/fixtures/reading-writing-v2.md').read_text()

    def test_explicit_reading_grammar_and_writing_are_separate(self):
        meta, blocks = contract.parse_lesson(self.source())
        self.assertEqual(meta['minRendererVersion'], 2)
        self.assertEqual(blocks[1]['skill'], 'reading')
        self.assertEqual(blocks[2]['skill'], 'grammar')
        self.assertEqual(blocks[3]['type'], 'writing')
        self.assertEqual(blocks[3]['referenceActivityIds'], ['notice'])
        with self.assertRaises(ValueError):
            contract.parse_lesson(self.source(), for_release=True)

    def test_same_swift_negative_cases(self):
        replacements = [
            ('"minRendererVersion":2', '"minRendererVersion":1'),
            ('"minRendererVersion":2', '"minRendererVersion":4'),
            ('"skill":"reading"', '"skill":null'),
            ('"skill":"reading"', '"skill":"writing"'),
            ('"skills":["reading","writing","grammar"]', '"skills":["writing","grammar"]'),
            ('"referenceActivityIds":["notice"]', '"referenceActivityIds":["missing"]'),
            ('"referenceActivityIds":["notice"]', '"referenceActivityIds":["write-reply"]'),
            ('"referenceActivityIds":["notice"]', '"referenceActivityIds":["reply-day"]'),
            ('"referenceActivityIds":["notice"]', '"referenceActivityIds":["notice","notice"]'),
            ('"minimumWords":20', '"minimumWords":0'),
            ('"maximumWords":40', '"maximumWords":10'),
        ]
        for old, new in replacements:
            with self.subTest(value=new):
                self.assertIn(old, self.source())
                with self.assertRaises(ValueError):
                    contract.parse_lesson(self.source().replace(old, new))

    def test_old_renderer_cannot_hide_skill_null(self):
        source = (ROOT / 'examples/food-dining-002.md').read_text()
        self.assertIn('"type": "choice"', source)
        with self.assertRaises(ValueError):
            contract.parse_lesson(source.replace('"type": "choice"', '"type": "choice", "skill": null'))


if __name__ == '__main__':
    unittest.main()
