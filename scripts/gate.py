"""Offline, read-only gate for independently pinned project receipts. Python 3.11+."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import platform
import re
import stat
import subprocess
import sys
from datetime import datetime, timezone, timedelta

CATEGORIES = {'static', 'dependencies', 'secrets', 'containers', 'supplyChain', 'ai'}
LEVELS = ('Informational', 'Low', 'Medium', 'High', 'Critical')
NOW = datetime.now(timezone.utc)
ROOT = Path.cwd().resolve()


class Invalid(ValueError):
    pass


def require(test, reason='invalid evidence'):
    if not test:
        raise Invalid(reason)


def fields(obj, required, optional=''):
    keys = set(required.split())
    require(type(obj) is dict and keys <= obj.keys() <= keys.union(optional.split()),
            'missing or unexpected fields')


def label(value):
    require(isinstance(value, str) and re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_.:@/-]{0,127}', value),
            'invalid identifier')
    return value


def text(value):
    require(isinstance(value, str) and 0 < len(value.strip()) <= 500 and value.isprintable(),
            'invalid description')


def sha(data):
    return hashlib.sha256(data).hexdigest()


def encode(obj):
    return json.dumps(obj, sort_keys=True, separators=(',', ':'), allow_nan=False).encode()


def unique(pairs):
    require(len(pairs) == len(dict(pairs)), 'duplicate keys')
    return dict(pairs)


def load(path, digest):
    require(isinstance(digest, str) and re.fullmatch('[a-f0-9]{64}', digest), 'missing SHA-256 pin')
    require(path.is_absolute() and not path.is_symlink() and path.resolve(strict=True) == path
            and not path.is_relative_to(ROOT) and path.is_file(), 'use external regular files')
    with path.open('rb') as stream:
        raw = stream.read(8 * 1024 * 1024 + 1)
    require(len(raw) <= 8 * 1024 * 1024 and sha(raw) == digest, 'file size or digest mismatch')
    obj = json.loads(raw.decode('utf-8'), object_pairs_hook=unique, parse_constant=lambda _: require(False))
    require(type(obj) is dict)
    return obj


def instant(value):
    require(isinstance(value, str) and re.fullmatch(r'\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(Z|[+-]\d\d:\d\d)', value))
    dt = datetime.fromisoformat(value).astimezone(timezone.utc)
    return dt


def policy_for(a):
    policy = load(a.policy, a.policy_sha256)
    fields(policy, 'schemaVersion repository revision maxHours additional checks')
    require(policy['schemaVersion'] == '1.0' and policy['additional'] in ('none', 'daybreak'))
    label(policy['revision'])
    label(policy['repository'])
    require(type(policy['maxHours']) is int and 1 <= policy['maxHours'] <= 720)
    checks = policy['checks']
    require(type(checks) is dict and checks.keys() == CATEGORIES, 'missing check categories')
    for key, spec in checks.items():
        if isinstance(spec, dict) and 'waiver' in spec:
            fields(spec, 'waiver')
            require(key in ('containers', 'dependencies', 'supplyChain'), 'mandatory check')
            text(spec['waiver'])
        else:
            fields(spec, 'tool origins install rules')
            label(spec['tool'])
            label(spec['rules'])
            require(type(spec['origins']) is list and spec['origins'] and set(spec['origins']) <= {'local','ci'})
            fields(spec['install'], 'macOS Windows Linux')
            for hint in spec['install'].values():
                text(hint)
    return policy


def git(*args):
    env = {k:v for k,v in os.environ.items() if not k.startswith('GIT_')}
    env.update(GIT_OPTIONAL_LOCKS='0', GIT_NO_LAZY_FETCH='1', GIT_NO_REPLACE_OBJECTS='1')
    return subprocess.check_output(['git', '-c', 'core.fsmonitor=false', *args], env=env,
                                   stderr=subprocess.DEVNULL, timeout=30)


def snapshot(a, policy):
    require(Path(os.fsdecode(git('rev-parse', '--show-toplevel').rstrip(b'\n'))).resolve() == ROOT,
            'run from repository root')
    head = git('rev-parse', '--verify', 'HEAD').decode().strip()
    require(a.mode == 'local' or a.head == head, 'expected PR head differs')
    base = a.base or head
    require(re.fullmatch(r'(?:[0-9a-f]{40}|[0-9a-f]{64})', base), 'full base commit required')
    git('merge-base', '--is-ancestor', base, head)
    rows = git('ls-files', '--cached', '--others', '--exclude-standard', '-z')
    require(not git('ls-files', '-u', '-z'), 'unmerged index')
    tracked = set(git('ls-files', '--cached', '-z').split(b'\0'))
    baseline = set(git('ls-tree', '-r', '-z', '--name-only', base).split(b'\0'))
    paths = (set(rows.split(b'\0')) | baseline) - {b''}
    require(paths, 'empty scope')
    visible = set(rows.split(b'\0')) - {b''}
    for component in a.required_component:
        require(os.fsencode(component) in visible and (ROOT / component).is_file(),
                'required component missing or ignored')
    content = hashlib.sha256()
    entries = {}
    if a.mode == 'pr':
        for record in filter(None, git('ls-tree', '-r', '-z', head).split(b'\0')):
            meta, name = record.split(b'\t', 1)
            mode, kind, oid = meta.split()
            require(kind == b'blob' and mode in (b'100644', b'100755'), 'unsupported Git type')
            entries[name] = (mode.decode(), oid.decode())
        require(set(entries) == tracked - {b''}, 'index differs from HEAD')
        require(not git('diff-index', '--cached', '--name-only', 'HEAD', '--'), 'staged PR changes')
    for name in sorted(paths):
        path = ROOT / os.fsdecode(name)
        require(not path.is_symlink() and path.resolve() == path, 'unsupported link')
        if not path.exists():
            require(a.mode == 'local' or name not in tracked, 'incomplete checkout')
            kind, digest = 'deleted', None
        else:
            info = path.lstat()
            require(stat.S_ISREG(info.st_mode), 'unsupported path type')
            kind = '100755' if info.st_mode & 0o111 else '100644'
            body = hashlib.sha256()
            if a.mode == 'pr':
                require(name in entries, 'untracked PR file')
                mode, expected = entries[name]
                if os.name == 'nt':
                    kind = mode  # Windows has no POSIX execute bits
                require(mode == kind, 'file mode differs')
                blob = hashlib.new('sha1' if len(expected) == 40 else 'sha256')
                blob.update(f'blob {info.st_size}\0'.encode())
            with path.open('rb') as stream:
                for chunk in iter(lambda: stream.read(1024 * 1024), b''):
                    body.update(chunk)
                    if a.mode == 'pr':
                        blob.update(chunk)
            if a.mode == 'pr':
                require(blob.hexdigest() == expected, 'PR bytes differ from Git')
            digest = body.hexdigest()
        content.update(encode([name.hex(), kind, digest]))
    require(git('rev-parse','HEAD').decode().strip() == head, 'HEAD changed')
    return dict(repository=policy['repository'], feature=label(a.feature), series=label(a.series),
                run=label(a.run), base=base, head=head, mode=a.mode, scope='repository',
                contentSha256=content.hexdigest(), policySha256=a.policy_sha256,
                predecessorSha256=a.handoff_sha256)


def check_handoff(a, subject):
    if not any((a.handoff, a.handoff_sha256, a.predecessor)):
        return None
    require(a.handoff and a.handoff_sha256 and a.predecessor, 'incomplete predecessor')
    previous = load(a.handoff, a.handoff_sha256)
    require(previous['schemaVersion'] == '1.0' and previous['decision'] == 'Pass'
            and previous['operation'] == 'review' and previous['reports']
            and not previous['blockers'] and not previous['pending'] and not previous['revalidate']
            and re.fullmatch('[a-f0-9]{64}', previous['receiptSha256'])
            and all(r['origin'] and re.fullmatch('[a-f0-9]{64}', r['sha256'])
                    for r in previous['reports']), 'invalid handoff')
    old = previous['subject']
    require(old['feature'] == label(a.predecessor) and old['feature'] != subject['feature']
            and all(old[key] == subject[key] for key in ('repository', 'series','policySha256')),
            'wrong predecessor')
    return instant(previous['validUntil'])


def extract(entry, raw):
    if entry['format'] == 'json':
        fields(raw, 'findings')
        require(type(raw['findings']) is list)
        return raw['findings']
    require(entry['format'] == 'sarif' and entry['check'] != 'ai')
    require(raw['version'] == '2.1.0' and type(raw['runs']) is list and len(raw['runs']) == 1)
    run = raw['runs'][0]
    driver = run['tool']['driver']
    require((driver['name'],driver['version']) == (entry['tool'],entry['version']))
    require(type(run['invocations']) is list and run['invocations']
            and all(v['executionSuccessful'] is True for v in run['invocations']))
    require(type(run['results']) is list)
    return [dict(id=r['ruleId'], severity=r['properties']['severity']) for r in run['results']]


def assess(finding, feature, expiry):
    fields(finding, 'id severity', 'acceptance')
    level = finding['severity']
    require(level in LEVELS, 'unknown severity')
    disposition = 'recorded' if level == 'Informational' else 'open'
    if 'acceptance' in finding:
        require(level == 'Low', 'only Low permits acceptance')
        acc = finding['acceptance']
        fields(acc, 'owner reason scope recheck expires')
        label(acc['owner'])
        text(acc['reason'])
        text(acc['recheck'])
        require(acc['scope'] == feature)
        end = instant(acc['expires'])
        if end > NOW:
            expiry.append(end)
            disposition = 'accepted'
    return dict(id=label(finding['id']), severity=level, disposition=disposition)


def evaluate(a):
    policy = policy_for(a)
    allow_cloud = a.mode == 'pr' and policy['additional'] == 'daybreak'
    checks = policy['checks']
    if allow_cloud:
        checks['additional'] = {'tool':'daybreak', 'origins':['local','ci'], 'rules':'standard'}
    subject = snapshot(a, policy)
    end = check_handoff(a, subject)
    ttl = timedelta(hours=policy['maxHours'])
    expiry = [end] if end else []
    blockers, waiting, stale, notes, results = [], [], [], [], []
    require(0 <= a.horizon_hours <= 8760, 'invalid review horizon')

    def warn(token, limit):
        if limit <= NOW:
            stale.append(token + ': expired')
        elif limit <= NOW + timedelta(hours=a.horizon_hours):
            notes.append(token + ': renew by ' + limit.isoformat())

    if end:
        warn('predecessor/' + a.predecessor, end)
    done = {}
    system = {'Darwin':'macOS'}.get(platform.system(), platform.system())
    extra = 'local-only' if a.mode == 'local' else 'disabled'
    output = dict(schemaVersion='1.0', operation=a.operation, subject=subject, reports=results,
                  blockers=blockers, pending=waiting, revalidate=stale, notes=notes,
                  receiptSha256=a.receipt_sha256, required=[], waived=[])
    if a.operation == 'request':
        require(not a.receipt and not a.receipt_sha256)
    if a.receipt or a.receipt_sha256:
        require(a.receipt and a.receipt_sha256)
        receipt = load(a.receipt, a.receipt_sha256)
        fields(receipt, 'schemaVersion subject reports', 'reusedSubject')
        require(receipt['schemaVersion'] == '1.0' and type(receipt['reports']) is list)
        old = receipt.get('reusedSubject')
        if 'reusedSubject' in receipt:
            require(type(old) is dict and old.keys() == subject.keys() and old['mode'] == 'local'
                    and a.mode == 'pr' and re.fullmatch(r'(?:[0-9a-f]{40}|[0-9a-f]{64})', old['head']),
                    'invalid reuse claim')
            if dict(old, head=subject['head'], mode='pr') != subject:
                stale.append('reused scope or policy differs')
        if receipt['subject'] != subject:
            return dict(output, decision='NeedsRevalidation', additional='unverified',
                        revalidate=['subject differs'])
        seen = set()
        for e in receipt['reports']:
            fields(e, 'id check tool version origin time status coverage format sha256', 'observedHead')
            key = e['check']
            rule = checks[key]
            require(e['tool'] == rule['tool'] and e['origin'] in rule['origins'], 'unapproved source')
            token = label(e['id'])
            require(token not in seen and '/' not in token and ':' not in token, 'invalid report id')
            seen.add(token)
            if 'observedHead' in e:
                require(key == 'additional' and e['observedHead'] == a.head,
                        'unverified additional job target')
            label(e['version'])
            stamp = instant(e['time'])
            require(stamp <= NOW, 'future report')
            offset = len(expiry)
            expiry.append(stamp + ttl)
            raw = load(a.receipt.with_name(token + '.json'), e['sha256'])
            status = e['status']
            require(e['coverage'] == 'full' and status in
                    ('complete','failure','denied','logout','running','unknown'), 'incomplete report')
            issues = [assess(f, a.feature, expiry) for f in extract(e, raw)]
            warn(key + '/' + token, min(expiry[offset:]))
            if key == 'additional' and (status == 'complete' or issues):
                require(e.get('observedHead') == a.head, 'missing additional job commit')
            if any(f['disposition'] == 'open' for f in issues):
                blockers.append(key + ': open findings')
            results.append(dict(e, findings=issues, rules=rule['rules']))
            done.setdefault(key, []).append(status)

    for key, rule in checks.items():
        if 'waiver' in rule:
            output['waived'].append(key)
            continue
        output['required'].append(key)
        states = done.get(key, [])
        if key == 'additional':
            require(len(states) <= 3 and all(s == 'failure' for s in states[:-1]),
                    'reconcile existing Daybreak job before retry')
            last = states[-1] if states else 'absent'
            extra = last
            if last == 'denied':
                notes.append('Daybreak: check repository access / Repository-Zugriff prüfen')
            elif last == 'logout':
                notes.append('Daybreak: sign in again / Bitte erneut anmelden')
            elif last == 'failure' and len(states) == 3:
                notes.append('Daybreak: three failures / drei technische Ausfälle')
            elif last != 'complete':
                waiting.append('Daybreak: ' + last + ' / check job status before any authorized retry')
        elif not states:
            blockers.append(key + ': ' + rule['tool'] + ' — ' + rule['install'][system])
        elif any(s not in ('complete','running','unknown') for s in states):
            blockers.append(key + ': failed')
        elif any(s != 'complete' for s in states):
            waiting.append(key)

    if expiry and min(expiry) <= NOW:
        stale.append('expired evidence')
    if a.operation == 'request':
        blockers.append('request only')
    if snapshot(a, policy) != subject:
        stale.append('candidate changed')
    decision = ('Blocked' if blockers else 'NeedsRevalidation' if stale else
                'Pending' if waiting else 'Pass')
    return dict(output, decision=decision, additional=extra,
                validUntil=min(expiry).isoformat() if expiry else None)


def main():
    parser = argparse.ArgumentParser(description='Nachweise prüfen / Review pinned feature evidence',
                                     allow_abbrev=False)
    parser.add_argument('operation', choices=['request', 'review', 'status'])
    for name in ('policy', 'receipt', 'handoff'):
        parser.add_argument('--'+name, type=Path, required=name == 'policy')
        parser.add_argument('--'+name+'-sha256', required=name == 'policy')
    for name in ('feature','run','series'):
        parser.add_argument('--'+name, required=True)
    parser.add_argument('--mode', choices=['local','pr'], required=True)
    parser.add_argument('--head')
    parser.add_argument('--base')
    parser.add_argument('--predecessor')
    parser.add_argument('--horizon-hours', type=int, default=0,
                        help='Vorlaufzeit / warn before expiry (0–8760 hours)')
    parser.add_argument('--required-component', action='append', default=[],
                        help='Pflichtdatei / expected repository file, repeatable')
    args = parser.parse_args()
    try:
        decision = evaluate(args)
    except (OSError, ValueError, KeyError, TypeError, RecursionError, OverflowError,
            subprocess.SubprocessError) as err:
        message = str(err) if isinstance(err, Invalid) else 'invalid input or inaccessible checkout'
        decision = dict(schemaVersion='1.0', decision='Blocked', blockers=[message])
    print(encode(decision).decode())
    return int(decision['decision'] != 'Pass')


if __name__ == '__main__':
    sys.exit(main())
