---
name: surgical-diff-guard
description: Deterministic Karpathy x Ponytail Exit-Code-2 surgical diff and test-count integrity hook (.claude/hooks/surgical_diff_guard.py) that blocks deleted test assertions, >150-line multi-file bloat, and out-of-scope file edits across Claude Code, Cursor, and Google Antigravity.
---

# /surgical-diff-guard: Karpathy x Ponytail Physical Diff & Test-Integrity Gate

Soft Markdown rules telling an agent to keep edits minimal suffer a 57.5% defiance rate past turn 15. `surgical_diff_guard.py` turns Karpathy's Surgical Changes principle and Ponytail's 53% code-bloat reduction benchmark into a zero-dependency physical gate.

## 1. Three Deterministic Invariants (`.claude/hooks/surgical_diff_guard.py`)
1. **Test-Count Integrity (`removed_tests <= added_tests`)**:
   - Scans unified `git diff --unified=0` (or `SURGICAL_DIFF_TEXT` in unit tests) for test and assertion tokens (`def test_`, `it(`, `test(`, `expect(`, `assert`).
   - Exits with code `2` whenever an agent deletes or comments out failing test assertions without adding equivalent replacements.
2. **Multi-File Bloat Ceiling (`SURGICAL_MAX_ADDED_LINES`, default `150`)**:
   - Exits with code `2` if net added lines (`added_lines - removed_lines`) exceed `150` across more than `3` touched files in a single stop turn.
3. **Allowed Scope Fence (`SURGICAL_ALLOWED_GLOBS`)**:
   - When `SURGICAL_ALLOWED_GLOBS` is set (for example `src/,tests/*.py`), exits with code `2` if any file outside the permitted prefixes or glob patterns was modified.

## 2. 4-IDE Physical Wiring
- **Claude Code (`.claude/settings.json`)**: Bound under `Stop` alongside `stop_verify_gate.py`.
- **Cursor 2.4+ (`.cursor/hooks.json`)**: Bound under `version: 1` `hooks.stop`.
- **Google Antigravity (`.agents/hooks.json`)**: Invoked automatically by `.agents/hooks/agy_hook_bridge.py stop`, translating Exit Code `2` into exit-0 camelCase protojson `{"decision": "continue", "reason": "..."}` while honoring `continuationActive`.
- **OpenAI Codex CLI (`AGENTS.md`)**: Declared in the self-contained root contract and executable via `python3 .claude/hooks/surgical_diff_guard.py`.
