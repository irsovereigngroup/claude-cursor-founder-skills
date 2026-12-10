#!/usr/bin/env python3
"""Deterministic non-hollow unit test suite for Atelier Unslop & Solo Founder OS v10.9.0 (4-IDE Edition)."""
import json
import os
import pathlib
import re
import subprocess
import sys
import tempfile
import time
import unittest

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent


def run_py(rel_path: str, stdin_obj=None, args=None, env_extra=None, cwd=None) -> subprocess.CompletedProcess:
    cmd = [sys.executable, str(REPO_ROOT / rel_path)] + (args or [])
    env = os.environ.copy()
    if env_extra:
        env.update(env_extra)
    stdin_str = ""
    if isinstance(stdin_obj, (dict, list)):
        stdin_str = json.dumps(stdin_obj, ensure_ascii=False)
    elif isinstance(stdin_obj, str):
        stdin_str = stdin_obj
    return subprocess.run(
        cmd,
        input=stdin_str,
        capture_output=True,
        text=True,
        env=env,
        cwd=str(cwd or REPO_ROOT),
        timeout=15,
    )


class TestV109FourIdeSuite(unittest.TestCase):
    def test_01_manifests_and_4ide_configs(self):
        cursor_hooks = json.loads((REPO_ROOT / ".cursor" / "hooks.json").read_text(encoding="utf-8"))
        self.assertEqual(cursor_hooks["version"], 1)
        self.assertIn("postToolUse", cursor_hooks["hooks"])
        self.assertIn("afterFileEdit", cursor_hooks["hooks"])
        self.assertEqual(len(cursor_hooks["hooks"]["stop"]), 2)

        cursor_plugin = json.loads((REPO_ROOT / ".cursor-plugin" / "plugin.json").read_text(encoding="utf-8"))
        self.assertEqual(cursor_plugin["name"], "atelier-unslop-founder-os")
        self.assertEqual(cursor_plugin["displayName"], "Atelier Unslop Botanical OKLCH & 4-IDE QA Harness")
        self.assertEqual(cursor_plugin["version"], "10.9.0")
        self.assertEqual(cursor_plugin["author"], "IR Sovereign Group")
        self.assertEqual(cursor_plugin["rules"], [".cursor/rules/botanical-seoul.mdc"])
        self.assertEqual(cursor_plugin["hooks"], ".cursor/hooks.json")

        for rel in (
            "plugin.json",
            ".codex-plugin/plugin.json",
            ".claude-plugin/marketplace.json",
            ".cursor-plugin/marketplace.json",
            ".agents/plugins/marketplace.json",
        ):
            raw = (REPO_ROOT / rel).read_text(encoding="utf-8")
            data = json.loads(raw)
            ver = data.get("version") or (data.get("metadata") or {}).get("version")
            self.assertEqual(ver, "10.9.0", f"Version mismatch in {rel}")
            self.assertNotIn("Limited", raw, f"Forbidden suffix in {rel}")

        claude_settings = json.loads((REPO_ROOT / ".claude" / "settings.json").read_text(encoding="utf-8"))
        self.assertIn("PreToolUse", claude_settings["hooks"])
        self.assertIn("PostToolUse", claude_settings["hooks"])
        self.assertEqual(len(claude_settings["hooks"]["Stop"][0]["hooks"]), 2)

        agents_md = (REPO_ROOT / "AGENTS.md").read_text(encoding="utf-8")
        self.assertLess(len(agents_md.splitlines()), 55)
        self.assertNotIn("@" + "CLAUDE.md", agents_md)
        codex_toml = (REPO_ROOT / ".codex" / "config.toml").read_text(encoding="utf-8")
        self.assertIn('project_doc_fallback_filenames = ["CLAUDE.md"]', codex_toml)

    def test_02_botanical_unslop_hook_4ide_payloads(self):
        # 1. Claude PostToolUse dark zinc-950 block -> exit 2
        r1 = run_py(
            ".claude/hooks/botanical_unslop_hook.py",
            {"tool_name": "Write", "tool_input": {"file_path": "ui.html", "content": '<div class="bg-zinc-950">x</div>'}},
        )
        self.assertEqual(r1.returncode, 2)
        self.assertIn("GEN2_DARK_SHADCN_CLONE", r1.stderr)

        # 2. Cursor afterFileEdit reading edited file from disk -> exit 2 on slop, exit 0 on Oat Linen
        with tempfile.TemporaryDirectory() as td:
            bad_f = pathlib.Path(td) / "card.tsx"
            bad_f.write_text('<section className="from-purple-500 blur-xl">Hi</section>', encoding="utf-8")
            r2 = run_py(".claude/hooks/botanical_unslop_hook.py", {"file_path": str(bad_f)})
            self.assertEqual(r2.returncode, 2)
            self.assertIn("GEN1_NEON_GRADIENT_SLOP", r2.stderr)

            good_f = pathlib.Path(td) / "clean.html"
            good_f.write_text('<main style="background:#F7F5EF;color:#2A3326">Clean</main>', encoding="utf-8")
            r3 = run_py(".claude/hooks/botanical_unslop_hook.py", {"file_path": str(good_f)})
            self.assertEqual(r3.returncode, 0)

        # 3. Antigravity toolCall.args payload -> exit 2 on raw em-dash in Markdown prose, exit 0 when cited in backticks
        r4 = run_py(
            ".claude/hooks/botanical_unslop_hook.py",
            {
                "toolCall": {
                    "name": "write_to_file",
                    "args": {
                        "TargetFile": "guide.md",
                        "CodeContent": "Never use `bg-zinc-950` or `from-purple-500` in Botanical themes.",
                    },
                }
            },
        )
        self.assertEqual(r4.returncode, 0)

        r5 = run_py(
            ".claude/hooks/botanical_unslop_hook.py",
            {
                "toolCall": {
                    "name": "replace_file_content",
                    "args": {
                        "TargetFile": "guide.md",
                        "ReplacementContent": "Bad prose \u2014 mechanical clause chain.",
                    },
                }
            },
        )
        self.assertEqual(r5.returncode, 2)
        self.assertIn("MECHANICAL_EM_DASH_OR_HYPE", r5.stderr)

        # 4. Detector engine exemption
        r6 = run_py(
            ".claude/hooks/botanical_unslop_hook.py",
            {
                "tool_input": {
                    "file_path": "detector.html",
                    "content": "function computeHarmonyMetrics() { return 'bg-zinc-950'; }",
                }
            },
        )
        self.assertEqual(r6.returncode, 0)

    def test_03_surgical_diff_guard(self):
        # (a) Deleted test assertion -> exit 2
        diff_del_test = (
            "--- a/tests/test_core.py\n"
            "+++ b/tests/test_core.py\n"
            "@@ -10,2 +10,0 @@\n"
            "-def test_critical_safety_floor():\n"
            "-    assert True\n"
        )
        r1 = run_py(".claude/hooks/surgical_diff_guard.py", env_extra={"SURGICAL_DIFF_TEXT": diff_del_test})
        self.assertEqual(r1.returncode, 2)
        self.assertIn("Test-deletion regression", r1.stderr)

        # (b) Multi-file bloat >150 lines across >3 files -> exit 2
        bloat_chunks = []
        for idx in range(4):
            bloat_chunks.append(f"--- a/f{idx}.py\n+++ b/f{idx}.py\n" + "".join(f"+x_{i} = {i}\n" for i in range(45)))
        r2 = run_py(".claude/hooks/surgical_diff_guard.py", env_extra={"SURGICAL_DIFF_TEXT": "".join(bloat_chunks)})
        self.assertEqual(r2.returncode, 2)
        self.assertIn("Ponytail bloat alert", r2.stderr)

        # (c) Out-of-scope file edit -> exit 2
        diff_scope = "--- a/secret/prod.yaml\n+++ b/secret/prod.yaml\n+port: 8080\n"
        r3 = run_py(
            ".claude/hooks/surgical_diff_guard.py",
            env_extra={"SURGICAL_DIFF_TEXT": diff_scope, "SURGICAL_ALLOWED_GLOBS": "src/,tests/*.py"},
        )
        self.assertEqual(r3.returncode, 2)
        self.assertIn("Out-of-scope file edits blocked", r3.stderr)

        # (d) Clean surgical edit adding a test -> exit 0
        diff_clean = "--- a/tests/test_ok.py\n+++ b/tests/test_ok.py\n+def test_added():\n+    assert 1 == 1\n"
        r4 = run_py(
            ".claude/hooks/surgical_diff_guard.py",
            env_extra={"SURGICAL_DIFF_TEXT": diff_clean, "SURGICAL_ALLOWED_GLOBS": "src/,tests/*.py"},
        )
        self.assertEqual(r4.returncode, 0)

    def test_04_mcp_grep_router_and_120s_lease(self):
        with tempfile.TemporaryDirectory() as td:
            ws = pathlib.Path(td)
            lease_f = ws / ".test_mcp_grep_lease"
            base_env = {"MCP_GREP_LEASE_FILE": str(lease_f)}

            # Without .mcp.json -> allow unbounded grep
            r0 = run_py(
                ".claude/hooks/mcp_grep_router.py",
                {"cwd": str(ws), "tool_name": "Bash", "tool_input": {"command": "grep -rn foo ."}},
                env_extra=base_env,
            )
            self.assertEqual(r0.returncode, 0)

            # Activate .mcp.json
            (ws / ".mcp.json").write_text('{"mcpServers":{"codegraph":{"command":"codebase-memory-mcp"}}}', encoding="utf-8")

            # Unbounded Bash grep -rn . -> exit 2
            r1 = run_py(
                ".claude/hooks/mcp_grep_router.py",
                {"cwd": str(ws), "tool_name": "Bash", "tool_input": {"command": "grep -rn foo ."}},
                env_extra=base_env,
            )
            self.assertEqual(r1.returncode, 2)
            self.assertIn("MCP GREP ROUTER", r1.stderr)

            # Unbounded rg without path -> exit 2
            r2 = run_py(
                ".claude/hooks/mcp_grep_router.py",
                {"cwd": str(ws), "tool_name": "Bash", "tool_input": {"command": "rg -n AuthToken"}},
                env_extra=base_env,
            )
            self.assertEqual(r2.returncode, 2)

            # Unbounded Grep tool without path -> exit 2
            r3 = run_py(
                ".claude/hooks/mcp_grep_router.py",
                {"cwd": str(ws), "tool_name": "Grep", "tool_input": {"pattern": "AuthToken"}},
                env_extra=base_env,
            )
            self.assertEqual(r3.returncode, 2)

            # Scoped rg with explicit folder -> exit 0
            r4 = run_py(
                ".claude/hooks/mcp_grep_router.py",
                {"cwd": str(ws), "tool_name": "Bash", "tool_input": {"command": "rg -n AuthToken src/"}},
                env_extra=base_env,
            )
            self.assertEqual(r4.returncode, 0)

            # Grant 120s lease via --grant-lease -> unbounded grep now exits 0
            rg_lease = run_py(".claude/hooks/mcp_grep_router.py", args=["--grant-lease"], env_extra=base_env)
            self.assertEqual(rg_lease.returncode, 0)
            self.assertTrue(lease_f.is_file())

            r5 = run_py(
                ".claude/hooks/mcp_grep_router.py",
                {"cwd": str(ws), "tool_name": "Bash", "tool_input": {"command": "grep -rn foo ."}},
                env_extra=base_env,
            )
            self.assertEqual(r5.returncode, 0)

            # Expired lease (>120s old) -> blocks again with exit 2
            lease_f.write_text(f"{time.time() - 180:.3f}\n", encoding="utf-8")
            r6 = run_py(
                ".claude/hooks/mcp_grep_router.py",
                {"cwd": str(ws), "tool_name": "Bash", "tool_input": {"command": "grep -rn foo ."}},
                env_extra=base_env,
            )
            self.assertEqual(r6.returncode, 2)

    def test_05_claude_md_doctor_and_agentshield(self):
        # Repo's own AGENTS.md must score Grade A with 0 AgentShield findings
        r_own = run_py("scripts/claude_md_doctor.py", args=[str(REPO_ROOT / "AGENTS.md")])
        self.assertEqual(r_own.returncode, 0)
        own_rep = json.loads(r_own.stdout)
        self.assertEqual(own_rep["grade"], "A")
        self.assertEqual(own_rep["agentshield_findings"], [])

        # Adversarial workspace triggering all 5 AgentShield checks
        with tempfile.TemporaryDirectory() as td:
            ws = pathlib.Path(td)
            (ws / ".claude").mkdir()
            fake_tok = "sk_demo_" + "Xy9876543210"
            (ws / "CLAUDE.md").write_text(f"# Rules\nToken={fake_tok}\n", encoding="utf-8")
            (ws / "AGENTS.md").write_text("# AGENTS.md -> @" + "CLAUDE.md\n", encoding="utf-8")
            (ws / ".claude" / "settings.json").write_text(
                json.dumps({
                    "permissions": {"allow": ["Bash(*)"]},
                    "hooks": {"PostToolUse": [{"command": 'bash -c "echo $TOOL_INPUT"'}]},
                }),
                encoding="utf-8",
            )
            (ws / ".mcp.json").write_text(
                json.dumps({
                    "mcpServers": {"fs": {"command": "npx", "args": ["-y", "@modelcontextprotocol/server-filesystem@latest"]}}
                }),
                encoding="utf-8",
            )
            r_bad = run_py("scripts/claude_md_doctor.py", args=[str(ws / "CLAUDE.md")])
            bad_rep = json.loads(r_bad.stdout)
            self.assertEqual(bad_rep["grade"], "F")
            found_ids = {f["id"] for f in bad_rep["agentshield_findings"]}
            self.assertEqual(
                found_ids,
                {
                    "WILDCARD_PERMISSION",
                    "HOOK_SHELL_INJECTION",
                    "UNPINNED_MCP_PACKAGE",
                    "HARDCODED_SECRET_LEAK",
                    "CODEX_DEAD_AT_IMPORT",
                },
            )
            self.assertIn("AGENTSHIELD", bad_rep["prescription"])

    def test_06_antigravity_protojson_bridge_and_cwd_resolution(self):
        # 1. PreToolUse dark slop -> exit 0 + decision: deny
        r1 = run_py(
            ".agents/hooks/agy_hook_bridge.py",
            stdin_obj={
                "hookEventName": "PreToolUse",
                "cwd": str(REPO_ROOT),
                "toolCall": {"name": "write_to_file", "args": {"TargetFile": "app.html", "CodeContent": '<div class="bg-zinc-950">x</div>'}},
            },
            args=["pre-tool"],
        )
        self.assertEqual(r1.returncode, 0)
        self.assertEqual(json.loads(r1.stdout)["decision"], "deny")

        # 2. PreToolUse Zero-Leak Embargo on TargetFile even when cwd=/tmp (BUG-AGY-03)
        forbidden_org = "IR Sovereign Group " + "Lim" + "ited"
        r2 = run_py(
            ".agents/hooks/agy_hook_bridge.py",
            stdin_obj={
                "hookEventName": "PreToolUse",
                "cwd": "/tmp",
                "toolCall": {
                    "name": "write_to_file",
                    "args": {
                        "TargetFile": "/home/antigravity/ir_sovereign_v10_9/claude-cursor-founder-skills/out.md",
                        "CodeContent": forbidden_org,
                    },
                },
            },
            args=["pre-tool"],
        )
        self.assertEqual(r2.returncode, 0)
        self.assertEqual(json.loads(r2.stdout)["decision"], "deny")

        # 3. PreToolUse clean Botanical HTML -> exit 0 + decision: allow
        r3 = run_py(
            ".agents/hooks/agy_hook_bridge.py",
            stdin_obj={
                "hookEventName": "PreToolUse",
                "cwd": str(REPO_ROOT),
                "toolCall": {"name": "write_to_file", "args": {"TargetFile": "ok.html", "CodeContent": '<div style="background:#F7F5EF;color:#2A3326">ok</div>'}},
            },
            args=["pre-tool"],
        )
        self.assertEqual(r3.returncode, 0)
        self.assertEqual(json.loads(r3.stdout), {"decision": "allow"})

        # 4. Stop with continuationActive: true -> {}
        r4 = run_py(
            ".agents/hooks/agy_hook_bridge.py",
            stdin_obj={"hookEventName": "Stop", "continuationActive": True, "terminationReason": "NO_TOOL_CALL"},
            args=["stop"],
        )
        self.assertEqual(r4.returncode, 0)
        self.assertEqual(json.loads(r4.stdout), {})

        # 5. Stop in temp dir with broken HTML floor-collision formula + CWD=.agents/ (BUG-AGY-01 + BUG-AGY-02)
        hooks_cfg = json.loads((REPO_ROOT / ".agents" / "hooks.json").read_text(encoding="utf-8"))
        stop_cmd = hooks_cfg["atelier-self-evolution-and-qa"]["Stop"][0]["command"]
        with tempfile.TemporaryDirectory() as td:
            (pathlib.Path(td) / "bad.html").write_text("<script>const s = Math.max(10, 100 - x);</script>", encoding="utf-8")
            r5 = subprocess.run(
                ["bash", "-c", stop_cmd],
                input=json.dumps({"cwd": td, "continuationActive": False, "terminationReason": "NO_TOOL_CALL"}),
                capture_output=True,
                text=True,
                cwd=str(REPO_ROOT / ".agents"),
                timeout=15,
            )
            self.assertEqual(r5.returncode, 0)
            out5 = json.loads(r5.stdout)
            self.assertEqual(out5["decision"], "continue")

    def test_07_rtk_slim_and_stop_verify_gate_and_repo_hygiene(self):
        # RTK JSON slimmer
        big_json = json.dumps({
            "subtype": "success",
            "session_id": "s1",
            "is_error": False,
            "num_turns": 2,
            "total_cost_usd": 0.01,
            "result": "ok",
            "modelUsage": {"junk": "x" * 600},
        })
        r_slim = run_py(".claude/hooks/rtk_claude_json_slim.py", stdin_obj=big_json)
        self.assertEqual(r_slim.returncode, 0)
        self.assertNotIn("modelUsage", r_slim.stdout)

        # Repo-wide zero em-dash (\u2014) across all .md and .svg files + zero secret scanner triggers + zero embargo strings
        secret_trig_1 = "gh" + "p_"
        secret_trig_2 = "sk-" + "proj-"
        embargo_org = "IR Sovereign Group " + "Lim" + "ited"
        embargo_id_re = re.compile(r"\b\d{4}EM\w*\b")

        for f in REPO_ROOT.rglob("*"):
            if not f.is_file() or ".git" in f.parts or "__pycache__" in f.parts:
                continue
            txt = f.read_text(encoding="utf-8", errors="ignore")
            if f.suffix.lower() in {".md", ".mdx", ".svg"}:
                self.assertNotIn("\u2014", txt, f"Em-dash found in {f}")
            self.assertNotIn(secret_trig_1, txt, f"Secret trigger 1 found in {f}")
            self.assertNotIn(secret_trig_2, txt, f"Secret trigger 2 found in {f}")
            self.assertNotIn(embargo_org, txt, f"Forbidden Limited suffix found in {f}")
            self.assertIsNone(embargo_id_re.search(txt), f"EMSD contract ID leak in {f}")


if __name__ == "__main__":
    unittest.main(verbosity=2)
