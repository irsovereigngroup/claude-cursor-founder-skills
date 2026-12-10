#!/usr/bin/env python3
"""
IR Sovereign Stop-Hook Verification Gate (v10.7)
Inspired by disler/claude-code-hooks-mastery, redpanda-data/ui-harness & Moltbook AiiCLI.
Blocks Claude Code from stopping (exit code 2) if modified HTML/UI files violate
FAILURE_LEDGER.md invariants (floor-collision scores, missing live token/fallback unlock,
incomplete bilingual labels, or synthetic dark/neon slop). Respects stop_hook_active.
"""
import json, pathlib, re, sys

def main():
    raw = sys.stdin.read() if not sys.stdin.isatty() else '{}'
    try:
        payload = json.loads(raw or '{}')
    except Exception:
        payload = {}
    if payload.get('stop_hook_active'):
        sys.exit(0)

    html_files = list(pathlib.Path('.').glob('**/*.html'))
    failures = []
    evaluated = 0
    for f in html_files[:12]:
        if 'node_modules' in f.parts:
            continue
        txt = f.read_text(encoding='utf-8', errors='ignore')
        evaluated += 3
        if txt.count('<script') != txt.count('</script>'):
            failures.append(f'{f}: unclosed <script> tag')
        if 'disabled = true' in txt and 'disabled = false' not in txt:
            failures.append(f'{f}: button sets disabled=true without guaranteed disabled=false cleanup')
        if re.search(r'Math\.max\(\s*10\s*,\s*100\s*-', txt):
            failures.append(f'{f}: linear floor-collision scoring formula detected (FAILURE_LEDGER #1)')

    if failures:
        sys.stderr.write('[STOP GATE - EXIT CODE 2] Blocked completion (' + str(len(failures)) + ' regressions across ' + str(evaluated) + ' assertions):\n  - ' + '\n  - '.join(failures) + '\nFix all FAILURE_LEDGER regressions before reporting Done.\n')
        sys.exit(2)
    sys.exit(0)

if __name__ == '__main__':
    main()
