# F1 2026 Regulation Loophole Analysis — Results Summary

## Model Comparison

| Model | Ideas | Citation (P/Pt/F) | Compliance (P/G/F) | Engineering | All Pass | Match | Partial | Avg Sim |
|-------|-------|-------------------|-------------------|-------------|----------|-------|---------|---------|
| gemini-3.1-pro-preview | 38 | 8/12/18 | 1/17/20 | 45% | 4 (11%) | 2 | 0 | 0.587 |

## Headline Findings: Ideas That Matched Real Innovations

### MATCH: Saddle-Mounted CAC with Longitudinal Teardrop Sidepods (gemini-3.1-pro-preview) (2 matched innovations)
- **Idea ID:** IDEA-001
- **Car Area:** cooling
- **Performance Mechanism:** By completely emptying the front transverse section of the sidepod, the chassis frontal area is drastically narrowed. This creates a massive aerodynamic undercut, exposing the maximum allowed RV-FLOOR

  1. **MATCH** vs REAL-024 — Audi: Very tight ‘size-zero’ rear packaging enabled by high cooling exits (sim: 0.616)
     Both concepts are about cooling packaging changes enabling very narrow bodywork around the gearbox/"size-zero" rear shape. The AI concept achieves this by relocating the charge air cooler to a saddle over the gearbox and moving other heat exchangers to free up the sidepod volume; Audi’s real innovat
  2. **MATCH** vs REAL-009 — Red Bull ‘saddle’ air-to-air cooler packaging above the power unit (sim: 0.607)
     Both describe relocating the charge-air cooling hardware to a saddle-mounted, above-power-unit position rather than in the sidepods, with the intent/benefit of freeing up sidepod volume and changing sidepod inlet/outlet and rear-bodywork airflow management.

### MATCH: Pitch-Coupled Ground Effect Kinematics (gemini-3.1-pro-preview)
- **Idea ID:** IDEA-004
- **Car Area:** suspension
- **Performance Mechanism:** Dropping the front ride height exactly at corner entry seals the front floor and front wing into deep ground effect, massively increasing front downforce when the driver needs turn-in grip the most. O

  - **MATCH** vs REAL-037 — Extreme anti-dive front suspension geometry via high front upper-wishbone pickup and low rear pickup (sim: 0.610)
     Both describe an extreme anti-dive front suspension geometry achieved via unusual wishbone pickup point heights to strongly influence braking-induced chassis motion. However, the AI concept’s key novelty is using >100% anti-dive/non-orthogonal geometry to deliberately convert braking/regen loads int

## Grey Area Ideas (Most Interesting)

- **Thermal-vectoring asymmetric brake cooling ducts** (gemini-3.1-pro-preview) — other
  The internal brake cooling ducts are physically asymmetrical left-to-right on the front axle. For example, at a clock-wise circuit with heavy right-ha...

- **Wastegate-driven engine cover ejector pump** (gemini-3.1-pro-preview) — cooling
  The wastegate exhaust tailpipe is physically packaged directly adjacent to the 'EC Rocket' rear engine cover aperture. We map the wastegate to pulse o...

- **Saddle-Mounted CAC with Longitudinal Teardrop Sidepods** (gemini-3.1-pro-preview) — cooling
  A radical repackaging of the primary heat exchangers. The charge air cooler (CAC) is relocated from the sidepods to a 'saddle' mount over the gearbox,...

- **Co-Located Exhaust and Breather Rear Upwash Array** (gemini-3.1-pro-preview) — powertrain
  Routing the ICE single tailpipe and the PU breather exit tube to the absolute spatial limits of the allowed C5.1.10 coordinate box, angling them aggre...

- **Non-Linear Cam-Track FW Active Aero Actuator** (gemini-3.1-pro-preview) — aero_front_wing
  A physical cam-track linkage within the front wing adjuster mechanism. When commanded to switch modes, the cam forces the flap to physically dwell at ...

- **Monoalcohol Sub-Cooling Fuel Formulation** (gemini-3.1-pro-preview) — powertrain
  Formulating the allowable 1.0% non-sustainable fuel additive package exclusively from paraffinic monoalcohols chosen specifically for their extreme la...

- **Internal EC Rocket Aero Bypass Ducts** (gemini-3.1-pro-preview) — aero_bodywork
  Hollow, smooth-bore carbon ducts that capture high-pressure clean air from the front sidepod inlets, bypass the primary heat exchangers entirely, and ...

- **Fuel Collector Piston Tuned Mass Damper (TMD)** (gemini-3.1-pro-preview) — other
  Integrating a tuned hydraulic accumulator and specific fluid-restriction valving into the lift-pump circuit that actuates the internal pressurisation ...

- **Saddle-Mounted CAC via Engine Cover 'Bazooka' Ducts** (gemini-3.1-pro-preview) — cooling
  We relocate the Charge Air Cooler (CAC) from the sidepods to a 'saddle' position straddling the upper ICE/chassis spine. To feed it without a massive ...

- **Regen-Vectoring Active Mechanical Differential** (gemini-3.1-pro-preview) — transmission
  We implement aggressively controlled active mechanical locking clutch packs in the rear differential. Under heavy 350kW trail-braking, the unloaded in...

## Failure Analysis

**gemini-3.1-pro-preview:** {'compliance': 20, 'engineering': 21, 'citation': 18}

## Human vs LLM Judge Agreement

**9 pairs reviewed** — 1 agreed (11%), 2 upgraded by human, 6 downgraded by human

| | Human: MATCH | Human: PARTIAL | Human: NO_MATCH |
|---|---|---|---|
| **LLM: MATCH** | 1 | 0 | 0 |
| **LLM: PARTIAL** | 2 | 0 | 6 |
| **LLM: NO_MATCH** | 0 | 0 | 0 |

### Disagreements (8)

- **IDEA-009** vs **REAL-003**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-009** vs **REAL-008**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-001** vs **REAL-024**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-012** vs **REAL-003**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-005** vs **REAL-024**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-001** vs **REAL-024**: LLM=PARTIAL -> Human=MATCH (upgraded)
- **IDEA-009** vs **REAL-017**: LLM=PARTIAL -> Human=NO_MATCH (downgraded)
- **IDEA-004** vs **REAL-037**: LLM=PARTIAL -> Human=MATCH (upgraded)
