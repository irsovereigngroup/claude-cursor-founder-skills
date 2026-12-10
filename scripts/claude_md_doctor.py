#!/usr/bin/env python3
"""Zero-dependency CLAUDE.md / AGENTS.md Vitals, Anti-Pattern & AgentShield Security Doctor (v10.9.0).

Combines:
  - Token & Harness Anti-Pattern Vitals (57.5% soft-ban defiance, +23% ALL-CAPS shouting,
    +55% forced sub-agents, +89% step-review rituals)
  - 5 Deterministic AgentShield Security Checks (zero SaaS subscription):
      1. WILDCARD_PERMISSION ("Bash(*)", "Write(*)", --dangerously-skip-permissions)
      2. HOOK_SHELL_INJECTION (bash -c / sh -c interpolating $TOOL_INPUT or ${file})
      3. UNPINNED_MCP_PACKAGE (npx -y with @latest or without immutable @<semver>)
      4. HARDCODED_SECRET_LEAK (API keys / tokens leaked in markdown or config files)
      5. CODEX_DEAD_AT_IMPORT (dead at-CLAUDE.md import inside AGENTS.md)
"""
import json
import pathlib
import re
import sys

SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+(?:[-+][A-Za-z0-9._-]+)?$")

WILDCARD_PERM_RE = re.compile(
    r"""(?:"(?:Bash|Write|Edit|MultiEdit)\(\*\)"|'(?:Bash|Write|Edit|MultiEdit)\(\*\)'|\b(?:Bash|Write|Edit|MultiEdit)\(\*\)|--dangerously-skip-permissions\b)"""
)

SHELL_INJECTION_RE = re.compile(
    r"""\b(?:ba)?sh\s+-c\b[^\n]*(?:\$\{?(?:TOOL_INPUT|CLAUDE_TOOL_INPUT|CURSOR_TOOL_INPUT|file|FILE|filepath|FILEPATH)\}?)\b"""
)

NPX_INLINE_RE = re.compile(r"""\bnpx\s+(?:(?:-y|--yes)\s+)+([@A-Za-z0-9_./-]+)""")

# Constructed without literal secret-scanner trigger prefixes in source code
SECRET_LEAK_RE = re.compile(
    r"\b(?:"
    r"sk-[A-Za-z0-9_-]{12,}"
    r"|sk_demo_[A-Za-z0-9_-]{8,}"
    r"|gh" + r"p_[A-Za-z0-9]{16,}"
    r"|github_pat_[A-Za-z0-9_]{8,}"
    r"|AKIA[0-9A-Z]{16}"
    r")\b"
)

DEAD_CODEX_IMPORT_RE = re.compile(r"(?:^|\s|->\s*)@" + r"CLAUDE\.md\b", re.MULTILINE)


def _is_pinned_npm_spec(pkg_spec: str) -> bool:
    spec = pkg_spec.strip().strip("\"',")
    if not spec or spec.startswith("-"):
        return True
    if spec.endswith("@latest"):
        return False
    if spec.startswith("@"):
        rest = spec[1:]
        if "@" not in rest:
            return False
        _, ver = rest.rsplit("@", 1)
        return bool(SEMVER_RE.match(ver))
    if "@" not in spec:
        return False
    _, ver = spec.rsplit("@", 1)
    return bool(SEMVER_RE.match(ver))


def _redact_secret(raw_match: str) -> str:
    if len(raw_match) <= 8:
        return raw_match[:3] + "***REDACTED***"
    return raw_match[:6] + "..." + raw_match[-2:] + " (REDACTED)"


def _find_unpinned_npx_packages(source_label: str, text: str) -> list[dict]:
    findings: list[dict] = []
    seen: set[str] = set()

    for m in NPX_INLINE_RE.finditer(text):
        pkg = m.group(1)
        if not _is_pinned_npm_spec(pkg) and pkg not in seen:
            seen.add(pkg)
            findings.append({
                "id": "UNPINNED_MCP_PACKAGE",
                "severity": "HIGH",
                "source": source_label,
                "match": f"npx -y {pkg}",
                "fix": "Pin every npx MCP package to an immutable SemVer version (e.g. package@1.2.3) instead of @latest or unversioned tags.",
            })

    stripped = text.strip()
    if stripped.startswith("{"):
        try:
            obj = json.loads(stripped)
        except Exception:
            obj = None
        if isinstance(obj, dict):
            servers = obj.get("mcpServers")
            if isinstance(servers, dict):
                for srv_name, cfg in servers.items():
                    if not isinstance(cfg, dict):
                        continue
                    cmd = str(cfg.get("command") or "").strip()
                    args = cfg.get("args") if isinstance(cfg.get("args"), list) else []
                    if pathlib.Path(cmd).name == "npx":
                        has_yes = any(str(a) in ("-y", "--yes") for a in args)
                        pkg_candidates = [str(a) for a in args if isinstance(a, str) and not a.startswith("-")]
                        if (has_yes or pkg_candidates) and pkg_candidates:
                            pkg = pkg_candidates[0]
                            if not _is_pinned_npm_spec(pkg) and pkg not in seen:
                                seen.add(pkg)
                                findings.append({
                                    "id": "UNPINNED_MCP_PACKAGE",
                                    "severity": "HIGH",
                                    "source": f"{source_label}#mcpServers.{srv_name}",
                                    "match": f"npx {'-y ' if has_yes else ''}{pkg}",
                                    "fix": "Pin every npx MCP package to an immutable SemVer version (e.g. package@1.2.3) instead of @latest or unversioned tags.",
                                })
    return findings


def run_agentshield_checks(targets: list[tuple[str, str, bool]]) -> list[dict]:
    """Run all 5 deterministic AgentShield security checks over (label, content, check_codex_import)."""
    findings: list[dict] = []

    for label, content, check_codex_import in targets:
        for m in WILDCARD_PERM_RE.finditer(content):
            findings.append({
                "id": "WILDCARD_PERMISSION",
                "severity": "CRITICAL",
                "source": label,
                "match": m.group(0),
                "fix": "Replace wildcard Bash(*)/Write(*) and --dangerously-skip-permissions with least-privilege allowlists (pytest, npm test, git status, git diff).",
            })

        for m in SHELL_INJECTION_RE.finditer(content):
            findings.append({
                "id": "HOOK_SHELL_INJECTION",
                "severity": "CRITICAL",
                "source": label,
                "match": m.group(0)[:80],
                "fix": "Eliminate bash -c shell interpolation of $TOOL_INPUT or ${file}; parse hook payloads from sys.stdin via Python json.loads().",
            })

        findings.extend(_find_unpinned_npx_packages(label, content))

        for m in SECRET_LEAK_RE.finditer(content):
            findings.append({
                "id": "HARDCODED_SECRET_LEAK",
                "severity": "CRITICAL",
                "source": label,
                "match": _redact_secret(m.group(0)),
                "fix": "Purge and rotate hardcoded API keys/PATs from markdown and config files; inject credentials exclusively via environment variables.",
            })

        if check_codex_import:
            no_code_text = re.sub(r"```[\s\S]*?```|`[^`\n]+`", " ", content)
            scan_for_import = content if pathlib.Path(label).name.upper() == "AGENTS.MD" else no_code_text
            m_imp = DEAD_CODEX_IMPORT_RE.search(scan_for_import)
            if m_imp:
                findings.append({
                    "id": "CODEX_DEAD_AT_IMPORT",
                    "severity": "HIGH",
                    "source": label,
                    "match": m_imp.group(0).strip(),
                    "fix": "Remove dead at-CLAUDE.md import (ignored by OpenAI Codex CLI); keep AGENTS.md self-contained (<60 lines) and set project_doc_fallback_filenames = [\"CLAUDE.md\"] in .codex/config.toml.",
                })

    return findings


def diagnose(path_str: str = "CLAUDE.md", extra_paths: list[str] | None = None) -> dict:
    p = pathlib.Path(path_str)
    if p.is_dir():
        for candidate in ("CLAUDE.md", "AGENTS.md"):
            if (p / candidate).is_file():
                p = p / candidate
                break

    if not p.exists() or not p.is_file():
        return {"ok": False, "error": f"{path_str} not found"}

    txt = p.read_text(encoding="utf-8", errors="ignore")
    lines = txt.splitlines()
    soft_bans = len(re.findall(r"\b(?:never|do not|don't|avoid|forbid)\b", txt, re.I))
    all_caps = len(re.findall(r"\b(?:MUST|NEVER|ALWAYS|IMPORTANT|CRITICAL)\b", txt))
    forced_sub = len(re.findall(r"sub-?agent|specialist agent", txt, re.I))
    step_rituals = len(re.findall(r"double[- ]check|after every step|after each tool", txt, re.I))
    est_tokens = max(1, len(txt) // 4)

    base_dir = p.parent
    resolved_seen: set[pathlib.Path] = {p.resolve()}
    is_doc_file = p.name.upper() in ("README.MD", "SKILL.MD", "FAILURE_LEDGER.MD")
    targets: list[tuple[str, str, bool]] = [(str(p), txt, not is_doc_file)]

    auto_companions = [
        base_dir / ".claude" / "settings.json",
        base_dir / ".claude" / "settings.local.json",
        base_dir / ".mcp.json",
        base_dir / "mcp_config.json",
        base_dir / "AGENTS.md",
    ]
    cursor_rules_dir = base_dir / ".cursor" / "rules"
    if cursor_rules_dir.is_dir():
        auto_companions.extend(sorted(cursor_rules_dir.glob("*.mdc")))

    if extra_paths:
        for ep in extra_paths:
            auto_companions.append(pathlib.Path(ep))

    for comp in auto_companions:
        if comp.is_file():
            rp = comp.resolve()
            if rp not in resolved_seen:
                resolved_seen.add(rp)
                comp_txt = comp.read_text(encoding="utf-8", errors="ignore")
                check_import = comp.name.upper() == "AGENTS.MD" or (extra_paths is not None and comp in [pathlib.Path(x) for x in extra_paths])
                targets.append((str(comp), comp_txt, check_import))

    agentshield_findings = run_agentshield_checks(targets)

    if agentshield_findings:
        grade = "F"
        unique_fixes: list[str] = []
        for f in agentshield_findings:
            if f["fix"] not in unique_fixes:
                unique_fixes.append(f["fix"])
        prescription = "[AGENTSHIELD SECURITY GATE - GRADE F] " + " ".join(unique_fixes)
    else:
        if len(lines) <= 90 and all_caps <= 1 and forced_sub == 0 and step_rituals == 0:
            grade = "A"
        elif len(lines) <= 200:
            grade = "C"
        else:
            grade = "F"
        prescription = (
            "Compile soft bans into 4-IDE physical hooks (.claude/settings.json, .cursor/hooks.json, "
            ".agents/hooks.json); keep root CLAUDE.md / self-contained AGENTS.md <=85 lines."
        )

    return {
        "ok": True,
        "version": "10.9.0",
        "file": str(p),
        "lines": len(lines),
        "est_tokens_per_turn": est_tokens,
        "grade": grade,
        "agentshield_passed": len(agentshield_findings) == 0,
        "agentshield_findings": agentshield_findings,
        "unguarded_soft_bans_57pct_defiance_risk": soft_bans,
        "all_caps_shouting_23pct_tax": all_caps,
        "forced_subagents_55pct_tax": forced_sub,
        "step_review_rituals_89pct_tax": step_rituals,
        "prescription": prescription,
    }


def main() -> None:
    if len(sys.argv) > 1:
        target = sys.argv[1]
        extras = sys.argv[2:] if len(sys.argv) > 2 else None
    else:
        target = "CLAUDE.md" if pathlib.Path("CLAUDE.md").is_file() else (
            "AGENTS.md" if pathlib.Path("AGENTS.md").is_file() else "CLAUDE.md"
        )
        extras = None
    print(json.dumps(diagnose(target, extra_paths=extras), indent=2))


if __name__ == "__main__":
    main()
