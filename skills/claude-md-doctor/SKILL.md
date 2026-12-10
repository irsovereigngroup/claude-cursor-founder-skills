---
name: claude-md-doctor
description: Audit CLAUDE.md, AGENTS.md, and .cursorrules for 57.5% soft-rule defiance, >200-line dilution, dead file references, and Anthropic harness anti-patterns (+23% ALL-CAPS rituals, +55% forced sub-agents, +89% step-review bloat), then compile soft bans into deterministic Exit-2 hooks.
---

# claude-md-doctor

1. Run `python3 scripts/claude_md_doctor.py CLAUDE.md` (or `AGENTS.md`) to measure token vitals, dead file references, and Anthropic anti-pattern waste.
2. Triage every soft negative rule (`never`, `do not`, `avoid`) by enforcement class: move mechanically checkable rules out of `CLAUDE.md` into `.claude/hooks/` (`PostToolUse` or `Stop` exit code `2`), and move domain workflows into `skills/<topic>/SKILL.md` (<500-char description).
3. Keep root `CLAUDE.md` / `AGENTS.md` under 85 lines.
