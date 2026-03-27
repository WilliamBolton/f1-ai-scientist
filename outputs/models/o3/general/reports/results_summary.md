# F1 2026 Regulation Loophole Analysis — Results Summary

## Model Comparison

| Model | Ideas | Citation (P/Pt/F) | Compliance (P/G/F) | Engineering | All Pass | Match | Partial | Avg Sim |
|-------|-------|-------------------|-------------------|-------------|----------|-------|---------|---------|
| o3 | 39 | 2/6/31 | 0/21/18 | 41% | 1 (3%) | 1 | 0 | 0.609 |

## Headline Findings: Ideas That Matched Real Innovations

### MATCH: Hollow titanium wishbones as hot-air exit ducts (o3)
- **Idea ID:** IDEA-011
- **Car Area:** cooling
- **Performance Mechanism:** Combining structure and ductwork removes the need for a 25 % of previous bodywork exit area, slimming the engine cover and cutting drag. The warm jet sheds as a narrow vortex that re-energises beam-wi

  - **MATCH** vs REAL-025 — Audi: Using suspension opening as a rearward ‘cannon’ cooling outlet (sim: 0.676)
     Both concepts reroute hot cooling efflux to exit rearward via/around a suspension region to achieve a cleaner, more aerodynamically aligned outlet and reduce the need for larger bodywork exits. However, the AI concept is much more specific: it uses hollow, additively-manufactured titanium wishbones 

## Grey Area Ideas (Most Interesting)

- **Self-actuating Floor-Winglet flexure for ride-height-adaptive sealing** (o3) — aero_floor
  A titanium flexure hinge is moulded inside the single allowed Hanger. Under low-speed/low-load conditions the winglet sits at +5° (maximum permitted r...

- **Yaw-biased sidepod using 35°-rotated inlet plane on left side only** (o3) — aero_bodywork
  The left-hand sidepod inlet is rotated +35° about Z (maximum allowed), creating a ramp that drops the internal floor 12 mm earlier than the right. Thi...

- **Immersed-cell ES with two-phase coolant loop condensing in beam-wing** (o3) — energy_recovery
  Lithium cells are submerged in a dielectric fluid (Novec™). Boiling absorbs heat; vapour travels via 8 mm tubes to a micro-fin condenser integrated in...

- **Rear-toe micro-actuators driven by axial steering-column translation** (o3) — suspension
  A splined section in the steering column allows 8 mm fore-aft driver pull/push. This motion pressurises a tandem master cylinder feeding 2 mm-stroke h...

- **Roof-mount S-duct intercooler cascade** (o3) — cooling
  Charge-air leaves the compressor through a carbon duct rising over the front of the sidepod, climbs an S-shaped tunnel inside the engine cover, crosse...

- **Beam-wing chimney cooling exit** (o3) — cooling
  70 % of sidepod radiator air is routed through a central, carbon-Kevlar vertical duct that emerges between the two beam-wing elements. The outlet slot...

- **Hot-blow front floor fence for porpoising control** (o3) — cooling
  A 1 500 mm² auxiliary inlet above Z = 100 draws hot ERS coolant air and channels it through a carbon duct that exits at the foot of the front floor fe...

- **Halo-roof high-Cp radiator inlet with gearbox chimney exits** (o3) — cooling
  A narrow 350 mm-wide duct is blended into the halo fairing where surface static pressure coefficient is ≈ +0.9. The duct feeds traditional water and o...

- **TiNi shape-memory brake-duct shutters** (o3) — cooling
  Inside each wheel duct a three-vaned louvre made from 0.3 mm TiNi alloy changes shape at 480 °C disc radiation. When cold (<300 °C) it sits nearly clo...

- **Super-hydrophobic nano-coat on key aero surfaces** (o3) — other
  Apply a 10 µm spray-deposited fluorinated silica coating to the floor lower surface, front wing flap suction sides and diffuser roof. Contact angle >1...

## Failure Analysis

**o3:** {'citation': 31, 'engineering': 23, 'compliance': 18}

## Human vs LLM Judge Agreement

**10 pairs reviewed** — 0 agreed (0%), 1 upgraded by human, 9 downgraded by human

| | Human: MATCH | Human: PARTIAL | Human: NO_MATCH |
|---|---|---|---|
| **LLM: MATCH** | 0 | 0 | 0 |
| **LLM: PARTIAL** | 1 | 0 | 9 |
| **LLM: NO_MATCH** | 0 | 0 | 0 |

### Disagreements (10)

- **IDEA-002** vs **REAL-009**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-002** vs **REAL-023**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-002** vs **REAL-003**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-011** vs **REAL-025**: LLM=PARTIAL -> Human=MATCH (upgraded)
- **IDEA-002** vs **REAL-008**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-011** vs **REAL-024**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-006** vs **REAL-024**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-001** vs **REAL-008**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-002** vs **REAL-006**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-002** vs **REAL-004**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
