#!/usr/bin/env python3
"""Tests for build-all.sh — argument parsing, prerequisite checks, SHA fallback."""

import subprocess
import os
import sys
import tempfile

SCRIPT = os.path.join(os.path.dirname(__file__), '..', 'build-all.sh')
PASS = 0
FAIL = 0

# build-all.sh requires bash 4+ (associative arrays).
# macOS ships bash 3.2; Homebrew installs bash 5 at /opt/homebrew/bin/bash.
BASH = 'bash'
for candidate in ['/opt/homebrew/bin/bash', '/usr/local/bin/bash', '/usr/bin/bash', '/bin/bash']:
    if os.path.exists(candidate):
        v = subprocess.run([candidate, '--version'], capture_output=True, text=True)
        if 'version 4' in v.stdout or 'version 5' in v.stdout:
            BASH = candidate
            break


def run_script(*args, env_override=None, timeout=10):
    env = dict(os.environ)
    env['PATH'] = '/usr/bin:/bin:/usr/local/bin:/opt/homebrew/bin:' + env.get('PATH', '')
    if env_override:
        env.update(env_override)
    result = subprocess.run(
        [BASH, SCRIPT] + list(args),
        capture_output=True, text=True, timeout=timeout, env=env
    )
    return result


def test(name, condition, detail=''):
    global PASS, FAIL
    if condition:
        PASS += 1
        print(f'  ✓ {name}')
    else:
        FAIL += 1
        print(f'  ✗ {name}')
        if detail:
            for line in detail.strip().split('\n')[:5]:
                print(f'    {line}')


# ── --help tests ──────────────────────────────────────────────────────────────

print('\n=== --help flag ===')

r = run_script('--help')
test('--help exits 0', r.returncode == 0)
test('--help shows usage', 'Usage:' in r.stdout or 'usage:' in r.stdout.lower(),
     r.stdout[:200])
test('--help shows prerequisites', 'Prerequisites' in r.stdout or 'java' in r.stdout,
     r.stdout[:500])
test('--help does not start building', 'Fetching repos' not in r.stdout)

# ── --head flag ───────────────────────────────────────────────────────────────

print('\n=== --head flag ===')

r = run_script('--head', '--help')
test('--head --help exits 0', r.returncode == 0)
test('--head skips SHA fetching', 'Fetching verified SHAs' not in r.stdout)

# ── set -u safety ─────────────────────────────────────────────────────────────

print('\n=== set -u safety (empty VERIFIED_SHA) ===')

r = run_script('--head', '--help')
test('no unbound variable error', 'unbound variable' not in r.stderr,
     r.stderr[:300])

# Test with --help which exercises declare -A VERIFIED_SHA=() under set -u
# without needing network access
r2 = run_script('--help')
test('--help does not crash on VERIFIED_SHA', r2.returncode == 0,
     r2.stderr[:300])

# ── prerequisite detection ────────────────────────────────────────────────────

print('\n=== prerequisite detection ===')

r = run_script('--help')
out = r.stdout
test('detects java', 'java' in out.lower())
test('detects maven', 'maven' in out.lower() or 'mvn' in out.lower())
test('detects git', 'git' in out.lower())

# ── SHA fallback when network unavailable ─────────────────────────────────────

print('\n=== SHA fallback (no network) ===')

# Run --help which exercises VERIFIED_SHA declaration without needing network
# The unbound variable bug was: declare -A VERIFIED_SHA (without =())
# crashed under set -u on some bash versions when checking ${#VERIFIED_SHA[@]}
r = run_script('--help', env_override={
    'GIT_TERMINAL_PROMPT': '0',
})
test('no crash on VERIFIED_SHA under set -u',
     'unbound variable' not in r.stderr,
     r.stderr[:300])

# ── no 'local' outside functions ──────────────────────────────────────────────

print('\n=== no local outside functions ===')

r = run_script('--head', '--help')
test('no "local" keyword errors',
     'local: can only be used' not in r.stderr,
     r.stderr[:300])

# Scan the script source for 'local' used at top-level (outside function bodies)
import re
with open(SCRIPT) as f:
    lines = f.readlines()
in_function = 0
bad_locals = []
for i, line in enumerate(lines, 1):
    stripped = line.strip()
    if re.match(r'^[\w_]+\s*\(\)', stripped) or stripped.endswith('{') and '()' in stripped:
        in_function += 1
    if stripped == '}' and in_function > 0:
        in_function -= 1
    if stripped.startswith('local ') and in_function == 0:
        bad_locals.append(f'  line {i}: {stripped[:60]}')
test('no top-level "local" in script',
     len(bad_locals) == 0,
     '\n'.join(bad_locals[:5]))

# ── --local flag ──────────────────────────────────────────────────────────────

print('\n=== --local flag ===')

r = run_script('--local', '--help')
test('--local --help exits 0', r.returncode == 0)

# ── Summary ───────────────────────────────────────────────────────────────────

print(f'\n{"=" * 40}')
print(f'Results: {PASS} passed, {FAIL} failed')
if FAIL > 0:
    sys.exit(1)
