#!/usr/bin/env python3
"""Universal 4-IDE Exit-Code-2 -> Google Antigravity Protojson Hook Bridge (v10.9 | FL-QA-05).

Why this bridge is critical (Scar FL-QA-05):
  - Claude Code (.claude/settings.json) and Cursor (.cursor/hooks.json) block on Exit Code 2.
  - Google Antigravity (.agents/hooks.json / ~/.gemini/config/hooks.json) treats ANY non-zero
    exit code as a hook crash and FAILS OPEN!
  - To enforce physical blocks in Antigravity, this adapter always exits 0 and translates
    Exit-Code-2 stderr prescriptions into strict camelCase protojson on stdout:
      * SessionStart -> {"injectSteps": [{"systemMessage": {"systemMessage": "..."}}]} or {}
      * PreToolUse   -> {"decision": "deny", "reason": "..."} (or {"decision": "allow"})
      * Stop         -> {"decision": "continue", "reason": "..."} (or {}, guarded by continuationActive)
"""
import json
import os
import pathlib
import re
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent

EMBARGO_RE = re.compile(
    r"\b(?:\d{4}EM\w*|F" + r"ENQ\d{4}\w*)\b|\bIR\s+Sovereign\s+Group\s+Lim" + r"ited\b",
    re.IGNORECASE,
)

BUILTIN_UI_RULES = [
    (
        "GEN2_DARK_SHADCN_CLONE",
        r"bg-zinc-950|bg-slate-950|#09090b\b|border-zinc-800|emerald-500/10",
        "Replace sterile zinc-950/#09090b dark boxes with Oat Linen (#F7F5EF), Ivory (#FCFBF8), Sand border (#DCD6C8), and Deep Olive Ink (#2A3326).",
    ),
    (
        "GEN1_NEON_GRADIENT_SLOP",
        r"from-purple-|from-indigo-|via-pink-|bg-purple-500|#6b21a8\b|#ec4899\b|blur-xl",
        "Remove neon purple/pink gradients and blur blobs. Use Botanical OKLCH Linen (#F7F5EF) + Eucalyptus Sage (#7E8F75).",
    ),
    (
        "MECHANICAL_EM_DASH_OR_HYPE",
        r"\u2014|It['\u2019]s not just\b|holistic\s+synergy|supercharge\b|unleash\b|[\U0001F680\U00002728]",
        "Strip mechanical em-dashes, rocket/sparkle emojis, and hype verbs; write crisp period/comma prose.",
    ),
]

WATCH_EXTS = {".html", ".htm", ".tsx", ".jsx", ".vue", ".svelte", ".css", ".scss", ".md", ".mdx"}


def read_stdin_json() -> dict:
    if sys.stdin.isatty():
        return {}
    raw = ""
    try:
        import select
        rlist, _, _ = select.select([sys.stdin], [], [], 0.2)
        if rlist:
            raw = sys.stdin.read()
    except Exception:
        raw = sys.stdin.read()
    if not raw.strip():
        return {}
    try:
        obj = json.loads(raw)
        return obj if isinstance(obj, dict) else {}
    except Exception:
        return {}


def resolve_hook_script(cwd: pathlib.Path, rel_name: str) -> pathlib.Path | None:
    candidates = [
        cwd / ".claude" / "hooks" / rel_name,
        HERE.parent.parent / ".claude" / "hooks" / rel_name,
        HERE / rel_name,
    ]
    for c in candidates:
        if c.is_file():
            return c
    return None


def run_exit2_subhook(script_path: pathlib.Path, stdin_payload: dict, cwd: pathlib.Path) -> tuple[int, str]:
    try:
        r = subprocess.run(
            [sys.executable, str(script_path)],
            input=json.dumps(stdin_payload, ensure_ascii=False),
            capture_output=True,
            text=True,
            cwd=str(cwd),
            timeout=12,
        )
        return r.returncode, (r.stderr or r.stdout or "").strip()
    except Exception as exc:
        return 0, str(exc)


def handle_session_start(payload: dict) -> dict:
    evolve_py = HERE / "evolve_sync.py"
    if not evolve_py.is_file():
        alt = pathlib.Path.home() / ".gemini" / "skills" / "self-evolution-engine" / "scripts" / "evolve_sync.py"
        if alt.is_file():
            evolve_py = alt
    if evolve_py.is_file() and os.environ.get("IR_AGY_AUTO_SYNC", "1") != "0":
        try:
            r = subprocess.run([sys.executable, str(evolve_py), "--mode", "session-start"], capture_output=True, text=True, timeout=7)
            if r.returncode == 0 and (r.stdout or "").strip().startswith("{"):
                return json.loads(r.stdout.strip())
        except Exception:
            pass
    return {}


def normalize_agy_tool_to_claude(payload: dict) -> tuple[str, dict]:
    tc = payload.get("toolCall") or {}
    tname = str(tc.get("name") or "")
    args = tc.get("args") or {}
    if not isinstance(args, dict):
        args = {}

    fpath = str(args.get("TargetFile") or args.get("file_path") or args.get("path") or "")
    chunks = []
    for k in ("CodeContent", "ReplacementContent", "content", "new_string", "new_str"):
        if isinstance(args.get(k), str):
            chunks.append(args[k])
    if isinstance(args.get("ReplacementChunks"), list):
        for ch in args["ReplacementChunks"]:
            if isinstance(ch, dict) and isinstance(ch.get("ReplacementContent"), str):
                chunks.append(ch["ReplacementContent"])

    norm_input = {
        "file_path": fpath,
        "content": "\n".join(chunks),
        "command": str(args.get("CommandLine") or args.get("command") or ""),
    }
    return tname, {"tool_name": tname, "tool_input": norm_input}


def handle_pre_tool(payload: dict) -> dict:
    cwd = pathlib.Path(payload.get("cwd") or ".").resolve()
    tname, claude_payload = normalize_agy_tool_to_claude(payload)
    ti = claude_payload["tool_input"]
    fpath = ti.get("file_path", "")
    content = ti.get("content", "")
    cmd_str = ti.get("command", "")

    # 1. Public Repo Zero-Leak Embargo Guard (checks cwd, fpath, and cmd_str)
    combined_targets = f"{cwd} {fpath} {cmd_str}"
    if ("irsovereigngroup" in combined_targets or "claude-cursor-founder-skills" in combined_targets):
        leak = EMBARGO_RE.search(content or cmd_str)
        if leak:
            return {
                "decision": "deny",
                "reason": f"[ZERO-LEAK EMBARGO BLOCK] Forbidden internal identifier or restricted suffix '{leak.group(0)}' detected in public IR Sovereign Group target.",
            }

    # 2. MCP Anti-Blind-Grep PreToolUse Router
    if tname in ("run_command", "Bash", "Grep") and cmd_str:
        mcp_script = resolve_hook_script(cwd, "mcp_grep_router.py")
        if mcp_script:
            rc, reason = run_exit2_subhook(mcp_script, claude_payload, cwd)
            if rc == 2:
                return {"decision": "deny", "reason": reason or "[MCP GREP ROUTER] Query structural index first."}

    # 3. Botanical & Seoul OKLCH UI / Copy Lint Gate
    if fpath or content:
        # Exempt anti-slop detector engine files that intentionally hold BEFORE slop fixtures
        if "computeHarmonyMetrics" in content or "ATELIER_UNSLOP_DETECTOR_ALLOW_FIXTURES" in content:
            return {"decision": "allow"}
        ext = pathlib.Path(fpath).suffix.lower() if fpath else ".html"
        scan_payload = claude_payload
        scan_text = content
        if ext in {".md", ".mdx"} and content:
            # Strip fenced/inline code citations (e.g. `bg-zinc-950`) so docs citing banned tokens do not self-block, while prose em-dashes still trigger
            scan_text = re.sub(r"```[\s\S]*?```|`[^`\n]+`", " ", content)
            scan_payload = {
                "tool_name": tname,
                "tool_input": {"file_path": fpath, "content": scan_text, "command": cmd_str},
            }
        bot_script = resolve_hook_script(cwd, "botanical_unslop_hook.py")
        if bot_script:
            rc, reason = run_exit2_subhook(bot_script, scan_payload, cwd)
            if rc == 2:
                return {"decision": "deny", "reason": reason}
        else:
            if ext in WATCH_EXTS and scan_text:
                hits = []
                for code, pat, fix in BUILTIN_UI_RULES:
                    m = re.findall(pat, scan_text, flags=re.IGNORECASE)
                    if m:
                        hits.append(f"* {code} ({len(m)}x) -> {fix}")
                if hits:
                    return {
                        "decision": "deny",
                        "reason": "[BOTANICAL OKLCH GATE] Blocked synthetic UI/copy:\n" + "\n".join(hits),
                    }

    return {"decision": "allow"}


def builtin_stop_html_audit(cwd: pathlib.Path) -> list[str]:
    failures = []
    for f in list(cwd.glob("**/*.html"))[:12]:
        if "node_modules" in f.parts or ".git" in f.parts:
            continue
        txt = f.read_text(encoding="utf-8", errors="ignore")
        if txt.count("<script") != txt.count("</script>"):
            failures.append(f"{f}: unclosed <script> tag")
        if "disabled = true" in txt and "disabled = false" not in txt:
            failures.append(f"{f}: button sets disabled=true without guaranteed disabled=false cleanup (FL-UI-04)")
        if re.search(r"Math\.max\(\s*10\s*,\s*100\s*-", txt):
            failures.append(f"{f}: linear floor-collision scoring formula detected (FL-UI-01)")
    return failures


def handle_stop(payload: dict) -> dict:
    # Critical Antigravity loop guard: respect continuationActive and non-normal terminations
    if payload.get("continuationActive") or payload.get("terminationReason", "NO_TOOL_CALL") != "NO_TOOL_CALL":
        return {}

    cwd = pathlib.Path(payload.get("cwd") or ".").resolve()
    reasons = []
    ran_stop_verify = False
    for hook_name in ("stop_verify_gate.py", "surgical_diff_guard.py"):
        script = resolve_hook_script(cwd, hook_name)
        if script:
            if hook_name == "stop_verify_gate.py":
                ran_stop_verify = True
            rc, reason = run_exit2_subhook(script, {"stop_hook_active": False}, cwd)
            if rc == 2 and reason:
                reasons.append(reason)

    if not ran_stop_verify:
        fb_failures = builtin_stop_html_audit(cwd)
        if fb_failures:
            reasons.append(
                "[STOP GATE - BUILTIN FAILURE_LEDGER BLOCK] Fix regressions before stopping:\n  - "
                + "\n  - ".join(fb_failures)
            )

    if reasons:
        return {
            "decision": "continue",
            "reason": "\n\n".join(reasons),
        }
    return {}


def main() -> None:
    event_arg = (sys.argv[1] if len(sys.argv) > 1 else "").strip().lower()
    payload = read_stdin_json()
    hook_event = event_arg or str(payload.get("hookEventName") or "").strip().lower()

    if hook_event in ("sessionstart", "session-start", "session_start"):
        out = handle_session_start(payload)
    elif hook_event in ("pretooluse", "pre-tool", "pre_tool", "pre-write"):
        out = handle_pre_tool(payload)
    elif hook_event in ("stop",):
        out = handle_stop(payload)
    else:
        out = {}

    # Always exit 0 so Antigravity honors our strict protojson decision without failing open!
    sys.stdout.write(json.dumps(out, ensure_ascii=False) + "\n")
    sys.exit(0)


if __name__ == "__main__":
    main()
