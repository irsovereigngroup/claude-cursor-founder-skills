---
name: mcp-grep-router
description: PreToolUse anti-blind-grep router (.claude/hooks/mcp_grep_router.py) that intercepts unbounded whole-repo grep/rg calls when .mcp.json is active, directing agents to structural MCP indices first with a 120-second fallback lease.
---

# /mcp-grep-router: 120-Second Lease Anti-Blind-Grep PreToolUse Router

Empirical telemetry across 3,633 agent sessions (`codebase-memory-mcp` Discussion #2025) shows agents ignore installed code-graph MCP servers 10 out of 12 times and burn 10x to 120x more tokens running blind whole-repo text searches.

## 1. Deterministic Routing Flow (`.claude/hooks/mcp_grep_router.py`)
1. **Workspace MCP Detection**:
   - Checks whether `.mcp.json`, `mcp_config.json`, or `.cursor/mcp.json` exists in the workspace root. Workspaces without MCP pass straight through with exit code `0`.
2. **Unbounded Search Interception**:
   - Intercepts whole-repo `grep -rn .`, pathless `rg <pattern>`, and pathless `Grep` tool calls when no active lease exists at `/tmp/.mcp_grep_lease`, returning `Exit Code 2` (or `{"decision": "deny"}` in Google Antigravity) so the agent queries the structural MCP index first.
   - Scoped searches targeting explicit subdirectories or files (such as `rg "diagnose" scripts/` or `grep -rn "token" tokens/`) always pass immediately.
3. **120-Second Empty-Result Fallback Lease**:
   - If the structural MCP index returns zero hits and exact literal search is required, running `python3 .claude/hooks/mcp_grep_router.py --grant-lease` (or setting `MCP_GREP_FALLBACK=1`) stamps a 120-second lease in `/tmp/.mcp_grep_lease` (`MCP_GREP_LEASE_SECONDS=120`) so follow-up whole-repo searches run without friction.
