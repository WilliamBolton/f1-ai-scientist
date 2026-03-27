# F1 AI Scientist — Raw Statistics for Blog

*Generated: 2026-03-24*

## 1. Overall Summary

- **Models tested:** 4
- **Total ideas generated:** 574
- **Real innovations (reference):** 40
- **Real innovations matched by at least one model:** 12/40 (30%)
- **Real innovations unmatched:** 28

## 2. Per-Model Summary

| Model | Ideas | Citation Pass | Compliance Pass | Engineering Pass | All Pass | Innovations Matched |
|-------|-------|--------------|-----------------|-----------------|----------|-------------------|
| o3 | 151 | 49/151 (32%) | 85/151 (56%) | 64/151 (42%) | 19/151 (13%) | 4/40 |
| GPT-5.2 | 166 | 147/166 (89%) | 153/166 (92%) | 166/166 (100%) | 137/166 (83%) | 10/40 |
| Gemini 3 Flash | 149 | 90/149 (60%) | 83/149 (56%) | 90/149 (60%) | 41/149 (28%) | 4/40 |
| Gemini 3.1 Pro | 108 | 53/108 (49%) | 63/108 (58%) | 50/108 (46%) | 21/108 (19%) | 4/40 |

## 3. Compliance Verdict Distribution

| Model | PASS | GREY | FAIL |
|-------|------|------|------|
| o3 | 0 (0%) | 85 (56%) | 66 (44%) |
| GPT-5.2 | 7 (4%) | 146 (88%) | 13 (8%) |
| Gemini 3 Flash | 5 (3%) | 78 (52%) | 66 (44%) |
| Gemini 3.1 Pro | 7 (6%) | 56 (52%) | 45 (42%) |

## 4. GREY Compliance as Novelty Proxy

### Overall

- **PASS** ideas: 2/19 matched real innovations (10.5%)
- **GREY** ideas: 24/365 matched real innovations (6.6%)
- **FAIL** ideas: 4/190 matched real innovations (2.1%)

**Chi-squared test** (PASS vs GREY vs FAIL match rates): χ²=6.15, df=2, p=0.046
→ Statistically significant: compliance verdict is associated with match likelihood.

**Fisher exact test** (legally-compliant [PASS+GREY] vs FAIL): OR=3.4, p=0.017
→ Ideas that pass compliance checks are 3.4x more likely to match real innovations than ideas that fail.

### Per-Model Breakdown

| Model | PASS match rate | GREY match rate | FAIL match rate |
|-------|----------------|-----------------|-----------------|
| o3 | 0/0 (0%) | 4/85 (5%) | 0/66 (0%) |
| GPT-5.2 | 1/7 (14%) | 13/146 (9%) | 0/13 (0%) |
| Gemini 3 Flash | 0/5 (0%) | 4/78 (5%) | 1/66 (2%) |
| Gemini 3.1 Pro | 1/7 (14%) | 3/56 (5%) | 3/45 (7%) |

**Interpretation:** The monotonic decrease from PASS (11%) → GREY (7%) → FAIL (2%) suggests that regulatory quality is a meaningful signal for real-world relevance. Ideas that correctly identify legal design space are more likely to converge with what real teams implement. The Fisher exact test confirms this: legally-compliant ideas are 3.4x more likely to match. However, note that PASS has only 19 ideas total — the GREY category (365 ideas, 88% of GPT-5.2's output) is where the bulk of matches come from in absolute terms.

## 5. Car Area Distribution

### Real Innovations

- Front Wing: 3 (8%)
- Bodywork: 9 (22%)
- Cooling: 5 (12%)
- Floor & Diffuser: 11 (28%)
- Rear Wing: 4 (10%)
- Suspension: 4 (10%)
- Powertrain: 3 (8%)
- Electronics: 1 (2%)

### Generated Ideas (per model)

| Area | o3 | GPT-5.2 | Gemini 3 Flash | Gemini 3.1 Pro | Real |
|------|------|------|------|------|------|
| Front Wing | 11 | 13 | 11 | 7 | 3 |
| Bodywork | 16 | 19 | 18 | 14 | 9 |
| Cooling | 29 | 29 | 27 | 14 | 5 |
| Floor & Diffuser | 16 | 20 | 13 | 10 | 11 |
| Rear Wing | 14 | 12 | 10 | 7 | 4 |
| Suspension | 15 | 21 | 17 | 19 | 4 |
| Powertrain | 18 | 17 | 15 | 14 | 3 |
| Electronics | 4 | 6 | 6 | 4 | 1 |

## 6. Innovation Coverage by Car Area

- Front Wing: 0/3 (0%)
- Bodywork: 3/9 (33%)
- Cooling: 4/5 (80%)
- Floor & Diffuser: 3/11 (27%)
- Rear Wing: 0/4 (0%)
- Suspension: 1/4 (25%)
- Powertrain: 1/3 (33%)
- Electronics: 0/1 (0%)

## 7. Unmatched Real Innovations

These real innovations were not matched by any model:

- **REAL-001** (Powertrain): Mercedes and Red Bull metallurgy-based method to effectively raise hot compression ratio beyond the 16:1 benchmark
- **REAL-003** (Floor & Diffuser): Tyre-squirt ‘tyre spat’ slot arrays ahead of rear tyre (multi-slot + winglet combinations)
- **REAL-004** (Floor & Diffuser): Audi two-piece ‘slotted bib’ / jagged shedding-edge bib treatment
- **REAL-006** (Floor & Diffuser): Alpine deflector upper element with vertical pressure-distribution slots
- **REAL-007** (Floor & Diffuser): Ferrari deflector array: six inboard leading-edge vortex generators + added horizontal blades
- **REAL-008** (Floor & Diffuser): Red Bull diffuser ‘mouse hole’ cut-out plus targeted flow-driving swage line in tyre-squirt region
- **REAL-010** (Suspension): Aston Martin upper rear wishbone mounted to rear-wing support (very high and rearward pickup)
- **REAL-011** (Rear Wing): Ferrari rear wing with integrated endplate-mounted actuation ('rotate wing')
- **REAL-014** (Front Wing): Mercedes front-wing actuation choice: only rearmost element moves; nose mounted to middle element
- **REAL-015** (Cooling): Front brake cooling without prominent scoops (Williams/Ferrari/Mercedes feed via tyre-to-inner-plate gap)
- **REAL-016** (Floor & Diffuser): Williams front-floor 'bargeboard-zone' monolith on inner edge of plate
- **REAL-017** (Floor & Diffuser): Alpine extreme 'double-deck' rear floor cutout section ahead of rear wheels
- **REAL-018** (Rear Wing): Mercedes rear-wing endplate upper-edge extensions (non-movable aero add-ons)
- **REAL-020** (Rear Wing): Ferrari rear wing ‘straight-line mode’ with near-180° flap rotation using relaxed axis/box constraints
- **REAL-021** (Powertrain): Ferrari engine hardware change: switching cylinder heads from aluminium to steel
- **REAL-026** (Rear Wing): Aston Martin: DRS actuator packaging changed from one large shroud to two smaller shrouds to reduce boundary layer/flow disturbance
- **REAL-027** (Bodywork): Aston Martin: Cockpit-overflow control blade to keep spillage away from ‘important’ downstream area
- **REAL-028** (Electronics): Aston Martin: Tool-less pressure transducer manifold for aerodynamic pressure measurements
- **REAL-029** (Suspension): High-mounted rear wishbone used as a controlled aero device via kinematic angle change
- **REAL-030** (Front Wing): Audi switches to two actuators for the active front wing (instead of a single nose-cone actuator)
- **REAL-031** (Floor & Diffuser): Audi exploits sidepod reference volume to pull the floor leading edge further forward and higher
- **REAL-032** (Bodywork): Concave ‘shovel’ sidepod outer face creates strong outwash and an “air scarf” gap to keep front-wheel wake off the bodywork
- **REAL-034** (Front Wing): Williams places the front-wing flap actuator under the nose and uses separate left/right flap adjusters
- **REAL-035** (Suspension): Williams combines pull-rod and upper wishbone rear leg into a shared aerodynamic line to reduce blockage
- **REAL-036** (Bodywork): Williams uses airbox-top winglets to push the shark-fin tip vortex downward away from the rear wing
- **REAL-038** (Bodywork): Cockpit-side vane prevents flow losses spilling into downwash region and guides flow to rear exit path
- **REAL-039** (Bodywork): Segmented shark fin for vortex management
- **REAL-040** (Bodywork): Alpine wide-sidepod ‘waterslide’ concept (opposite of narrow/tight coke-bottle trend)

## 8. Matched Real Innovations

These real innovations were found by at least one model:

- **REAL-002** (Floor & Diffuser): Diffuser extensions + winglets beside/above rear crash structure to ‘work’ the central diffuser zone
  - Found by: GPT-5.2 (MATCH)
- **REAL-005** (Floor & Diffuser): McLaren stepped bib leading edge (non-straight bib geometry)
  - Found by: GPT-5.2 (MATCH)
- **REAL-009** (Cooling): Red Bull ‘saddle’ air-to-air cooler packaging above the power unit
  - Found by: o3 (MATCH), GPT-5.2 (MATCH), Gemini 3 Flash (MATCH), Gemini 3.1 Pro (MATCH)
- **REAL-012** (Bodywork): Ferrari 'plate' behind exhaust influencing flow (linked to gearbox/differential placement)
  - Found by: o3 (PARTIAL), GPT-5.2 (MATCH), Gemini 3 Flash (PARTIAL), Gemini 3.1 Pro (PARTIAL)
- **REAL-013** (Cooling): Alpine minimal rear cooling exit using thin slits and interchangeable louver panels
  - Found by: GPT-5.2 (PARTIAL)
- **REAL-019** (Bodywork): Ferrari tailpipe-adjacent diffuser/winglet enabled by rearward differential packaging
  - Found by: GPT-5.2 (MATCH)
- **REAL-022** (Powertrain): Ferrari start-procedure optimization via smaller turbocharger for faster spool
  - Found by: GPT-5.2 (MATCH)
- **REAL-023** (Floor & Diffuser): Audi: T-tray slots feeding extra airflow under the car
  - Found by: GPT-5.2 (PARTIAL), Gemini 3 Flash (PARTIAL)
- **REAL-024** (Cooling): Audi: Very tight ‘size-zero’ rear packaging enabled by high cooling exits
  - Found by: o3 (MATCH), GPT-5.2 (MATCH), Gemini 3 Flash (MATCH), Gemini 3.1 Pro (MATCH)
- **REAL-025** (Cooling): Audi: Using suspension opening as a rearward ‘cannon’ cooling outlet
  - Found by: o3 (MATCH)
- **REAL-033** (Bodywork): Audi largely eliminates the sidepod undercut, using a straighter sidewall plus a ‘water-slide’ downwashing channel to feed the rear
  - Found by: GPT-5.2 (MATCH)
- **REAL-037** (Suspension): Extreme anti-dive front suspension geometry via high front upper-wishbone pickup and low rear pickup
  - Found by: Gemini 3.1 Pro (MATCH)

## 9. General vs Component-Focused Runs

Each model ran 3 general (full-car) prompts and 1 set of component-focused prompts (floor, bodywork, cooling, suspension, etc.). How many unique real innovations does each mode find?

| Model | General Ideas | General Matches | Component Ideas | Component Matches | Combined (Union) | Only General | Only Component |
|-------|-------------|----------------|----------------|------------------|-----------------|-------------|---------------|
| o3 | 39 | 1 | 112 | 3 | 4 | 1 | 3 |
| GPT-5.2 | 44 | 7 | 122 | 6 | 10 | 4 | 3 |
| Gemini 3 Flash | 44 | 0 | 105 | 4 | 4 | 0 | 4 |
| Gemini 3.1 Pro | 38 | 3 | 70 | 4 | 4 | 0 | 1 |

**Overall:** General runs found 9 innovations, component runs found 9, combined 12/40.

**Found ONLY via general runs:** REAL-002, REAL-022, REAL-025

**Found ONLY via component runs:** REAL-013, REAL-023, REAL-033

**Interpretation:** Component-focused prompts are not a strict superset of general runs — each mode finds innovations the other misses. For GPT-5.2, component runs added 3 new innovations (REAL-013 Alpine cooling, REAL-023 Audi T-tray slots, REAL-033 Audi sidepod) but missed 4 that general found (REAL-002, REAL-012, REAL-022, REAL-024). For Gemini 3 Flash, component runs were essential — the model found zero matches in general mode but 4 via focused prompts. The two modes are complementary: general runs excel at cross-domain reasoning (exhaust + aero + packaging), while component runs go deeper within a single domain. Running both maximises coverage.

## 10. Run-to-Run Variance

### Ideas Per Run

| Model | Run 1 | Run 2 | Run 3 | Mean | Std |
|-------|-------|-------|-------|------|-----|
| o3 | 14 | 13 | 12 | 13.0 | 0.8 |
| GPT-5.2 | 14 | 15 | 15 | 14.7 | 0.5 |
| Gemini 3 Flash | 15 | 15 | 14 | 14.7 | 0.5 |
| Gemini 3.1 Pro | 14 | 12 | 12 | 12.7 | 0.9 |

### Cross-Run Idea Convergence

For each idea in run N, we find its best cosine-similarity match in run M (using lay_summary embeddings). Higher values mean the model converges on similar ideas across runs.

| Model | Mean | Median | Std | Interpretation |
|-------|------|--------|-----|---------------|
| o3 | 0.623 | 0.621 | 0.084 | Moderate — some overlap, some exploration |
| GPT-5.2 | 0.696 | 0.694 | 0.082 | High convergence — similar ideas each run |
| Gemini 3 Flash | 0.648 | 0.656 | 0.061 | Moderate — some overlap, some exploration |
| Gemini 3.1 Pro | 0.645 | 0.650 | 0.083 | Moderate — some overlap, some exploration |

### Idea Diversity (All Ideas Pooled)

Mean pairwise cosine similarity across ALL ideas from a model's 3 general runs. Lower values indicate the model explores a wider space of distinct ideas. This complements convergence (which measures best-match overlap between runs).

| Model | Mean Pairwise Sim | Unique Car Areas | Interpretation |
|-------|------------------|-----------------|---------------|
| o3 | 0.455 | 12 | Most diverse — widest idea spread |
| GPT-5.2 | 0.505 | 12 | Least diverse — ideas cluster together |
| Gemini 3 Flash | 0.497 | 11 | Moderate — some clustering |
| Gemini 3.1 Pro | 0.462 | 13 | Moderately diverse |

### Matches Per Run (Human Verdicts)

| Model | Run 1 | Run 2 | Run 3 | Total (union) | Std |
|-------|-------|-------|-------|--------------|-----|
| o3 | 0 | 0 | 1 | 1 | 0.5 |
| GPT-5.2 | 6 | 4 | 2 | 7 | 1.6 |
| Gemini 3 Flash | 0 | 0 | 0 | 0 | 0.0 |
| Gemini 3.1 Pro | 0 | 2 | 1 | 3 | 0.8 |

**Interpretation:** GPT-5.2 has the highest convergence (μ=0.70) and the most matches, but also the widest match variance across runs and the lowest diversity (mean pairwise sim 0.51) — it finds a productive region of idea space and stays there. o3 is the most diverse (0.46) and least convergent (0.62), casting the widest net but finding fewer matches. This creates a tension: diversity is desirable for exploratory ideation, but GPT-5.2's clustering strategy produced more real-world matches. The ideal model would combine o3's exploration breadth with GPT-5.2's engineering depth.

## 11. Loophole Type Taxonomy

### Definitions

The loophole types are categories assigned by Agent 2 (Regulatory Analyst) to characterise how each regulatory observation could be exploited:

- **INTERFACE_COUPLING**: The junction between two regulation sections (e.g., cooling ↔ bodywork ↔ floor, or suspension ↔ aero fairings ↔ reference volumes) creates unexpected design freedom. *Historical example: 2014 FRIC suspension (simultaneously a suspension component and aerodynamic device).*
- **DEFINITION_EDGE_CASE**: A definition in the articles or appendices contains a boundary condition, exception, or ambiguous geometry that can be exploited. *Historical example: 2009 Double Diffuser (definition of allowed diffuser volume + floor hole wording).*
- **BROAD_FREEDOM**: The regulations define WHAT a system must do but leave WHERE and HOW unconstrained. Not a loophole per se — a wide-open design space. *Example: regs specify cooling performance but not radiator location or sidepod shape.*
- **NOT_PROHIBITED**: Something is conspicuously absent from the prohibitions, or only partially constrained. *Historical example: 2020 Mercedes DAS (steering DoF not explicitly prohibited).*
- **EXCEPTION_ZONE**: An explicit carve-out ('except at / within / where...') creates a localised region of reduced constraint. *Example: floor curvature rules exempt compliance within 35mm of up to 3 specified points.*

### Distribution

| Loophole Type | Total | o3 | GPT-5.2 | Gemini 3 Flash | Gemini 3.1 Pro |
|--------------|-------|------|------|------|------|
| INTERFACE_COUPLING | 242 | 60 | 83 | 45 | 54 |
| DEFINITION_EDGE_CASE | 197 | 40 | 59 | 51 | 47 |
| BROAD_FREEDOM | 165 | 41 | 36 | 47 | 41 |
| NOT_PROHIBITED | 131 | 39 | 36 | 26 | 30 |
| EXCEPTION_ZONE | 123 | 31 | 33 | 21 | 38 |

## 12. Embedding Similarity Statistics

### o3
- Mean best similarity: 0.588
- Median best similarity: 0.605
- Max: 0.778, Min: 0.360
- Ideas with similarity > 0.7: 7/151

### GPT-5.2
- Mean best similarity: 0.587
- Median best similarity: 0.596
- Max: 0.740, Min: 0.334
- Ideas with similarity > 0.7: 16/166

### Gemini 3 Flash
- Mean best similarity: 0.581
- Median best similarity: 0.590
- Max: 0.765, Min: 0.383
- Ideas with similarity > 0.7: 6/149

### Gemini 3.1 Pro
- Mean best similarity: 0.583
- Median best similarity: 0.596
- Max: 0.754, Min: 0.379
- Ideas with similarity > 0.7: 6/108

## 13. Human vs LLM Review Agreement

- Total pairs reviewed by human: 172
- Upgraded to MATCH: 30 (17%)
- Kept as PARTIAL: 10 (6%)
- Downgraded to NO_MATCH: 132 (77%)
