import importlib.util
import json
from pathlib import Path
import re
import tempfile
import unittest
import zipfile

ROOT=Path(__file__).resolve().parents[1]
# The command is also an importable build API; its validator stays independent
# of native App code and consumes only this original content repository.
import sys
sys.path.insert(0,str(ROOT/'scripts'))
import build_package as p

class PackageTests(unittest.TestCase):
    def source(self, folder, reviewed=True):
        root=Path(folder).resolve()/'source';(root/'lessons').mkdir(parents=True)
        text=(ROOT/'examples/email-messaging-008.md').read_text()
        if reviewed:
            def change(m):
                o=json.loads(m[1]);o.update(status='reviewed',license='LicenseRef-Synthetic-Test',reviewedBy='synthetic-contract-test-not-editorial-review')
                return '```els-meta\n'+json.dumps(o,ensure_ascii=False)+'\n```'
            text=re.sub(r'```els-meta\n(.*?)\n```',change,text,flags=re.S)
        (root/'lessons/email-messaging-008.md').write_text(text)
        return root
    def test_repeatable_payload_and_exact_renderer2_manifest(self):
        with tempfile.TemporaryDirectory() as folder:
            root=self.source(folder);parent=root.parent
            one=p.build(root,parent/'one','0.2.0',8);two=p.build(root,parent/'two','0.2.0',8)
            self.assertEqual(one,two);self.assertEqual((parent/'one/courses.zip').read_bytes(),(parent/'two/courses.zip').read_bytes())
            self.assertEqual(one['minRendererVersion'],2);self.assertIn('course.writing.v1',one['requiredCapabilities'])
            self.assertEqual(one['repositoryID'],1479453367)
            with zipfile.ZipFile(parent/'one/courses.zip') as z:
                self.assertEqual(z.namelist(),['lessons/email-messaging-008.md']);self.assertIsNone(z.testzip())
                self.assertEqual(z.read(z.namelist()[0]),(root/z.namelist()[0]).read_bytes())
    def test_drafts_never_build_and_existing_output_is_never_overwritten(self):
        with tempfile.TemporaryDirectory() as folder:
            root=self.source(folder,False);out=root.parent/'output'
            with self.assertRaisesRegex(ValueError,'editorial review'):p.build(root,out,'0.2.0',8)
            self.assertFalse(out.exists());out.mkdir();(out/'old').write_bytes(b'old')
            with self.assertRaisesRegex(ValueError,'immutable'):p.build(root,out,'0.2.0',8)
            self.assertEqual((out/'old').read_bytes(),b'old')
    def test_symlink_and_mismatched_filename_rejected_before_output(self):
        with tempfile.TemporaryDirectory() as folder:
            root=self.source(folder);lesson=root/'lessons/email-messaging-008.md';outside=root.parent/'original.md';lesson.rename(outside);lesson.symlink_to(outside)
            with self.assertRaises(OSError):p.build(root,root.parent/'out','0.2.0',8)
            lesson.unlink();outside.rename(root/'lessons/wrong-name.md')
            with self.assertRaisesRegex(ValueError,'filename'):p.build(root,root.parent/'out','0.2.0',8)
    def test_version_sequence_and_unsafe_paths_reject(self):
        with tempfile.TemporaryDirectory() as folder:
            root=self.source(folder)
            for version,sequence in [('../moving',1),('0.1.0',True),('0.1.0',0)]:
                with self.assertRaises(ValueError):p.build(root,root.parent/'out',version,sequence)
        for path in ['assets/x\0.png','assets/x\n.png','assets/a/../x.png','/assets/x.png','assets/a.png ', 'assets/x%2e.png']:
            with self.assertRaises(ValueError):p.safe_path(path)
    def test_media_requires_explicit_license_and_regular_bounded_file(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder).resolve();(root/'assets').mkdir();(root/'assets/x.png').write_bytes(b'test')
            self.assertEqual(p.read_regular(root,'assets/x.png',4),b'test')
            with self.assertRaises(ValueError):p.read_regular(root,'assets/x.png',3)
            (root/'assets/link.png').symlink_to(root/'assets/x.png')
            with self.assertRaises(OSError):p.read_regular(root,'assets/link.png',4)
    def test_illustration_build_requires_licensed_media_and_preserves_its_exact_bytes(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder).resolve()/'source';(root/'lessons').mkdir(parents=True)
            source=(ROOT/'examples/workplace-collaboration-003.md').read_text()
            def change(m):
                o=json.loads(m[1]);o.update(status='reviewed',license='LicenseRef-Synthetic-Test',reviewedBy='synthetic-contract-test-not-editorial-review')
                return '```els-meta\n'+json.dumps(o,ensure_ascii=False)+'\n```'
            (root/'lessons/workplace-collaboration-003.md').write_text(re.sub(r'```els-meta\n(.*?)\n```',change,source,flags=re.S))
            asset='assets/office/office-floor-plan-v1.png';(root/asset).parent.mkdir(parents=True)
            (root/asset).write_bytes((ROOT/asset).read_bytes())
            with self.assertRaisesRegex(ValueError,'media license'):p.build(root,root.parent/'out','0.2.0',8)
            result=p.build(root,root.parent/'out','0.2.0',8,{asset:'LicenseRef-Synthetic-Test'})
            self.assertEqual(result['assets'][0]['sha256'],p.digest((root/asset).read_bytes()))
