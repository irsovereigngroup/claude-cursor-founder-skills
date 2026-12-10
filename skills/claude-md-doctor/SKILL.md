---
name: claude-md-doctor
description: Zero-dependency CLAUDE.md/AGENTS.md token-vitals doctor and 5-check AgentShield security scanner (scripts/claude_md_doctor.py) detecting 57.5% soft-rule defiance, harness token taxes, wildcard permissions, hook shell injection, unpinned npx MCP servers, leaked secrets, and broken Codex imports.
---

# /claude-md-doctor (v10.9: Vitals + AgentShield Security Scanner)

Run `python3 scripts/claude_md_doctor.py` (defaults to `CLAUDE.md` or `AGENTS.md`, and automatically inspects `.claude/settings.json`, `.mcp.json`, `AGENTS.md`, and `.cursor/rules/*.mdc` in the same workspace) with zero SaaS fees or external packages.

## 1. Token Vitals & Harness Tax Audit
- Flags **57.5% soft-rule defiance risk** (`never`, `do not`, `avoid` left as unguarded prose), **+23% ALL-CAPS shouting tax**, **+55% forced sub-agent rituals**, and **+89% per-step review bloat**.
- Prescribes moving mechanically verifiable rules into 4-IDE hooks (`.claude/settings.json`, `.cursor/hooks.json`, `.agents/hooks.json`) and keeping root `CLAUDE.md` and self-contained `AGENTS.md` under 85 lines.

## 2. Five Deterministic AgentShield Security Checks (Auto-Downgrades to Grade `F`)
1. **`WILDCARD_PERMISSION`**: Catches `"Bash(*)"`, `"Write(*)"`, `"Edit(*)"`, and `--dangerously-skip-permissions`, prescribing narrow test/git allowlists.
2. **`HOOK_SHELL_INJECTION`**: Catches `bash -c` or `sh -c` interpolating `$TOOL_INPUT` or `${file}`, prescribing `sys.stdin.read()` + `json.loads()` in Python.
3. **`UNPINNED_MCP_PACKAGE`**: Catches `npx -y` commands or `.mcp.json` `mcpServers` entries using `@latest` or missing immutable `@<major.minor.patch>` SemVer pins.
4. **`HARDCODED_SECRET_LEAK`**: Detects accidentally pasted API keys, cloud access keys, or GitHub personal access tokens across agent markdown and config files (redacting matches in output).
5. **`CODEX_DEAD_AT_IMPORT`**: Detects unsupported `@`-file import directives inside `AGENTS.md` (which OpenAI Codex CLI reads as inert text instead of expanding), prescribing a self-contained `AGENTS.md` paired with `project_doc_fallback_filenames = ["CLAUDE.md"]` in `.codex/config.toml`.
