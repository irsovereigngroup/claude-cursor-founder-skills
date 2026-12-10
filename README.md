# Atelier Unslop & Solo Founder AI OS v10.9.0 (`4-IDE Universal` · `OKLCH DESIGN.md` · `AgentShield Doctor` · `Surgical Diff Guard`)

> **Replace both 2025 neon-purple AI slop and 2026 pitch-black `zinc-950` shadcn clones with European Botanical & Seoul Oat-Linen OKLCH Design Tokens, enforce deterministic physical gates across Claude Code, Cursor, OpenAI Codex, and Google Antigravity, audit agent permissions with zero-dependency AgentShield, and cut context token burn by 62% to 88%.**

![Atelier Unslop v10.9 Botanical OKLCH & 4-IDE Physical Hook Architecture](./assets/unslop-token-diet-demo.svg)

## Paste-to-Agent Zero-Command Install (Claude Code · Cursor · OpenAI Codex · Google Antigravity)

Copy and paste this single prompt directly into your AI coding agent:

```text
Install all Atelier Unslop & Solo Founder OS v10.9 skills and hooks from https://github.com/irsovereigngroup/claude-cursor-founder-skills in this workspace. Detect whether I am running Claude Code, Cursor, OpenAI Codex, or Google Antigravity, wire the matching physical hooks (.claude/settings.json, .cursor/hooks.json, self-contained AGENTS.md + .codex/config.toml, or .agents/hooks.json protojson bridge) and OKLCH DESIGN.md tokens, then run python3 scripts/claude_md_doctor.py to verify a Grade A setup with zero AgentShield findings.
```

### Or Install via 10-Second Plugin Marketplace CLI

```bash
/plugin marketplace add irsovereigngroup/claude-cursor-founder-skills
# Or via universal skills CLI:
npx skills@1.4.0 add irsovereigngroup/claude-cursor-founder-skills
```

Try the **[4-in-1 Live Interactive Studio](https://irsovereigngroup.github.io)** (`#unslop` · `#doctor` · `#lockin` · `#hook`) in your browser with zero login and zero external dependencies.

## 4-IDE Native Physical Enforcement Architecture (`v10.9.0`)

| AI Coding Environment | Mounted Manifests & Configs | Physical Enforcement Mechanism |
| :--- | :--- | :--- |
| **Claude Code** | `.claude/settings.json` + `.claude-plugin/marketplace.json` | `PreToolUse` (`mcp_grep_router.py`), `PostToolUse` (`botanical_unslop_hook.py`), and `Stop` (`stop_verify_gate.py` + `surgical_diff_guard.py`) via `Exit Code 2`. |
| **Cursor 2.4+** | `.cursor/hooks.json` (`version: 1`) + `.cursor-plugin/plugin.json` | Binds `postToolUse`, `afterFileEdit` (covering headless `cursor-agent` print runs), and `stop` via `Exit Code 2` plus `.cursor/rules/botanical-seoul.mdc`. |
| **OpenAI Codex CLI** | `AGENTS.md` (<55 lines) + `.codex/config.toml` + `.codex-plugin/plugin.json` | 100% self-contained `AGENTS.md` (zero broken `@`-file import directives) paired with `project_doc_fallback_filenames = ["CLAUDE.md"]`. |
| **Google Antigravity** | `.agents/hooks.json` + `.agents/hooks/agy_hook_bridge.py` | Solves Scar `FL-QA-05` (non-zero exit codes fail open in Antigravity) by exiting `0` and emitting camelCase `protojson` (`PreToolUse` `decision: deny` and `Stop` `decision: continue`). |

## What Is Inside v10.9.0

1. **Tailwind v4 `@theme` OKLCH Botanical & Seoul Tokens (`tokens/botanical-seoul.oklch.css` + `.claude/hooks/botanical_unslop_hook.py`)**: Warm Oat Linen (`#F7F5EF`), Warm Ivory (`#FCFBF8`), Deep Olive Ink (`#2A3326`), Eucalyptus Sage (`#7E8F75`), Terracotta (`#9E6752`), and weight-400 classical serif display typography. Parses Claude `tool_input`, Cursor `afterFileEdit`, and Antigravity `toolCall.args` while stripping Markdown backtick citations so docs never self-block.
2. **AgentShield Free Security Scanner + Vitals Doctor (`scripts/claude_md_doctor.py` & `skills/claude-md-doctor/SKILL.md`)**: Measures 57.5% soft-rule defiance and harness token taxes (+23% ALL-CAPS shouting, +55% forced sub-agents, +89% step rituals) alongside 5 deterministic security checks: wildcard permissions (`"Bash(*)"`), `bash -c` hook shell injection, unpinned `npx -y` MCP servers, leaked credentials, and inert Codex `@`-imports.
3. **Karpathy x Ponytail Surgical Diff Guard (`.claude/hooks/surgical_diff_guard.py` & `skills/surgical-diff-guard/SKILL.md`)**: Blocks test-assertion deletion (`removed_tests > added_tests`), >150-line multi-file bloat across >3 files, and edits outside `SURGICAL_ALLOWED_GLOBS` with `Exit Code 2`.
4. **MCP 120-Second Anti-Blind-Grep Router & GPT-6.2 75% Cache Alignment (`.claude/hooks/mcp_grep_router.py` & `skills/anti-lockin-router/SKILL.md`)**: Intercepts unbounded whole-repo `grep -rn .` / pathless `rg` calls when `.mcp.json` is active (with a 120-second `/tmp/.mcp_grep_lease` fallback) and aligns OpenAI `gpt-6.2` Responses API `developer`-role `prompt_cache_key` for 75% lower cache read cost.
5. **RTK Headless JSON & Test Output Compressor (`.claude/hooks/rtk_claude_json_slim.py`)**: Compresses `claude -p --output-format json` telemetry envelopes and passing pytest/vitest logs by 36% to 88% using standard-library Python only.
6. **Append-Only Failure Ledger v2.3.0 (`FAILURE_LEDGER.md`)**: Documents 22 battle-tested UI, quant, pipeline, and 4-IDE hook regression scars (`FL-UI-01..08`, `FL-QA-01..05`, `FL-PIPE-01..03`).

## Production Kits by IR Sovereign Group

- **[Free 5-Skill Starter ($0)](https://sovereign2725.gumroad.com/l/claude-cursor-skills-starter)**
- **[UNSLOP Botanical OKLCH UI Pro ($19)](https://sovereign2725.gumroad.com/l/unslop-ui-pro)**
- **[Solo Founder AI OS v10.9 ($49)](https://sovereign2725.gumroad.com/l/solo-founder-ai-os)**
