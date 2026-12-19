#!/usr/bin/env python3
"""Publish allowlisted KUZAI-CHAT audit metrics on an isolated report branch."""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import build_opener, ProxyHandler

BRANCH = 'ops/gogit-kuzai-chat'
STEP = 'KUZAI-CHAT-STEP-08C-SEARXNG-AUDIT-001'
ALTERNATIVES = ('google', 'bing', 'wikipedia', 'yep', 'mwmbl', 'searchmysite')
ENGINES = set(ALTERNATIVES) | {'duckduckgo', 'startpage', 'mojeek', 'qwant', 'brave'}
ROOT = Path(__file__).resolve().parent.parent
SEARX = Path('/opt/searxng/src')
OPENER = build_opener(ProxyHandler({}))


def fail(message):
    raise RuntimeError(message)


def git(*args, cwd=ROOT, timeout=30):
    p = subprocess.run(['git', *args], cwd=cwd, text=True, capture_output=True,
                       timeout=timeout, check=False)
    if p.returncode:
        fail(f'GIT_{args[0].upper()}_FAILED_EXIT_{p.returncode}')
    return p.stdout.strip()


def sha(value):
    return value if re.fullmatch(r'[0-9a-f]{40}', value) else 'UNKNOWN'


def reason(value):
    val = str(value).lower()
    for token, label in [('captcha', 'CAPTCHA'), ('denied', 'ACCESS_DENIED'),
                         ('timeout', 'TIMEOUT'), ('suspend', 'SUSPENDED'),
                         ('rate', 'RATE_LIMIT'), ('429', 'RATE_LIMIT')]:
        if token in val:
            return label
    return 'OTHER_ERROR'


def summarize(payload):
    results = payload.get('results', [])
    if not isinstance(results, list):
        fail('INVALID_SEARCH_RESULTS')
    failures = []
    for item in payload.get('unresponsive_engines', []) or []:
        if isinstance(item, (list, tuple)) and len(item) >= 2:
            failures.append({'engine': item[0] if isinstance(item[0], str) and item[0] in ENGINES else 'OTHER',
                             'reason': reason(item[1])})
    return {'status': 'PASS' if results else 'NO_RESULTS', 'results_count': len(results),
            'infobox_count': len(payload.get('infoboxes') or []),
            'result_engines': sorted({x.get('engine') for x in results if isinstance(x, dict)
                                      and isinstance(x.get('engine'), str) and x['engine'] in ENGINES}),
            'engine_failures': failures}


def search(engines=None):
    data = {'q': 'Linux kernel', 'format': 'json', 'language': 'en'}
    if engines:
        data['engines'] = ','.join(engines)
    try:
        with OPENER.open('http://127.0.0.1:8888/search?' + urlencode(data), timeout=40) as response:
            parsed = json.loads(response.read(4 * 1024 * 1024))
            return {'http_status': response.status, **summarize(parsed)}
    except HTTPError as e:
        return {'status': 'HTTP_ERROR', 'http_status': e.code, 'results_count': 0}
    except (URLError, TimeoutError, OSError):
        return {'status': 'CONNECTION_ERROR', 'results_count': 0}
    except (ValueError, RuntimeError, TypeError, AttributeError):
        return {'status': 'INVALID_RESPONSE', 'results_count': 0}


def source_info():
    result = {'local_commit': 'UNKNOWN', 'upstream_head': 'UNKNOWN', 'commit_date_utc': 'UNKNOWN',
              'working_tree': 'UNKNOWN'}
    try:
        result['local_commit'] = sha(git('rev-parse', 'HEAD', cwd=SEARX))
        ts = int(git('log', '-1', '--format=%ct', cwd=SEARX))
        result['commit_date_utc'] = datetime.fromtimestamp(ts, timezone.utc).isoformat()
        result['working_tree'] = 'CLEAN' if not git('status', '--porcelain', cwd=SEARX) else 'DIRTY'
        origin = git('remote', 'get-url', 'origin', cwd=SEARX)
        if origin.lower().rstrip('/').removesuffix('.git') in {
                'https://github.com/searxng/searxng', 'git@github.com:searxng/searxng',
                'ssh://git@github.com/searxng/searxng'}:
            result['upstream_head'] = sha(git('ls-remote', 'origin', 'HEAD', cwd=SEARX).split()[0])
    except (RuntimeError, OSError, ValueError, IndexError, subprocess.TimeoutExpired):
        pass
    return result


def audit():
    default = search()
    alternative = search(ALTERNATIVES)
    ok = default['status'] == 'PASS'
    return {'STEP_ID': STEP, 'STEP_STATUS': 'PASS' if ok else 'FAIL',
            'NEXT_ACTION': 'CONTINUE_FUNCTIONAL_TESTS' if ok else
            ('REVIEW_ENGINE_CONFIGURATION' if alternative['status'] == 'PASS' else 'REVIEW_SOURCE_AND_CONNECTIVITY'),
            'searxng_source': source_info(), 'default_search': default, 'alternative_search': alternative}


def remote_head():
    fields = git('ls-remote', '--exit-code', 'origin', 'refs/heads/' + BRANCH).split()
    if len(fields) != 2 or sha(fields[0]) == 'UNKNOWN' or fields[1] != 'refs/heads/' + BRANCH:
        fail('INVALID_REMOTE_HEAD')
    return fields[0]


def publish():
    if git('branch', '--show-current') != BRANCH or git('status', '--porcelain'):
        fail('REPORT_BRANCH_NOT_CLEAN')
    origin = git('remote', 'get-url', 'origin').lower().rstrip('/').removesuffix('.git')
    if origin not in {'https://github.com/kusanagi8200/kuzai-chat', 'git@github.com:kusanagi8200/kuzai-chat',
                      'ssh://git@github.com/kusanagi8200/kuzai-chat'}:
        fail('UNEXPECTED_REPORT_REMOTE')
    if git('rev-parse', 'HEAD') != remote_head():
        fail('REPORT_BRANCH_OUT_OF_SYNC')
    git('push', '--dry-run', 'origin', 'HEAD:refs/heads/' + BRANCH, timeout=60)
    report = audit()
    now = datetime.now(timezone.utc)
    stamp = now.strftime('%Y%m%dT%H%M%S%fZ')
    report.update({'schema': 1, 'created_utc': now.isoformat(), 'WORKTREE_BEFORE': 'CLEAN'})
    reports = ROOT / 'reports' / 'assistant-results'
    history = reports / 'history' / (STEP + '-' + stamp + '.json')
    latest = reports / 'latest.json'
    data = (json.dumps(report, indent=2, sort_keys=True) + '\n').encode()
    if latest.exists():
        backup = Path('/root/kuzai-chat-backups') / ('GOGIT-' + stamp)
        backup.mkdir(parents=True, mode=0o700, exist_ok=False)
        original = latest.read_bytes()
        bmp = backup / 'latest.json'
        bmp.write_bytes(original)
        if hashlib.sha256(bmp.read_bytes()).digest() != hashlib.sha256(original).digest():
            fail('REPORT_BACKUP_FAILED')
    history.parent.mkdir(parents=True, exist_ok=True)
    with history.open('xb') as f:
        f.write(data)
    temp = latest.with_suffix('.tmp')
    with temp.open('xb') as f:
        f.write(data)
    os.replace(temp, latest)
    if latest.read_bytes() != history.read_bytes():
        fail('REPORT_INTEGRITY_FAILED')
    paths = [str(x.relative_to(ROOT)) for x in (history, latest)]
    git('add', '--', *paths)
    if sorted(git('diff', '--cached', '--name-only').splitlines()) != sorted(paths):
        fail('UNEXPECTED_STAGED_FILES')
    git('diff', '--cached', '--check')
    git('-c', 'user.name=Kusanagi8200', '-c', 'user.email=116643083+Kusanagi8200@users.noreply.github.com',
        'commit', '-m', 'gogit: ' + STEP)
    head = git('rev-parse', 'HEAD')
    git('push', 'origin', 'HEAD:refs/heads/' + BRANCH, timeout=90)
    if remote_head() != head or git('status', '--porcelain'):
        fail('REPORT_PUSH_NOT_VERIFIED')
    print('##### SECTION RESULTS FOR ASSISTANT ######')
    print('STEP_ID=' + STEP)
    print('STEP_STATUS=' + report['STEP_STATUS'])
    print('REPORT_COMMIT=' + head)
    print('GOGIT_PUBLISH=PASS')


def self_test():
    data = summarize({'results': [{'engine': 'google', 'url': 'PRIVATE_URL', 'title': 'SECRET_TEXT'}],
                      'unresponsive_engines': [['duckduckgo', 'CAPTCHA: PRIVATE_TOKEN'], ['PRIVATE_ENGINE', 'SECRET']]})
    s = json.dumps(data)
    assert data['results_count'] == 1 and data['status'] == 'PASS'
    assert data['engine_failures'] == [{'engine': 'duckduckgo', 'reason': 'CAPTCHA'}, {'engine': 'OTHER', 'reason': 'OTHER_ERROR'}]
    assert all(x not in s for x in ('PRIVATE_URL', 'SECRET_TEXT', 'PRIVATE_TOKEN', 'PRIVATE_ENGINE', 'SECRET'))
    assert summarize({'results': []})['status'] == 'NO_RESULTS'
    assert sha('private') == 'UNKNOWN'
    print('SELF_TEST=PASS')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    actions = parser.add_mutually_exclusive_group(required=True)
    actions.add_argument('--step', choices=['08C'])
    actions.add_argument('--self-test', action='store_true')
    args = parser.parse_args()
    os.umask(0o077)
    try:
        self_test() if args.self_test else publish()
    except (RuntimeError, OSError, subprocess.TimeoutExpired) as exc:
        print('GOGIT_PUBLISH=FAIL', file=sys.stderr)
        print(str(exc) if isinstance(exc, RuntimeError) else type(exc).__name__, file=sys.stderr)
        sys.exit(1)
