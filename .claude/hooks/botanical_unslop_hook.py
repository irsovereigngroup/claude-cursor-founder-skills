#!/usr/bin/env python3
"""
IR Sovereign Botanical & Seoul 4-IDE Unslop Lint Hook (v10.9.0)
Deterministic Exit-Code-2 interceptor for Claude Code (.claude/settings.json),
Cursor (.cursor/hooks.json postToolUse + afterFileEdit), pre-commit workflows,
and Google Antigravity (.agents/hooks/agy_hook_bridge.py protojson adapter).

Blocks Gen-1 neon-purple gradients, Gen-2 pitch-black zinc-950 shadcn Bento clones,
glowing status pills, and mechanical em-dash hype prose, returning Oat-Linen (#F7F5EF)
and Deep-Olive (#2A3326) OKLCH token prescriptions via stderr.
"""
import json
import pathlib
import re
import sys

WATCH_EXTS = {".html", ".htm", ".tsx", ".jsx", ".vue", ".svelte", ".css", ".scss", ".md", ".mdx"}

DETECTOR_EXEMPT_MARKERS = (
    "computeHarmonyMetrics",
    "ATELIER_UNSLOP_DETECTOR_ALLOW_FIXTURES",
)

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


def strip_markdown_code_spans(md_text: str) -> str:
    """Strip fenced code blocks and inline backtick spans so docs citing banned tokens do not self-block."""
    no_fenced = re.sub(r"```[\s\S]*?```|~~~[\s\S]*?~~~", " ", md_text)
    return re.sub(r"`[^`\n]+`", " ", no_fenced)


def is_detector_exempt(fpath: str, text: str) -> bool:
    if any(m in text for m in DETECTOR_EXEMPT_MARKERS):
        return True
    if fpath and fpath not in ("inline", "stdin.txt"):
        p = pathlib.Path(fpath)
        if p.is_file():
            try:
                disk_txt = p.read_text(encoding="utf-8", errors="ignore")
                if any(m in disk_txt for m in DETECTOR_EXEMPT_MARKERS):
                    return True
            except Exception:
                pass
    return False


def extract_target_text() -> tuple[str, str]:
    if len(sys.argv) > 1:
        p = pathlib.Path(sys.argv[1])
        if p.exists() and p.is_file():
            return str(p), p.read_text(encoding="utf-8", errors="ignore")

    raw_stdin = ""
    if not sys.stdin.isatty():
        try:
            import select
            rlist, _, _ = select.select([sys.stdin], [], [], 0.2)
            if rlist:
                raw_stdin = sys.stdin.read()
        except Exception:
            raw_stdin = sys.stdin.read()
    if not raw_stdin.strip():
        return "", ""

    try:
        payload = json.loads(raw_stdin)
        if not isinstance(payload, dict):
            return "stdin.txt", raw_stdin
    except Exception:
        return "stdin.txt", raw_stdin

    ti = payload.get("tool_input") or payload.get("input") or {}
    if not isinstance(ti, dict):
        ti = {}
    tc = payload.get("toolCall") or {}
    tc_args = tc.get("args") if isinstance(tc, dict) and isinstance(tc.get("args"), dict) else {}

    fpath = (
        ti.get("file_path")
        or ti.get("TargetFile")
        or ti.get("path")
        or tc_args.get("TargetFile")
        or tc_args.get("file_path")
        or tc_args.get("path")
        or payload.get("file_path")
        or payload.get("TargetFile")
        or payload.get("path")
        or ""
    )
    fpath = str(fpath) if fpath else ""

    if fpath:
        ext = pathlib.Path(fpath).suffix.lower()
        if ext and ext not in WATCH_EXTS:
            return fpath, ""

    chunks = []
    str_keys = ("content", "contents", "new_string", "new_str", "CodeContent", "ReplacementContent", "replacement")
    for container in (ti, tc_args, payload):
        for k in str_keys:
            val = container.get(k)
            if isinstance(val, str) and val:
                chunks.append(val)

    for container in (ti, payload):
        edits = container.get("edits")
        if isinstance(edits, list):
            for ed in edits:
                if isinstance(ed, dict):
                    for ek in ("new_string", "new_str", "replacement", "content"):
                        if isinstance(ed.get(ek), str) and ed.get(ek):
                            chunks.append(ed[ek])

    for container in (tc_args, ti):
        rchunks = container.get("ReplacementChunks")
        if isinstance(rchunks, list):
            for ch in rchunks:
                if isinstance(ch, dict) and isinstance(ch.get("ReplacementContent"), str) and ch.get("ReplacementContent"):
                    chunks.append(ch["ReplacementContent"])

    if not chunks and fpath and pathlib.Path(fpath).is_file():
        chunks.append(pathlib.Path(fpath).read_text(encoding="utf-8", errors="ignore"))

    return fpath or "inline", "\n".join(chunks)


def main() -> None:
    fpath, text = extract_target_text()
    if not text:
        sys.exit(0)

    if is_detector_exempt(fpath, text):
        sys.exit(0)

    ext = pathlib.Path(fpath).suffix.lower() if fpath else ""
    scan_text = strip_markdown_code_spans(text) if ext in {".md", ".mdx"} else text

    violations = []
    for code, pattern, fix in RULES:
        matches = re.findall(pattern, scan_text, flags=re.IGNORECASE)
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
