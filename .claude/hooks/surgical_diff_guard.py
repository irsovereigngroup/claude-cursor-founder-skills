#!/usr/bin/env python3
"""Zero-dependency Karpathy x Ponytail Surgical Diff & Test-Integrity Guard (v10.9.0 | Exit Code 2).

Blocks completion (Exit Code 2) if git diff (or SURGICAL_DIFF_TEXT in unit tests) reveals:
  (a) Test-deletion regression: removed_tests > added_tests (def test_, it(, test(, expect(, assert)
  (b) Multi-file bloat: net_bloat > SURGICAL_MAX_ADDED_LINES (default 150) across > 3 touched files
  (c) Out-of-scope edits: touched files outside comma-separated SURGICAL_ALLOWED_GLOBS when set.
"""
import fnmatch
import json
import os
import re
import subprocess
import sys

TEST_TOKEN_RE = re.compile(r"\b(?:def test_|it\(|test\(|expect\(|assert\b)")


def run_git(args: list[str]) -> str:
    try:
        r = subprocess.run(["git"] + args, capture_output=True, text=True, timeout=5)
        return r.stdout if r.returncode == 0 else ""
    except Exception:
        return ""


def matches_allowed_scope(filepath: str, patterns: list[str]) -> bool:
    norm = filepath.lstrip("./")
    for pat in patterns:
        p = pat.strip().lstrip("./")
        if not p:
            continue
        if any(ch in p for ch in ("*", "?", "[")):
            if fnmatch.fnmatch(norm, p):
                return True
            if p.endswith("/**") and (norm == p[:-3] or norm.startswith(p[:-2])):
                return True
        else:
            if norm == p or norm.startswith(p.rstrip("/") + "/") or norm.startswith(p):
                return True
    return False


def analyze_diff(diff_text: str, max_net_added: int = 150, allowed_scope: str = "") -> list[str]:
    if not diff_text or not diff_text.strip():
        return []

    removed_tests = 0
    added_tests = 0
    added_lines = 0
    removed_lines = 0
    touched_files: set[str] = set()

    for line in diff_text.splitlines():
        if line.startswith("+++ "):
            raw_path = line[4:].strip()
            if raw_path != "/dev/null":
                if raw_path.startswith("b/"):
                    raw_path = raw_path[2:]
                if raw_path:
                    touched_files.add(raw_path)
        elif line.startswith("--- "):
            raw_path = line[4:].strip()
            if raw_path != "/dev/null":
                if raw_path.startswith("a/"):
                    raw_path = raw_path[2:]
                if raw_path:
                    touched_files.add(raw_path)
        elif line.startswith("+") and not line.startswith("+++"):
            added_lines += 1
            if TEST_TOKEN_RE.search(line[1:]):
                added_tests += 1
        elif line.startswith("-") and not line.startswith("---"):
            removed_lines += 1
            if TEST_TOKEN_RE.search(line[1:]):
                removed_tests += 1

    violations: list[str] = []
    if removed_tests > added_tests:
        violations.append(
            f"Test-deletion regression: removed {removed_tests} test/assertion lines while adding only {added_tests}."
        )

    net_bloat = added_lines - removed_lines
    if net_bloat > max_net_added and len(touched_files) > 3:
        violations.append(
            f"Ponytail bloat alert: +{net_bloat} net lines across {len(touched_files)} files (limit {max_net_added}). Keep changes surgical."
        )

    scope_str = allowed_scope.strip()
    if scope_str and touched_files:
        patterns = [p.strip() for p in scope_str.split(",") if p.strip()]
        if patterns:
            out_of_scope = [f for f in touched_files if not matches_allowed_scope(f, patterns)]
            if out_of_scope:
                violations.append("Out-of-scope file edits blocked: " + ", ".join(sorted(out_of_scope)))

    return violations


def _stdin_has_data(timeout_sec: float = 0.2) -> bool:
    if sys.stdin.isatty():
        return False
    try:
        import select
        rlist, _, _ = select.select([sys.stdin], [], [], timeout_sec)
        return bool(rlist)
    except Exception:
        return True


def main() -> None:
    env_diff = os.environ.get("SURGICAL_DIFF_TEXT")
    if env_diff is None and _stdin_has_data():
        raw_in = sys.stdin.read()
        if raw_in.strip():
            try:
                payload = json.loads(raw_in)
                if isinstance(payload, dict) and payload.get("stop_hook_active"):
                    sys.exit(0)
            except Exception:
                pass

    max_net_added = int(os.environ.get("SURGICAL_MAX_ADDED_LINES", "150"))
    allowed_scope = os.environ.get("SURGICAL_ALLOWED_GLOBS", "")
    diff_text = env_diff if env_diff is not None else run_git(["diff", "--unified=0"])

    violations = analyze_diff(diff_text, max_net_added=max_net_added, allowed_scope=allowed_scope)
    if violations:
        sys.stderr.write("[SURGICAL DIFF GUARD - EXIT CODE 2]\n- " + "\n- ".join(violations) + "\n")
        sys.exit(2)
    sys.exit(0)


if __name__ == "__main__":
    main()
