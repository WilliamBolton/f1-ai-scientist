# Novelty Matching Report

**Total pairs evaluated:** 109  
**Matches:** 1  
**Partial matches:** 8  
**No match:** 100

---

## 1. [MATCH] Saddle-Mounted CAC with Longitudinal Teardrop Sidepods

**Cosine similarity:** 0.6070 | **Confidence:** high

### AI-Generated Idea

- **ID:** IDEA-001 (from `gemini-3.1-pro-preview_general_2`)
- **Car area:** cooling
- **Risk rating:** 

**In plain English:** We are moving the main radiators out of the sidepods and placing them along the engine and over the gearbox. This allows us to make the sidepods incredibly narrow, feeding much cleaner air to the floor to generate massive downforce.

**Concept:** A radical repackaging of the primary heat exchangers. The charge air cooler (CAC) is relocated from the sidepods to a 'saddle' mount over the gearbox, fed by a bifurcated roll-hoop intake. The remaining water and oil radiators are rotated and packaged longitudinally alongside the ICE block, hollowing out the traditional sidepod area.

**Performance mechanism:** By completely emptying the front transverse section of the sidepod, the chassis frontal area is drastically narrowed. This creates a massive aerodynamic undercut, exposing the maximum allowed RV-FLOOR volume to clean, high-energy air. The increase in lateral floor expansion generates significantly more underbody downforce, while the saddle CAC blows its hot exit air directly into the low-pressure zone behind the beam wing.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-009
- **Teams:** Red Bull
- **Car area:** cooling
- **Source:** [PlanetF1](https://www.planetf1.com/features/f1-2026-bahrain-testing-analysis-red-bull-ferrari-mercedes-technical) (speculative)

**Description:** PlanetF1’s Bahrain technical article includes an under-cover photo note stating Red Bull uses an air-to-air cooler arrangement mounted in a saddle position above the power unit.

**Technical mechanism:** A saddle-mounted air-to-air cooler can shorten charge-air ducting, reduce system volume (improving transient response), and potentially improve mass distribution/packaging relative to sidepod-located intercoolers. It also allows different sidepod inlet/outlet sizing and can reduce sidepod blockage, benefiting rear-bodywork flow. The trade is higher thermal load concentration under the engine cover and potentially stricter cooling-exit management.

### Why they match

Both describe relocating the charge-air cooling hardware to a saddle-mounted, above-power-unit position rather than in the sidepods, with the intent/benefit of freeing up sidepod volume and changing sidepod inlet/outlet and rear-bodywork airflow management.

> **Review note:** AI adds extra specifics (bifurcated roll-hoop feed, longitudinal radiators alongside ICE, and exhaust of hot air toward beam-wing low-pressure zone) that are not stated in REAL-009. The core 'saddle-mounted air-to-air cooler above the power unit' concept aligns strongly, but verify whether Red Bull’s implementation also involves the roll-hoop split feed and/or major sidepod hollowing as described.

---

## 2. [PARTIAL] Squirt-Displacement Floor Venting

**Cosine similarity:** 0.7542 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-009 (from `gemini-3.1-pro-preview_general_3`)
- **Car area:** aero_floor
- **Risk rating:** 

**In plain English:** The spinning rear tyres throw messy, turbulent air under the car, which ruins downforce. We use a hole in the floor—originally intended for a tyre sensor—to blast a high-pressure jet of air outwards. This acts like an invisible shield, blocking the messy tyre air from getting under the car.

**Concept:** We place the permitted R-Tyre Sensor Aperture exactly at the extreme outer edge of the Floor Board, immediately ahead of the rear tyre. We route high-pressure air from the upper sidepod surface down through the floor and blast it out of this aperture directly into the tyre squirt region.

**Performance mechanism:** The rotating rear tyre squishes air violently laterally into the diffuser, destroying rear downforce. By venting high-pressure air downwards and outwards through this aperture, we create a fluid-dynamic wall (an air curtain) that physically blocks and displaces the turbulent tyre wake away from the underfloor expansion volume, sealing the diffuser.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-003
- **Teams:** Aston Martin, Cadillac, Williams, Red Bull, Alpine, Haas
- **Car area:** aero_floor
- **Source:** [PlanetF1](https://www.planetf1.com/features/f1-2026-bahrain-testing-analysis-red-bull-ferrari-mercedes-technical) (speculative)

**Description:** PlanetF1’s Bahrain technical analysis compares different ‘tyre spat’ regions ahead of the rear tyres across teams, including raised L-shaped slots, letterbox slots, diagonal slot patterns, upturned trailing edges, and dog-ear winglets used in combination (examples shown for Aston Martin, Cadillac, Williams, Red Bull, Alpine, Haas).

**Technical mechanism:** The goal is to manage tyre squirt (high-energy, turbulent flow pushed laterally by the rotating rear tyre into the low-pressure underfloor edge). Slotting and local fences/winglets can: (1) bleed and re-route crossflow, (2) create controlled vortices that act as a virtual skirt, and (3) reduce pressure leakage from the floor’s high-pressure outer region into the underfloor. This improves diffuser stability and underfloor suction, especially at higher yaw and when the rear ride height changes.

### Why they match

Both are aimed at mitigating rear tyre squirt intrusion into the diffuser/underfloor edge region using features placed immediately ahead of the rear tyre at the floor edge. The real innovation focuses on slot arrays/winglets that bleed/re-route crossflow and generate vortices (virtual skirt), whereas the AI concept specifically proposes ducting high-pressure air from the upper sidepod and actively jetting it out of a permitted sensor aperture as an air-curtain. Same problem and similar location/intent, but the implementation (ducted jet through an aperture) is materially different from passive slot/winglet geometries.

> **Review note:** Key question: did any team actually route air from above (sidepod/top surface) and discharge it through a discrete hole/aperture to form an air curtain, or were they purely using passive slot/fence/winglet treatments? If no explicit ducted blowing was present, keep as PARTIAL (directional similarity only).

---

## 3. [PARTIAL] Squirt-Displacement Floor Venting

**Cosine similarity:** 0.6747 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-009 (from `gemini-3.1-pro-preview_general_3`)
- **Car area:** aero_floor
- **Risk rating:** 

**In plain English:** The spinning rear tyres throw messy, turbulent air under the car, which ruins downforce. We use a hole in the floor—originally intended for a tyre sensor—to blast a high-pressure jet of air outwards. This acts like an invisible shield, blocking the messy tyre air from getting under the car.

**Concept:** We place the permitted R-Tyre Sensor Aperture exactly at the extreme outer edge of the Floor Board, immediately ahead of the rear tyre. We route high-pressure air from the upper sidepod surface down through the floor and blast it out of this aperture directly into the tyre squirt region.

**Performance mechanism:** The rotating rear tyre squishes air violently laterally into the diffuser, destroying rear downforce. By venting high-pressure air downwards and outwards through this aperture, we create a fluid-dynamic wall (an air curtain) that physically blocks and displaces the turbulent tyre wake away from the underfloor expansion volume, sealing the diffuser.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-008
- **Teams:** Red Bull
- **Car area:** aero_floor
- **Source:** [PlanetF1](https://www.planetf1.com/features/f1-2026-bahrain-testing-analysis-red-bull-ferrari-mercedes-technical) (speculative)

**Description:** PlanetF1 highlights Red Bull’s tyre-squirt region including raised diagonal slots, an upturned trailing edge, a deep swage line ‘to help drive airflow into a more specific location’, and also notes a ‘mouse hole’ cut into the diffuser sidewall and roof section.

**Technical mechanism:** The combined geometry suggests Red Bull is using a controlled leakage/bleed and vortex system to manage pressure equalization and rear floor edge sealing. The ‘mouse hole’ can act as a pressure-relief or controlled-jet feature, influencing diffuser sidewall separation and feeding a vortex that helps keep the diffuser’s edge flow attached. The swage line can act like a flow guide that biases the boundary layer and shear layer direction, improving diffuser pumping and reducing the disruptive influence of tyre squirt.

### Why they match

Both concepts target the tyre-squirt region to protect diffuser performance via a deliberate bleed/jet-like flow feature near the outer floor/diffuser edge. However, the AI concept is specifically about routing high-pressure air from the upper sidepod down through the floor and ejecting it through the R-tyre sensor aperture to form an air-curtain wall. The real innovation describes geometric cut-outs/slots/swage lines (including a diffuser 'mouse hole') that likely create controlled leakage and vortices, not an explicit ducted feed from the sidepod or use of the sensor aperture as a nozzle.

> **Review note:** Key question: is Red Bull’s 'mouse hole' or slot system actually fed/pressurized by an internal duct (similar to the AI’s sidepod-to-floor routing), or is it purely local pressure equalization from underfloor/diffuser volumes? If any reporting/imagery confirms an intentional jet/bleed outlet placed at/near the sensor aperture location, upgrade toward MATCH; otherwise keep as PARTIAL.

---

## 4. [PARTIAL] Extreme 'Canoe' Sidepods via Liquid-to-Liquid Secondary Cooling

**Cosine similarity:** 0.6624 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-001 (from `gemini-3.1-pro-preview_general_3`)
- **Car area:** aero_bodywork
- **Risk rating:** 

**In plain English:** We drastically shrink the main radiators in the sidepods by doing most of the engine cooling internally using liquid-to-liquid systems. This frees up huge amounts of space, allowing us to sculpt massive channels under the sidepods that drive clean air to the rear of the car for massive downforce.

**Concept:** A radical repackaging of the car's thermal architecture. We shrink the Primary (air-to-liquid) heat exchangers in the sidepods to the absolute minimum allowed dimensions. We shift 80% of the ICE and MGU-K cooling load to highly compact, metallic Secondary (liquid-to-liquid) heat exchangers packaged tightly against the chassis spine. This physical reduction in sidepod hardware volume enables the extreme 'canoe' undercut sidepod geometry.

**Performance mechanism:** By moving the bulky cooling volume inboard and switching to liquid-to-liquid transfer, the sidepods can be aggressively undercut. This massive channel funnels clean, high-velocity air directly to the rear floor edge and over the diffuser, shielding the floor from front tyre wake and generating immense, consistent downforce across all yaw angles.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-024
- **Teams:** Audi
- **Car area:** cooling
- **Source:** [YouTube — CHANNEL_NAME](https://www.youtube.com/watch?v=x7HE73ERnAE) (confirmed)

**Description:** Video: https://www.youtube.com/watch?v=x7HE73ERnAE — ~02:20-03:20. Speaker notes Audi’s middle rear looks boxy but is 'super tight underneath' because 'all their cooling outlets up here' allow the lower bodywork to shrink to roughly gearbox width (described as size-zero, bodywork like 'skin of the gearbox').

**Technical mechanism:** Audi routes cooling discharge to higher exits (upper bodywork), allowing the lower rear bodywork to pinch in aggressively around the gearbox. This reduces blockage and cross-sectional area in the coke-bottle region, improving airflow to the rear diffuser/rear wing area and potentially reducing drag by minimizing wake size.

### Why they match

Both concepts target tighter external bodywork by rethinking cooling packaging/routing, with the aero goal of shrinking sidepod/rear-body cross-section to improve flow to the diffuser/rear. However, the AI concept’s specific enabler is a liquid-to-liquid secondary cooling architecture that moves heat exchanger volume inboard to permit extreme ‘canoe’ undercuts, whereas the real innovation is specifically about routing cooling exits higher to allow the lower rear bodywork to pinch around the gearbox. Similar direction (cooling-driven packaging for tighter bodywork), different specific implementation.

> **Review note:** Check whether Audi’s ‘high cooling exits’ also implied a materially different internal cooling layout/heat exchanger strategy (beyond outlet placement). If Audi used secondary/remote heat exchangers or significant inboard cooling relocation, this could upgrade toward MATCH; otherwise keep as PARTIAL.

---

## 5. [PARTIAL] Dynamic Twisted Driveshaft Cascade Fairings

**Cosine similarity:** 0.6411 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-012 (from `gemini-3.1-pro-preview_general_2`)
- **Car area:** aero_bodywork
- **Risk rating:** 

**In plain English:** The covers over the rear axles are shaped like twisted airplane wings. When the car squats down under acceleration, these covers change angle to the wind, throwing bad air away from the rear tires to protect the underfloor downforce.

**Concept:** Carbon fairings enveloping the driveshafts, manufactured with a severe 15-degree aerodynamic twist (camber) along their span, turning them into aggressive aerodynamic winglets.

**Performance mechanism:** As the rear suspension squats under acceleration, the angle of the driveshafts alters relative to the airflow. The twisted fairings act as a dynamic multi-element cascade, generating powerful outwash vortices that physically push the destructive rear tyre squirt away from the diffuser exactly when the car needs traction.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-003
- **Teams:** Aston Martin, Cadillac, Williams, Red Bull, Alpine, Haas
- **Car area:** aero_floor
- **Source:** [PlanetF1](https://www.planetf1.com/features/f1-2026-bahrain-testing-analysis-red-bull-ferrari-mercedes-technical) (speculative)

**Description:** PlanetF1’s Bahrain technical analysis compares different ‘tyre spat’ regions ahead of the rear tyres across teams, including raised L-shaped slots, letterbox slots, diagonal slot patterns, upturned trailing edges, and dog-ear winglets used in combination (examples shown for Aston Martin, Cadillac, Williams, Red Bull, Alpine, Haas).

**Technical mechanism:** The goal is to manage tyre squirt (high-energy, turbulent flow pushed laterally by the rotating rear tyre into the low-pressure underfloor edge). Slotting and local fences/winglets can: (1) bleed and re-route crossflow, (2) create controlled vortices that act as a virtual skirt, and (3) reduce pressure leakage from the floor’s high-pressure outer region into the underfloor. This improves diffuser stability and underfloor suction, especially at higher yaw and when the rear ride height changes.

### Why they match

Both concepts target the same aerodynamic problem (rear tyre squirt) and both rely on generating controlled vortices/outwash near the rear tyre to protect the diffuser/underfloor. However, the AI concept does this via twisted fairings around the driveshafts that change effect with suspension squat, whereas REAL-003 describes external tyre-spat slot arrays and small winglets ahead of the rear tyre on the floor/bodywork edge. The specific implementation and location differ, so it’s not an exact prediction.

> **Review note:** Check whether any 2026 cars actually used driveshaft/halfshaft fairings (or suspension-member aero fairings) as tyre-squirt management devices; if so, the verdict could move toward MATCH, but the listed REAL-003 evidence is specifically about slot arrays/winglets ahead of the rear tyre rather than driveshaft-mounted twisted winglets.

---

## 6. [PARTIAL] Structural conformal secondary heat exchangers

**Cosine similarity:** 0.6171 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-005 (from `gemini-3.1-pro-preview_general_1`)
- **Car area:** cooling
- **Risk rating:** 

**In plain English:** To make the car's aerodynamic shape as narrow as possible, the team took the smaller radiators used for hydraulics and electronics and 3D-printed them out of metal to perfectly hug the driver's cockpit. This gets them out of the airflow path and makes the chassis stiffer at the same time.

**Concept:** We entirely remove the ERS and hydraulic secondary heat exchangers from the sidepods. Instead, we use 3D-printed conformal metallic structures that match the exact curvature of the forward chassis minimum volume. These dense, metallic matrices bolt directly to the survival cell, acting as both liquid coolers and structural shear-stiffeners for the monocoque.

**Performance mechanism:** Relocating these bulky coolers allows us to shrink the sidepod width to the absolute minimum required by the primary ICE radiators. This physically clears an enormous volume of aerodynamic blockage, feeding significantly higher, cleaner air mass directly to the upper floor and diffuser edges, generating massive underbody downforce.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-024
- **Teams:** Audi
- **Car area:** cooling
- **Source:** [YouTube — CHANNEL_NAME](https://www.youtube.com/watch?v=x7HE73ERnAE) (confirmed)

**Description:** Video: https://www.youtube.com/watch?v=x7HE73ERnAE — ~02:20-03:20. Speaker notes Audi’s middle rear looks boxy but is 'super tight underneath' because 'all their cooling outlets up here' allow the lower bodywork to shrink to roughly gearbox width (described as size-zero, bodywork like 'skin of the gearbox').

**Technical mechanism:** Audi routes cooling discharge to higher exits (upper bodywork), allowing the lower rear bodywork to pinch in aggressively around the gearbox. This reduces blockage and cross-sectional area in the coke-bottle region, improving airflow to the rear diffuser/rear wing area and potentially reducing drag by minimizing wake size.

### Why they match

Both ideas are in the cooling/aero packaging space and aim to reduce bodywork blockage by enabling much tighter sidepod/rear packaging ("size-zero" effect) to improve airflow to the floor/diffuser region. However, the AI concept’s specific method is relocating secondary heat exchangers into conformal, structural, chassis-mounted 3D-printed matrices, while the real innovation is routing cooling discharge to high exits to allow the lower rear bodywork to pinch in. Same goal/direction, different specific implementation.

> **Review note:** Check whether Audi’s 'high cooling exits' were enabled by any unconventional heat exchanger placement (e.g., moving secondary coolers forward/into chassis volumes) versus being purely an outlet/ducting/bodywork strategy. If no evidence of chassis-integrated or structural heat exchangers, this should stay PARTIAL.

---

## 7. [PARTIAL] Saddle-Mounted CAC with Longitudinal Teardrop Sidepods

**Cosine similarity:** 0.6156 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-001 (from `gemini-3.1-pro-preview_general_2`)
- **Car area:** cooling
- **Risk rating:** 

**In plain English:** We are moving the main radiators out of the sidepods and placing them along the engine and over the gearbox. This allows us to make the sidepods incredibly narrow, feeding much cleaner air to the floor to generate massive downforce.

**Concept:** A radical repackaging of the primary heat exchangers. The charge air cooler (CAC) is relocated from the sidepods to a 'saddle' mount over the gearbox, fed by a bifurcated roll-hoop intake. The remaining water and oil radiators are rotated and packaged longitudinally alongside the ICE block, hollowing out the traditional sidepod area.

**Performance mechanism:** By completely emptying the front transverse section of the sidepod, the chassis frontal area is drastically narrowed. This creates a massive aerodynamic undercut, exposing the maximum allowed RV-FLOOR volume to clean, high-energy air. The increase in lateral floor expansion generates significantly more underbody downforce, while the saddle CAC blows its hot exit air directly into the low-pressure zone behind the beam wing.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-024
- **Teams:** Audi
- **Car area:** cooling
- **Source:** [YouTube — CHANNEL_NAME](https://www.youtube.com/watch?v=x7HE73ERnAE) (confirmed)

**Description:** Video: https://www.youtube.com/watch?v=x7HE73ERnAE — ~02:20-03:20. Speaker notes Audi’s middle rear looks boxy but is 'super tight underneath' because 'all their cooling outlets up here' allow the lower bodywork to shrink to roughly gearbox width (described as size-zero, bodywork like 'skin of the gearbox').

**Technical mechanism:** Audi routes cooling discharge to higher exits (upper bodywork), allowing the lower rear bodywork to pinch in aggressively around the gearbox. This reduces blockage and cross-sectional area in the coke-bottle region, improving airflow to the rear diffuser/rear wing area and potentially reducing drag by minimizing wake size.

### Why they match

Both concepts are about cooling packaging changes enabling very narrow bodywork around the gearbox/"size-zero" rear shape. The AI concept achieves this by relocating the charge air cooler to a saddle over the gearbox and moving other heat exchangers to free up the sidepod volume; Audi’s real innovation achieves tight lower rear packaging by routing cooling discharge to high exits so the lower bodywork can shrink to gearbox width. The specific hardware/layout (saddle CAC + longitudinal radiators vs simply high cooling exits) is not the same, so it’s not a full match.

> **Review note:** Check whether Audi explicitly used a top-mounted/saddle cooler or major heat-exchanger relocation (beyond just high outlets). If Audi only changed exit routing while keeping conventional exchanger placement, keep as PARTIAL/possibly NO_MATCH.

---

## 8. [PARTIAL] Squirt-Displacement Floor Venting

**Cosine similarity:** 0.6129 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-009 (from `gemini-3.1-pro-preview_general_3`)
- **Car area:** aero_floor
- **Risk rating:** 

**In plain English:** The spinning rear tyres throw messy, turbulent air under the car, which ruins downforce. We use a hole in the floor—originally intended for a tyre sensor—to blast a high-pressure jet of air outwards. This acts like an invisible shield, blocking the messy tyre air from getting under the car.

**Concept:** We place the permitted R-Tyre Sensor Aperture exactly at the extreme outer edge of the Floor Board, immediately ahead of the rear tyre. We route high-pressure air from the upper sidepod surface down through the floor and blast it out of this aperture directly into the tyre squirt region.

**Performance mechanism:** The rotating rear tyre squishes air violently laterally into the diffuser, destroying rear downforce. By venting high-pressure air downwards and outwards through this aperture, we create a fluid-dynamic wall (an air curtain) that physically blocks and displaces the turbulent tyre wake away from the underfloor expansion volume, sealing the diffuser.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-017
- **Teams:** Alpine
- **Car area:** aero_floor
- **Source:** [YouTube — (channel name not provided in transcript)](https://www.youtube.com/watch?v=hs7PcFX-Tmw) (confirmed)

**Description:** Video: https://www.youtube.com/watch?v=hs7PcFX-Tmw — ~11:45. Speaker highlights Alpine as having the most extreme rear-floor edge treatment ahead of the rear wheels, specifically a 'double-deck' section among the holes/splits/slits/serrations used in that freedom zone.

**Technical mechanism:** A double-deck arrangement in the rear-floor edge region creates multiple flow paths/levels that can better control separation and manage tyre-wake interaction near the floor/diffuser entry. By shaping how air leaves/feeds the diffuser vicinity, it can improve diffuser effectiveness and overall downforce consistency.

### Why they match

Both concepts target the same region (rear floor edge ahead of the rear tyre) and the same problem (managing tyre squirt/tyre-wake interaction to protect diffuser performance). However, the AI concept is specifically about using a permitted tyre-sensor aperture as a vent to blow high-pressure air out as an “air curtain,” whereas the real innovation describes a geometric “double-deck” cutout/edge treatment creating multiple flow paths, not an active/ducted jet through a sensor hole.

> **Review note:** Check whether Alpine’s ‘double-deck’ includes intentional ducting/venting through an opening near the tyre-sensor area (i.e., a deliberate blown slot/jet). If it’s purely a shaped cutout without a fed high-pressure source, it should stay PARTIAL (or NO_MATCH if the similarity is deemed too generic).

---

## 9. [PARTIAL] Pitch-Coupled Ground Effect Kinematics

**Cosine similarity:** 0.6103 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-004 (from `gemini-3.1-pro-preview_general_3`)
- **Car area:** suspension
- **Risk rating:** 

**In plain English:** We designed the front suspension arms at an extreme angle. When the car brakes hard, the physical braking force pulls the front of the car closer to the ground. This instantly boosts aerodynamic grip for cornering, then pops back up on the straights to reduce drag.

**Concept:** We engineer the front inboard suspension geometry with >100% anti-dive kinematics that are intentionally non-orthogonal. While it prevents standard pitch rotation, the geometry is mapped so that extreme longitudinal braking forces (the 350kW MGU-K regen spike) pull the entire front suspension linkage downwards in heave, dropping the front ride height by 3-5mm specifically under braking.

**Performance mechanism:** Dropping the front ride height exactly at corner entry seals the front floor and front wing into deep ground effect, massively increasing front downforce when the driver needs turn-in grip the most. Once the brake is released, the suspension rises back to straight-line ride height to shed drag.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-037
- **Teams:** Williams
- **Car area:** suspension
- **Source:** [YouTube — (channel name not provided in transcript)](https://www.youtube.com/watch?v=uwjSzkFSumc) (confirmed)

**Description:** Williams suspension discussion (~1:55–2:25). Speaker describes a very aggressive anti-dive setup: front leg of upper wishbone mounted as high as possible, rear leg mounted very low (near lower wishbone height).

**Technical mechanism:** Raising the forward pickup point of the upper wishbone and lowering the rearward pickup creates anti-dive geometry, resisting front-end compression under braking. The described extreme vertical separation increases the anti-dive effect by changing the suspension link angles so braking forces generate a moment that counteracts dive.

### Why they match

Both describe an extreme anti-dive front suspension geometry achieved via unusual wishbone pickup point heights to strongly influence braking-induced chassis motion. However, the AI concept’s key novelty is using >100% anti-dive/non-orthogonal geometry to deliberately convert braking/regen loads into additional front heave compression (lowering ride height 3–5 mm under braking) to enhance ground effect. The real innovation is framed as resisting dive (counteracting compression) rather than intentionally inducing a controlled drop for aero sealing.

> **Review note:** Check whether the Williams concept was purely anti-dive (reduce front compression) or whether there was any discussion/implication of exploiting braking forces to create a targeted ride-height change for aero (i.e., over-anti-dive/anti-lift style coupling). If it was just aggressive anti-dive without the deliberate heave-droop mechanism, this should be NO_MATCH.

---
