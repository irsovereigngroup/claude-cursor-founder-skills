# AGENTS.md — Universal Cross-Agent Engineering Contract

- **Design System (`DESIGN.md` & `tokens/botanical-seoul.oklch.css`)**: Warm Oat Linen (`#F7F5EF`), Warm Ivory (`#FCFBF8`), Deep Olive Ink (`#2A3326`), Eucalyptus Sage (`#7E8F75`), Terracotta (`#9E6752`), classical serif H1 (`Baskerville` / `Cormorant Garamond`, weight 400), `16px` body floor.
- **Mechanical Quality Gates (`.claude/settings.json`)**:
  - `PostToolUse` (`python3 .claude/hooks/botanical_unslop_hook.py`): Exits with code `2` on `bg-zinc-950` dark Bento clones, neon purple gradients, glowing `rounded-full` pills, or mechanical em-dashes.
  - `Stop` (`python3 .claude/hooks/stop_verify_gate.py`): Exits with code `2` if `FAILURE_LEDGER.md` assertions fail.
- **On-Demand Skills (Load Only When Needed)**:
  - `skills/claude-md-doctor/SKILL.md` — Audit `CLAUDE.md` / `AGENTS.md` for 57.5% soft-rule defiance & Anthropic harness anti-patterns.
  - `skills/rtk-output-compressor/SKILL.md` — Compress `claude -p --output-format json` & verbose test logs by 36%–88%.
