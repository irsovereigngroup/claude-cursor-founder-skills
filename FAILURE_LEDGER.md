# FAILURE_LEDGER.md: Append-Only Regression Scar Tissue (v2.3.0 | 22-Scar Standard)

Every human-caught or independent-breaker-caught failure class is permanently recorded here as an executable pre-ship gate (`POLICY: APPEND_ONLY_NEVER_DELETE`). Never overwrite history; append new failure classes with deterministic assertions.

## Core UI & Studio Scars (`FL-UI-01` to `FL-UI-08`)

1. **FL-01 / FL-UI-01 Floor-Collision Scoring (`10/100` Flatline)**: Never use linear floor-clamped subtraction (`Math.max(10, 100 - x)`) where distinct inputs collide at the minimum score. Assert `score(dark) !== score(neon) !== score(copy)`.
2. **FL-02 / FL-UI-02 Zero-Token Mock Disguised as Live AI**: Every promised AI button must execute a real LLM token round-trip with visible `Prompt / Completion / Session` token telemetry, plus an explicit `0 tok` deterministic AST fallback label if upstream returns 429 or times out.
3. **FL-03 / FL-UI-08 Gen-2 Dark `shadcn` Slop Regression**: Never swap neon-purple gradients for `#09090b` / `bg-zinc-950` pitch-black Bento clones. Enforce `#F7F5EF` Oat Linen + `#FCFBF8` Warm Ivory + `#2A3326` Deep Olive Ink + classical serif display type.
4. **FL-04 / FL-UI-04 Timeout Button Freeze**: Any async handler setting `btn.disabled = true` must re-enable all interactive buttons inside an unconditional `finally` cleanup block.
5. **FL-05 / FL-UI-05 Partial Bilingual UI Toggle Leak**: Clicking `English Atelier` (`#btnEn`) must translate 100% of mode tabs, sample chips, KPI labels, diagnosis boxes, and toasts with zero leftover CJK characters (`[\u4e00-\u9fff]`).
6. **FL-06 / FL-UI-06 Internal Meta-Copy & Raw Path Leak**: Block any deliverable or social post exposing raw internal sandbox paths, internal funnel notes, or unrendered template tokens.
7. **FL-UI-03 Mobile `390x844` Horizontal Overflow & Sticky Occlusion**: Emulate `390x844` mobile and `1440x900` desktop viewports in headless Chromium; assert `documentElement.scrollWidth <= innerWidth + 2` across all interactive tabs with zero uncaught runtime exceptions.
8. **FL-UI-07 CDN Script Timeout / Offline `ReferenceError`**: Never block `DOMContentLoaded` event binding on external CDN scripts; load via `file://` in headless Chromium and assert zero runtime errors across 10+ real clicks.

## Universal QA, Pipeline & 4-IDE Hook Scars (`FL-QA-01` to `FL-QA-05` & `FL-PIPE-01` to `FL-PIPE-03`)

9. **FL-QA-01 Hollow Green Check (Skipped Branch Reported as PASS)**: Every verification run must report exact `evaluated_assertions >= 1`, `failed == 0`, and `skipped == 0`, or exit with code `2`.
10. **FL-QA-02 Author Self-Grading Without Independent Breaker Oracle**: Substantive code, hook bridges, and multi-step builds require an independent adversarial breaker verification script separate from the author context.
11. **FL-QA-03 Quote-to-Verify Primary File Reading**: Never rely on cached memory or file summaries; inspect exact lines of primary source files before stating parameters, line counts, or status.
12. **FL-QA-04 Honest Async / Propagation Timestamps**: Inspect actual `LAST_HEARTBEAT` / `modifiedTime` timestamps and report propagation windows honestly without claiming pending triggers have already fired.
13. **FL-PIPE-01 Hex Color Hashtag Stripping**: Exempt 6-digit/8-digit CSS hex tokens (`#F7F5EF`, `#2A3326`) before stripping or extracting social hashtags so color tokens never turn into empty `()`.
14. **FL-PIPE-02 Live SKU S3 Refresh & `$0` Free-Lead Separation**: Explicitly refresh S3 assets on already-published SKUs during version upgrades and classify `unitPrice == 0` items strictly as free leads.
15. **FL-PIPE-03 Outbound Queue & Em-Dash Hygiene**: Normalize queue status to exact `READY_TO_POST`, verify real media IDs, and strip mechanical em-dashes (`\u2014`) across all English prose and docs.
16. **FL-QA-05 Antigravity Hook Non-Zero Exit-Code Fail-Open Blindspot (v2.3.0 / v10.9)**:
    - **Root Cause**: Claude Code (`.claude/settings.json`) and Cursor (`.cursor/hooks.json` v1) block tool execution on `Exit Code 2`, whereas Google Antigravity (`.agents/hooks.json`) treats any non-zero exit code as a hook execution error and **fails open**! Additionally, Antigravity executes hook commands with CWD set to `.agents/` (`BUG-AGY-02`), external `cwd` stop checks need a built-in HTML fallback (`BUG-AGY-01`), and Zero-Leak Embargo checks must inspect `cwd`, `fpath`, and `cmd_str` (`BUG-AGY-03`).
    - **Executable Assertion (`A31`)**: Wrap Exit-Code-2 hooks in CWD-agnostic `.agents/hooks/agy_hook_bridge.py` so Antigravity hooks always exit `0` and emit strict camelCase `protojson`: `SessionStart` (`{}` or `injectSteps`), `PreToolUse` (`{"decision": "deny", "reason": "..."}` or `{"decision": "allow"}`), and `Stop` (`{"decision": "continue", "reason": "..."}` guarded by `continuationActive` and `terminationReason == "NO_TOOL_CALL"`).
17. **v10.9 4-IDE Extended Gate Assertions (`A26` to `A32`)**:
    - `A26`: Valid `.cursor/hooks.json` (`version: 1`) binding `postToolUse`, `afterFileEdit`, and `stop`.
    - `A27`: Self-contained `AGENTS.md` (<55 lines, zero dead `@`-file imports for OpenAI Codex CLI) + `.codex/config.toml` (`project_doc_fallback_filenames = ["CLAUDE.md"]`).
    - `A28`: `scripts/claude_md_doctor.py` AgentShield 5-check security scanner downgrading wildcard permissions, hook shell injection, unpinned `npx` MCP packages, leaked secrets, and dead Codex imports to Grade `F`.
    - `A29`: `.claude/hooks/surgical_diff_guard.py` returning `Exit Code 2` on deleted test assertions (`removed_tests > added_tests`), >150-line multi-file bloat, or out-of-scope file edits.
    - `A32`: `.claude/hooks/mcp_grep_router.py` blocking unbounded whole-repo `grep -rn .` / `rg` when `.mcp.json` is active (with 120s `/tmp/.mcp_grep_lease` fallback) + GPT-6.2 `developer`-role `prompt_cache_key` 75% cache cost alignment.
