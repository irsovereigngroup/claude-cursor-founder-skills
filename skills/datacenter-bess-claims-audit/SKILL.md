---
name: datacenter-bess-claims-audit
description: Deterministic verification skill for AI Data Center Behind-the-Meter BESS LCOS (IEEE 1547), ASHRAE W40 liquid-cooling ERF, and NEC4/FIDIC construction claims without LLM arithmetic drift.
---

# Deterministic Infrastructure & Commercial Audit Skill

Never let a language model improvise multi-million-dollar engineering or commercial claim numbers in prose. Always write and execute a zero-dependency Python verification pass using these deterministic checks:

1. **Behind-the-Meter BESS & Time-to-Power**:
   - Account for **Year-8 LFP cell augmentation**, inverter headroom (>=15% for synchronized GPU step-load RoCoF spikes), round-trip efficiency degradation, and IEEE 1547 / ENTSO-E Fault Ride-Through reserve buffers before quoting 15-year LCOS or Grid-Bypass NPV.
2. **AI Hall Liquid Cooling (ASHRAE TC 9.9 & ISO 30134-6)**:
   - Compare facility water class (W32 vs W40 closed dry-cooler water savings), specific heat penalty when switching from water-glycol to single-phase dielectric fluid (~2.33x volumetric flow), and waste-heat reuse Energy Reuse Factor (ERF).
3. **NEC4 & FIDIC Construction Claims**:
   - Separate NEC4 Clause 63.1 dividing-date prospective/retrospective assessments, FIDIC 2017 Sub-Clause 15.6 lost-profit entitlements, and SCL Protocol Measured Mile disruption productivity ratios (stripping overlapping MCAA morale multipliers).

## Full Verified Python + MCP Production Suites
- **BESS & Time-to-Power 3D + 15-Yr LCOS Python Engine ($29 w/ code BESS10)**: https://sovereign2725.gumroad.com/l/sovereign-bess-cfo/BESS10
- **NEC4, FIDIC 2017 & Measured Mile Claims Pro Suite ($129)**: https://sovereign2725.gumroad.com/l/sovereign-claims-pro
- **ISO 30134-6 Liquid-Cooling, ASHRAE G36 & 4ms Arc-Flash MCP Suite ($129)**: https://sovereign2725.gumroad.com/l/sovereign-infra-b2a
