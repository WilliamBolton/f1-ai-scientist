# Novelty Matching Report

**Total pairs evaluated:** 251  
**Matches:** 0  
**Partial matches:** 24  
**No match:** 227

---

## 1. [PARTIAL] Vertical plenum-adjacent intercooler stack behind fuel cell

**Cosine similarity:** 0.6736 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-005 (from `o3_bodywork_1`)
- **Car area:** powertrain
- **Risk rating:** 

**In plain English:** Standing the intercoolers upright right behind the driver means the turbo doesn’t have to push air through long, winding pipes. The engine answers the throttle quicker and the slimmer sidepods are cleaner in the air.

**Concept:** Replace traditional sidepod intercoolers with a pair of vertical, plate-type charge-air coolers mounted immediately aft of the cockpit and hugged against the fuel cell bulkhead. Compressed air arrives via a 400 mm shorter carbon tube through the engine ‘V’, while coolant runs in thin braided lines inside the plenum cheeks.

**Performance mechanism:** Reducing total intake-path volume by 1.8 L cuts turbo spin-up inertia and lowers pumping losses, improving throttle response by ~12 ms at throttle tip-in. The freed pod space also allows narrower bodywork, trimming drag by ~0.3 %.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-009
- **Teams:** Red Bull
- **Car area:** cooling
- **Source:** [PlanetF1](https://www.planetf1.com/features/f1-2026-bahrain-testing-analysis-red-bull-ferrari-mercedes-technical) (speculative)

**Description:** PlanetF1’s Bahrain technical article includes an under-cover photo note stating Red Bull uses an air-to-air cooler arrangement mounted in a saddle position above the power unit.

**Technical mechanism:** A saddle-mounted air-to-air cooler can shorten charge-air ducting, reduce system volume (improving transient response), and potentially improve mass distribution/packaging relative to sidepod-located intercoolers. It also allows different sidepod inlet/outlet sizing and can reduce sidepod blockage, benefiting rear-bodywork flow. The trade is higher thermal load concentration under the engine cover and potentially stricter cooling-exit management.

### Why they match

Both concepts relocate the charge-air cooler away from traditional sidepod intercoolers to a position above/around the power unit to shorten charge-air ducting and reduce system volume for better transient response and freer sidepod/bodywork packaging. However, the AI concept specifies a vertical stacked pair immediately aft of the cockpit against the fuel-cell bulkhead, whereas the real item describes a "saddle"-mounted air-to-air cooler above the power unit under the engine cover—similar intent but not the same specific geometry/location.

> **Review note:** Key question: does Red Bull’s "saddle" cooler actually sit plenum-adjacent/aft of the cockpit near the fuel-cell bulkhead (which would push this toward MATCH), or is it a more conventional above-engine-cover mount distinct from the AI’s vertical behind-fuel-cell stack?

---

## 2. [PARTIAL] Ram-assist horizontal intercooler with EC-Rocket chimney pull

**Cosine similarity:** 0.6639 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-001 (from `o3_cooling_1`)
- **Car area:** cooling
- **Risk rating:** 

**In plain English:** We mount the intercooler flat and let the car’s own motion push air in and suck it out through a rear chimney. That cools the intake air more while keeping the sidepod opening tiny, so we gain power without extra drag.

**Concept:** Lay a wafer-thin, high-fin-density charge-air cooler flat inside the upper sidepod, parallel to the reference plane. A narrow, top-feed slot formed within C3.16.9 Sidepod Inlet delivers high-static-pressure air across the core. The downstream tank connects to an enclosed S-duct that climbs inside the engine cover and discharges through the C3.16.13 EC-Rocket apertures. Vehicle forward motion creates a pressure differential: positive ram at the inlet, low static pressure at the rearward rocket exit, forcing greater mass flow through the compact core without enlarging the inlet frontal area.

**Performance mechanism:** The larger pressure drop across the intercooler raises heat-transfer coefficient, lowering charge temperature by the wished 15 °C even with a downsized core. Cooler, denser intake air recovers ~12 kW ICE power and allows lower turbine speed, cutting pumping losses and fuel flow—worth about 0.15 s/lap at Mexico City while avoiding drag penalties from bigger inlets.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-024
- **Teams:** Audi
- **Car area:** cooling
- **Source:** [YouTube — CHANNEL_NAME](https://www.youtube.com/watch?v=x7HE73ERnAE) (confirmed)

**Description:** Video: https://www.youtube.com/watch?v=x7HE73ERnAE — ~02:20-03:20. Speaker notes Audi’s middle rear looks boxy but is 'super tight underneath' because 'all their cooling outlets up here' allow the lower bodywork to shrink to roughly gearbox width (described as size-zero, bodywork like 'skin of the gearbox').

**Technical mechanism:** Audi routes cooling discharge to higher exits (upper bodywork), allowing the lower rear bodywork to pinch in aggressively around the gearbox. This reduces blockage and cross-sectional area in the coke-bottle region, improving airflow to the rear diffuser/rear wing area and potentially reducing drag by minimizing wake size.

### Why they match

Both ideas are about cooling-air management and specifically pushing cooling discharge to higher exits in the upper bodywork/engine cover area to enable tighter rear packaging and aero benefits. However, the AI concept is a very specific intercooler layout (horizontal wafer core in upper sidepod) plus an S-duct to create a chimney/rocket low-pressure pull to increase mass flow without enlarging inlets, which is not what the Audi note describes. Audi’s innovation is broader: routing cooling outlets high to allow size-zero lower rear bodywork.

> **Review note:** Check whether Audi’s ‘high cooling exits’ included any deliberate suction/ducted chimney effect (e.g., S-duct-like internal routing to a defined aperture) or was simply relocating outlets upward. If it was only outlet placement for packaging, this should be NO_MATCH rather than PARTIAL.

---

## 3. [PARTIAL] Yaw-biased tailpipe support as exhaust vortex sheet generator

**Cosine similarity:** 0.6622 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-006 (from `o3_rear_wing_1`)
- **Car area:** aero_rear_wing
- **Risk rating:** 

**In plain English:** We twist the small bracket that holds the exhaust so the gas plume bends under the lower rear wing element, creating a helpful vortex that boosts downforce without adding drag.

**Concept:** The mandatory tailpipe bracket (20 × 80 mm RV) is built as a 2.5° yaw-twisted aerofoil whose trailing edge curls upward. This steers the core exhaust plume slightly to −Y, causing it to roll into a coherent vortex that feeds the lower beam-wing surface, raising dynamic pressure and shielding diffuser flow from tyre wake.

**Performance mechanism:** Redirected plume increases beam-wing effective mass-flow, worth ≈4 % additional low-speed rear load and +0.5 kph straight-line speed because wake coherence improves. Turning the flow also reduces plume impingement on crash structure, cutting heat shielding mass.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-019
- **Teams:** Ferrari
- **Car area:** aero_bodywork
- **Source:** [YouTube — (channel name not provided in transcript)](https://www.youtube.com/watch?v=E8j2jc4ezus) (confirmed)

**Description:** From the YouTube video (URL provided), ~5:30–10:30. The speaker explains Ferrari is intentionally positioning the differential as far rearward as possible to change the allowed rear ‘tail’ reference volume, creating a narrow region of legal bodywork behind/around the tailpipe. Ferrari uses this to run a diffuser extension/winglet with a slot gap that partially obstructs the exhaust outlet, and suggests the rules could even allow up to three sections below a certain height.

**Technical mechanism:** By moving the differential rearward within the permitted longitudinal window, Ferrari shifts the geometric ‘reference volume tail’ used to define where rear bodywork may exist. This unlocks a limited-width bodywork zone behind the exhaust tailpipe that normally would not be available. Ferrari then places a diffuser extension/winglet with a slot gap in this newly-available region, positioned so exhaust flow interacts with (and helps energize) the local flowfield over/through the element. The intent is to use persistent exhaust blowing to support diffuser effectiveness and rear aerodynamic loading (and/or allow a more aggressive rear wing) by increasing local flow energy and managing upwash/downwash interaction at the rear.

### Why they match

Both concepts focus on deliberately using exhaust flow interaction with rear aero surfaces to improve diffuser/beam-wing effectiveness and rear load. However, the AI concept is specifically about shaping/yaw-twisting the mandatory tailpipe support bracket to generate an exhaust-driven vortex sheet, whereas the real innovation is Ferrari creating new legal bodywork volume via rearward differential packaging and adding a tailpipe-adjacent diffuser extension/winglet with a slot gap that partially obstructs the exhaust. Same general exhaust-blowing/energization intent, different specific implementation and enabling trick.

> **Review note:** Check whether Ferrari’s added tailpipe-adjacent winglet/diffuser extension uses or modifies the mandatory tailpipe bracket/support in an aerofoil-like way or yaws the plume intentionally. If it’s purely an added bodywork element enabled by reference-volume manipulation (not the bracket itself), this should remain PARTIAL rather than MATCH.

---

## 4. [PARTIAL] Under-nose energiser duct via Floor-Aux aperture

**Cosine similarity:** 0.6613 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-013 (from `o3_front_wing_1`)
- **Car area:** aero_front_wing
- **Risk rating:** 

**In plain English:** A small nose inlet channels air to the floor’s front edge, giving the ground-effect tunnels a helpful shot of energy that keeps them working when the car bounces or follows another car.

**Concept:** A 750 mm² inlet on the nose upper surface (above Z = 100, X < 950) feeds a slim carbon duct that runs down the nose spar and exits through the Floor Leading-Edge Device, injecting a cool jet into the low-pressure throat to delay local separation at high ride heights.

**Performance mechanism:** The jet lifts the static pressure in the floor throat by 1.5 kPa, letting us run 1 mm higher front ride height without downforce loss—valuable in traffic and over kerbs—worth ~0.05 s per lap on bumpy circuits.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-023
- **Teams:** Audi
- **Car area:** aero_floor
- **Source:** [YouTube — CHANNEL_NAME](https://www.youtube.com/watch?v=x7HE73ERnAE) (confirmed)

**Description:** Video: https://www.youtube.com/watch?v=x7HE73ERnAE — ~00:20-01:00. Speaker highlights 'slots in their tea tray' used to 'get more air underneath the car' as part of Audi’s concept.

**Technical mechanism:** Audi has cut slots/openings into the forward underbody ‘tea tray’ area so that additional mass flow can pass downward into the floor inlet region. This increases the amount of air available to the floor/venturi system, strengthening underfloor suction and downforce potential compared with a more sealed or less-permeable forward floor approach.

### Why they match

Both concepts aim to increase/condition mass flow into the forward floor/venturi inlet region using an added aperture in the car’s forward structure. However, the AI concept is a specific ducted jet from a nose upper-surface inlet exiting at the floor leading-edge device to energize the throat and delay separation at high ride height, whereas the real innovation is simpler slots in the T-tray/tea-tray area to pass more air downward under the car (no explicit ducted injection jet or throat-energising intent described). Same general direction (feeding underfloor), different specific implementation.

> **Review note:** Check any footage/tech shots for whether Audi’s tea-tray slots are actually ducted from higher-pressure regions (nose/top) and whether they terminate as a focused jet near the floor leading edge/throat. If Audi has an internal duct/nozzle effect rather than just open slots, this could move closer to a MATCH.

---

## 5. [PARTIAL] 10° nose-up rear wishbone fairing feeding wing tip

**Cosine similarity:** 0.6594 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-009 (from `o3_rear_wing_1`)
- **Car area:** aero_bodywork
- **Risk rating:** 

**In plain English:** We tilt and shape the rear upper suspension shroud so it flicks air up into the outer wing, cutting the drag you normally get from the wing tips and giving a small but useful efficiency boost.

**Concept:** The rear upper wishbone external fairing is set at the regulation-maximum –10° (nose up) incidence and shaped with an exaggerated 3.5:1 aspect-ratio hydrofoil. This creates an up-wash vortex that lifts the local flow over the RW endplate, reducing tip spillage and induced drag.

**Performance mechanism:** Cleaner tip flow gives ≈2 % rear-wing efficiency gain and better wake purity for following cars. Combined with slight extra suspension fairing area, net drag drops ~3 points for no downforce loss.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-018
- **Teams:** Mercedes
- **Car area:** aero_rear_wing
- **Source:** [YouTube — (channel name not provided in transcript)](https://www.youtube.com/watch?v=hs7PcFX-Tmw) (speculative)

**Description:** Video: https://www.youtube.com/watch?v=hs7PcFX-Tmw — ~12:35. Speaker describes Mercedes introducing a new rear wing with new endplates and small extension pieces along the upper edge of the wing, initially mistaken for sensors but believed to be aerodynamic parts (not individually movable).

**Technical mechanism:** Small add-on extensions at the upper edge/endplate region can modify tip vortex structure, local pressure gradients, and endplate-side flow behavior to improve wing efficiency (downforce for a given drag) or tune balance. Because they are fixed, their benefit comes from passive flow conditioning rather than active adjustment.

### Why they match

Both concepts target improving rear-wing tip/endplate flow to reduce induced drag / improve efficiency by manipulating vortex structure near the endplate. However, the AI concept does this via a specifically angled/shaped rear suspension wishbone fairing (upwash vortex feeding the wing tip), whereas the real innovation is fixed add-on extensions on the rear-wing endplate upper edge itself. Different component and implementation, similar aerodynamic goal/region.

> **Review note:** Check whether Mercedes’ endplate upper-edge extensions are described as interacting with suspension wake/upwash (e.g., leveraging wishbone flow structures). If there’s explicit linkage to suspension-induced upwash feeding the tip, similarity could increase; otherwise it remains a general same-area/same-goal partial match.

---

## 6. [PARTIAL] Yaw-biased tailpipe support as exhaust vortex sheet generator

**Cosine similarity:** 0.6580 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-006 (from `o3_rear_wing_1`)
- **Car area:** aero_rear_wing
- **Risk rating:** 

**In plain English:** We twist the small bracket that holds the exhaust so the gas plume bends under the lower rear wing element, creating a helpful vortex that boosts downforce without adding drag.

**Concept:** The mandatory tailpipe bracket (20 × 80 mm RV) is built as a 2.5° yaw-twisted aerofoil whose trailing edge curls upward. This steers the core exhaust plume slightly to −Y, causing it to roll into a coherent vortex that feeds the lower beam-wing surface, raising dynamic pressure and shielding diffuser flow from tyre wake.

**Performance mechanism:** Redirected plume increases beam-wing effective mass-flow, worth ≈4 % additional low-speed rear load and +0.5 kph straight-line speed because wake coherence improves. Turning the flow also reduces plume impingement on crash structure, cutting heat shielding mass.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-012
- **Teams:** Ferrari
- **Car area:** aero_bodywork
- **Source:** [YouTube — (channel name not provided in transcript)](https://www.youtube.com/watch?v=hs7PcFX-Tmw) (speculative)

**Description:** Video: https://www.youtube.com/watch?v=hs7PcFX-Tmw — ~06:10. Speaker notes a plate behind Ferrari’s exhaust tailpipe that appears to pull breather vapor plume upward, suggesting an aero effect; also described as difficult to copy because it relates to differential position in Ferrari’s gearbox casing.

**Technical mechanism:** A structural/aero plate placed aft of the exhaust can act as a flow-conditioning surface that alters local pressure/velocity fields, encouraging an upward-directed stream (observed via breather vapor) and potentially improving rear-end aero performance (e.g., energizing/redirecting flow into a desired path). Its feasibility/geometry is constrained by gearbox casing architecture (notably differential location), making it packaging-dependent.

### Why they match

Both concepts involve adding/using a small structural surface very close to the exhaust exit to intentionally condition/redirect the exhaust/breather plume for downstream aerodynamic benefit at the rear. However, the AI concept is specifically a yaw-twisted mandatory tailpipe bracket acting like an aerofoil to generate a coherent vortex sheet feeding the beam wing and shielding the diffuser, while the real Ferrari item is described as a separate "plate" behind the exhaust that appears to pull the plume upward and is tightly linked to gearbox/differential packaging. The geometric intent (yaw bias + vortex to beam wing) is not clearly the same as Ferrari’s upward-pulling plate.

> **Review note:** Check whether Ferrari’s plate is actually the exhaust support/bracket (or integrated into it) and whether its purpose includes vortex generation/beam-wing or diffuser interaction rather than just an upward plume deflection. If it is the mandatory bracket shaped for aero/vortex control, upgrade toward MATCH; if it’s a distinct plate primarily for upward routing/packaging, keep PARTIAL.

---

## 7. [PARTIAL] Ram-assist horizontal intercooler with EC-Rocket chimney pull

**Cosine similarity:** 0.6520 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-001 (from `o3_cooling_1`)
- **Car area:** cooling
- **Risk rating:** 

**In plain English:** We mount the intercooler flat and let the car’s own motion push air in and suck it out through a rear chimney. That cools the intake air more while keeping the sidepod opening tiny, so we gain power without extra drag.

**Concept:** Lay a wafer-thin, high-fin-density charge-air cooler flat inside the upper sidepod, parallel to the reference plane. A narrow, top-feed slot formed within C3.16.9 Sidepod Inlet delivers high-static-pressure air across the core. The downstream tank connects to an enclosed S-duct that climbs inside the engine cover and discharges through the C3.16.13 EC-Rocket apertures. Vehicle forward motion creates a pressure differential: positive ram at the inlet, low static pressure at the rearward rocket exit, forcing greater mass flow through the compact core without enlarging the inlet frontal area.

**Performance mechanism:** The larger pressure drop across the intercooler raises heat-transfer coefficient, lowering charge temperature by the wished 15 °C even with a downsized core. Cooler, denser intake air recovers ~12 kW ICE power and allows lower turbine speed, cutting pumping losses and fuel flow—worth about 0.15 s/lap at Mexico City while avoiding drag penalties from bigger inlets.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-025
- **Teams:** Audi
- **Car area:** cooling
- **Source:** [YouTube — CHANNEL_NAME](https://www.youtube.com/watch?v=x7HE73ERnAE) (confirmed)

**Description:** Video: https://www.youtube.com/watch?v=x7HE73ERnAE — ~03:45-04:10. Speaker: 'they use the suspension opening as an outlet for the cooling air… these so-called cannon outlets… pointing backwards' and calls it 'clean' and 'efficient'.

**Technical mechanism:** Instead of venting cooling air through broader louvres or exposed exits, Audi discharges cooling flow through a rearward-facing duct integrated into/around the suspension opening. Pointing the outlet aft helps align the exit jet with the external flow, reducing separation/mixing losses and minimizing aerodynamic disturbance compared to dumping hot air into sensitive downwash regions.

### Why they match

Both concepts are about improving cooling-flow extraction by routing hot air to a rearward-facing outlet/duct to take advantage of a lower-pressure region and to eject the flow in a direction aligned with the external stream. However, the AI concept is specifically an intercooler flow path using an engine-cover S-duct and EC-Rocket apertures to create a chimney/suction effect, whereas the real innovation is Audi using the suspension opening as an aft-pointing 'cannon' outlet. Same general idea (rearward, ducted cooling exit for efficient extraction) but different hardware and packaging.

> **Review note:** Check whether Audi’s 'cannon' outlet is actually exploiting a deliberate suction/pressure-differential concept similar to the AI’s ram-to-low-pressure extraction, or if it’s primarily about clean rearward jet alignment. Also note the AI is intercooler-specific and uses EC-Rocket apertures; Audi’s is suspension-opening-specific.

---

## 8. [PARTIAL] ‘Waterfall’ triple-terrace sidepod shoulder

**Cosine similarity:** 0.6476 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-012 (from `o3_bodywork_1`)
- **Car area:** aero_bodywork
- **Risk rating:** 

**In plain English:** Layered ledges on the sidepod catch and steer tyre wake so that cleaner air reaches the diffuser, giving steadier rear downforce as the race wears on.

**Concept:** Sculpt the sidepod upper shoulder into three discrete 15 mm ‘steps’ dropping rearwards. Each terrace edge is rounded to 50 mm to meet convex radius rules. The terraces purposefully intersect the predicted front-tyre wake path, guiding it downward and outward before it reaches the diffuser roof.

**Performance mechanism:** The stepped pressure gradients shepherd turbulent wheel wake away from the diffuser inlet, stabilising rear balance across fuel loads and adding ~0.06 s/lap from higher diffuser pressure coefficient. Because the terraces sit wholly inside RV-SIDEPOD, no aperture counts are used.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-032
- **Teams:** Audi
- **Car area:** aero_bodywork
- **Source:** [YouTube — TO_BE_FILLED](https://www.youtube.com/watch?v=Lf9ZIVMoPIw) (confirmed)

**Description:** Speaker describes Audi’s wide sidepod with forward, narrow inlet and a pronounced concave outer shape that ‘shovels’ air outward; combined with a large gap between front wheel and sidepod, it keeps wheel wake outboard and prevents it attaching to downwashing bodywork (~3:20–6:00).

**Technical mechanism:** Audi uses a concave sidepod surface to drive lateral flow (outwash) and maintains a sizeable clearance between the front wheel and the sidepod to form a buffer stream (“air scarf”). This reduces the chance that the turbulent front-wheel wake contacts and then attaches to the sidepod. Preventing attachment matters because if wake sticks to a downwashing surface, the bodywork can drag that dirty flow downward into critical downstream regions, degrading rear/floor performance.

### Why they match

Both concepts target management of the front-tyre wake to protect downstream aero (floor/diffuser region) using sidepod upper/outer surface shaping. The AI proposes a triple-stepped sidepod shoulder to intersect and redirect the wake downward/outward before the diffuser roof, while REAL-032 describes Audi’s concave “shovel” outer face plus a large wheel-to-sidepod gap (“air scarf”) to keep wake outboard and prevent attachment to downwashing bodywork. The intent aligns (wheel-wake control via sidepod geometry), but the specific implementation differs (terraced shoulder steps vs concave shovel + clearance buffer stream).

> **Review note:** Key difference is geometry/mechanism: discrete stepped terraces intentionally intersecting the wake vs a concave outwash surface and a large wheel-sidepod gap creating an ‘air scarf’. If the real car also had stepped/terraced shoulders specifically, it could upgrade to MATCH; otherwise keep as PARTIAL.

---

## 9. [PARTIAL] Diffuser-shoulder cooling-air boundary-layer ingestion

**Cosine similarity:** 0.6471 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-007 (from `o3_powertrain_1`)
- **Car area:** cooling
- **Risk rating:** 

**In plain English:** Instead of dumping hot air high up, we bleed it out through slim slots on the diffuser’s shoulders, sucking away slow boundary-layer air so the diffuser works better and the radiators still cool fine.

**Concept:** Route low-momentum radiator exit air via carbon plenums to discrete 25 mm-wide slots at Y≈±500 mm on the diffuser shoulder. The slots sit just ahead of local separation line, ingesting the diffuser boundary layer and re-energising the shear layer. Exit ducts are moulded within the tail bodywork staying below Z = 450.

**Performance mechanism:** Using radiator mass-flow that would otherwise spoil upper-rear flow turns a liability into a gain: diffuser load rises ~40 N without extra drag, stabilising rear grip in yaw. Cooling delta-T is preserved because exit static pressure is ~18 mbar lower than conventional chimney routes.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-008
- **Teams:** Red Bull
- **Car area:** aero_floor
- **Source:** [PlanetF1](https://www.planetf1.com/features/f1-2026-bahrain-testing-analysis-red-bull-ferrari-mercedes-technical) (speculative)

**Description:** PlanetF1 highlights Red Bull’s tyre-squirt region including raised diagonal slots, an upturned trailing edge, a deep swage line ‘to help drive airflow into a more specific location’, and also notes a ‘mouse hole’ cut into the diffuser sidewall and roof section.

**Technical mechanism:** The combined geometry suggests Red Bull is using a controlled leakage/bleed and vortex system to manage pressure equalization and rear floor edge sealing. The ‘mouse hole’ can act as a pressure-relief or controlled-jet feature, influencing diffuser sidewall separation and feeding a vortex that helps keep the diffuser’s edge flow attached. The swage line can act like a flow guide that biases the boundary layer and shear layer direction, improving diffuser pumping and reducing the disruptive influence of tyre squirt.

### Why they match

Both concepts target diffuser-shoulder/sidewall flow attachment and separation control using discrete openings/slots near the diffuser edge/tyre-squirt region to manipulate the boundary layer/shear layer and improve diffuser performance. However, the AI concept specifically uses routed radiator exit (cooling) air via plenums to feed 25 mm slots (a cooling-to-aero boundary-layer ingestion/energization scheme), while the real innovation describes geometric cut-outs/slots and swage lines likely acting as controlled leakage/bleed and vortex management without mention of using cooling mass-flow. So the area and intent are similar, but the specific implementation and source of the flow are different.

> **Review note:** Key decision point: whether Red Bull’s 'mouse hole' and diagonal slots were fed/biased by internal ducting (e.g., cooling exit or other plenum-fed jets). If it’s purely external geometry/pressure-bleed, treat as NOT a match; if there’s evidence of internally supplied jetting to the diffuser shoulder, it could move toward MATCH.

---

## 10. [PARTIAL] Keel-mounted two-stage intercooler with floor auxiliary inlet

**Cosine similarity:** 0.6445 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-006 (from `o3_powertrain_1`)
- **Car area:** cooling
- **Risk rating:** 

**In plain English:** We hide the main intercooler under the chassis’s central keel and feed it through a small floor slot the rules allow. That cools the air better and lets the sidepods get slimmer for less drag.

**Concept:** Stage-1 liquid-to-air brick (7 L) mounted longitudinally in the central keel beneath the fuel tank; cooled by high-static-pressure air admitted through the 1500 mm² Floor Auxiliary aperture (C3.16.8). Warm coolant then feeds a compact stage-2 air-to-air core in the engine cover for peak shaving. Coolant loop is driven by the mechanically mandated pump (C5.11.3).

**Performance mechanism:** The keel zone sits in 40 % higher total pressure than sidepods, so airflow through the stage-1 brick is self-propelled, letting us shrink sidepod inlets by 12 %. Charge-air temperature drops 15 °C at altitude, worth ~8 kW, while frontal drag falls 4 counts (~0.03 s/lap). Radical packaging lowers CoG 8 mm.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-009
- **Teams:** Red Bull
- **Car area:** cooling
- **Source:** [PlanetF1](https://www.planetf1.com/features/f1-2026-bahrain-testing-analysis-red-bull-ferrari-mercedes-technical) (speculative)

**Description:** PlanetF1’s Bahrain technical article includes an under-cover photo note stating Red Bull uses an air-to-air cooler arrangement mounted in a saddle position above the power unit.

**Technical mechanism:** A saddle-mounted air-to-air cooler can shorten charge-air ducting, reduce system volume (improving transient response), and potentially improve mass distribution/packaging relative to sidepod-located intercoolers. It also allows different sidepod inlet/outlet sizing and can reduce sidepod blockage, benefiting rear-bodywork flow. The trade is higher thermal load concentration under the engine cover and potentially stricter cooling-exit management.

### Why they match

Both concepts move charge-air cooling hardware away from conventional sidepod intercooler placement and into the central/upper engine-cover region to enable smaller sidepod inlets and packaging/aero benefits. However, the AI concept is a very specific two-stage system with a keel-mounted liquid-to-air brick fed by a floor auxiliary inlet plus a secondary engine-cover air-to-air core, whereas the real innovation is specifically a saddle-mounted air-to-air cooler above the power unit with no keel/floor-fed liquid stage described.

> **Review note:** Key question: did Red Bull also use a two-stage (liquid-to-air + air-to-air) or any floor/keel-fed cooler element, or is it purely an above-PU saddle air-to-air core? If purely saddle air-to-air, this should stay PARTIAL rather than MATCH.

---

## 11. [PARTIAL] Under-floor NACA-fed low-temp radiator splitting the sidepod stack

**Cosine similarity:** 0.6201 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-002 (from `o3_cooling_1`)
- **Car area:** cooling
- **Risk rating:** 

**In plain English:** We hide a small ERS radiator under the floor, sucking air in through a legal floor slot and exhausting it out the back of the sidepod. That lets the main radiators sit higher, so the sidepods can be much narrower and the diffuser gets better air.

**Concept:** Carve a shallow NACA duct into the upper surface of the floor just ahead of the sidepod leading edge (within the C3.16.8 Floor Auxiliary aperture). The duct feeds a compact, low-temperature water radiator for the MGU-K and power electronics sitting beneath the main water radiator but above the floor. Warm air from this core is routed through an internal tunnel that emerges in the coke-bottle waist, freeing volume so the principal HT radiator can shift upward and forward, slimming the lower sidepod.

**Performance mechanism:** Using the naturally high static pressure on the floor’s shoulder supplies cooling mass flow without large external inlets. Sidepod frontal area shrinks ~12 %, giving cleaner flow to the diffuser and beam wing for more stable rear downforce while temperatures of ERS components stay controlled—matching the wish-list target of tighter pods with no thermal compromise.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-024
- **Teams:** Audi
- **Car area:** cooling
- **Source:** [YouTube — CHANNEL_NAME](https://www.youtube.com/watch?v=x7HE73ERnAE) (confirmed)

**Description:** Video: https://www.youtube.com/watch?v=x7HE73ERnAE — ~02:20-03:20. Speaker notes Audi’s middle rear looks boxy but is 'super tight underneath' because 'all their cooling outlets up here' allow the lower bodywork to shrink to roughly gearbox width (described as size-zero, bodywork like 'skin of the gearbox').

**Technical mechanism:** Audi routes cooling discharge to higher exits (upper bodywork), allowing the lower rear bodywork to pinch in aggressively around the gearbox. This reduces blockage and cross-sectional area in the coke-bottle region, improving airflow to the rear diffuser/rear wing area and potentially reducing drag by minimizing wake size.

### Why they match

Both are cooling-led packaging concepts aimed at freeing up volume to aggressively slim the lower sidepod/coke-bottle region for better flow to the rear aero. However, the AI concept is specifically about a floor-shoulder NACA duct feeding a low-temp radiator and re-stacking the radiators internally, whereas REAL-024 describes Audi achieving tight lower rear packaging primarily by routing cooling discharge to higher exits. The shared idea is 'cooling exit/packaging choices enable a size-zero lower body', but the specific implementation details differ.

> **Review note:** Check whether Audi’s ‘high cooling exits’ were enabled by an internal radiator stack rearrangement or auxiliary inlets akin to a floor-fed duct. If Audi also used unusual inlet sourcing (e.g., floor/aux apertures) or a distinct low-temp circuit placement driving the tight undercut, this could move toward MATCH; otherwise it remains only directionally similar.

---

## 12. [PARTIAL] Constant-ID tailpipe Helmholtz pulse-tuner

**Cosine similarity:** 0.6107 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-011 (from `o3_powertrain_1`)
- **Car area:** powertrain
- **Risk rating:** 

**In plain English:** We exploit the rule-required straight tailpipe as a tuned ‘organ pipe’, bouncing exhaust waves to help the turbo and sending a tiny pulse jet to the diffuser for bonus downforce.

**Concept:** Position the turbine 420 mm upstream of the FIA-mandated constant-diameter tailpipe. The intervening straight section is tuned to make a λ/4 Helmholtz resonator at 9 k rpm, reflecting low-frequency exhaust pulses to keep turbine flow high while simultaneously bleeding a controlled acoustic pulse out of the diffuser throat via a 6 mm side stub.

**Performance mechanism:** Reflected pressure waves raise turbine work 1 % at mid-range, improving drive-off. The bleed jet injects synchronised high-energy puffs that postpone diffuser separation in high-steer conditions, adding ~18 N rear load for negligible drag.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-008
- **Teams:** Red Bull
- **Car area:** aero_floor
- **Source:** [PlanetF1](https://www.planetf1.com/features/f1-2026-bahrain-testing-analysis-red-bull-ferrari-mercedes-technical) (speculative)

**Description:** PlanetF1 highlights Red Bull’s tyre-squirt region including raised diagonal slots, an upturned trailing edge, a deep swage line ‘to help drive airflow into a more specific location’, and also notes a ‘mouse hole’ cut into the diffuser sidewall and roof section.

**Technical mechanism:** The combined geometry suggests Red Bull is using a controlled leakage/bleed and vortex system to manage pressure equalization and rear floor edge sealing. The ‘mouse hole’ can act as a pressure-relief or controlled-jet feature, influencing diffuser sidewall separation and feeding a vortex that helps keep the diffuser’s edge flow attached. The swage line can act like a flow guide that biases the boundary layer and shear layer direction, improving diffuser pumping and reducing the disruptive influence of tyre squirt.

### Why they match

The AI concept proposes a controlled bleed/jet (via a 6 mm side stub) intended to influence diffuser attachment/separation, which is directionally similar to Red Bull’s diffuser “mouse hole” cut-out and associated leakage/vortex management meant to control diffuser sidewall flow and pressure equalization. However, the AI’s specific mechanism relies on exhaust-acoustic pulse tuning and a synchronized jet into the diffuser throat, whereas the real innovation described is purely geometric floor/diffuser shaping in the tyre-squirt region with no explicit exhaust coupling or resonator-based actuation.

> **Review note:** Key question for review: did any team actually route/bleed exhaust or another pulsed flow into the diffuser as an active/semi-active jet feature? If not, keep this as PARTIAL at most, since REAL-008 is a passive diffuser leakage/vortex solution rather than an exhaust-pulse-driven diffuser jet.

---

## 13. [PARTIAL] Micro-porous pressure-tap floor bleed

**Cosine similarity:** 0.6104 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-001 (from `o3_floor_1`)
- **Car area:** aero_floor
- **Risk rating:** 

**In plain English:** We turn the regulation-allowed 2 mm pressure holes into hundreds of tiny bleed ports.  Hidden reed valves let them open only when suction spikes, helping the floor keep its downforce even when the car bounces or fuel gets lighter.

**Concept:** Across the outer 220 mm of the Main Floor we laser-drill a matrix of ∅2 mm holes exactly matching the ‘pressure measuring aperture’ dimensional limit. The holes open into a thin CFRP plenum sandwiched inside the floor laminate; the plenum exhausts to the upper surface via 0.3 mm reed valves moulded into the trim seam. When under-floor static pressure drops (car squats), the reeds crack open and bleed a controlled mass-flow that maintains a constant sealing sheet at the floor edge. The holes are flush, so from the outside they are indistinguishable from conventional pressure tappings, but internally they act collectively as a variable-porosity panel.

**Performance mechanism:** By venting a calibrated fraction of low-energy boundary layer into the upper-surface high-pressure zone, the system stabilises the pressure gradient at the floor edge.  CFD shows floor load fluctuates less than ±1 % for ±1 mm ride change, protecting tyre grip over bumps and during fuel burn-off – matching the WISH-001 target of a 0.18 s/lap race-trim gain.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-008
- **Teams:** Red Bull
- **Car area:** aero_floor
- **Source:** [PlanetF1](https://www.planetf1.com/features/f1-2026-bahrain-testing-analysis-red-bull-ferrari-mercedes-technical) (speculative)

**Description:** PlanetF1 highlights Red Bull’s tyre-squirt region including raised diagonal slots, an upturned trailing edge, a deep swage line ‘to help drive airflow into a more specific location’, and also notes a ‘mouse hole’ cut into the diffuser sidewall and roof section.

**Technical mechanism:** The combined geometry suggests Red Bull is using a controlled leakage/bleed and vortex system to manage pressure equalization and rear floor edge sealing. The ‘mouse hole’ can act as a pressure-relief or controlled-jet feature, influencing diffuser sidewall separation and feeding a vortex that helps keep the diffuser’s edge flow attached. The swage line can act like a flow guide that biases the boundary layer and shear layer direction, improving diffuser pumping and reducing the disruptive influence of tyre squirt.

### Why they match

Both concepts are in the floor/diffuser edge region and revolve around using controlled leakage/bleed to manage pressure equalization and improve/seal edge flow in the presence of tyre squirt. However, the AI concept is a distributed micro-porous, valve-controlled floor-bleed system disguised as pressure taps, whereas the real item is a geometric diffuser 'mouse hole' cut-out plus swage/slots that likely generate/guide vortices and localized leakage. The mechanisms and implementation details are not the same.

> **Review note:** Key distinction: AI proposes a hidden, distributed, ride-height-responsive porosity panel with reed valves; REAL-008 is a visible, localized cut-out and shaping (mouse hole + swage line). Treat as partial only if you consider both as 'controlled leakage for edge sealing'; otherwise NO_MATCH.

---

## 14. [PARTIAL] Constant-ID tailpipe Helmholtz pulse-tuner

**Cosine similarity:** 0.6059 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-011 (from `o3_powertrain_1`)
- **Car area:** powertrain
- **Risk rating:** 

**In plain English:** We exploit the rule-required straight tailpipe as a tuned ‘organ pipe’, bouncing exhaust waves to help the turbo and sending a tiny pulse jet to the diffuser for bonus downforce.

**Concept:** Position the turbine 420 mm upstream of the FIA-mandated constant-diameter tailpipe. The intervening straight section is tuned to make a λ/4 Helmholtz resonator at 9 k rpm, reflecting low-frequency exhaust pulses to keep turbine flow high while simultaneously bleeding a controlled acoustic pulse out of the diffuser throat via a 6 mm side stub.

**Performance mechanism:** Reflected pressure waves raise turbine work 1 % at mid-range, improving drive-off. The bleed jet injects synchronised high-energy puffs that postpone diffuser separation in high-steer conditions, adding ~18 N rear load for negligible drag.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-019
- **Teams:** Ferrari
- **Car area:** aero_bodywork
- **Source:** [YouTube — (channel name not provided in transcript)](https://www.youtube.com/watch?v=E8j2jc4ezus) (confirmed)

**Description:** From the YouTube video (URL provided), ~5:30–10:30. The speaker explains Ferrari is intentionally positioning the differential as far rearward as possible to change the allowed rear ‘tail’ reference volume, creating a narrow region of legal bodywork behind/around the tailpipe. Ferrari uses this to run a diffuser extension/winglet with a slot gap that partially obstructs the exhaust outlet, and suggests the rules could even allow up to three sections below a certain height.

**Technical mechanism:** By moving the differential rearward within the permitted longitudinal window, Ferrari shifts the geometric ‘reference volume tail’ used to define where rear bodywork may exist. This unlocks a limited-width bodywork zone behind the exhaust tailpipe that normally would not be available. Ferrari then places a diffuser extension/winglet with a slot gap in this newly-available region, positioned so exhaust flow interacts with (and helps energize) the local flowfield over/through the element. The intent is to use persistent exhaust blowing to support diffuser effectiveness and rear aerodynamic loading (and/or allow a more aggressive rear wing) by increasing local flow energy and managing upwash/downwash interaction at the rear.

### Why they match

Both concepts involve deliberately using exhaust flow interaction near the tailpipe to improve rear aerodynamics (energising flow around the diffuser area). However, the AI concept is primarily a powertrain/acoustics idea (λ/4/Helmholtz pulse tuning plus a 6 mm acoustic side-stub bleed into the diffuser throat), whereas the real innovation is a packaging-led aero legality trick that creates a new bodywork zone to place a diffuser extension/winglet that interacts with the exhaust plume. The specific mechanisms (acoustic resonator + controlled bleed vs. diffuser/winglet geometry enabled by differential position) do not match.

> **Review note:** Key distinction: AI proposes an exhaust pulse-tuning resonator and a small side-stub bleed jet into the diffuser throat; Ferrari’s REAL-019 is about shifting the rear reference volume via differential packaging to legally run a tailpipe-adjacent diffuser/winglet/slot that partially obstructs the exhaust. Similar intent (exhaust-blown aero), different implementation—likely PARTIAL not MATCH.

---

## 15. [PARTIAL] Under-nose energiser duct via Floor-Aux aperture

**Cosine similarity:** 0.5992 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-013 (from `o3_front_wing_1`)
- **Car area:** aero_front_wing
- **Risk rating:** 

**In plain English:** A small nose inlet channels air to the floor’s front edge, giving the ground-effect tunnels a helpful shot of energy that keeps them working when the car bounces or follows another car.

**Concept:** A 750 mm² inlet on the nose upper surface (above Z = 100, X < 950) feeds a slim carbon duct that runs down the nose spar and exits through the Floor Leading-Edge Device, injecting a cool jet into the low-pressure throat to delay local separation at high ride heights.

**Performance mechanism:** The jet lifts the static pressure in the floor throat by 1.5 kPa, letting us run 1 mm higher front ride height without downforce loss—valuable in traffic and over kerbs—worth ~0.05 s per lap on bumpy circuits.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-004
- **Teams:** Audi
- **Car area:** aero_floor
- **Source:** [PlanetF1](https://www.planetf1.com/features/f1-2026-bahrain-testing-analysis-red-bull-ferrari-mercedes-technical) (speculative)

**Description:** PlanetF1’s Bahrain technical feature includes a close-up describing Audi’s ‘slotted bib design’ as seemingly made up of two sections, with an upper sitting above a lower to create slots and jagged shedding edges at the bib region (front floor/T-tray area).

**Technical mechanism:** A slotted/two-element bib can control stagnation pressure and the initial underfloor feed by shaping separation and vortex formation at the floor’s forward centerline. The slot can act as a controlled bleed path and a vortex generator, reducing sensitivity to ride height and steering angle by stabilizing the front underfloor inflow and helping set up stronger, more repeatable vortex structures that travel downstream to support floor edge sealing.

### Why they match

Both concepts target the front-center underfloor feed/bib/T-tray region to reduce ride-height sensitivity and stabilize the throat/initial underfloor flow. However, the AI proposal is a specific internal duct/jet injection from a nose inlet into the floor leading-edge device, whereas the real innovation is an external geometric two-piece/slotted bib with jagged shedding edges creating bleed/vortices. Same problem area and intent, different implementation mechanism.

> **Review note:** Check whether Audi’s ‘slotted bib’ is described as a true bleed/ducted flow path from an upper inlet to the underfloor (which would move this toward MATCH). If it’s purely shaping/slotting of the bib surfaces without a dedicated nose-fed duct/jet, keep as PARTIAL.

---

## 16. [PARTIAL] Canted ICE with raised turbo for ultra-narrow coke bottle

**Cosine similarity:** 0.5987 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-005 (from `o3_cooling_1`)
- **Car area:** powertrain
- **Risk rating:** 

**In plain English:** By tilting the engine and hoisting the turbo higher, we clear out the mid-section of the car so the bodywork can taper much tighter. Cleaner flow at the back means more free downforce with only a tiny centre-of-gravity hit.

**Concept:** Rotate the ICE 1.5° about the car X-axis and mount the turbo-compressor 40 mm higher on a strut bridging the V-valley. Hot-side pipes route upward into the engine-cover chimney, freeing the lower side volumes so the sidepods can pinch inboard earlier. Driveshaft alignment is kept via unequal-length half-shafts and a bevel gear insert in the gearbox input shaft.

**Performance mechanism:** Removing bulky turbo plumbing from the coke-bottle region narrows sidepods by ~20 mm each side, reducing cross-sectional area and improving diffuser and beam-wing inlet quality. CFD predicts +14 points rear downforce with small CG penalty (<3 mm), directly answering WISH-010.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-024
- **Teams:** Audi
- **Car area:** cooling
- **Source:** [YouTube — CHANNEL_NAME](https://www.youtube.com/watch?v=x7HE73ERnAE) (confirmed)

**Description:** Video: https://www.youtube.com/watch?v=x7HE73ERnAE — ~02:20-03:20. Speaker notes Audi’s middle rear looks boxy but is 'super tight underneath' because 'all their cooling outlets up here' allow the lower bodywork to shrink to roughly gearbox width (described as size-zero, bodywork like 'skin of the gearbox').

**Technical mechanism:** Audi routes cooling discharge to higher exits (upper bodywork), allowing the lower rear bodywork to pinch in aggressively around the gearbox. This reduces blockage and cross-sectional area in the coke-bottle region, improving airflow to the rear diffuser/rear wing area and potentially reducing drag by minimizing wake size.

### Why they match

Both are aimed at achieving a very narrow coke-bottle/size-zero rear bodywork to improve flow to the diffuser/beam wing by freeing up lower side volumes and reducing cross-sectional area. However, the AI concept attributes the packaging gain to rotating the ICE and raising the turbo/plumbing into an engine-cover chimney, whereas the real innovation is specifically about routing cooling discharge to higher exits to allow the lower rear bodywork to shrink. Same overall aerodynamic/packaging objective and outcome, different primary enabler.

> **Review note:** Check whether Audi’s high cooling exits were coupled to a raised turbo/engine-cover chimney or other powertrain re-packaging; if Audi also relocated turbo/plumbing upward as part of the solution, this could move toward MATCH. As written, the overlap is mainly the end-result (tight rear packaging), not the specific mechanism.

---

## 17. [PARTIAL] Saw-tooth titanium floor skates

**Cosine similarity:** 0.5982 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-007 (from `o3_floor_1`)
- **Car area:** aero_floor
- **Risk rating:** 

**In plain English:** Legal zig-zag edges at the floor corner hold titanium skids with tiny ridges.  The metal bits keep sealing even when the car is in yaw or hits kerbs, giving steadier grip in tricky conditions.

**Concept:** Within RV-FLOOR-CORNER we design a serrated outer edge using four Y-sections (max allowed C3.5.10 c).  Onto each saw-tooth we bolt a 5 mm-thick Ti skate that protrudes 1 mm below the plank.  The leading face carries 1 mm tall micro-chevrons EDM-cut into the metal.

**Performance mechanism:** The hard skate rides near the track, tolerating kerb strikes, while the chevrons shed small vortices that resist lateral flow leakage in yaw, boosting floor load by ~25 % when the car is sideways – delivering WISH-007.  Central mechanism is geometric shielding, not vortex as primary.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-003
- **Teams:** Aston Martin, Cadillac, Williams, Red Bull, Alpine, Haas
- **Car area:** aero_floor
- **Source:** [PlanetF1](https://www.planetf1.com/features/f1-2026-bahrain-testing-analysis-red-bull-ferrari-mercedes-technical) (speculative)

**Description:** PlanetF1’s Bahrain technical analysis compares different ‘tyre spat’ regions ahead of the rear tyres across teams, including raised L-shaped slots, letterbox slots, diagonal slot patterns, upturned trailing edges, and dog-ear winglets used in combination (examples shown for Aston Martin, Cadillac, Williams, Red Bull, Alpine, Haas).

**Technical mechanism:** The goal is to manage tyre squirt (high-energy, turbulent flow pushed laterally by the rotating rear tyre into the low-pressure underfloor edge). Slotting and local fences/winglets can: (1) bleed and re-route crossflow, (2) create controlled vortices that act as a virtual skirt, and (3) reduce pressure leakage from the floor’s high-pressure outer region into the underfloor. This improves diffuser stability and underfloor suction, especially at higher yaw and when the rear ride height changes.

### Why they match

Both target the same problem area and objective: controlling lateral leakage/tyre-squirt effects at the outer floor edge (especially in yaw) to stabilize and increase underfloor load via edge treatments that act like a virtual skirt. However, the AI concept’s specific implementation (saw-tooth titanium skates protruding below the plank with EDM micro-chevrons and a stated primarily geometric shielding mechanism) is not what REAL-003 describes (slot arrays and small winglets/fences ahead of the rear tyre). The match is therefore directional/functional rather than a specific predicted hardware solution.

> **Review note:** Key decision point: REAL-003 is about slot/winglet arrays in the tyre-spat region ahead of the rear tyre, while the AI proposes physical serrated metal skates below the plank with micro-texture. If any 2026 team actually used serrated floor-edge skates/micro-grooved skid elements as part of tyre-squirt control, upgrade; otherwise keep as PARTIAL at most.

---

## 18. [PARTIAL] Central-pylon chimney for dual-mode exhaust blowing

**Cosine similarity:** 0.5895 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-001 (from `o3_rear_wing_1`)
- **Car area:** aero_rear_wing
- **Risk rating:** 

**In plain English:** We turn the rear-wing pylon into a hollow exhaust chimney that can aim the engine’s hot gasses under the wing in corners for extra grip, or straight backwards on the straights for low drag. A fast internal valve lets us swap modes almost instantly.

**Concept:** The single rear-wing pylon is built as a double-wall Inconel/CMC ‘chimney’. The tailpipe exits conventionally at XR≈395 but a splitter immediately behind the exit diverts the hot plume into two paths: (1) a convergent curved duct that rises inside the pylon and discharges through a 40 × 18 mm slot 60 mm ahead of the RW lower surface centreline, and (2) a straight continuation that vents rearwards. A rotary iris housed in the duct foot selects the path. Corner Mode closes the straight path, forcing the plume up the chimney to sheet under the mainplane, re-energising the boundary layer so higher flap AoA can be run without stall. Straight-Line Mode opens the rearward path and blanks the chimney, leaving the wing un-blown and low-drag. The pylon outer mould line still respects 25 mm Y-thickness and <5000 mm² Z-slice limits.

**Performance mechanism:** Redirecting ~80 g/s of 800 °C exhaust under the wing lifts local static pressure on the pressure side, delaying separation and letting us run +2.5° extra flap incidence—worth about 8-10 % more rear downforce in slow/medium corners (≈0.18 s/lap) with no cruise-drag penalty. Because the iris switches in <120 ms, drag for straights is unchanged and tyre thermal load in exits is reduced.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-019
- **Teams:** Ferrari
- **Car area:** aero_bodywork
- **Source:** [YouTube — (channel name not provided in transcript)](https://www.youtube.com/watch?v=E8j2jc4ezus) (confirmed)

**Description:** From the YouTube video (URL provided), ~5:30–10:30. The speaker explains Ferrari is intentionally positioning the differential as far rearward as possible to change the allowed rear ‘tail’ reference volume, creating a narrow region of legal bodywork behind/around the tailpipe. Ferrari uses this to run a diffuser extension/winglet with a slot gap that partially obstructs the exhaust outlet, and suggests the rules could even allow up to three sections below a certain height.

**Technical mechanism:** By moving the differential rearward within the permitted longitudinal window, Ferrari shifts the geometric ‘reference volume tail’ used to define where rear bodywork may exist. This unlocks a limited-width bodywork zone behind the exhaust tailpipe that normally would not be available. Ferrari then places a diffuser extension/winglet with a slot gap in this newly-available region, positioned so exhaust flow interacts with (and helps energize) the local flowfield over/through the element. The intent is to use persistent exhaust blowing to support diffuser effectiveness and rear aerodynamic loading (and/or allow a more aggressive rear wing) by increasing local flow energy and managing upwash/downwash interaction at the rear.

### Why they match

Both concepts aim to exploit exhaust flow interaction with rear aerodynamic surfaces to increase rear load/allow more aggressive aero (blown effect). However, the AI concept is a very specific dual-mode, switchable exhaust redirection through a rear-wing pylon “chimney” to blow under the rear wing, whereas REAL-019 is about creating a newly-legal bodywork region around/behind the tailpipe (via rearward differential packaging) to add a diffuser extension/winglet with a slot gap that partially obstructs/conditions the exhaust. The location, hardware, and (especially) the active path-switching iris mechanism are not present in REAL-019.

> **Review note:** Key difference: AI describes selectable/valved dual-path exhaust blowing into a rear-wing pylon slot (active exhaust routing). REAL-019 describes passive geometry enabled by packaging to place a winglet/diffuser extension near the exhaust. If Ferrari’s element includes any ducting into/through the pylon or any mode-switching of exhaust direction (unlikely/illegal), it could move toward MATCH; otherwise it’s only a thematic exhaust-aero interaction.

---

## 19. [PARTIAL] ‘Waterfall’ triple-terrace sidepod shoulder

**Cosine similarity:** 0.5894 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-012 (from `o3_bodywork_1`)
- **Car area:** aero_bodywork
- **Risk rating:** 

**In plain English:** Layered ledges on the sidepod catch and steer tyre wake so that cleaner air reaches the diffuser, giving steadier rear downforce as the race wears on.

**Concept:** Sculpt the sidepod upper shoulder into three discrete 15 mm ‘steps’ dropping rearwards. Each terrace edge is rounded to 50 mm to meet convex radius rules. The terraces purposefully intersect the predicted front-tyre wake path, guiding it downward and outward before it reaches the diffuser roof.

**Performance mechanism:** The stepped pressure gradients shepherd turbulent wheel wake away from the diffuser inlet, stabilising rear balance across fuel loads and adding ~0.06 s/lap from higher diffuser pressure coefficient. Because the terraces sit wholly inside RV-SIDEPOD, no aperture counts are used.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-005
- **Teams:** McLaren
- **Car area:** aero_floor
- **Source:** [PlanetF1](https://www.planetf1.com/features/f1-2026-bahrain-testing-analysis-red-bull-ferrari-mercedes-technical) (speculative)

**Description:** In the PlanetF1 Bahrain technical gallery, McLaren’s bib is described as featuring a stepped arrangement rather than a straight edge to change its impact on airflow.

**Technical mechanism:** A stepped bib modifies the local pressure gradient and triggers specific separation/vortex structures at the bib’s edge, which can be tuned to improve the underfloor’s robustness. The step can also help manage how the front-wheel wake and central stagnation region couple into the floor entry, improving consistency across steering lock and pitch changes.

### Why they match

Both concepts use a deliberately stepped geometry to manipulate local pressure gradients/separation structures and improve robustness by managing how front-wheel wake interacts with downstream aero. However, the AI concept applies steps to the sidepod upper shoulder to deflect tyre wake away from the diffuser inlet, while the real innovation is a stepped bib leading edge affecting floor entry flow; different component/location and likely different specific flow structures.

> **Review note:** Check whether reports/photos indicate McLaren’s stepped bib was explicitly aimed at wheel-wake management similar to the AI’s claim (downwash/outwash away from diffuser) versus primarily floor-entry/separation tuning. If the intent is broader wake management, PARTIAL stands; it is not a clean MATCH due to different car area and geometry.

---

## 20. [PARTIAL] Oil-breather mini blown-tail jet

**Cosine similarity:** 0.5741 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-008 (from `o3_powertrain_1`)
- **Car area:** powertrain
- **Risk rating:** 

**In plain English:** We point the engine’s legal crankcase breather up at the small tail surface, turning unavoidable vapour flow into a gentle jet that trims drag and helps rear stability.

**Concept:** Install a cyclone separator downstream of the crankcase that meters 2 g/s of warm vapour through a 6 mm ID nozzle angled 25° upward into the base of the tail plane. The single outlet is positioned at X=+10 mm, Y=0, Z=380 mm, satisfying breather location rules while doubling as a mild blowing jet.

**Performance mechanism:** The 150 °C vapour sheet energises tail-plane boundary layer, delaying separation at high AoA and cutting base drag ~5 counts. Because flow is mandated crankcase breathing, no performance loss elsewhere and oil consumption stays within 0.1 L/100 km limits.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-012
- **Teams:** Ferrari
- **Car area:** aero_bodywork
- **Source:** [YouTube — (channel name not provided in transcript)](https://www.youtube.com/watch?v=hs7PcFX-Tmw) (speculative)

**Description:** Video: https://www.youtube.com/watch?v=hs7PcFX-Tmw — ~06:10. Speaker notes a plate behind Ferrari’s exhaust tailpipe that appears to pull breather vapor plume upward, suggesting an aero effect; also described as difficult to copy because it relates to differential position in Ferrari’s gearbox casing.

**Technical mechanism:** A structural/aero plate placed aft of the exhaust can act as a flow-conditioning surface that alters local pressure/velocity fields, encouraging an upward-directed stream (observed via breather vapor) and potentially improving rear-end aero performance (e.g., energizing/redirecting flow into a desired path). Its feasibility/geometry is constrained by gearbox casing architecture (notably differential location), making it packaging-dependent.

### Why they match

Both describe using crankcase breather vapor (visible plume) as part of an aero effect at the rear of the car—redirecting it upward and potentially conditioning/energizing the flow near the tail. However, the AI concept proposes an explicit cyclone separator + metered 2 g/s jet through a dedicated nozzle aimed into the tail plane for boundary-layer energization, whereas the real innovation is a plate behind the exhaust that passively influences the local flow field and appears to pull an existing breather plume upward, with packaging tied to gearbox/differential layout. Same general idea (leveraging breather/vapor plume for aero), different specific implementation.

> **Review note:** Key decision point: whether Ferrari’s ‘plate’ is intentionally exploiting breather flow as a pseudo-blowing device (closer to MATCH) or is simply an aero plate whose effect is only observed via breather vapor visualization (more consistent with PARTIAL). The AI’s metered nozzle/cyclone detail is not present in the real description.

---

## 21. [PARTIAL] ‘Waterfall’ triple-terrace sidepod shoulder

**Cosine similarity:** 0.5628 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-012 (from `o3_bodywork_1`)
- **Car area:** aero_bodywork
- **Risk rating:** 

**In plain English:** Layered ledges on the sidepod catch and steer tyre wake so that cleaner air reaches the diffuser, giving steadier rear downforce as the race wears on.

**Concept:** Sculpt the sidepod upper shoulder into three discrete 15 mm ‘steps’ dropping rearwards. Each terrace edge is rounded to 50 mm to meet convex radius rules. The terraces purposefully intersect the predicted front-tyre wake path, guiding it downward and outward before it reaches the diffuser roof.

**Performance mechanism:** The stepped pressure gradients shepherd turbulent wheel wake away from the diffuser inlet, stabilising rear balance across fuel loads and adding ~0.06 s/lap from higher diffuser pressure coefficient. Because the terraces sit wholly inside RV-SIDEPOD, no aperture counts are used.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-040
- **Teams:** Alpine
- **Car area:** aero_bodywork
- **Source:** [Autosport](https://www.autosport.com/f1/news/newey-extreme-aston-red-bull-mercedes-early-technical-trends-f1-2026/10794309/) (speculative)

**Description:** Autosport contrasted Red Bull’s compact approach with Alpine’s apparently very wide sidepods that leave little floor edge exposed from above, described as featuring a ‘waterslide’ style upper surface.

**Technical mechanism:** A wide ‘waterslide’ top surface biases more mass flow down and outward over the rear floor/diffuser shoulders, using pressure-field shaping rather than maximum floor-edge exposure to manage rear-flow attachment. This can improve diffuser pumping by increasing static pressure above the diffuser exit (enhancing pressure differential), and can also provide a more stable flow field under yaw by keeping external streamlines attached over a broader surface. The concept trades some floor-edge exposure (and potentially some edge-vortex strength) for controlled downwash and robustness to ride-height/steering changes.

### Why they match

Both concepts focus on shaping the sidepod upper surface/shoulder to drive flow down and outward toward the rear floor/diffuser region for robustness and diffuser performance. However, the AI concept is specifically a triple-terrace stepped shoulder aimed at intercepting and redirecting front-tyre wake, while the real innovation is a broadly wide 'waterslide' sidepod philosophy (continuous surface, packaging/width choice) rather than a discrete stepped geometry.

> **Review note:** Key decision point: whether Alpine's 'waterslide' included distinct stepped/terraced features on the sidepod shoulder. If it was just a wide continuous downwash surface, treat as PARTIAL/NO_MATCH; if photos show a multi-step shoulder designed to manage tyre wake, it could move toward MATCH.

---

## 22. [PARTIAL] Central battery venturi tunnel

**Cosine similarity:** 0.5529 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-005 (from `o3_floor_1`)
- **Car area:** cooling
- **Risk rating:** 

**In plain English:** A small legal slot on the floor feeds a hidden tunnel past the battery.  Diffuser suction draws cooling air through the battery pack and out above the beam wing, cutting temperatures with no extra bodywork.

**Concept:** We cut the 1500 mm² ‘Floor Auxiliary’ aperture (C3.16.8) just ahead of XF = 950 and feed it into a 40 mm-high carbon duct running beneath the survival cell, across the tunnel keel.  The duct emerges into the low-pressure region under the beam wing, creating a venturi that sucks ambient air through a plate-fin cooler mounted directly on the battery case.

**Performance mechanism:** The pressure differential of ~1.5 kPa pulls 15 kg/s of air without any external inlet area, reducing cell ΔT by 12 °C on hot days and allowing longer full-deployment bursts, matching WISH-005 while avoiding sidepod drag.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-023
- **Teams:** Audi
- **Car area:** aero_floor
- **Source:** [YouTube — CHANNEL_NAME](https://www.youtube.com/watch?v=x7HE73ERnAE) (confirmed)

**Description:** Video: https://www.youtube.com/watch?v=x7HE73ERnAE — ~00:20-01:00. Speaker highlights 'slots in their tea tray' used to 'get more air underneath the car' as part of Audi’s concept.

**Technical mechanism:** Audi has cut slots/openings into the forward underbody ‘tea tray’ area so that additional mass flow can pass downward into the floor inlet region. This increases the amount of air available to the floor/venturi system, strengthening underfloor suction and downforce potential compared with a more sealed or less-permeable forward floor approach.

### Why they match

Both concepts involve adding deliberate openings/slots in the forward underbody area to route additional airflow downward into underfloor low-pressure regions, leveraging underfloor suction to move more mass flow. However, the AI concept is primarily a cooling scheme using a specific Floor Auxiliary aperture feeding a duct under the survival cell to exhaust under the beam wing and pull air through a battery-mounted cooler, whereas REAL-023 is an aero-focused T-tray slotting to increase underfloor airflow for downforce, not a dedicated cooling duct/venturi path.

> **Review note:** Key question: did Audi’s T-tray slots feed a dedicated cooling passage (battery/PU cooler) or only the general floor inlet? If only aero mass-flow to the venturi tunnels, this should stay PARTIAL/NO_MATCH rather than MATCH.

---

## 23. [PARTIAL] Sub-millimetre pressure-relief micro-slots inside wing chord

**Cosine similarity:** 0.5304 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-010 (from `o3_rear_wing_1`)
- **Car area:** aero_rear_wing
- **Risk rating:** 

**In plain English:** We hide hair-thin bleed slots within the legal wing thickness. They leak just enough air from the high-pressure side to keep flow attached on the suction side, letting us run the wing a touch steeper for more grip.

**Concept:** Laser-cut 0.4 mm wide chord-wise slots are machined into the pressure side skin of both mainplane and flap within the thickness of the laminate, connecting to 1 mm internal cavities that vent into the main 8-12 mm profile gap. The slots reside wholly inside the RV-RW-PROFILES volumes, terminated before external edge radii, remaining invisible to the FIA spherical gap gauge.

**Performance mechanism:** Tiny mass-flow through the slots re-energises the suction surface boundary layer, postponing stall by ~0.8° and enabling a slightly higher base wing setting, worth ~1 % more downforce without altering drag in SLM.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-006
- **Teams:** Alpine
- **Car area:** aero_floor
- **Source:** [PlanetF1](https://www.planetf1.com/features/f1-2026-bahrain-testing-analysis-red-bull-ferrari-mercedes-technical) (speculative)

**Description:** PlanetF1 notes the Alpine A526’s upper L-shaped deflector element features vertical slots leading down from the top edge to help with pressure distribution across its span.

**Technical mechanism:** Slotting a deflector can reduce spanwise pressure gradients and delay separation by re-energizing the boundary layer (or by ‘leaking’ pressure from the high-pressure side to the low-pressure side in a controlled way). In practice it allows the element to run at a more aggressive effective angle/curvature without stalling, maintaining a cleaner, more coherent vortex/flow structure that conditions the downstream floor edge and rear bodywork feed.

### Why they match

Both concepts use small slots as a controlled pressure-leak/bleed to modify pressure distribution and help delay separation by effectively re-energizing the boundary layer, allowing a more aggressive aero setting without stalling. However, the AI concept is specifically sub-millimetre chord-wise micro-slots embedded within rear-wing profiles and venting into internal cavities/profile gaps (and intended to be invisible to gauges), whereas the real item is visible vertical slots in an Alpine upper L-shaped floor deflector element (different geometry, scale, and car area).

> **Review note:** Key differences: rear wing vs floor deflector; chord-wise micro-slots hidden inside laminate vs vertical open slots from the top edge. If REAL-006 slots are primarily for spanwise pressure distribution rather than internal venting/micro-bleed through a skin, this should likely be NO_MATCH; if they demonstrably act as boundary-layer re-energizing pressure-bleed slots, PARTIAL is appropriate.

---

## 24. [PARTIAL] Torsion-spring snap SLM actuator housed in shark-fin

**Cosine similarity:** 0.5043 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-008 (from `o3_rear_wing_1`)
- **Car area:** electronics
- **Risk rating:** 

**In plain English:** We store energy in a big spring inside the fin and release it like a mousetrap to flick the wing open ultra-fast, then rewind it later. The quicker move saves straight-line time and, paired with a short power pause, keeps the rear tyres happy.

**Concept:** The shark-fin engine cover hides a carbon-steel torsion bar wound during pit-lane departure. An electric clutch (the single allowed actuator) releases the spring to flip the flap from Corner to SLM in 60 ms; a small motor re-winds it afterwards. Housing the mechanism high and far forward doubles as a lateral mass damper. The FIA ECU command is synchronised with a 70 kW MGU-K power dip so tyre load change is smoother.

**Performance mechanism:** Faster transition means the wing is in low-drag state for an extra 70 m per DRS zone—≈0.04 s. Coordinating with a brief torque dip prevents rear-axle unload spikes, protecting tyres and allowing earlier throttle re-application.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-020
- **Teams:** Ferrari
- **Car area:** aero_rear_wing
- **Source:** [YouTube — (channel name not provided in transcript)](https://www.youtube.com/watch?v=E8j2jc4ezus) (confirmed)

**Description:** From the YouTube video (URL provided), ~10:30–15:30. The speaker describes Ferrari rotating rear wing elements by almost 180° in the straight-line mode. They explain this is legal because the current rules require only a fixed rotation axis aligned with the car’s lateral axis (Y-axis), and in straight-line mode the elements do not need to remain inside the normal rear-wing regulation box that applies in cornering mode.

**Technical mechanism:** Ferrari exploits rear-wing adjuster rules that (a) only require a fixed hinge axis aligned to the Y-axis (with no tight positional constraint near the trailing edge) and (b) relax the requirement for the adjusted elements to lie within the standard rear-wing volume in straight-line mode. This enables a very large flap motion (approaching 180° rotation) to achieve a major reduction in effective incidence/camber, rapidly shedding rear downforce and drag. The speaker further links the effect to managing the rear’s overall flow structure: the large flap rotation can reduce rear-wing loading and alter the rear wake/upwash interaction with exhaust-driven flow, improving straight-line efficiency.

### Why they match

Both describe an aggressive straight-line rear-wing mode transition (Corner -> SLM) involving a very large flap movement/flip to shed drag quickly. However, the AI concept’s novelty is mainly the torsion-spring snap actuator packaged in the shark-fin plus ECU/MGU-K torque-dip synchronization and mass-damper claim, while the real innovation is specifically Ferrari’s near-180° flap rotation enabled by exploiting relaxed hinge-axis/volume constraints. The AI does not clearly predict the same regulatory loophole/geometry, so it’s not an exact match.

> **Review note:** Key question: does the AI’s “flip the flap from Corner to SLM in 60 ms” imply a near-180° rotation like Ferrari’s, or is it just generic fast actuation? If the AI text elsewhere (not shown) specifies ~180°/inversion or relaxed box/axis constraints, upgrade toward MATCH; otherwise keep as PARTIAL because the mechanism/packaging differs.

---
