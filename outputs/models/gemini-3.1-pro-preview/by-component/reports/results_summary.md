# F1 2026 Regulation Loophole Analysis — Results Summary

## Model Comparison

| Model | Ideas | Citation (P/Pt/F) | Compliance (P/G/F) | Engineering | All Pass | Match | Partial | Avg Sim |
|-------|-------|-------------------|-------------------|-------------|----------|-------|---------|---------|
| gemini-3.1-pro-preview | 70 | 11/22/37 | 6/39/25 | 47% | 17 (24%) | 4 | 1 | 0.586 |

## Headline Findings: Ideas That Matched Real Innovations

### MATCH: Flush-Mounted V-Radiator Architecture (gemini-3.1-pro-preview) (2 matched innovations)
- **Idea ID:** IDEA-001
- **Car Area:** cooling
- **Performance Mechanism:** Radically shrinks the lower sidepod undercut to the absolute structural limits of the crash structures. This opens up massive, unobstructed volume for underbody airflow expansion, drastically increasi

  1. **MATCH** vs REAL-009 — Red Bull ‘saddle’ air-to-air cooler packaging above the power unit (sim: 0.659)
     Both describe moving cooling hardware up high and centrally above the power unit to free up sidepod volume/undercut for aero benefits. However, the AI concept is specifically a V-shaped, flush-mounted radiator matrix forming the external engine-cover/louvre surface, whereas the real item is a saddle
  2. **MATCH** vs REAL-024 — Audi: Very tight ‘size-zero’ rear packaging enabled by high cooling exits (sim: 0.625)
     Both concepts revolve around moving cooling flow/exits higher in the car to enable a much tighter lower sidepod/coke-bottle region, improving underbody/rear flow quality. However, the AI concept is specifically a flush-mounted, V-shaped radiator architecture where the heat exchanger matrix becomes t

### MATCH: Longitudinal Spine-Mounted Primary Heat Exchangers (gemini-3.1-pro-preview) (2 matched innovations)
- **Idea ID:** IDEA-008
- **Car Area:** cooling
- **Performance Mechanism:** Relocating the massive radiator cores frees up unprecedented volume in the lower sidepods. This allows for an extreme high-waisted double-floor undercut, channeling a massive, undisturbed tunnel of hi

  1. **MATCH** vs REAL-024 — Audi: Very tight ‘size-zero’ rear packaging enabled by high cooling exits (sim: 0.637)
     Both concepts are in the cooling/packaging space and hinge on moving cooling discharge to high exits to enable very tight lower rear bodywork and improved airflow to the diffuser/rear aero. However, the AI concept specifically relocates the primary radiator cores to a longitudinal spine above the en
  2. **MATCH** vs REAL-009 — Red Bull ‘saddle’ air-to-air cooler packaging above the power unit (sim: 0.613)
     Both describe moving a major heat-exchanger element from the sidepods to a position above the power unit under the engine cover to free up sidepod volume/shape. However, the AI concept relocates the primary ICE+ERS radiators into a longitudinal spine and vents through a specific aperture, whereas th

### MATCH: Inverted-T Horizontal Primary Radiator Cascade (gemini-3.1-pro-preview)
- **Idea ID:** IDEA-001
- **Car Area:** aero_bodywork
- **Performance Mechanism:** By relocating the bulk of the cooling volume to the high-shoulder region, we can sculpt an exceptionally deep and aggressive sidepod undercut. This massive lower channel drastically increases the mass

  - **MATCH** vs REAL-024 — Audi: Very tight ‘size-zero’ rear packaging enabled by high cooling exits (sim: 0.639)
     Both ideas hinge on relocating cooling hardware/flow so that the cooling discharge exits higher up on the bodywork, which in turn frees up lower bodywork volume to create a more aggressive undercut/coke-bottle pinch and improve airflow to the floor/diffuser region. However, the AI concept is more sp

### MATCH: Extreme Mechanical Anti-Dive/Anti-Squat Platform Lock (gemini-3.1-pro-preview)
- **Idea ID:** IDEA-001
- **Car Area:** suspension
- **Performance Mechanism:** Under severe braking, the mechanical reaction forces physically prop up the chassis, entirely preventing the front from diving and the rear from lifting without requiring overly stiff heave springs. T

  - **MATCH** vs REAL-037 — Extreme anti-dive front suspension geometry via high front upper-wishbone pickup and low rear pickup (sim: 0.568)
     Both describe an unusually aggressive mechanical anti-dive suspension geometry achieved by extreme vertical separation/angling of wishbone pickup points to resist front-end compression under braking and stabilize the aero platform. However, the AI concept goes beyond the listed real innovation by cl

### PARTIAL: Exhaust-Coupled Thermal Expansion Pylon (gemini-3.1-pro-preview)
- **Idea ID:** IDEA-001
- **Car Area:** aero_rear_wing
- **Performance Mechanism:** By placing an internal volume within the exhaust tailpipe, we create a nozzle effect that accelerates the exhaust gas velocity. This higher-energy exhaust plume is then directed perfectly upward to bl

  - **PARTIAL** vs REAL-012 — Ferrari 'plate' behind exhaust influencing flow (linked to gearbox/differential placement) (sim: 0.594)
     Both ideas target manipulating the exhaust-adjacent flow to encourage an upward-directed plume that could benefit rear aero. However, the AI concept specifically places an internal pylon/stator/nozzle-like structure inside the tailpipe volume to accelerate and aim exhaust to blow the rear wing under

## Grey Area Ideas (Most Interesting)

- **Inverted-T Horizontal Primary Radiator Cascade** (gemini-3.1-pro-preview) — aero_bodywork
  A radical repackaging of the sidepod where the primary heat exchangers are mounted nearly horizontally at the absolute upper limit of the sidepod volu...

- **Exhaust-Aligned Undercut Engine Cover** (gemini-3.1-pro-preview) — aero_bodywork
  The rear trailing edge of the engine cover features a highly aggressive undercut strictly localized above the Z=350 height plane. This geometry violen...

- **Suspension-Blended Forward Sidepod Inlets** (gemini-3.1-pro-preview) — aero_bodywork
  The inboard section of the front suspension wishbone fairings is heavily cambered and twisted to physically merge into the leading edge of the sidepod...

- **Centerline Chimney Beam Wing Feeder** (gemini-3.1-pro-preview) — aero_bodywork
  A highly localized, vertically oriented cooling chimney located on the absolute spine of the engine cover. It features specifically angled internal lo...

- **Structural Internal Aero Secondary Heat Exchangers** (gemini-3.1-pro-preview) — cooling
  We replace standard secondary radiators with deep, multi-element metallic structures that function primarily as internal aerodynamic flow conditioners...

- **Ejector-Pump Exhaust Cooling Exits** (gemini-3.1-pro-preview) — cooling
  Utilise the dual-aperture allowance within the EC Rocket volume to design a concentric, dual-plume exit. The central aperture ejects the primary high-...

- **Suspension-Blown Diffuser via RSU IB Apertures** (gemini-3.1-pro-preview) — aero_bodywork
  Maximize the 12,000mm2 RSU IB suspension articulation apertures to their absolute legal limit. Route a portion of the hot internal PU cooling air out ...

- **Waterfall Sidepod Inlets for Front Tyre Wake Ingestion** (gemini-3.1-pro-preview) — internal_flow
  Relocate the primary Sidepod Inlet aperture to the top-inboard surface of the sidepod ('waterfall' configuration) rather than a forward-facing intake....

- **Structural Cell-Tab Matrix Battery Architecture** (gemini-3.1-pro-preview) — energy_recovery
  Rather than placing standard battery cells inside a heavy, load-bearing carbon composite box, we redesign the internal pack architecture to use ultra-...

- **Switched Dielectric Thermal Capacitor Cooling** (gemini-3.1-pro-preview) — cooling
  We submerge the MGU-K stator and Power Electronics in an oversized volume of dielectric cooling fluid. The electrically driven ERS coolant pump is map...

## Failure Analysis

**gemini-3.1-pro-preview:** {'citation': 37, 'engineering': 37, 'compliance': 25}

## Human vs LLM Judge Agreement

**24 pairs reviewed** — 1 agreed (4%), 6 upgraded by human, 17 downgraded by human

| | Human: MATCH | Human: PARTIAL | Human: NO_MATCH |
|---|---|---|---|
| **LLM: MATCH** | 0 | 0 | 0 |
| **LLM: PARTIAL** | 6 | 1 | 17 |
| **LLM: NO_MATCH** | 0 | 0 | 0 |

### Disagreements (23)

- **IDEA-004** vs **REAL-003**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-004** vs **REAL-007**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-004** vs **REAL-003**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-003** vs **REAL-033**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-004** vs **REAL-004**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-001** vs **REAL-009**: LLM=PARTIAL -> Human=MATCH (upgraded)
- **IDEA-001** vs **REAL-024**: LLM=PARTIAL -> Human=MATCH (upgraded)
- **IDEA-007** vs **REAL-003**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-008** vs **REAL-024**: LLM=PARTIAL -> Human=MATCH (upgraded)
- **IDEA-002** vs **REAL-003**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-001** vs **REAL-009**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-001** vs **REAL-024**: LLM=PARTIAL -> Human=MATCH (upgraded)
- **IDEA-002** vs **REAL-008**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-008** vs **REAL-009**: LLM=PARTIAL -> Human=MATCH (upgraded)
- **IDEA-001** vs **REAL-019**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-004** vs **REAL-012**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-004** vs **REAL-006**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-006** vs **REAL-012**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-007** vs **REAL-007**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-004** vs **REAL-019**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-001** vs **REAL-037**: LLM=PARTIAL -> Human=MATCH (upgraded)
- **IDEA-007** vs **REAL-005**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-008** vs **REAL-003**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
