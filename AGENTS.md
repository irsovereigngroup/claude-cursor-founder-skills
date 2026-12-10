# AGENTS.md: Self-Contained 4-IDE Engineering Contract (v10.9)

This contract is 100% self-contained for OpenAI Codex CLI, Claude Code, Cursor, and Google Antigravity without external file-import directives.

## 1. Botanical & Seoul OKLCH Design System (`tokens/botanical-seoul.oklch.css`)
- **Surfaces**: Warm Oat Linen canvas (`#F7F5EF` / `oklch(0.968 0.009 88.5)`), Warm Ivory card (`#FCFBF8`), 1px Sand Limestone border (`#DCD6C8`).
- **Typography & Accents**: Deep Olive Ink (`#2A3326`), Olive Shade (`#4D5B46`), Eucalyptus Sage (`#7E8F75`), Terracotta (`#9E6752`), weight-400 serif display headers (`Baskerville` / `Cormorant Garamond`), `16px` body floor, `4px` radius.
- **UI & Prose Discipline**: Replace `bg-zinc-950` dark Bento clones, neon-purple gradients, glowing `rounded-full` status pills, and mechanical em-dashes with calm editorial hierarchy and crisp punctuation.

## 2. Physical 4-IDE Hook Enforcement
- **Claude Code (`.claude/settings.json`)**:
  - `PreToolUse` (`Bash|Grep`): `python3 .claude/hooks/mcp_grep_router.py` routes unbounded whole-repo greps to structural MCP indices first (with 120s fallback lease).
  - `PostToolUse` (`Write|Edit|MultiEdit`): `python3 .claude/hooks/botanical_unslop_hook.py` returns Exit Code `2` on synthetic UI or prose slop.
  - `Stop`: `stop_verify_gate.py` + `surgical_diff_guard.py` return Exit Code `2` on `FAILURE_LEDGER.md` regressions, deleted test assertions, or >150-line multi-file bloat.
- **Cursor 2.4+ (`.cursor/hooks.json` & `.cursor-plugin/plugin.json`)**:
  - Version `1` hook config binding `postToolUse`, `afterFileEdit` (for headless `cursor-agent` print runs), and `stop`.
- **OpenAI Codex CLI (`AGENTS.md` & `.codex/config.toml`)**:
  - Self-contained root `AGENTS.md` paired with `project_doc_fallback_filenames = ["CLAUDE.md"]` in `.codex/config.toml`.
- **Google Antigravity (`.agents/hooks.json` & `.agents/hooks/agy_hook_bridge.py`)**:
  - Wraps Exit-Code-2 hooks into exit-0 camelCase protojson (`SessionStart`, `PreToolUse` `{"decision": "deny"}`, `Stop` `{"decision": "continue"}` guarded by `continuationActive`) to close Scar `FL-QA-05`.

## 3. On-Demand Skills (`skills/*/SKILL.md`)
- `skills/claude-md-doctor/SKILL.md`: Token vitals + 5-check AgentShield security audit (`python3 scripts/claude_md_doctor.py`).
- `skills/surgical-diff-guard/SKILL.md`: Karpathy x Ponytail test-count integrity & scope guard.
- `skills/mcp-grep-router/SKILL.md`: 120-second lease anti-blind-grep `PreToolUse` router.
- `skills/antigravity-native-hooks/SKILL.md`: Native Google Antigravity protojson hook bridge.
- `skills/anti-lockin-router/SKILL.md`: Multi-provider router with GPT-6.2 `developer`-role `prompt_cache_key` 75% cache cost alignment.
- `skills/rtk-output-compressor/SKILL.md`: Headless `claude -p` JSON & verbose test log compressor (`-36%` to `-88%` tokens).
