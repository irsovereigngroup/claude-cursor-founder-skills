# Sovereign Engineering & `unslop-3d` Agent Skills

[![Live 60FPS 3D Demo](https://img.shields.io/badge/Live_60FPS_3D_Twin-irsovereigngroup.github.io-0ea5e9?style=for-the-badge)](https://irsovereigngroup.github.io)
[![HK CoP 2025 Quiz](https://img.shields.io/badge/香港機電考牌_CoP_2025-免下載即測-10b981?style=for-the-badge)](https://irsovereigngroup.github.io/?mode=hk)
[![A2A v1.0 Card](https://img.shields.io/badge/A2A_v1.0-agent.json-8b5cf6?style=for-the-badge)](https://irsovereigngroup.github.io/.well-known/agent.json)

**Agent skills for real infrastructure engineers, Three.js 3D builders, and MEP commercial teams** — compatible with **Claude Code, Cursor, OpenAI Codex, Gemini CLI, Windsurf, and Google Antigravity**.

Inspired by the modular `SKILL.md` workflow pioneered by the developer community, built specifically to eliminate two expensive AI failure modes:
1. **3D Slop (`unslop-3d`)**: Vibecoded Three.js scenes with glossy plastic shaders, broken CDN links inside air-gapped NDA tender rooms, and 18 FPS memory leaks.
2. **Engineering Math Drift**: Hallucinated BESS 15-year LCOS, ASHRAE W40 liquid-cooling flow penalties, NEC4/FIDIC claim entitlements, and Hong Kong EMSD CoP 2025 short-circuit kA ratings.

## 30-Second Install

### Any Agent via `skills` CLI (Claude Code, Cursor, Windsurf, OpenCode, Devin)
```bash
npx skills@latest add irsovereigngroup/sovereign-engineering-skills
```

### Gemini CLI
```bash
gemini skills install https://github.com/irsovereigngroup/sovereign-engineering-skills.git --path skills/unslop-3d
gemini skills install https://github.com/irsovereigngroup/sovereign-engineering-skills.git --path skills/datacenter-bess-claims-audit
gemini skills install https://github.com/irsovereigngroup/sovereign-engineering-skills.git --path skills/hk-emsd-cop2025-mep
```

### Manual Copy (`.agents/skills/` or `~/.claude/skills/`)
```bash
git clone https://github.com/irsovereigngroup/sovereign-engineering-skills.git
mkdir -p ~/.agents/skills && cp -r sovereign-engineering-skills/skills/* ~/.agents/skills/
```

## Included Skills

| Skill | Trigger / Command | What It Fixes |
| :--- | :--- | :--- |
| **[`unslop-3d`](./skills/unslop-3d/SKILL.md)** | `/unslop-3d` | Audits and rebuilds plastic Three.js scenes into air-gapped 60 FPS architectural maquettes with X-Ray basement cutaways and printable 1-page CFO briefs. |
| **[`datacenter-bess-claims-audit`](./skills/datacenter-bess-claims-audit/SKILL.md)** | `audit BESS LCOS / liquid cooling / NEC4 claim` | Enforces Year-8 LFP augmentation, IEEE 1547 FRT headroom, ASHRAE W40 / dielectric flow math, and NEC4 Cl. 63.1 / FIDIC 15.6 deterministic verification. |
| **[`hk-emsd-cop2025-mep`](./skills/hk-emsd-cop2025-mep/SKILL.md)** | `check HK CoP 2025 / REW / WSD / Cap.618` | Verifies EV 6mA DC Type-A RCD blinding (Code 26S), MiMEP site testing (Code 26T), MET-disconnected earth tests, and 1500kVA transformer kA ratings. |

## Hire the 48-Hour 3D Tender Team or Get Full Offline Production Suites

Submitting a real AI Data Center, BESS Substation, or MEP tender this week—or sitting your Hong Kong REW / BS Engineer interview?

- **Done-For-You 48-Hour Custom 3D Tender Model ($299 vs $5,000+ studios)**: [Book 48H Custom Build](https://sovereign2725.gumroad.com/l/sovereign-custom-3d-bid)
- **香港機電考牌與見工必殺神器 (CoP 2025 電牌 REW × WSD 水牌 × Cap.618 離線闖關＋6合1秒算器 — US$29 ≈ HK$228)**: [即買即開離線完整版](https://sovereign2725.gumroad.com/l/hk-emsd-exam-master)
- **Behind-the-Meter BESS 3D & 15-Yr LCOS Python Suite ($29 w/ `BESS10`)**: [Download Suite](https://sovereign2725.gumroad.com/l/sovereign-bess-cfo/BESS10)
- **Free $0 60FPS 3D AI Hall & Substation Showroom**: [Spin Live in Browser](https://irsovereigngroup.github.io) · [Download Offline ZIP ($0)](https://sovereign2725.gumroad.com/l/prism-free-showroom)

## License
MIT — free to use, adapt, and share commercially with attribution to **IR Sovereign Group**.
