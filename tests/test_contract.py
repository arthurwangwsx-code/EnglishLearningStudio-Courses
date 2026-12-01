import copy
import importlib.util
import json
from pathlib import Path
import unittest
import tempfile
import shutil

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('validate', ROOT/'scripts/validate.py')
v = importlib.util.module_from_spec(spec); spec.loader.exec_module(v)

class ContractTests(unittest.TestCase):
    def source(self):
        return (ROOT/'examples/food-dining-002.md').read_text(encoding='utf-8')
    def test_all_plans_and_examples(self):
        v.main()
    def test_unknown_schema_rejected(self):
        with self.assertRaisesRegex(ValueError,'unsupported schema'):
            v.parse_lesson(self.source().replace('"schemaVersion": 1','"schemaVersion": 2'))
    def test_duplicate_ids_rejected(self):
        with self.assertRaisesRegex(ValueError,'duplicate stable ID'):
            v.parse_lesson(self.source().replace('turn-02','turn-01'))
    def test_unknown_task_is_not_silently_skipped(self):
        with self.assertRaisesRegex(ValueError,'unknown required block'):
            v.parse_lesson(self.source().replace('"type": "choice"','"type": "run-code"'))
    def test_answer_must_reference_a_choice(self):
        with self.assertRaisesRegex(ValueError,'invalid answer'):
            v.parse_lesson(self.source().replace('"correctChoiceId": "no"','"correctChoiceId": "missing"'))
    def test_draft_never_counts_as_release(self):
        with self.assertRaisesRegex(ValueError,'editorial review'):
            v.parse_lesson(self.source(),for_release=True)
    def test_images_stay_in_package(self):
        for value in ['../x.png','/assets/x.png','assets/../../x.png','https://example.com/x.png','assets/x.svg','assets\\x.png','assets/%2e%2e/x.png','assets//x.png','assets/./x.png','assets/x.png?track=1']:
            with self.subTest(path=value), self.assertRaises(ValueError):v.asset_path(value)
        self.assertEqual(str(v.asset_path('assets/office/map.png')),'assets/office/map.png')
    def test_missing_art_cannot_release(self):
        with self.assertRaisesRegex(ValueError,'missing final art'):
            v.parse_lesson((ROOT/'fixtures/legacy/workplace-collaboration-003-v1.md').read_text(encoding='utf-8'),for_release=True)

    def test_real_office_media_has_matching_provenance_and_remains_draft(self):
        meta, blocks = v.parse_lesson((ROOT/'examples/workplace-collaboration-003.md').read_text(encoding='utf-8'))
        self.assertEqual(meta['revision'], 2); self.assertEqual(meta['status'], 'draft')
        self.assertEqual(v.validate_media(ROOT, blocks), 1)
        with self.assertRaisesRegex(ValueError, 'editorial review'):
            v.parse_lesson((ROOT/'examples/workplace-collaboration-003.md').read_text(encoding='utf-8'), for_release=True)

    def test_media_missing_corrupt_dimensions_and_symlink_are_rejected(self):
        _, blocks = v.parse_lesson((ROOT/'examples/workplace-collaboration-003.md').read_text(encoding='utf-8'))
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            shutil.copytree(ROOT/'assets', root/'assets'); shutil.copytree(ROOT/'docs/media', root/'docs/media')
            image = root/'assets/office/office-floor-plan-v1.png'
            original = image.read_bytes()
            image.write_bytes(original[:-1])
            with self.assertRaisesRegex(ValueError, 'digest mismatch'):v.validate_media(root, blocks)
            image.write_bytes(original)
            record_path = image.with_suffix('.provenance.json'); record = json.loads(record_path.read_text()); record['width'] = 1
            record_path.write_text(json.dumps(record))
            with self.assertRaisesRegex(ValueError, 'dimensions mismatch'):v.validate_media(root, blocks)
            record['width'] = 1254; record_path.write_text(json.dumps(record)); image.unlink()
            with self.assertRaisesRegex(ValueError, 'missing media'):v.validate_media(root, blocks)
            image.symlink_to(ROOT/'assets/office/office-floor-plan-v1.png')
            with self.assertRaisesRegex(ValueError, 'symlink media'):v.validate_media(root, blocks)
    def test_duplicate_json_keys_rejected(self):
        with self.assertRaisesRegex(ValueError,'duplicate JSON key'):
            v.parse_lesson(self.source().replace('"revision": 1','"revision": 1, "revision": 2'))
    def test_reviewed_label_requires_review_and_rights_even_before_release(self):
        with self.assertRaisesRegex(ValueError,'editorial review'):
            v.parse_lesson(self.source().replace('"status": "draft"','"status": "reviewed"'))
    def test_missing_lesson_does_not_meet_400_goal(self):
        plan=json.loads((ROOT/'planning/curriculum-v1.json').read_text(encoding='utf-8'));plan['lessons'].pop()
        with self.assertRaisesRegex(ValueError,'20 planned lessons'):v.validate_plan(plan)

if __name__=='__main__':unittest.main()
