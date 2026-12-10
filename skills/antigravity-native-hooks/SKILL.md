---
name: antigravity-native-hooks
description: Native Google Antigravity camelCase protojson hook bridge (.agents/hooks.json + .agents/hooks/agy_hook_bridge.py) solving Scar FL-QA-05 where non-zero Exit-Code-2 hooks fail open in Antigravity.
---

# /antigravity-native-hooks: Solving Exit-Code-2 Fail-Open (`FL-QA-05`)

Claude Code (`.claude/settings.json`) and Cursor (`.cursor/hooks.json`) block tool calls and completion turns when a hook exits with code `2`. Google Antigravity treats any non-zero hook exit code as a process crash and **fails open**, silently permitting synthetic UI edits or unverified stops.

## 1. Native Protojson Adapter (`.agents/hooks/agy_hook_bridge.py`)
`agy_hook_bridge.py` wraps all workspace Exit-Code-2 Python hooks, always exits with code `0`, and emits strict camelCase `protojson` on `stdout`:
- **`SessionStart`**: Runs optional incremental boot sync and emits `{}` or `{"injectSteps": [{"systemMessage": {"systemMessage": "..."}}]}`.
- **`PreToolUse`** (`write_to_file|replace_file_content|multi_replace_file_content|run_command`):
  - Enforces public-repo Zero-Leak Embargo checks across `cwd`, target file path, and command line (`BUG-AGY-03`).
  - Routes unbounded shell `grep -rn .` / `rg` through `mcp_grep_router.py` and UI/prose writes through `botanical_unslop_hook.py`.
  - Emits `{"decision": "deny", "reason": "<prescription>"}` on violations or `{"decision": "allow"}` when clean.
- **`Stop`**:
  - Checks `continuationActive` and `terminationReason == "NO_TOOL_CALL"` first to prevent infinite continuation loops.
  - Runs `stop_verify_gate.py` (with a built-in HTML `FAILURE_LEDGER` fallback when invoked in external directories, `BUG-AGY-01`) plus `surgical_diff_guard.py`, emitting `{"decision": "continue", "reason": "<prescription>"}` when regressions remain.

## 2. CWD-Agnostic `.agents/hooks.json` Mounting (`BUG-AGY-02`)
Antigravity executes hook commands from the directory containing `hooks.json` (`.agents/`). Always use the CWD-agnostic command form in `.agents/hooks.json` (`if [ -f hooks/agy_hook_bridge.py ]; then exec python3 hooks/agy_hook_bridge.py <event>; elif [ -f .agents/hooks/agy_hook_bridge.py ]; ...`) so execution succeeds from both `.agents/` and the repository root.
