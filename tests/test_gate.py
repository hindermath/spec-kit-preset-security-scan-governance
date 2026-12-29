"""Synthetic receipts only. No provider, network or real project required."""
import copy
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime, timezone, timedelta

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / 'scripts' / 'gate.py'
PY = [sys.executable, '-I', str(SCRIPT)]


def put(path, value):
    data = json.dumps(value, sort_keys=True).encode()
    path.write_bytes(data)
    return hashlib.sha256(data).hexdigest()


class TestGate(unittest.TestCase):
    def git(self, *args):
        return subprocess.check_output(['git', *args], cwd=self.repo).decode().strip()

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name).resolve()
        self.repo = self.folder / 'sample'
        self.repo.mkdir()
        self.git('init', '-q')
        self.git('config', 'user.name', 'Test')
        self.git('config', 'user.email', 'test@example.invalid')
        self.git('config', 'core.autocrlf', 'false')
        (self.repo / 'Main.cs').write_bytes(b'class Main {}')
        self.git('add', 'Main.cs')
        self.git('commit', '-qm', 'sample')
        self.policy = json.loads((ROOT / 'templates/dotnet.json').read_text(encoding='utf-8'))
        self.mode = 'local'
        self.proof = []
        self.now = datetime.now(timezone.utc).replace(microsecond=0)
        self.at = (self.now - timedelta(seconds=5)).isoformat()
        self.extra = []
        self.reuse = None
        self.issue()

    def issue(self):
        state = self.run_gate('request', expected='Blocked')
        self.binding = state['subject']
        self.proof = []
        for key, rule in self.policy['checks'].items():
            if 'waiver' in rule:
                continue
            self.add(key, rule['tool'])

    def add(self, key, tool, status='complete'):
        self.proof.append(dict(check=key, tool=tool, version='1.0', origin='local',
                               time=self.at, status=status, coverage='full',
                               format='json', body={'findings': []}))

    def run_gate(self, op='review', expected='Pass', launcher=PY, pin=None):
        policy = put(self.folder / 'policy.json', self.policy)
        args = [op, '--policy', str(self.folder / 'policy.json'), '--policy-sha256', policy,
                '--feature', 'calc', '--series', 's1', '--run', 'r1', '--mode', self.mode]
        if self.mode == 'pr':
            args.extend(['--head', self.git('rev-parse', 'HEAD')])
        if op != 'request':
            entries = []
            for i, original in enumerate(self.proof):
                e = copy.deepcopy(original)
                e['id'] = 'attempt-' + str(i)
                e['sha256'] = put(self.folder / (e['id'] + '.json'), e.pop('body'))
                if e['check'] == 'additional' and (e['status'] == 'complete' or original['body']['findings']):
                    e.setdefault('observedHead', self.binding['head'])
                entries.append(e)
            receipt = dict(schemaVersion='1.0', subject=self.binding, reports=entries)
            if self.reuse:
                receipt['reusedSubject'] = self.reuse
            sha = put(self.folder / 'receipt.json', receipt)
            args.extend(['--receipt', str(self.folder / 'receipt.json'), '--receipt-sha256', pin or sha])
        out = subprocess.run([*launcher, *args, *self.extra], cwd=self.repo,
                             capture_output=True, text=True, encoding='utf-8')
        self.assertIn(out.returncode, [0, 1], out.stderr)
        result = json.loads(out.stdout)
        self.assertEqual(expected, result['decision'], result)
        self.assertEqual(out.returncode, int(expected != 'Pass'))
        return result

    def test_read_only_and_parity(self):
        before = (self.repo / '.git/index').read_bytes()
        files = list(self.repo.iterdir())
        expected = self.run_gate('status')
        for exe, ext in [('bash', 'sh'), ('pwsh', 'ps1')]:
            if exe == 'bash' and os.name == 'nt':
                continue
            self.assertTrue(shutil.which(exe))
            runner = [exe] + (['-NoProfile', '-File'] if exe == 'pwsh' else [])
            runner += [str(ROOT / ('scripts/Test-FeatureEvidence.' + ext))]
            self.assertEqual(expected, self.run_gate('status', launcher=runner))
            self.run_gate('review', launcher=runner, pin='0'*64, expected='Blocked')
        self.assertEqual(before, (self.repo / '.git/index').read_bytes())
        self.assertEqual(files, list(self.repo.iterdir()))

    def test_changes(self):
        f = self.repo / 'Extra.cs'
        f.write_text('foo')
        self.run_gate(expected='NeedsRevalidation')
        self.issue()
        f.write_text('bar')
        self.run_gate(expected='NeedsRevalidation')
        self.issue()
        (self.repo / 'Main.cs').unlink()
        self.run_gate(expected='NeedsRevalidation')
        self.issue()
        self.run_gate()
        self.policy['revision'] = '2'
        self.run_gate(expected='NeedsRevalidation')

    def test_missing_unknown_and_incomplete(self):
        old = copy.deepcopy(self.proof)
        for key, val in [('origin','untrusted'), ('version',''), ('body',{}),
                         ('status','skipped'), ('coverage','partial')]:
            self.proof[0][key] = val
            self.run_gate(expected='Blocked')
            self.proof = copy.deepcopy(old)
        self.proof[0]['status'] = 'running'
        self.run_gate(expected='Pending')
        self.proof.pop(0)
        self.assertIn('install', str(self.run_gate(expected='Blocked')).lower())
        self.proof = []
        self.run_gate(expected='Blocked')

    def test_severity_and_risk(self):
        finding = {'id':'F1','severity':'Informational'}
        self.proof[0]['body']['findings'].append(finding)
        self.run_gate()
        for value in ('Critical','High','Medium','unknown','Low'):
            finding['severity'] = value
            self.run_gate(expected='Blocked')
        finding['acceptance'] = dict(owner='reviewer', reason='bounded', scope='calc',
                                     recheck='dependency change', expires=(self.now+timedelta(days=1)).isoformat())
        self.run_gate()
        finding['acceptance']['expires'] = self.at
        self.run_gate(expected='Blocked')

    def test_sarif(self):
        e = self.proof[0]
        e['format'] = 'sarif'
        run = dict(tool={'driver':dict(name=e['tool'],version='1.0')},
                   invocations=[dict(executionSuccessful=True)], results=[])
        e['body'] = {'version':'2.1.0','runs':[run]}
        self.run_gate()
        run['results'].append(dict(ruleId='R1', properties=dict(severity='High')))
        self.run_gate(expected='Blocked')
        run['results'] = []
        run['invocations'] = []
        self.run_gate(expected='Blocked')

    def test_inventory_and_horizon(self):
        self.extra = ["--required-component", "Main.cs", "--horizon-hours", str(self.policy["maxHours"])]
        result = self.run_gate()
        self.assertTrue(any("attempt-0" in n for n in result["notes"]))
        self.extra += ["--required-component", "build.sh"]
        (self.repo / ".git/info/exclude").write_text("build.sh\n")
        (self.repo / "build.sh").write_bytes(b"build")
        self.assertIn("component", self.run_gate(expected="Blocked")["blockers"][0])

    def test_inconsistent_predecessor(self):
        result = self.run_gate()
        result["pending"] = ["unfinished"]
        digest = put(self.folder / "prev.json", result)
        self.extra = ["--handoff", str(self.folder / "prev.json"), "--handoff-sha256", digest,
                      "--predecessor", "calc", "--feature", "next"]
        self.assertIn("handoff", self.run_gate(expected="Blocked")["blockers"][0])

    def test_chain(self):
        result = self.run_gate()
        self.assertEqual(result, self.run_gate())
        digest = put(self.folder / 'pass.json', result)
        self.extra = ['--handoff', str(self.folder / 'pass.json'), '--handoff-sha256', digest,
                      '--predecessor', 'calc', '--feature', 'next']
        self.issue()
        self.run_gate()
        self.proof.pop()
        self.run_gate(expected='Blocked')
        self.extra.extend(['--series', 's2'])
        self.run_gate(expected='Blocked')
        self.extra = ['--series','s2']
        self.issue()
        self.run_gate()

    def test_daybreak(self):
        self.policy['additional'] = 'daybreak'
        self.issue()
        self.assertEqual('local-only', self.run_gate()['additional'])
        self.mode = 'pr'
        self.issue()
        base = copy.deepcopy(self.proof)
        for status, verdict in [('running','Pending'), ('unknown','Pending'), ('logout','Pass'),
                                ('denied','Pass'), ('complete','Pass'), ('failure','Pending')]:
            self.proof = copy.deepcopy(base)
            self.add('additional', 'daybreak', status)
            self.run_gate(expected=verdict)
        self.add('additional','daybreak','failure')
        self.run_gate(expected='Pending')
        self.add('additional','daybreak','failure')
        self.run_gate()
        self.proof[0]['body']['findings'] = [dict(id='first',severity='Medium')]
        self.run_gate(expected='Blocked')
        self.binding['head'] = 'a'*40
        self.run_gate(expected='NeedsRevalidation')

    def test_stale(self):
        self.proof[0]['time'] = '2000-01-01T00:00:00Z'
        self.run_gate(expected='NeedsRevalidation')

    def test_explicit_reuse(self):
        old = copy.deepcopy(self.binding)
        self.mode = 'pr'
        self.run_gate(expected='NeedsRevalidation')
        self.binding = self.run_gate('request', expected='Blocked')['subject']
        self.reuse = old
        self.run_gate()
        self.reuse['contentSha256'] = '0'*64
        self.run_gate(expected='NeedsRevalidation')

    def test_daybreak_retains_partial_findings(self):
        self.mode = 'pr'
        self.policy['additional'] = 'daybreak'
        self.issue()
        self.add('additional', 'daybreak', 'failure')
        self.proof[-1]['body']['findings'].append({'id':'F1','severity':'High'})
        self.add('additional', 'daybreak', 'failure')
        self.add('additional', 'daybreak', 'failure')
        self.run_gate(expected='Blocked')

    def test_immutable_receipt_and_dirty_pr(self):
        self.run_gate(pin='f'*64, expected='Blocked')
        self.mode = 'pr'
        self.issue()
        (self.repo / 'Main.cs').write_bytes(b'changed')
        self.run_gate(expected='Blocked')

    def test_predecessor_cannot_be_substituted(self):
        result = self.run_gate()
        result['decision'] = 'Pending'
        digest = put(self.folder / 'pending.json', result)
        self.extra = ['--handoff', str(self.folder / 'pending.json'), '--handoff-sha256', digest,
                      '--predecessor', 'calc','--feature','next']
        self.run_gate(expected='Blocked')

    def test_mandatory_coverage(self):
        self.policy['checks']['ai'] = dict(waiver='No AI available')
        self.run_gate(expected='Blocked')

    def test_wrong_additional_commit(self):
        self.mode = 'pr'
        self.policy['additional'] = 'daybreak'
        self.issue()
        self.add('additional', 'daybreak')
        self.proof[-1]['observedHead'] = 'a'*40
        self.run_gate(expected='Blocked')
