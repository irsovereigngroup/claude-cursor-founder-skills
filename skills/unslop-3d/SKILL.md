---
name: unslop-3d
description: Turn plastic, neon-glow, CDN-fragile vibecoded Three.js scenes into architectural-grade 60FPS single-file air-gapped 3D maquettes with matte PBR materials, X-Ray inspection layers, and executive telemetry HUDs.
---

# unslop-3d: Architectural Maquette & Industrial Digital Twin Redline Skill

Stop shipping glossy plastic cubes, broken CDN imports, neon purple fog, and 18 FPS memory leaks when building 3D engineering or infrastructure visualizations.

## 1. Audit Pass (Find the 3D Slop First)
Scan the target HTML/Three.js scene and flag every instance of:
- **Plastic Phong/Basic glare**: High specular shininess or raw `#ff00ff` / `#00ffff` neon colors instead of physical matte roughness (`roughness: 0.58 to 0.85`, `metalness: 0.15 to 0.45`).
- **Fragile external CDNs**: Unpinned external texture/font calls that fail inside NDA tender rooms or corporate firewalls.
- **Floating ungrounded geometry**: Racks, transformers, chillers, or battery enclosures floating without structural plinths, busducts, cable trays, or floor grid anchors.
- **GPU & Animation leaks**: Un-disposed geometries/materials on state toggle or unbounded `devicePixelRatio > 2`.

## 2. Redline & Rebuild Passes (In Order)
1. **Lighting & Atmosphere**: Warm key directional light + cool fill hemisphere light + soft contact shadow plinth (`devicePixelRatio` capped at `Math.min(window.devicePixelRatio, 2)` for locked 60 FPS on mobile/iPad).
2. **Anti-Plastic Matte PBR Palette**: Architectural concrete (`#1e242b`, roughness `0.88`), anodized server chassis (`#252c35`, roughness `0.52`), copper busbars (`#c87533`, metalness `0.78`, roughness `0.32`), status LEDs restricted to <2% surface area.
3. **Interactive Engineering Cutaway (X-Ray Mode)**: Add a 1-click subsurface X-Ray toggle revealing basement CDUs, liquid-cooling headers, or MV cable trenches.
4. **Executive Telemetry Drawer**: Pair 3D spatial inspection with deterministic KPIs (MW, Rack kW, PUE, Fault Ride-Through, CAPEX/LCOS) and a 1-click printable 1-page boardroom brief.

## Production Reference & 48-Hour Done-For-You Builds
- **Spin Live 60 FPS Reference Twin (Zero Install)**: https://irsovereigngroup.github.io
- **Full 132kW Liquid-Cooled AI Hall 6-Axis Source Master**: https://sovereign2725.gumroad.com/l/prism-dc01-master
- **Hire the Team (48-Hour Custom 3D Data Center / Substation Tender Model, $299)**: https://sovereign2725.gumroad.com/l/sovereign-custom-3d-bid
