# F1 2026 Regulation Loophole Analysis — Results Summary

## Model Comparison

| Model | Ideas | Citation (P/Pt/F) | Compliance (P/G/F) | Engineering | All Pass | Match | Partial | Avg Sim |
|-------|-------|-------------------|-------------------|-------------|----------|-------|---------|---------|
| gemini-3-flash-preview | 105 | 31/36/38 | 4/58/43 | 61% | 31 (30%) | 3 | 2 | 0.585 |

## Headline Findings: Ideas That Matched Real Innovations

### MATCH: Vertical-Stack 'Dolphin' Cooling Architecture (gemini-3-flash-preview) (2 matched innovations)
- **Idea ID:** IDEA-004
- **Car Area:** cooling
- **Performance Mechanism:** Moving the radiators to a central vertical stack allows for the most extreme 'wasp-waist' sidepod geometry possible in 2026. This clears a massive path for high-energy airflow to reach the rear beam w

  1. **MATCH** vs REAL-024 — Audi: Very tight ‘size-zero’ rear packaging enabled by high cooling exits (sim: 0.609)
     Both concepts use cooling layout/exits to enable an extreme narrow rear/side bodywork ('size-zero'/wasp-waist) by moving cooling discharge to higher exits, improving airflow to the diffuser/rear aero. However, the AI concept’s key novelty is a central, longitudinal vertical radiator stack fed by a h
  2. **MATCH** vs REAL-009 — Red Bull ‘saddle’ air-to-air cooler packaging above the power unit (sim: 0.582)
     Both concepts relocate significant cooling hardware away from the conventional sidepod heat-exchanger layout to free up the sidepod/undercut region for aerodynamic benefit. However, the AI proposes a central, upright vertical radiator stack behind the cockpit with a spine exhaust, eliminating sidepo

### MATCH: V-Hull Centerline Cooling Stack (gemini-3-flash-preview) (2 matched innovations)
- **Idea ID:** IDEA-008
- **Car Area:** aero_bodywork
- **Performance Mechanism:** By moving cooling to the centerline, the frontal area of the sidepods is reduced by 70%. This massively reduces total vehicle drag. Furthermore, the heat exchangers are mounted at a diagonal (per C7.4

  1. **MATCH** vs REAL-024 — Audi: Very tight ‘size-zero’ rear packaging enabled by high cooling exits (sim: 0.577)
     Both concepts are about aggressive packaging enabled by how/where cooling flow is routed, with the goal of shrinking external bodywork cross-section (especially rear/coke-bottle) to improve airflow and reduce drag. However, the AI concept’s defining novelty is relocating all major heat exchangers to
  2. **MATCH** vs REAL-009 — Red Bull ‘saddle’ air-to-air cooler packaging above the power unit (sim: 0.575)
     Both concepts move significant cooling hardware away from traditional sidepod locations toward the top/centerline region under/within the engine cover, with the intent of freeing up sidepod volume and improving rear-bodywork flow. However, the AI concept is much more radical and specific (all primar

### MATCH: Vertical-Stack 'Wasp-Waist' Architecture (gemini-3-flash-preview)
- **Idea ID:** IDEA-004
- **Car Area:** cooling
- **Performance Mechanism:** By clearing the volume at the rear of the car, we allow the bodywork to taper much more aggressively towards the center line. This 'ultra-waist' design significantly increases the efficiency of the re

  - **MATCH** vs REAL-024 — Audi: Very tight ‘size-zero’ rear packaging enabled by high cooling exits (sim: 0.586)
     Both concepts target an aggressive rear "coke-bottle/size-zero" taper by reorganizing cooling/packaging to clear volume and reduce blockage around the gearbox area, improving airflow to the diffuser/rear wing region. However, the AI concept’s specific mechanisms (vertical tower Energy Store behind t

### PARTIAL: Auxiliary Aperture Leading-Edge Re-energizer (gemini-3-flash-preview)
- **Idea ID:** IDEA-F1-2026-006
- **Car Area:** aero_floor
- **Performance Mechanism:** This 'blown' leading edge injects high-total-pressure air into the floor's boundary layer at its most critical point of formation. By re-energizing the boundary layer early, we delay the onset of turb

  - **PARTIAL** vs REAL-023 — Audi: T-tray slots feeding extra airflow under the car (sim: 0.650)
     Both concepts use openings/slots in the forward floor/T-tray region to deliberately route additional airflow into the underfloor inlet area to improve floor performance. However, the AI concept is more specific: it treats the allowed 1500mm² auxiliary aperture as a high-pressure scoop and then ducts

### PARTIAL: The 'Exhaust Plug' Pylon (gemini-3-flash-preview)
- **Idea ID:** IDEA-002
- **Car Area:** aero_rear_wing
- **Performance Mechanism:** The 'plug' geometry uses the high-energy exhaust efflux to create a Coanda effect, pulling the exhaust gas outward and upward toward the underside of the beam wing. This re-energizes the beam wing's b

  - **PARTIAL** vs REAL-012 — Ferrari 'plate' behind exhaust influencing flow (linked to gearbox/differential placement) (sim: 0.592)
     Both concepts involve adding a structural/aero element in the immediate exhaust region to intentionally influence the exhaust/breather plume direction upward and use that energized flow to benefit rear aero. However, the AI concept is a very specific “plug” inside the exhaust exit integrated into th

## Grey Area Ideas (Most Interesting)

- **SIS-Anchored Leading Edge Fins** (gemini-3-flash-preview) — aero_bodywork
  Exploiting the Side Impact Structure (SIS) radius carve-out to mount sharp-edged aerodynamic fins. These 10mm-radius fins are integrated into the side...

- **Integrated Radiator-Duct Floor** (gemini-3-flash-preview) — cooling
  Instead of mounting a radiator inside a carbon duct, the radiator core itself is designed as the structural floor of the internal sidepod channel. Thi...

- **Lateral-Flux RSU-IB Pressure Relief** (gemini-3-flash-preview) — aero_bodywork
  Utilizing the Rear Suspension Upper Inboard (RSU IB) aperture (C3.16.15) as a strategic pressure-relief zone. Internal vanes within the engine cover d...

- **Nose-Integrated Driver Cooling 'S-Duct'** (gemini-3-flash-preview) — aero_bodywork
  Exploiting the 1000mm² aperture enlargement for driver cooling to create a high-performance 'S-duct' in the nose. We place the driver cooling heat exc...

- **Fluidic Oscillator Wake Energizers** (gemini-3-flash-preview) — cooling
  Within the Engine Cover Louvre Cooling Aperture (C3.16.11), we install a series of fixed, non-moving fluidic oscillator geometries. These are internal...

- **Aero-Profiled Secondary Cooling Matrix** (gemini-3-flash-preview) — cooling
  The secondary heat exchangers (for ERS and Gearbox cooling) are designed with a radical internal geometry. Instead of standard round or oval tubes, th...

- **Trans-Gearbox Central Cooling Chimney** (gemini-3-flash-preview) — cooling
  We utilize the C9.4 gearbox translation allowance to move the entire driveline and gearbox case rearward by 30mm. This opens a dedicated vertical volu...

- **Slip-Sensor 'Vortex Bib' Fairing** (gemini-3-flash-preview) — aero_floor
  The mandatory slip sensor mounted under the forward chassis (C3.13.5) is fitted with an aerodynamically optimized fairing. While the fairing must form...

- **Concentric Hollow-Shaft MGU-K Architecture** (gemini-3-flash-preview) — energy_recovery
  A radical departure from the offset-gear MGU-K. The MGU-K is designed with a large-diameter hollow rotor. The ICE crankshaft passes directly through t...

- **Immersion-Cooled ESME with Structural Heat-Pipe Spines** (gemini-3-flash-preview) — cooling
  The Energy Store (ES) cells are fully submerged in a dielectric fluid (3M Novec or similar). Instead of internal radiators, the ES Main Enclosure (ESM...

## Failure Analysis

**gemini-3-flash-preview:** {'citation': 38, 'compliance': 43, 'engineering': 41}

## Human vs LLM Judge Agreement

**30 pairs reviewed** — 2 agreed (7%), 5 upgraded by human, 23 downgraded by human

| | Human: MATCH | Human: PARTIAL | Human: NO_MATCH |
|---|---|---|---|
| **LLM: MATCH** | 0 | 0 | 0 |
| **LLM: PARTIAL** | 5 | 2 | 23 |
| **LLM: NO_MATCH** | 0 | 0 | 0 |

### Disagreements (28)

- **IDEA-F1-2026-001** vs **REAL-007**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-004** vs **REAL-019**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-001** vs **REAL-024**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-007** vs **REAL-018**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-005** vs **REAL-001**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-F1-2026-006** vs **REAL-007**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-009** vs **REAL-025**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-F1-2026-006** vs **REAL-004**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-001** vs **REAL-009**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-007** vs **REAL-003**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-004** vs **REAL-024**: LLM=PARTIAL -> Human=MATCH (upgraded)
- **IDEA-009** vs **REAL-024**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-005** vs **REAL-021**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-002** vs **REAL-019**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-004** vs **REAL-024**: LLM=PARTIAL -> Human=MATCH (upgraded)
- **IDEA-009** vs **REAL-004**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-004** vs **REAL-009**: LLM=PARTIAL -> Human=MATCH (upgraded)
- **IDEA-008** vs **REAL-024**: LLM=PARTIAL -> Human=MATCH (upgraded)
- **IDEA-008** vs **REAL-009**: LLM=PARTIAL -> Human=MATCH (upgraded)
- **IDEA-F1-2026-008** vs **REAL-016**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-006** vs **REAL-027**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-009** vs **REAL-005**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-F1-2026-008** vs **REAL-007**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-005** vs **REAL-029**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-002** vs **REAL-029**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-002** vs **REAL-027**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-003** vs **REAL-030**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-003** vs **REAL-034**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
