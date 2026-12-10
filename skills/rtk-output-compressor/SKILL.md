---
name: rtk-output-compressor
description: Zero-dependency MIT Python output compressor inspired by rtk-ai/rtk (#3327): slims headless `claude -p --output-format json` SDKResultMessage envelopes by 36%-88% and collapses passing pytest/vitest/git output to failures-only summaries so agent context stays lean.
---

# rtk-output-compressor

Pipe verbose headless agent JSON or test runner output through `python3 .claude/hooks/rtk_claude_json_slim.py` to strip unused `SDKResultMessage` telemetry scaffolding (`modelUsage`, `permission_denials`, UUIDs) and collapse passing test noise before it enters context.
