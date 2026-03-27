# F1 2026 Regulation Loophole Analysis — Results Summary

## Model Comparison

| Model | Ideas | Citation (P/Pt/F) | Compliance (P/G/F) | Engineering | All Pass | Match | Partial | Avg Sim |
|-------|-------|-------------------|-------------------|-------------|----------|-------|---------|---------|
| gpt-5.2 | 44 | 17/24/3 | 2/40/2 | 100% | 40 (91%) | 6 | 2 | 0.609 |

## Headline Findings: Ideas That Matched Real Innovations

### MATCH: Tailpipe-bracket strake to condition diffuser-exit shear layer and rear stability (gpt-5.2) (3 matched innovations)
- **Idea ID:** IDEA-013
- **Car Area:** aero_bodywork
- **Performance Mechanism:** Diffuser performance and rear stability are sensitive to the exit shear layer and plume interaction. A small strake at the right location can improve pressure recovery consistency and reduce yaw-induc

  1. **MATCH** vs REAL-002 — Diffuser extensions + winglets beside/above rear crash structure to ‘work’ the central diffuser zone (sim: 0.692)
     Both concepts target the same aero problem and region: conditioning flow at/around the diffuser exit and central rear-end zone to improve attachment/pressure recovery and reduce yaw/ride-height sensitivity (rear stability). However, the AI concept is specifically about shaping the mandated tailpipe 
  2. **MATCH** vs REAL-012 — Ferrari 'plate' behind exhaust influencing flow (linked to gearbox/differential placement) (sim: 0.670)
     Both concepts involve using a small structural element located immediately behind/around the exhaust outlet as an aerodynamic flow-conditioning surface to influence the exhaust/plume and the sensitive rear-end flow field. The AI proposes shaping the mandated tailpipe support bracket into a thin camb
  3. **MATCH** vs REAL-019 — Ferrari tailpipe-adjacent diffuser/winglet enabled by rearward differential packaging (sim: 0.656)
     Both concepts target aero gains at the tailpipe/diffuser-exit junction by using a small piece of bodywork to condition the exhaust plume and the diffuser exit shear layer for improved rear stability/downforce consistency. However, the AI concept specifically exploits the mandated tailpipe support br

### MATCH: Charge-air cooling rethink: ultra-short charge path with distributed engine-cover extraction (gpt-5.2) (2 matched innovations)
- **Idea ID:** IDEA-011
- **Car Area:** cooling
- **Performance Mechanism:** Short, low-volume charge paths reduce filling time and improve torque response after lifts—critical without MGU-H (WISH-006). Maintaining cooler effectiveness in dirty air reduces worst-case charge te

  1. **MATCH** vs REAL-009 — Red Bull ‘saddle’ air-to-air cooler packaging above the power unit (sim: 0.660)
     Both describe moving the charge-air cooler up high under/above the engine cover, close to the compressor/plenum, specifically to shorten charge ducting volume and improve transient response. However, the AI concept’s distinctive element is the distributed multi-point extraction strategy (louvres/roc
  2. **MATCH** vs REAL-024 — Audi: Very tight ‘size-zero’ rear packaging enabled by high cooling exits (sim: 0.575)
     Both discuss cooling architecture changes that use higher/upper bodywork exits to manage cooling flow and packaging. The AI concept proposes distributed extraction via engine-cover louvres/upper apertures to sustain pressure differential across a centrally mounted charge-air cooler, while Audi’s rea

### MATCH: Radical ‘stacked exchangers + rear chimney exits’ cooling architecture for minimum sidepod inlet (gpt-5.2) (2 matched innovations)
- **Idea ID:** IDEA-004
- **Car Area:** cooling
- **Performance Mechanism:** Reducing inlet area and sidepod cross-section lowers cooling drag and blockage, improving underfloor feed and rear-wing efficiency. Separating hot and cold circuits improves thermal control (less heat

  1. **MATCH** vs REAL-024 — Audi: Very tight ‘size-zero’ rear packaging enabled by high cooling exits (sim: 0.614)
     Both describe routing cooling discharge upward/high on the engine cover to enable a very tight lower-rear coke-bottle/gearbox-width packaging and cleaner flow to the floor/diffuser/rear wing. The AI concept adds a specific internal two-level heat-exchanger stack (cold pack forward/high + hot pack re
  2. **MATCH** vs REAL-009 — Red Bull ‘saddle’ air-to-air cooler packaging above the power unit (sim: 0.560)
     Both describe moving at least part of the charge-air cooling away from conventional sidepod-mounted volumes to a higher, more central location under/near the engine cover to shorten ducting and enable smaller sidepod inlets and tighter rear bodywork. However, the AI concept is broader (two-level sta

### MATCH: Tailpipe-bracket aero-structural ‘strake’ with free spatial orientation to stabilise rear load in low-drag mode (gpt-5.2) (2 matched innovations)
- **Idea ID:** IDEA-010
- **Car Area:** aero_rear_wing
- **Performance Mechanism:** Rear wing low-drag mode can reduce rear suction and disrupt the downstream pressure field that supports diffuser flow. A strategically placed, aero-shaped bracket can reduce sensitivity by guiding the

  1. **MATCH** vs REAL-002 — Diffuser extensions + winglets beside/above rear crash structure to ‘work’ the central diffuser zone (sim: 0.681)
     Both concepts target the same aerodynamic region (central diffuser/beam-wing/lower rear wing interaction near the rear crash structure) and use small, local appendage-like surfaces to condition flow and stabilize diffuser performance across straight/active-aero state changes. However, the AI concept
  2. **MATCH** vs REAL-012 — Ferrari 'plate' behind exhaust influencing flow (linked to gearbox/differential placement) (sim: 0.640)
     Both describe adding an aero-influencing surface immediately behind/around the exhaust/tailpipe that is also tied to structural/packaging constraints, with the intent of conditioning rear-end flow. However, the AI concept is specifically an exhaust support bracket shaped as a strake to stabilize dif

### MATCH: Radical: split/stacked primary heat exchangers high-forward to unlock ultra-narrow sidepod waist (gpt-5.2)
- **Idea ID:** IDEA-009
- **Car Area:** cooling
- **Performance Mechanism:** This directly targets WISH-006 and WISH-007: by moving bulk cooling hardware away from the lower sidepod, the external sidepod shape can be optimized to deliver cleaner, higher-energy flow to the floo

  - **MATCH** vs REAL-024 — Audi: Very tight ‘size-zero’ rear packaging enabled by high cooling exits (sim: 0.605)
     Both ideas use cooling-system architecture to enable more aggressive external bodywork shrink-wrapping (narrower waist/coke-bottle) by moving cooling flow/exits upward, freeing lower sidepod/rear volume for better airflow to the floor/diffuser. However, the AI concept is specifically about splitting

### MATCH: No-MGU-H turbo response: low-inertia turbo + tuned manifold volumes aided by non-ERS ancillary energy buffer (gpt-5.2)
- **Idea ID:** IDEA-012
- **Car Area:** powertrain
- **Performance Mechanism:** WISH-009 wants 100–200 ms better time-to-torque without thermal/efficiency penalty. Reduced air-path volume and rotor inertia directly shorten boost rise time; stabilizing ancillary electrical demand 

  - **MATCH** vs REAL-022 — Ferrari start-procedure optimization via smaller turbocharger for faster spool (sim: 0.607)
     Both describe improving transient boost response by selecting a smaller/lower-inertia turbocharger to spool faster under low-speed transient conditions. However, the AI concept also adds additional specifics (minimized plenum/charge volumes and a dedicated non-ERS ancillary energy buffer to avoid HV

### PARTIAL: Three ‘kink-zone’ floor-board side-profile triggers for ride-height robustness (gpt-5.2)
- **Idea ID:** IDEA-003
- **Car Area:** aero_floor
- **Performance Mechanism:** Peak underfloors are often ride-height sensitive because pressure recovery collapses abruptly as the floor approaches stall. Localised inflections can act as ‘soft clamps’ on pressure gradient, preven

  - **PARTIAL** vs REAL-005 — McLaren stepped bib leading edge (non-straight bib geometry) (sim: 0.634)
     Both focus on using deliberate non-smooth/stepped geometry at the front underfloor/bib region to manipulate local pressure gradients, separation/reattachment behavior, and improve underfloor robustness to ride-height/pitch changes. However, the AI concept is specifically about exploiting three rule-

### PARTIAL: Radical cooling architecture: high-pressure micro-inlet sidepods feeding roof/engine-cover exits (gpt-5.2)
- **Idea ID:** IDEA-010
- **Car Area:** cooling
- **Performance Mechanism:** Smaller inlets reduce cooling drag and free external bodywork shaping. Moving the main exits to controlled engine-cover louvres/rockets creates better extraction in traffic (more reliable Δp), and the

  - **PARTIAL** vs REAL-024 — Audi: Very tight ‘size-zero’ rear packaging enabled by high cooling exits (sim: 0.682)
     Both describe a cooling concept that relocates the main cooling exits to higher/upper bodywork (engine cover/top exits) specifically to enable extreme rear-end shrink/size-zero coke-bottle packaging around the gearbox. The AI adds extra specifics (micro-inlet sidepods, split-core stacked radiators, 

## Grey Area Ideas (Most Interesting)

- **Rear-wing separator bearings tuned to preserve aero balance through SLM transitions** (gpt-5.2) — aero_rear_wing
  Design the mandatory Rear Wing Separators as true bearing elements with a controlled, load-stiffened seat geometry. In Corner Mode the separator defin...

- **Pre-session adjustable floor-stay pre-tension to tune floor attitude and SLM balance** (gpt-5.2) — aero_floor
  Use the allowed Floor Body Stays as pre-session adjustable tension members with a fine-thread turnbuckle (the 10 mm adjustment-mechanism allowance) lo...

- **Three ‘kink-zone’ floor-board side-profile triggers for ride-height robustness** (gpt-5.2) — aero_floor
  Exploit the three local exemption points in the floor-board side-visible tangent/concave-radius rules to introduce three compact, high-curvature ‘step...

- **Bib-zone compliant ‘hinge strip’ to decouple kerb strikes from tunnel sealing** (gpt-5.2) — aero_floor
  Within the bib plan-view and below Z=150, integrate an ‘isolated’ thin-laminate strip that acts as a controlled compliance hinge between the forward f...

- **Floor-winglet hanger as a near-invisible diffuser fence (directional visibility edge case)** (gpt-5.2) — aero_floor
  Use the Floor Winglet’s single Hanger (within RV-HANGER, freely positioned) as a very thin, tall strake-like element placed to influence the underfloo...

- **Corner-entry platform control via legal compliance tailoring in suspension interfaces** (gpt-5.2) — suspension
  Engineer suspension member end-fittings (inboard clevises, upright inserts) with anisotropic laminate/elastomer layers that are stiff in wheel vertica...

- **Rear traction ‘torque shock absorber’ using the permitted MGU-K passive torque limiter** (gpt-5.2) — powertrain
  Implement the C5.18.4 in-line passive dissipative torque limitation device in the MGU-K mechanical link with a deliberately shaped engagement curve: a...

- **Radical cooling architecture: high-pressure micro-inlet sidepods feeding roof/engine-cover exits** (gpt-5.2) — cooling
  Adopt a split-core cooling layout with very small Sidepod Inlet apertures placed for highest local stagnation pressure, feeding narrow, high-velocity ...

- **Charge-air cooling rethink: ultra-short charge path with distributed engine-cover extraction** (gpt-5.2) — cooling
  Place the charge-air cooler (air-to-water or compact air-to-air within allowed materials rules) high and central, directly above/forward of the engine...

- **Wheel-bodywork internal ducting to tune tyre shoulder temperatures (swirl-managed drum)** (gpt-5.2) — other
  Develop a multi-path internal cooling duct system inside the Scooped Drum: one path targets brake disc/caliper, a second deliberately washes the rim b...

## Failure Analysis

**gpt-5.2:** {'compliance': 2, 'citation': 3}

## Human vs LLM Judge Agreement

**26 pairs reviewed** — 2 agreed (8%), 11 upgraded by human, 13 downgraded by human

| | Human: MATCH | Human: PARTIAL | Human: NO_MATCH |
|---|---|---|---|
| **LLM: MATCH** | 0 | 0 | 0 |
| **LLM: PARTIAL** | 11 | 2 | 13 |
| **LLM: NO_MATCH** | 0 | 0 | 0 |

### Disagreements (24)

- **IDEA-006** vs **REAL-003**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-005** vs **REAL-013**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-006** vs **REAL-002**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-006** vs **REAL-007**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-013** vs **REAL-002**: LLM=PARTIAL -> Human=MATCH (upgraded)
- **IDEA-006** vs **REAL-016**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-010** vs **REAL-013**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-009** vs **REAL-019**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-006** vs **REAL-008**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-010** vs **REAL-002**: LLM=PARTIAL -> Human=MATCH (upgraded)
- **IDEA-013** vs **REAL-012**: LLM=PARTIAL -> Human=MATCH (upgraded)
- **IDEA-009** vs **REAL-012**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-011** vs **REAL-009**: LLM=PARTIAL -> Human=MATCH (upgraded)
- **IDEA-013** vs **REAL-019**: LLM=PARTIAL -> Human=MATCH (upgraded)
- **IDEA-010** vs **REAL-009**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-010** vs **REAL-012**: LLM=PARTIAL -> Human=MATCH (upgraded)
- **IDEA-014** vs **REAL-003**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-004** vs **REAL-024**: LLM=PARTIAL -> Human=MATCH (upgraded)
- **IDEA-012** vs **REAL-022**: LLM=PARTIAL -> Human=MATCH (upgraded)
- **IDEA-009** vs **REAL-024**: LLM=PARTIAL -> Human=MATCH (upgraded)
- **IDEA-011** vs **REAL-013**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-003** vs **REAL-008**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-011** vs **REAL-024**: LLM=PARTIAL -> Human=MATCH (upgraded)
- **IDEA-004** vs **REAL-009**: LLM=PARTIAL -> Human=MATCH (upgraded)
