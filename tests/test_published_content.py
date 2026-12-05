"""Owner publication does not invent human teaching review."""
import copy
import json
from pathlib import Path
import re
import sys
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'scripts'))
import build_package
from compile_authored_lessons import material, PUBLISHED_LICENSE
from validate import parse_lesson

def metadata_change(source, *, remove=(), **updates):
    def change(match):
        row = json.loads(match[1])
        for key in remove:
            row.pop(key, None)
        row.update(updates)
        return '```els-meta\n' + json.dumps(row, ensure_ascii=False) + '\n```'
    return re.sub(r'```els-meta\n(.*?)\n```', change, source, count=1, flags=re.S)

class PublishedContentTests(unittest.TestCase):
    def setUp(self):
        self.example = (ROOT/'examples/email-messaging-008.md').read_text(encoding='utf-8')
        self.published = metadata_change(self.example, status='published', minRendererVersion=3,
            license='LicenseRef-Synthetic-Publisher-Authorization', extensions={'humanReview':'pending'})

    def temporary_source(self, folder, source):
        root = Path(folder).resolve()/'source'
        (root/'lessons').mkdir(parents=True)
        (root/'lessons/email-messaging-008.md').write_text(source, encoding='utf-8')
        return root

    def test_published_works_without_a_fabricated_reviewer(self):
        meta, blocks = parse_lesson(self.published, for_release=True)
        self.assertEqual(meta['status'], 'published')
        self.assertEqual(meta['extensions']['humanReview'], 'pending')
        self.assertNotIn('reviewedBy', meta)
        self.assertTrue(any(b['type']=='writing' for b in blocks))
        self.assertTrue(any(b.get('skill')=='reading' for b in blocks))

    def test_publication_requires_renderer3_and_distribution_rights(self):
        for version in [1, 2]:
            with self.subTest(version=version), self.assertRaisesRegex(ValueError, 'renderer3'):
                parse_lesson(metadata_change(self.published, minRendererVersion=version), for_release=True)
        for value in ['', 'NOASSERTION']:
            with self.subTest(license=value), self.assertRaisesRegex(ValueError, 'distribution rights'):
                parse_lesson(metadata_change(self.published, license=value), for_release=True)
        with self.assertRaisesRegex(ValueError, 'distribution rights'):
            parse_lesson(metadata_change(self.published, remove=['license']), for_release=True)

    def test_reviewed_still_requires_a_reviewer(self):
        reviewed = metadata_change(self.example, status='reviewed',
            license='LicenseRef-Synthetic', reviewedBy='synthetic-test-only')
        self.assertEqual(parse_lesson(reviewed, for_release=True)[0]['minRendererVersion'], 2)
        with self.assertRaisesRegex(ValueError, 'editorial review'):
            parse_lesson(metadata_change(reviewed, remove=['reviewedBy']), for_release=True)

    def test_draft_does_not_become_published_by_bumping_renderer(self):
        draft = metadata_change(self.published, status='draft')
        with self.assertRaisesRegex(ValueError, 'published status'):
            parse_lesson(draft, for_release=True)
        with tempfile.TemporaryDirectory() as folder:
            source = self.temporary_source(folder, draft)
            with self.assertRaises(ValueError):
                build_package.build(source, source.parent/'out', '0.3.0', 5, channel='stable')
            self.assertFalse((source.parent/'out').exists())

    def test_stable_package_capabilities_bytes_and_repeatability(self):
        with tempfile.TemporaryDirectory() as folder:
            source = self.temporary_source(folder, self.published)
            original = (source/'lessons/email-messaging-008.md').read_bytes()
            first = build_package.build(source, source.parent/'one', '0.3.0', 5, channel='stable')
            second = build_package.build(source, source.parent/'two', '0.3.0', 5, channel='stable')
            self.assertEqual(first, second)
            self.assertEqual(first['minRendererVersion'], 3)
            for capability in ['course.published.v1','course.writing.v1','course.reading-choice.v1']:
                self.assertIn(capability, first['requiredCapabilities'])
            self.assertNotIn('course.pilot-draft.v1', first['requiredCapabilities'])
            self.assertEqual((source.parent/'one/courses.zip').read_bytes(), (source.parent/'two/courses.zip').read_bytes())
            with zipfile.ZipFile(source.parent/'one/courses.zip') as archive:
                self.assertEqual(archive.read('lessons/email-messaging-008.md'), original)

    def test_legacy_reviewed_packages_keep_renderer2_without_published_capability(self):
        reviewed = metadata_change(self.example, status='reviewed',
            license='LicenseRef-Synthetic', reviewedBy='synthetic-test-only')
        with tempfile.TemporaryDirectory() as folder:
            source = self.temporary_source(folder, reviewed)
            result = build_package.build(source, source.parent/'out', '0.3.0', 5)
            self.assertEqual(result['minRendererVersion'], 2)
            self.assertNotIn('course.published.v1', result['requiredCapabilities'])

    def test_compiler_has_fixed_revisions_and_truthful_review_status(self):
        plan = {row['id']:row for row in json.loads((ROOT/'planning/curriculum-v1.json').read_text())['lessons']}
        original = json.loads((ROOT/'authoring/daily-connections.json').read_text())[0]
        expected = {original['id']:2, 'food-dining-002':3, 'grammar-patterns-001':3,
            'workplace-collaboration-003':4, 'email-messaging-008':4}
        for identity, revision in expected.items():
            row = copy.deepcopy(original); row['id'] = identity
            before = copy.deepcopy(row)
            first, second = material(row, plan), material(row, plan)
            self.assertEqual(first, second); self.assertEqual(row, before)
            meta, _ = parse_lesson(first, for_release=True)
            self.assertEqual(meta['revision'], revision)
            self.assertEqual(meta['license'], PUBLISHED_LICENSE)
            self.assertEqual(meta['extensions']['humanReview'], 'pending')
            self.assertNotIn('reviewedBy', meta)

if __name__ == '__main__':
    unittest.main()

