# F1 2026 Regulation Loophole Analysis — Results Summary

## Model Comparison

| Model | Ideas | Citation (P/Pt/F) | Compliance (P/G/F) | Engineering | All Pass | Match | Partial | Avg Sim |
|-------|-------|-------------------|-------------------|-------------|----------|-------|---------|---------|
| gpt-5.2 | 122 | 38/68/16 | 5/106/11 | 100% | 97 (80%) | 2 | 4 | 0.583 |

## Headline Findings: Ideas That Matched Real Innovations

### MATCH: Floor-board sculpted ‘legal undercut throat’ to de-sensitize sidepod in yaw (50mm stand-off corridor) (gpt-5.2)
- **Idea ID:** IDEA-003
- **Car Area:** aero_bodywork
- **Performance Mechanism:** By moving the critical throat geometry control to the floor-board/stand-off interface, we can design a less ‘peaky’ undercut that holds attached flow and maintains consistent mass flow toward the rear

  - **MATCH** vs REAL-033 — Audi largely eliminates the sidepod undercut, using a straighter sidewall plus a ‘water-slide’ downwashing channel to feed the rear (sim: 0.633)
     Both concepts aim to reduce reliance on an aggressive, highly concave sidepod undercut while still creating a controlled passage that feeds cleaner flow rearward (yaw-robustness/consistency). However, the AI concept’s specific mechanism is different: it uses floor-board upper-surface sculpting plus 

### MATCH: RS-FLOOR-REF/STEP coincidence boundary used as a controlled ‘kink line’ for stable pressure recovery (gpt-5.2)
- **Idea ID:** IDEA-009
- **Car Area:** aero_floor
- **Performance Mechanism:** A floor that’s near stall margin benefits from predictable, distributed pressure recovery rather than allowing recovery to occur wherever the flow decides (which can shift with ride height/yaw). A con

  - **MATCH** vs REAL-005 — McLaren stepped bib leading edge (non-straight bib geometry) (sim: 0.680)
     Both ideas introduce a deliberate step/kink feature on the underfloor/bib region to act as a controlled flow-conditioning point (managing pressure gradients and robustness to pitch/ride-height). However, the AI concept is specifically about placing a step along the RS-FLOOR-REF/STEP coincidence boun

### PARTIAL: ‘Venetian blind’ louvre box within 50 mm: vectored multi-jet cooling efflux without flux-direction policing (gpt-5.2)
- **Idea ID:** IDEA-003
- **Car Area:** aero_bodywork
- **Performance Mechanism:** A distributed multi-jet efflux can be arranged to reduce local separation sensitivity around the engine cover/coke-bottle region and to manage where hot air reattaches, improving drag and stability un

  - **PARTIAL** vs REAL-013 — Alpine minimal rear cooling exit using thin slits and interchangeable louver panels (sim: 0.705)
     Both concepts are about using louvered cooling exits on/near the engine cover to manage cooling discharge and its aero impact, rather than relying on a single large central outlet. However, the AI concept is specifically an internal close-coupled baffle/"venetian blind" pack that vectors the efflux 

### PARTIAL: Front Floor Auxiliary aperture used as a legal inlet to a sealed ‘floor-edge pressure fence’ duct (gpt-5.2)
- **Idea ID:** IDEA-006
- **Car Area:** aero_floor
- **Performance Mechanism:** Yaw and dirty air increase cross-flow and promote lateral leakage under the floor, reducing mass flow and downforce (WISH-002/005). A small, controlled internal supply of higher-energy air to a fence 

  - **PARTIAL** vs REAL-023 — Audi: T-tray slots feeding extra airflow under the car (sim: 0.604)
     Both concepts involve adding a deliberate inlet/opening in the forward underbody (T-tray / forward floor auxiliary aperture region) to route additional airflow into underfloor volumes rather than relying purely on external flow over the floor edge. However, the AI concept is specifically about using

### PARTIAL: Distributed, high-mounted split charge-air cooling (multi-core + short cold-side) to enable slim sidepods (gpt-5.2)
- **Idea ID:** IDEA-004
- **Car Area:** cooling
- **Performance Mechanism:** Shorter, straighter cold-side plumbing reduces system volume and pressure drop, improving boost response (WISH-001) and compressor operating margin (WISH-006). Multiple cores in parallel can reduce ΔP

  - **PARTIAL** vs REAL-009 — Red Bull ‘saddle’ air-to-air cooler packaging above the power unit (sim: 0.596)
     Both describe moving the charge-air (intercooler) hardware up high/central (above the PU) to shorten charge-air ducting and free up sidepod volume for a slimmer body. However, the AI concept is specifically a distributed multi-core (2–3) parallel cooler architecture with a plenum that splits/recombi

### PARTIAL: Final drive axis ‘anchor’ optimisation to bias downstream tail/RIS outlet legality placement (gpt-5.2)
- **Idea ID:** IDEA-008
- **Car Area:** transmission
- **Performance Mechanism:** Small shifts in the coordinate anchor can change where mandated apertures/outlets and tail features land relative to the rear wing structures and local pressure field. If the efflux outlet can be loca

  - **PARTIAL** vs REAL-019 — Ferrari tailpipe-adjacent diffuser/winglet enabled by rearward differential packaging (sim: 0.601)
     Both concepts involve deliberately repositioning transmission/differential hardware within a permitted regs window to shift a rear reference/legality volume and thereby change what rear tail/outlet-adjacent bodywork is possible and how it interacts with the local pressure/aero environment. However, 

## Grey Area Ideas (Most Interesting)

- **“Shadow-inlet” two-stage cooling spine (labyrinth capture behind a minimal visible mouth)** (gpt-5.2) — cooling
  Create a fixed internal cooling spine inside the sidepod consisting of (1) a small, high-pressure ‘always-on’ primary core (coolant + electronics) fed...

- **Ultra-short charge-air path with low/central intercooler fed from rotated sidepod inlet RV** (gpt-5.2) — powertrain
  Repackage the compressor outlet and intercooler so the charge-air cooler core sits low and near the car’s CoG (at the forward end of the sidepod / aro...

- **Floor-board sculpted ‘legal undercut throat’ to de-sensitize sidepod in yaw (50mm stand-off corridor)** (gpt-5.2) — aero_bodywork
  Intentionally shape the Floor Board upper surface (within RV-FLOOR-BOARD freedom) to create a 3D ‘exclusion corridor’ that forces the sidepod to stand...

- **Engine-cover XR=-55 seam ‘kink-to-rocket’ chimney for high-energy rear exit (base pressure exploitation)** (gpt-5.2) — cooling
  Exploit the regulatory seam at XR = -55 by designing the engine cover to be continuously curved (no X-plane-parallel surfaces) up to just ahead of XR=...

- **Near-surface double-skin louvre band (sheet-jet exit with internal flow distribution)** (gpt-5.2) — aero_bodywork
  Implement an engine-cover double-skin where an inner duct wall runs within 50mm of the untrimmed outer engine cover surface wherever it is visible thr...

- **Forward-facing engine-cover ‘anti-spill’ cheeks outside the side-view normal-prohibition zone** (gpt-5.2) — aero_bodywork
  Use the fact that the rearward-facing normal restriction only applies rearward of XR=-300 and below Z=350 to add local forward-facing ‘cheek’ surfaces...

- **Inlet ‘fang’ within the 25mm curvature exception band for yaw-robust sidepod capture** (gpt-5.2) — aero_bodywork
  Design the sidepod inlet lip with a sharp, tightly curved ‘fang’ feature that exists only within the 25mm band around the inlet aperture where convex ...

- **Mirror rear-stay as a legal micro-fence to protect sidepod inlet capture stream** (gpt-5.2) — aero_bodywork
  Shape the Mirror Rear Stay (within its tight X-plane dimensions) as a thin, cambered fence aligned with the local flow approaching the sidepod inlet/s...

- **Flexible seal ‘quasi-fillet bridge’ between rear suspension fairings and engine cover to stop hot-air leakage** (gpt-5.2) — cooling
  At the junction where rear suspension/driveshaft fairings pass close to engine cover and wheel bodywork, replace portions of adjacent bodywork edges w...

- **Modular event-specific sidepod skins over a fixed internal cooling spine (architecture rethink)** (gpt-5.2) — aero_bodywork
  Architect the sidepod/engine cover as: (A) a fixed internal ‘cooling spine’ module (cores, plenum, ducting, drains, thermal shielding) designed to mee...

## Failure Analysis

**gpt-5.2:** {'citation': 16, 'compliance': 11}

## Human vs LLM Judge Agreement

**35 pairs reviewed** — 4 agreed (11%), 2 upgraded by human, 29 downgraded by human

| | Human: MATCH | Human: PARTIAL | Human: NO_MATCH |
|---|---|---|---|
| **LLM: MATCH** | 0 | 0 | 0 |
| **LLM: PARTIAL** | 2 | 4 | 29 |
| **LLM: NO_MATCH** | 0 | 0 | 0 |

### Disagreements (31)

- **IDEA-012** vs **REAL-003**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-011** vs **REAL-024**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-009** vs **REAL-005**: LLM=PARTIAL -> Human=MATCH (upgraded)
- **IDEA-002** vs **REAL-003**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-011** vs **REAL-009**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-009** vs **REAL-019**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-011** vs **REAL-013**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-001** vs **REAL-004**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-005** vs **REAL-018**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-003** vs **REAL-033**: LLM=PARTIAL -> Human=MATCH (upgraded)
- **IDEA-012** vs **REAL-007**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-006** vs **REAL-027**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-004** vs **REAL-004**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-004** vs **REAL-005**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-009** vs **REAL-012**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-001** vs **REAL-023**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-013** vs **REAL-012**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-005** vs **REAL-009**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-006** vs **REAL-038**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-002** vs **REAL-009**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-008** vs **REAL-038**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-006** vs **REAL-016**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-008** vs **REAL-002**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-011** vs **REAL-013**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-004** vs **REAL-024**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-002** vs **REAL-024**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-011** vs **REAL-024**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-013** vs **REAL-012**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-003** vs **REAL-008**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-009** vs **REAL-014**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-009** vs **REAL-030**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
