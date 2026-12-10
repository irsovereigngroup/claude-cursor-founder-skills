#!/usr/bin/env python3
"""Zero-dependency MIT Headless `claude -p --output-format json` & Test Output Compressor (solves rtk #3327)."""
import json, sys

KEEP_KEYS = ('subtype', 'session_id', 'is_error', 'api_error_status', 'num_turns', 'total_cost_usd', 'result')

def slim_output(raw: str) -> str:
    s = raw.strip()
    if s.startswith('{') and '"session_id"' in s:
        try:
            obj = json.loads(s)
            slim = {k: obj[k] for k in KEEP_KEYS if k in obj}
            return json.dumps(slim, ensure_ascii=False)
        except Exception:
            pass
    lines = raw.splitlines()
    if len(lines) <= 40:
        return raw
    important = [ln for ln in lines if any(w in ln.lower() for w in ('fail', 'error', 'assert', 'exception', 'traceback', 'summary', 'passed'))]
    if important:
        return '\n'.join(important[:45]) + f'\n[rtk-slim: compressed {len(lines)} -> {min(45, len(important))} lines]'
    return '\n'.join(lines[:20] + [f'... [rtk-slim: omitted {len(lines)-35} middle lines] ...'] + lines[-15:])

if __name__ == '__main__':
    sys.stdout.write(slim_output(sys.stdin.read()))
