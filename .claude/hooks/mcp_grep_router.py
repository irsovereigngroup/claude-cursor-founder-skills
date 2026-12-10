#!/usr/bin/env python3
"""MCP 120-Second Anti-Blind-Grep PreToolUse Router (v10.9.0 | Exit Code 2).

Solves codebase-memory-mcp Discussion #2025 (agents ignoring structural MCP indices and burning
10x-120x tokens on whole-repo grep/rg scans):
  1. Checks whether .mcp.json or mcp_config.json (or .cursor/mcp.json) exists in the workspace.
  2. If present and no valid 120-second lease (/tmp/.mcp_grep_lease) exists, intercepts unbounded
     whole-repo `grep -rn .`, `rg <pattern>` without a path, or pathless `Grep` tool calls and
     exits with code 2 instructing the agent to query the structural MCP index first.
  3. On empty MCP fallback (`--grant-lease`, `MCP_GREP_FALLBACK=1`, or `mcp_empty_fallback: true`),
     writes a 120-second lease timestamp to /tmp/.mcp_grep_lease and exits 0 so precision text
     search can proceed without friction.
"""
import json
import os
import pathlib
import re
import shlex
import sys
import time

DEFAULT_LEASE_PATH = "/tmp/.mcp_grep_lease"
DEFAULT_LEASE_TTL = 120

RG_VALUE_FLAGS = {
    "-g", "--glob", "-t", "--type", "-T", "--type-not",
    "-m", "--max-count", "-A", "--after-context", "-B", "--before-context",
    "-C", "--context", "-e", "--regexp", "-f", "--file",
    "--max-depth", "--max-filesize", "--iglob", "--pre", "--threads", "-j",
}
GREP_VALUE_FLAGS = {
    "-e", "--regexp", "-f", "--file", "-m", "--max-count",
    "-A", "--after-context", "-B", "--before-context", "-C", "--context",
    "--include", "--exclude", "--exclude-dir",
}
WHOLE_REPO_TARGETS = {"", ".", "./", "*"}


def get_lease_path() -> pathlib.Path:
    return pathlib.Path(os.environ.get("MCP_GREP_LEASE_FILE", DEFAULT_LEASE_PATH))


def get_lease_ttl() -> int:
    try:
        return int(os.environ.get("MCP_GREP_LEASE_SECONDS", str(DEFAULT_LEASE_TTL)))
    except Exception:
        return DEFAULT_LEASE_TTL


def has_mcp_config(cwd: pathlib.Path) -> bool:
    candidates = (
        cwd / ".mcp.json",
        cwd / "mcp_config.json",
        cwd / ".cursor" / "mcp.json",
    )
    return any(c.is_file() for c in candidates)


def has_valid_lease(lease_path: pathlib.Path | None = None, ttl: int | None = None, now: float | None = None) -> bool:
    lp = lease_path or get_lease_path()
    limit = ttl if ttl is not None else get_lease_ttl()
    now_ts = now if now is not None else time.time()
    if not lp.is_file():
        return False
    try:
        raw = lp.read_text(encoding="utf-8", errors="ignore").strip()
        if raw:
            if raw.startswith("{"):
                ts = float(json.loads(raw).get("timestamp", 0.0))
            else:
                ts = float(raw.splitlines()[0].strip())
        else:
            ts = lp.stat().st_mtime
        return 0.0 <= (now_ts - ts) < float(limit)
    except Exception:
        try:
            ts = lp.stat().st_mtime
            return 0.0 <= (now_ts - ts) < float(limit)
        except Exception:
            return False


def grant_lease(lease_path: pathlib.Path | None = None, now: float | None = None) -> float:
    lp = lease_path or get_lease_path()
    ts = now if now is not None else time.time()
    lp.parent.mkdir(parents=True, exist_ok=True)
    lp.write_text(f"{ts:.6f}\n", encoding="utf-8")
    return ts


def _check_rg_tokens(tokens: list[str]) -> bool:
    """Return True if an `rg` invocation searches the whole repo without a specific path or sub-glob."""
    has_explicit_pattern_flag = False
    has_restrictive_glob = False
    positionals: list[str] = []
    i = 1
    while i < len(tokens):
        tok = tokens[i]
        if tok == "--":
            positionals.extend(tokens[i + 1:])
            break
        if tok in RG_VALUE_FLAGS:
            if tok in ("-e", "--regexp", "-f", "--file"):
                has_explicit_pattern_flag = True
            if tok in ("-g", "--glob", "--iglob") and i + 1 < len(tokens):
                gval = tokens[i + 1].strip()
                if "/" in gval and not gval.startswith("!"):
                    has_restrictive_glob = True
            i += 2
            continue
        if tok.startswith(("--glob=", "--iglob=")):
            gval = tok.split("=", 1)[1].strip()
            if "/" in gval and not gval.startswith("!"):
                has_restrictive_glob = True
            i += 1
            continue
        if tok.startswith(("--regexp=", "--file=")):
            has_explicit_pattern_flag = True
            i += 1
            continue
        if tok.startswith("-"):
            i += 1
            continue
        positionals.append(tok)
        i += 1

    if has_restrictive_glob:
        return False
    paths = positionals if has_explicit_pattern_flag else positionals[1:]
    if not paths:
        return True
    return all(p.rstrip("/") in WHOLE_REPO_TARGETS or p in WHOLE_REPO_TARGETS for p in paths)


def _check_grep_tokens(tokens: list[str]) -> bool:
    """Return True if a `grep` invocation is recursive across the whole workspace without a scoped path."""
    is_recursive = False
    has_explicit_pattern_flag = False
    positionals: list[str] = []
    i = 1
    while i < len(tokens):
        tok = tokens[i]
        if tok == "--":
            positionals.extend(tokens[i + 1:])
            break
        if tok in ("--recursive", "--dereference-recursive"):
            is_recursive = True
            i += 1
            continue
        if tok in GREP_VALUE_FLAGS:
            if tok in ("-e", "--regexp", "-f", "--file"):
                has_explicit_pattern_flag = True
            i += 2
            continue
        if tok.startswith(("--regexp=", "--file=")):
            has_explicit_pattern_flag = True
            i += 1
            continue
        if tok.startswith("-") and not tok.startswith("--"):
            flags_chars = tok[1:]
            if "r" in flags_chars or "R" in flags_chars:
                is_recursive = True
            if "e" in flags_chars or "f" in flags_chars:
                has_explicit_pattern_flag = True
                if flags_chars.endswith(("e", "f")):
                    i += 2
                    continue
            i += 1
            continue
        if tok.startswith("--"):
            i += 1
            continue
        positionals.append(tok)
        i += 1

    if not is_recursive:
        return False
    paths = positionals if has_explicit_pattern_flag else positionals[1:]
    if not paths:
        return True
    return all(p.rstrip("/") in WHOLE_REPO_TARGETS or p in WHOLE_REPO_TARGETS for p in paths)


def is_unbounded_shell_grep(cmd_str: str) -> bool:
    if not cmd_str or not cmd_str.strip():
        return False
    segments = re.split(r"\s*(?:&&|\|\||;|\|)\s*", cmd_str)
    for seg in segments:
        seg = seg.strip()
        if not seg:
            continue
        try:
            tokens = shlex.split(seg)
        except Exception:
            tokens = seg.split()
        while tokens and "=" in tokens[0] and not tokens[0].startswith("-"):
            tokens = tokens[1:]
        if not tokens:
            continue
        prog = pathlib.Path(tokens[0]).name
        if prog == "rg":
            if _check_rg_tokens(tokens):
                return True
        elif prog in ("grep", "egrep", "fgrep"):
            if _check_grep_tokens(tokens):
                return True
    return False


def is_unbounded_grep(tool_name: str, tool_input: dict) -> bool:
    tname = (tool_name or "").strip()
    if tname in ("Grep", "grep_search"):
        target_path = str(tool_input.get("path") or tool_input.get("SearchPath") or "").strip()
        glob_filter = str(tool_input.get("glob") or "").strip()
        if "/" in glob_filter and not glob_filter.startswith("!"):
            return False
        return target_path in WHOLE_REPO_TARGETS or target_path.rstrip("/") in WHOLE_REPO_TARGETS

    cmd_str = str(tool_input.get("command") or tool_input.get("CommandLine") or "").strip()
    if cmd_str:
        return is_unbounded_shell_grep(cmd_str)
    return False


def evaluate_pre_tool(
    payload: dict,
    cwd: pathlib.Path | None = None,
    lease_path: pathlib.Path | None = None,
) -> tuple[int, str]:
    ws_dir = cwd or pathlib.Path(
        payload.get("cwd") or os.environ.get("MCP_WORKSPACE_DIR") or "."
    ).resolve()
    lp = lease_path or get_lease_path()

    if not has_mcp_config(ws_dir):
        return 0, ""

    tc = payload.get("toolCall") if isinstance(payload.get("toolCall"), dict) else {}
    tc_args = tc.get("args") if isinstance(tc.get("args"), dict) else {}
    ti = payload.get("tool_input") or payload.get("input") or tc_args or {}
    if not isinstance(ti, dict):
        ti = {}
    tool_name = str(payload.get("tool_name") or tc.get("name") or "")
    cmd_str = str(ti.get("command") or ti.get("CommandLine") or "")

    # Empty-MCP fallback or explicit lease request stamps a 120-second lease
    if (
        os.environ.get("MCP_GREP_FALLBACK") == "1"
        or payload.get("mcp_empty_fallback") is True
        or payload.get("retry_after_empty_mcp") is True
        or "MCP_GREP_FALLBACK=1" in cmd_str
        or "--grant-lease" in cmd_str
    ):
        grant_lease(lp)
        return 0, ""

    if has_valid_lease(lp):
        return 0, ""

    if is_unbounded_grep(tool_name, ti):
        msg = (
            "[MCP GREP ROUTER - EXIT CODE 2] Unbounded whole-repo grep/rg blocked because an active MCP config "
            "(.mcp.json / mcp_config.json) was detected in this workspace.\n"
            "  1. Query your structural MCP code-graph/index tool first (saves 10x-120x context tokens).\n"
            "  2. Or scope grep/rg to an explicit file or directory path (e.g. `rg pattern src/`).\n"
            "  3. If the MCP index returned 0 results, grant a 120-second fallback lease via "
            "`python3 .claude/hooks/mcp_grep_router.py --grant-lease` (or prefix `MCP_GREP_FALLBACK=1`).\n"
        )
        return 2, msg

    return 0, ""


def main() -> None:
    if "--grant-lease" in sys.argv[1:]:
        ts = grant_lease()
        sys.stdout.write(json.dumps({"lease_granted": True, "lease_file": str(get_lease_path()), "timestamp": ts, "ttl_seconds": get_lease_ttl()}) + "\n")
        sys.exit(0)
    if "--clear-lease" in sys.argv[1:]:
        lp = get_lease_path()
        if lp.exists():
            lp.unlink()
        sys.exit(0)

    raw_in = ""
    if not sys.stdin.isatty():
        try:
            import select
            rlist, _, _ = select.select([sys.stdin], [], [], 0.2)
            if rlist:
                raw_in = sys.stdin.read()
        except Exception:
            raw_in = sys.stdin.read()
    payload: dict = {}
    if raw_in.strip():
        try:
            parsed = json.loads(raw_in)
            if isinstance(parsed, dict):
                payload = parsed
        except Exception:
            payload = {"tool_name": "Bash", "tool_input": {"command": raw_in.strip()}}

    rc, msg = evaluate_pre_tool(payload)
    if rc == 2:
        sys.stderr.write(msg)
        sys.exit(2)
    sys.exit(0)


if __name__ == "__main__":
    main()
