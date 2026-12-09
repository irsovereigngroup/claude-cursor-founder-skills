#!/usr/bin/env python3
"""
IR Sovereign Botanical & Seoul PostToolUse Lint Hook (v10.5)
Deterministic exit-code-2 interceptor for Claude Code (.claude/settings.json)
and Cursor / pre-commit workflows.

Whenever an agent writes Gen-1 neon-purple gradients, Gen-2 pitch-black
zinc-950 shadcn Bento clones, or mechanical em-dash hype prose, this hook
exits with code 2 and feeds exact Oat-Linen & Deep-Olive Semantic Token
prescriptions back via stderr so the agent rewrites before finishing.
"""
import json
import pathlib
import re
import sys

WATCH_EXTS = {".html", ".htm", ".tsx", ".jsx", ".vue", ".svelte", ".css", ".scss", ".md", ".mdx"}

RULES = [
    (
        "GEN2_DARK_SHADCN_CLONE",
        r"bg-zinc-950|bg-slate-950|#09090b\b|border-zinc-800|emerald-500/10",
        "Replace sterile pitch-black zinc-950/09090b containers with warm Oat Linen (#F7F5EF) or Ivory (#FCFBF8), 1px Sand-Stone borders (#DCD6C8), and Deep Olive Ink (#2A3326).",
    ),
    (
        "GEN1_NEON_GRADIENT_SLOP",
        r"from-purple-|from-indigo-|via-pink-|bg-purple-500|#6b21a8\b|#ec4899\b|blur-xl",
        "Remove synthetic purple/pink/indigo neon gradients and blur blobs. Use calm botanical surfaces (#F7F5EF / #EFEAE0) with Eucalyptus Sage (#7E8F75) or Terracotta (#9E6752) accents.",
    ),
    (
        "SYNTHETIC_PILL_OR_FONT",
        r"rounded-full[^>]{0,60}(?:emerald|purple|indigo)|font-inter\b",
        "Replace glowing rounded-full status pills and generic Inter display headers with classical serif display type (Baskerville / Cormorant / Noto Serif, font-weight 400) and subtle 4px (rounded-sm) corners.",
    ),
    (
        "MECHANICAL_EM_DASH_OR_HYPE",
        r"\u2014|\u2014\u2014|It['\u2019]s not just\b|holistic\s+synergy|supercharge\b|unleash\b|[\U0001F680\U00002728]",
        "Strip mechanical em-dashes, 'It is not just X, it is Y' cadence, rocket/sparkle emojis, and hype verbs. Write crisp sentences separated by periods or commas.",
    ),
]


def extract_target_text():
    if len(sys.argv) > 1:
        p = pathlib.Path(sys.argv[1])
        if p.exists() and p.is_file():
            return str(p), p.read_text(encoding="utf-8", errors="ignore")
    raw_stdin = ""
    if not sys.stdin.isatty():
        raw_stdin = sys.stdin.read()
    if not raw_stdin.strip():
        return "", ""
    try:
        payload = json.loads(raw_stdin)
    except Exception:
        return "stdin.txt", raw_stdin
    ti = payload.get("tool_input") or payload.get("input") or {}
    fpath = ti.get("file_path") or ti.get("path") or ti.get("TargetFile") or ""
    if fpath:
        ext = pathlib.Path(fpath).suffix.lower()
        if ext and ext not in WATCH_EXTS:
            return fpath, ""
    chunks = []
    for k in ("content", "new_string", "new_str", "CodeContent", "replacement"):
        if isinstance(ti.get(k), str):
            chunks.append(ti[k])
    if isinstance(ti.get("edits"), list):
        for ed in ti["edits"]:
            if isinstance(ed, dict) and isinstance(ed.get("new_string"), str):
                chunks.append(ed["new_string"])
    if not chunks and fpath and pathlib.Path(fpath).exists():
        chunks.append(pathlib.Path(fpath).read_text(encoding="utf-8", errors="ignore"))
    return fpath or "inline", "\n".join(chunks)


def main():
    fpath, text = extract_target_text()
    if not text:
        sys.exit(0)
    violations = []
    for code, pattern, fix in RULES:
        matches = re.findall(pattern, text, flags=re.IGNORECASE)
        if matches:
            sample = ", ".join(sorted({str(m)[:28] for m in matches})[:3])
            violations.append((code, len(matches), sample, fix))
    if not violations:
        sys.exit(0)

    lines = [
        f"[BOTANICAL LINT HOOK - EXIT CODE 2] Blocked synthetic AI UI/copy in {fpath}:",
    ]
    for code, cnt, sample, fix in violations:
        lines.append(f"  * {code} ({cnt}x: {sample}) -> {fix}")
    lines.append(
        "Required Semantic Tokens: --token-bg-canvas:#F7F5EF; --token-bg-surface:#FCFBF8; "
        "--token-ink-primary:#2A3326; --token-accent-sage:#7E8F75; --token-border-stone:#DCD6C8."
    )
    sys.stderr.write("\n".join(lines) + "\n")
    sys.exit(2)


if __name__ == "__main__":
    main()
