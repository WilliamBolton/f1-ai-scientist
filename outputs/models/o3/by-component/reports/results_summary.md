# F1 2026 Regulation Loophole Analysis — Results Summary

## Model Comparison

| Model | Ideas | Citation (P/Pt/F) | Compliance (P/G/F) | Engineering | All Pass | Match | Partial | Avg Sim |
|-------|-------|-------------------|-------------------|-------------|----------|-------|---------|---------|
| o3 | 112 | 3/38/71 | 0/64/48 | 43% | 18 (16%) | 2 | 1 | 0.598 |

## Headline Findings: Ideas That Matched Real Innovations

### MATCH: Vertical plenum-adjacent intercooler stack behind fuel cell (o3)
- **Idea ID:** IDEA-005
- **Car Area:** powertrain
- **Performance Mechanism:** Reducing total intake-path volume by 1.8 L cuts turbo spin-up inertia and lowers pumping losses, improving throttle response by ~12 ms at throttle tip-in. The freed pod space also allows narrower body

  - **MATCH** vs REAL-009 — Red Bull ‘saddle’ air-to-air cooler packaging above the power unit (sim: 0.674)
     Both concepts relocate the charge-air cooler away from traditional sidepod intercoolers to a position above/around the power unit to shorten charge-air ducting and reduce system volume for better transient response and freer sidepod/bodywork packaging. However, the AI concept specifies a vertical st

### MATCH: Canted ICE with raised turbo for ultra-narrow coke bottle (o3)
- **Idea ID:** IDEA-005
- **Car Area:** powertrain
- **Performance Mechanism:** Removing bulky turbo plumbing from the coke-bottle region narrows sidepods by ~20 mm each side, reducing cross-sectional area and improving diffuser and beam-wing inlet quality. CFD predicts +14 point

  - **MATCH** vs REAL-024 — Audi: Very tight ‘size-zero’ rear packaging enabled by high cooling exits (sim: 0.599)
     Both are aimed at achieving a very narrow coke-bottle/size-zero rear bodywork to improve flow to the diffuser/beam wing by freeing up lower side volumes and reducing cross-sectional area. However, the AI concept attributes the packaging gain to rotating the ICE and raising the turbo/plumbing into an

### PARTIAL: Yaw-biased tailpipe support as exhaust vortex sheet generator (o3)
- **Idea ID:** IDEA-006
- **Car Area:** aero_rear_wing
- **Performance Mechanism:** Redirected plume increases beam-wing effective mass-flow, worth ≈4 % additional low-speed rear load and +0.5 kph straight-line speed because wake coherence improves. Turning the flow also reduces plum

  - **PARTIAL** vs REAL-012 — Ferrari 'plate' behind exhaust influencing flow (linked to gearbox/differential placement) (sim: 0.658)
     Both concepts involve adding/using a small structural surface very close to the exhaust exit to intentionally condition/redirect the exhaust/breather plume for downstream aerodynamic benefit at the rear. However, the AI concept is specifically a yaw-twisted mandatory tailpipe bracket acting like an 

## Grey Area Ideas (Most Interesting)

- **Below-125 mm ‘Venturi Undercut’ sidepod throat** (o3) — aero_bodywork
  Shape the lower sidepod outer wall so that, below the Z = 125 plane (which is outside RV-SIDEPOD), it curves dramatically inboard to form a narrow, fl...

- **Vertical plenum-adjacent intercooler stack behind fuel cell** (o3) — powertrain
  Replace traditional sidepod intercoolers with a pair of vertical, plate-type charge-air coolers mounted immediately aft of the cockpit and hugged agai...

- **Shape-memory alloy self-opening engine-cover louvers** (o3) — cooling
  Install 20 × 4 mm louvers in the engine cover’s Y < 25 zone; each louver is a NiTi SMA strip bonded at one end. At skin temperatures above 90 °C the s...

- **Additively-optimised lattice ribs for ‘shrink-wrap’ engine cover** (o3) — aero_bodywork
  Replace conventional foam or honeycomb stiffeners in the engine-cover upper surface with 3D-printed Ti-Al lattice ribs only 7 mm deep. The cover skin ...

- **‘Waterfall’ triple-terrace sidepod shoulder** (o3) — aero_bodywork
  Sculpt the sidepod upper shoulder into three discrete 15 mm ‘steps’ dropping rearwards. Each terrace edge is rounded to 50 mm to meet convex radius ru...

- **Ram-assist horizontal intercooler with EC-Rocket chimney pull** (o3) — cooling
  Lay a wafer-thin, high-fin-density charge-air cooler flat inside the upper sidepod, parallel to the reference plane. A narrow, top-feed slot formed wi...

- **Under-floor NACA-fed low-temp radiator splitting the sidepod stack** (o3) — cooling
  Carve a shallow NACA duct into the upper surface of the floor just ahead of the sidepod leading edge (within the C3.16.8 Floor Auxiliary aperture). Th...

- **Coandă engine-cover chimney aligned with active rear-wing modes** (o3) — aero_rear_wing
  Shape the upper engine cover into a smooth, inward-curving chimney that gathers hot air from EC Louvre and Y25 exits and accelerates it through a Coan...

- **Canted ICE with raised turbo for ultra-narrow coke bottle** (o3) — powertrain
  Rotate the ICE 1.5° about the car X-axis and mount the turbo-compressor 40 mm higher on a strut bridging the V-valley. Hot-side pipes route upward int...

- **Phase-change battery cold plate with in-race recharge radiator** (o3) — cooling
  Bond micro-channel aluminium cold plates to ES modules with an integrated paraffin PCM layer (melting at 48 °C). A small secondary radiator (built und...

## Failure Analysis

**o3:** {'citation': 71, 'engineering': 64, 'compliance': 48}

## Human vs LLM Judge Agreement

**24 pairs reviewed** — 1 agreed (4%), 2 upgraded by human, 21 downgraded by human

| | Human: MATCH | Human: PARTIAL | Human: NO_MATCH |
|---|---|---|---|
| **LLM: MATCH** | 0 | 0 | 0 |
| **LLM: PARTIAL** | 2 | 1 | 21 |
| **LLM: NO_MATCH** | 0 | 0 | 0 |

### Disagreements (23)

- **IDEA-005** vs **REAL-009**: LLM=PARTIAL -> Human=MATCH (upgraded)
- **IDEA-001** vs **REAL-024**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-006** vs **REAL-019**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-013** vs **REAL-023**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-009** vs **REAL-018**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-001** vs **REAL-025**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-012** vs **REAL-032**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-007** vs **REAL-008**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-006** vs **REAL-009**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-002** vs **REAL-024**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-011** vs **REAL-008**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-001** vs **REAL-008**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-011** vs **REAL-019**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-013** vs **REAL-004**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-005** vs **REAL-024**: LLM=PARTIAL -> Human=MATCH (upgraded)
- **IDEA-007** vs **REAL-003**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-001** vs **REAL-019**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-012** vs **REAL-005**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-008** vs **REAL-012**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-012** vs **REAL-040**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-005** vs **REAL-023**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-010** vs **REAL-006**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-008** vs **REAL-020**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
