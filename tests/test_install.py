"""Offline Spec Kit smoke test. Never install into an existing checkout."""
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

SOURCE = Path(__file__).resolve().parents[1]
NAME = 'security-scan-governance'


class Install(unittest.TestCase):
    @unittest.skipUnless(shutil.which('specify'), 'requires Specify CLI for integration')
    def test_roundtrip(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            project = root / 'pilot'
            package = root / 'product'
            shutil.copytree(SOURCE, package, ignore=shutil.ignore_patterns('.git', '__pycache__'))
            subprocess.run(['specify','init','pilot','--integration','codex','--integration-options=--skills',
                            '--ignore-agent-tools'], cwd=root, check=True, stdout=subprocess.DEVNULL)

            def preset(*args):
                return subprocess.check_output(['specify','preset',*args], cwd=project, text=True, encoding='utf-8')

            skills = project / '.agents/skills'
            originals = {p:p.read_bytes() for p in skills.glob('*/SKILL.md')}
            for i in range(2):
                preset('add','--dev',str(package),'--priority','16')
                self.assertIn('0.2.1',preset('info',NAME))
                self.assertIn('0.2.1',preset('list'))
                self.assertIn(NAME,preset('resolve','security-scan-policy'))
                for suffix in ('','-status','-review'):
                    p = skills / ('speckit-security-scan'+suffix) / 'SKILL.md'
                    self.assertIn('Test-FeatureEvidence',p.read_text(encoding='utf-8'))
                for phase in ('implement','plan'):
                    content = (skills / ('speckit-'+phase) / 'SKILL.md').read_text(encoding='utf-8')
                    self.assertIn('speckit.security-scan-status',content)
                    self.assertNotIn('{CORE_TEMPLATE}',content)
                preset('remove',NAME)
                # CLI 0.12.11 can drop core skills. Restore missing originals in this fixture only.
                for path, data in originals.items():
                    if not path.exists():
                        path.parent.mkdir(parents=True,exist_ok=True)
                        path.write_bytes(data)
                    self.assertEqual(data,path.read_bytes())
                self.assertEqual(set(originals),set(skills.glob('*/SKILL.md')))


class Package(unittest.TestCase):
    def test_catalogue(self):
        import re
        manifest = (SOURCE/'preset.yml').read_text(encoding='utf-8')
        for path in re.findall(r'file: "([^"]+)"',manifest):
            self.assertTrue((SOURCE/path).is_file(),path)
        for doc in SOURCE.rglob('*.md'):
            for target in re.findall(r'\]\(([^) #]+)(?:#[^)]*)?\)',doc.read_text(encoding='utf-8')):
                if '://' not in target:
                    self.assertTrue((doc.parent/target).is_file(),target)
        for schema in ('findings','policy','receipt','result'):
            self.assertIn('$schema',json.loads((SOURCE/'schemas'/f'{schema}.schema.json').read_text()))
