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
from validate import parse_lesson
import test_package


class PilotPreviewTests(unittest.TestCase):
    def test_explicit_pilot_preserves_actual_draft_bytes_and_declares_required_capability(self):
        with tempfile.TemporaryDirectory() as folder:
            source = test_package.PackageTests().source(folder, reviewed=False)
            path = source/'lessons/email-messaging-008.md'; original = path.read_bytes()
            result = build_package.build(source, source.parent/'out', '0.1.0', 2, channel='pilot', allow_drafts=True)
            self.assertIn('course.pilot-draft.v1', result['requiredCapabilities'])
            self.assertEqual(result['minRendererVersion'], 2)
            with zipfile.ZipFile(source.parent/'out/courses.zip') as archive:
                packaged = archive.read('lessons/email-messaging-008.md')
            self.assertEqual(packaged, original); self.assertEqual(path.read_bytes(), original)
            metadata, _ = parse_lesson(packaged.decode())
            self.assertEqual(metadata['status'], 'draft'); self.assertNotIn('reviewedBy', metadata)

    def test_default_or_stable_never_admits_a_draft(self):
        for channel, allowed in [('stable', False), ('stable', True), ('pilot', False)]:
            with self.subTest(channel=channel, allowed=allowed), tempfile.TemporaryDirectory() as folder:
                source = test_package.PackageTests().source(folder, reviewed=False)
                with self.assertRaises(ValueError):
                    build_package.build(source, source.parent/'out', '0.1.0', 2, channel=channel, allow_drafts=allowed)
                self.assertFalse((source.parent/'out').exists())

    def test_licensed_draft_still_requires_explicit_distribution_rights(self):
        with tempfile.TemporaryDirectory() as folder:
            source = test_package.PackageTests().source(folder, reviewed=False)
            path = source/'lessons/email-messaging-008.md'
            def licensed(match):
                row = json.loads(match[1]); row['rights'] = 'licensed'; row.pop('license', None)
                return '```els-meta\n'+json.dumps(row)+'\n```'
            path.write_text(re.sub(r'```els-meta\n(.*?)\n```', licensed, path.read_text(), flags=re.S))
            with self.assertRaisesRegex(ValueError, 'licensed draft'):
                build_package.build(source, source.parent/'out', '0.1.0', 2, channel='pilot', allow_drafts=True)
            self.assertFalse((source.parent/'out').exists())

    def test_missing_final_illustration_is_not_accepted_as_a_preview(self):
        with tempfile.TemporaryDirectory() as folder:
            source = Path(folder).resolve()/'source'; (source/'lessons').mkdir(parents=True)
            original = (ROOT/'examples/workplace-collaboration-003.md').read_text()
            def without_art(match):
                row = json.loads(match[1])
                if row['type'] == 'illustration': row.update(asset=None, brief='Unfinished test art')
                return '```els-block\n'+json.dumps(row)+'\n```'
            text = re.sub(r'```els-block\n(.*?)\n```', without_art, original, flags=re.S)
            (source/'lessons/workplace-collaboration-003.md').write_text(text)
            with self.assertRaises(ValueError):
                build_package.build(source, source.parent/'out', '0.1.0', 2, channel='pilot', allow_drafts=True)

    def test_actual_illustration_preview_keeps_media_license_gate(self):
        with tempfile.TemporaryDirectory() as folder:
            source = Path(folder).resolve()/'source'; (source/'lessons').mkdir(parents=True)
            (source/'lessons/workplace-collaboration-003.md').write_bytes((ROOT/'examples/workplace-collaboration-003.md').read_bytes())
            asset = 'assets/office/office-floor-plan-v1.png'; (source/asset).parent.mkdir(parents=True)
            (source/asset).write_bytes((ROOT/asset).read_bytes())
            with self.assertRaisesRegex(ValueError, 'media license'):
                build_package.build(source, source.parent/'out', '0.1.0', 2, channel='pilot', allow_drafts=True)
            result = build_package.build(source, source.parent/'out', '0.1.0', 2,
                {asset:'LicenseRef-Synthetic-Test'}, channel='pilot', allow_drafts=True)
            self.assertIn('course.pilot-draft.v1', result['requiredCapabilities'])
            self.assertEqual(result['assets'][0]['sha256'], build_package.digest((ROOT/asset).read_bytes()))

    def test_reviewed_content_does_not_gain_preview_capability_from_channel_alone(self):
        with tempfile.TemporaryDirectory() as folder:
            source = test_package.PackageTests().source(folder)
            result = build_package.build(source, source.parent/'out', '0.1.0', 2, channel='pilot', allow_drafts=True)
            self.assertNotIn('course.pilot-draft.v1', result['requiredCapabilities'])
