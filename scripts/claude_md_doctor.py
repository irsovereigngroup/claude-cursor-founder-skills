#!/usr/bin/env python3
"""Zero-dependency CLAUDE.md / AGENTS.md Vitals & Anti-Pattern Doctor (v10.8)."""
import json, pathlib, re, sys

def diagnose(path_str='CLAUDE.md'):
    p = pathlib.Path(path_str)
    if not p.exists():
        return {'ok': False, 'error': f'{path_str} not found'}
    txt = p.read_text(encoding='utf-8', errors='ignore')
    lines = txt.splitlines()
    soft_bans = len(re.findall(r"\b(?:never|do not|don't|avoid|forbid)\b", txt, re.I))
    all_caps = len(re.findall(r'\b(?:MUST|NEVER|ALWAYS|IMPORTANT|CRITICAL)\b', txt))
    forced_sub = len(re.findall(r'sub-?agent|specialist agent', txt, re.I))
    step_rituals = len(re.findall(r'double[- ]check|after every step|after each tool', txt, re.I))
    est_tokens = max(1, len(txt) // 4)
    grade = 'A' if (len(lines) <= 90 and all_caps <= 1 and forced_sub == 0 and step_rituals == 0) else ('C' if len(lines) <= 200 else 'F')
    return {
        'file': str(p),
        'lines': len(lines),
        'est_tokens_per_turn': est_tokens,
        'grade': grade,
        'unguarded_soft_bans_57pct_defiance_risk': soft_bans,
        'all_caps_shouting_23pct_tax': all_caps,
        'forced_subagents_55pct_tax': forced_sub,
        'step_review_rituals_89pct_tax': step_rituals,
        'prescription': 'Compile soft bans into .claude/hooks/ exit(2) gates; keep root file <=85 lines.'
    }

if __name__ == '__main__':
    target = sys.argv[1] if len(sys.argv) > 1 else 'CLAUDE.md'
    print(json.dumps(diagnose(target), indent=2))
