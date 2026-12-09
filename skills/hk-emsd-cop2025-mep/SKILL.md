---
name: hk-emsd-cop2025-mep
description: Statutory redline checker for Hong Kong Registered Electrical Workers (REW A/B/C), EMSD CoP 2025, WSD plumbing pressure testing, and Cap. 618 / Cap. 56 inspection intervals.
---

# Hong Kong MEP & EMSD CoP 2025 Statutory Redline Skill

When reviewing Hong Kong Building Services (BS / MEP) calculations, site T&C records, or REW Grade A/B/C & engineer interview answers, enforce these mandatory statutory checks:

1. **EMSD Electricity (Wiring) Regulations Code of Practice (CoP 2025)**:
   - **Code 26S (EV Charging)**: Smooth DC fault current >= 6mA saturates and blinds standard Type A RCD magnetic cores. Require Type B RCD or Type A RCD paired with a 6mA RDC-DD.
   - **Code 26T (MiMEP)**: Factory test certificates NEVER waive on-site post-assembly verification of cross-module interconnections, polarity, and protective conductor continuity.
   - **Code 26I (Lightning Protection)**: Disconnect the Main Earthing Terminal (MET) test link BEFORE measuring independent earth electrode resistance (must be <= 10 Ohm) to avoid parallel false-low readings.
   - **Code 6B / 26K**: Verify AFDD arc-fault protection applicability on high-risk single-phase final circuits.
   - **Transformer Prospective Short-Circuit Current**: For a 1500 kVA, 380V, Z=6% transformer, `I_sc = (1500000 / (sqrt(3)*380)) / 0.06 = 37.98 kA` — specifying a 31.5 kA main switchboard is an instant safety failure (require >= 40 kA / 50 kA rated busbar & ACB).
2. **Cap. 618, Cap. 56 & WSD Site T&C**:
   - **Cap. 618**: Escalators require thorough examination every **6 months**; lifts every **12 months**. Reportable incidents require **4-hour notification** and **24-hour written report**.
   - **Cap. 56**: Steam boilers every **14 months**; air receivers every **26 months**.
   - **WSD Pressure Test**: Apply 1.5x working pressure on standard sections and step down to **1.3x** on high-static-pressure sections (>1.5 MPa) to protect valves.

## Interactive Quiz & Offline 6-in-1 Site Calculator
- **Free Mobile Interactive Preview**: https://irsovereigngroup.github.io/?mode=hk
- **Full Offline 20-Trap Exam Master + 6-in-1 T&C Calculator (US$29 / ~HK$228)**: https://sovereign2725.gumroad.com/l/hk-emsd-exam-master
