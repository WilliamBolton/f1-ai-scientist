# Novelty Matching Report

**Total pairs evaluated:** 219  
**Matches:** 0  
**Partial matches:** 30  
**No match:** 189

---

## 1. [PARTIAL] Internal 'Hanger-Vane' Manifold

**Cosine similarity:** 0.6966 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-F1-2026-001 (from `gemini-3-flash-preview_floor_1`)
- **Car area:** aero_floor
- **Risk rating:** 

**In plain English:** We are turning the internal support brackets of the floor into hidden aerodynamic wings. These 'hangers' guide high-speed air into the diffuser, helping the car generate more downforce without the usual risk of the airflow 'stalling' during heavy braking or cornering.

**Concept:** Utilizing the eight 'Hangers' permitted by C3.5.13(b) not as structural rods, but as high-aspect-ratio aerodynamic turning vanes. These vanes are situated in the internal volume between the sidepod's lower surface and the floor's upper surface. They are shaped with cambered profiles to aggressively turn air from the high-pressure sidepod undercut inward toward the floor centerline and rearward toward the diffuser kick-line. Because they are classified as Floor Auxiliary Components, they are exempt from the C3.2.4 single-section and single-volume rules.

**Performance mechanism:** By turning high-energy air that would otherwise stay outside the 'coke-bottle' inward, we can energize the floor upper-surface flow. This creates a higher pressure differential across the diffuser roof, delaying flow separation and allowing for a more aggressive diffuser expansion angle ('kick-line'). This directly addresses the need for high-yaw and high-pitch flow attachment (PERF-2026-003).

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-007
- **Teams:** Ferrari
- **Car area:** aero_floor
- **Source:** [PlanetF1](https://www.planetf1.com/features/f1-2026-bahrain-testing-analysis-red-bull-ferrari-mercedes-technical) (speculative)

**Description:** PlanetF1 describes six vortex generators added to the inboard leading edge of the vertical section of Ferrari’s deflector array, and horizontal blades between floor strakes visible in the same region on the SF-26.

**Technical mechanism:** Small vortex generators at the inboard leading edge can create controlled streamwise vortices that energize the local boundary layer and help ‘organize’ the front-floor/deflector wake into stable, high-energy structures. Combined with extra horizontal blades, Ferrari can better shape the shear layers feeding the floor edge, improving sealing (reducing lateral pressure leakage) and increasing diffuser mass flow. This is especially valuable with reduced 2026 ground-effect reliance and higher sensitivity to wheel-wake interactions.

### Why they match

Both concepts target the same region (floor/deflector/sidepod undercut interface) and aim to improve floor/diffuser performance by conditioning/energizing flow with added internal aero elements. However, the AI concept is a very specific reinterpretation of permitted 'hangers' as internal high-aspect-ratio turning vanes inside the sidepod-to-floor gap to drive flow inboard toward the diffuser kick-line, whereas the real innovation is Ferrari adding small inboard leading-edge vortex generators and extra horizontal blades on the deflector array to generate vortices and better shape/seal the floor-edge flow. Similar goal and area, different specific hardware and mechanism (turning vanes vs VG/blades).

> **Review note:** Check whether Ferrari’s added horizontal blades/deflector features are actually located in an internal undercut-to-floor volume and function as strong turning vanes (inboard turning) rather than primarily vortex generators/sealing devices. If Ferrari’s elements are just external deflector VGs/blades, this should stay PARTIAL (or possibly NO_MATCH).

---

## 2. [PARTIAL] Ceramic Shrouded Wastegate Ejector

**Cosine similarity:** 0.6671 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-004 (from `gemini-3-flash-preview_cooling_1`)
- **Car area:** aero_rear_wing
- **Risk rating:** 

**In plain English:** Wraps the exhaust wastegate in a specially shaped, thick insulation that acts like a jet nozzle. When the engine is at full power, it blows high-speed exhaust gas under the rear wing, pulling more air through the diffuser to give the car extra grip when accelerating out of corners.

**Concept:** Utilizing the exception for thick thermal insulation (C15.6.3), we design an ultra-thick ceramic-composite shroud around the wastegate exit pipe. This shroud is aerodynamically shaped into a convergent nozzle. It sits within the 'EC Rocket' aperture (C3.16.13) and directs high-velocity wastegate pulses directly into the low-pressure region beneath the beam wing.

**Performance mechanism:** When the wastegate opens (during full-throttle, high-RPM acceleration), it ejects high-velocity exhaust gas. By nozzle-shaping the insulation, we turn this into a 'blown beam wing' effect. The high-energy gas entrains the surrounding air, increasing the velocity of flow through the diffuser. This generates a temporary spike in downforce exactly when the car is traction-limited on corner exit, improving 0-200km/h acceleration.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-019
- **Teams:** Ferrari
- **Car area:** aero_bodywork
- **Source:** [YouTube — (channel name not provided in transcript)](https://www.youtube.com/watch?v=E8j2jc4ezus) (confirmed)

**Description:** From the YouTube video (URL provided), ~5:30–10:30. The speaker explains Ferrari is intentionally positioning the differential as far rearward as possible to change the allowed rear ‘tail’ reference volume, creating a narrow region of legal bodywork behind/around the tailpipe. Ferrari uses this to run a diffuser extension/winglet with a slot gap that partially obstructs the exhaust outlet, and suggests the rules could even allow up to three sections below a certain height.

**Technical mechanism:** By moving the differential rearward within the permitted longitudinal window, Ferrari shifts the geometric ‘reference volume tail’ used to define where rear bodywork may exist. This unlocks a limited-width bodywork zone behind the exhaust tailpipe that normally would not be available. Ferrari then places a diffuser extension/winglet with a slot gap in this newly-available region, positioned so exhaust flow interacts with (and helps energize) the local flowfield over/through the element. The intent is to use persistent exhaust blowing to support diffuser effectiveness and rear aerodynamic loading (and/or allow a more aggressive rear wing) by increasing local flow energy and managing upwash/downwash interaction at the rear.

### Why they match

Both concepts exploit exhaust/wastegate flow to energize rear aerodynamics in the diffuser/beam-wing region via a nearby bodywork element (a blown/energized diffuser extension/winglet concept). However, the AI concept is specifically about shaping an ultra-thick ceramic insulation shroud into a convergent nozzle within a particular aperture to create a pulsed wastegate ejector aimed under the beam wing. The real innovation is about differential packaging to unlock a legal bodywork zone behind/around the tailpipe and adding a diffuser extension/winglet with a slot gap that partially obstructs the exhaust outlet, using persistent exhaust interaction rather than a wastegate-nozzle/insulation trick.

> **Review note:** Key distinction: AI relies on wastegate pulses and nozzle-shaped thermal insulation as the mechanism; Ferrari’s is a packaging/rule-volume exploit enabling a winglet/diffuser extension near the tailpipe with slot gap interacting with main exhaust. If evidence shows Ferrari also nozzle-shapes/insulates or specifically targets beam-wing underside with wastegate flow, upgrade; otherwise keep as PARTIAL.

---

## 3. [PARTIAL] V-Spine Horizontal Cooling Architecture

**Cosine similarity:** 0.6661 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-001 (from `gemini-3-flash-preview_cooling_1`)
- **Car area:** cooling
- **Risk rating:** 

**In plain English:** Moves the car's radiators from the sidepods to a flat, V-shaped layout at the very bottom of the car. This lowers the center of gravity for better handling and allows for much slimmer bodywork, which significantly reduces drag and improves airflow to the rear wing.

**Concept:** Radical repackaging of the primary heat exchangers into a low-profile, horizontal 'V' configuration located beneath the fuel cell and above the floor's reference plane. Instead of vertical sidepod-mounted radiators, these units use the external survival cell walls and the upper floor surface as the ducting boundaries. Air is fed via the Floor Auxiliary Apertures (C3.16.8) and exhausted through a central 'chimney' at the rear of the engine cover.

**Performance mechanism:** By relocating the bulk of the cooling mass to the lowest possible point in the chassis, the Center of Gravity (CoG) is reduced by approximately 15mm. More importantly, this clears the sidepod volumes entirely, allowing for an 'extreme undercut' aerodynamic profile. This geometry maximizes the quality of airflow to the rear of the car and the beam wing, significantly increasing high-speed downforce and reducing total vehicle drag by eliminating the frontal area of traditional radiator inlets.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-024
- **Teams:** Audi
- **Car area:** cooling
- **Source:** [YouTube — CHANNEL_NAME](https://www.youtube.com/watch?v=x7HE73ERnAE) (confirmed)

**Description:** Video: https://www.youtube.com/watch?v=x7HE73ERnAE — ~02:20-03:20. Speaker notes Audi’s middle rear looks boxy but is 'super tight underneath' because 'all their cooling outlets up here' allow the lower bodywork to shrink to roughly gearbox width (described as size-zero, bodywork like 'skin of the gearbox').

**Technical mechanism:** Audi routes cooling discharge to higher exits (upper bodywork), allowing the lower rear bodywork to pinch in aggressively around the gearbox. This reduces blockage and cross-sectional area in the coke-bottle region, improving airflow to the rear diffuser/rear wing area and potentially reducing drag by minimizing wake size.

### Why they match

Both focus on cooling/thermal packaging being used to unlock very aggressive external bodywork shaping and a tighter coke-bottle/undercut for aero benefit. However, the AI concept’s specific novelty is a radical horizontal V-mounted heat exchanger layout under the fuel cell with floor-fed inlets and a central chimney exhaust, whereas the real innovation is specifically about routing cooling discharge to high exits to enable a size-zero lower rear bodywork pinch. The shared idea is ‘cooling layout enables tight bodywork,’ but the implementations differ substantially.

> **Review note:** Key question: did Audi actually relocate/reshape radiators into a low horizontal chassis-mounted arrangement or use floor-fed cooling/central chimney? If not, this should stay PARTIAL (same goal, different mechanism). If evidence emerges Audi used a central high exhaust chimney concept, similarity could increase, but current description only supports high exits enabling tight lower rear packaging.

---

## 4. [PARTIAL] The 'High-Notch' Aggressive Tip

**Cosine similarity:** 0.6619 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-007 (from `gemini-3-flash-preview_rear_wing_1`)
- **Car area:** aero_rear_wing
- **Risk rating:** 

**In plain English:** We are making the very ends of the rear wing much more curved than the middle. This extra curve is only allowed in a small 'notch' zone, and it helps push the car down harder and reduce drag on the straights.

**Concept:** A rear wing profile that utilizes the RV-RW-NOTCH exception zone to its absolute limit. While the rest of the wing's surface normals must be within 20°, the area within 50mm of the endplate (the Notch) features a radical 'twist' where the camber increases sharply and the surface normals reach 45°.

**Performance mechanism:** This creates a high-lift 'winglet' at the very extremity of the wing. This local spike in downforce is positioned as far outboard as possible, maximizing the aerodynamic rolling moment. It also allows us to manage the tip-vortex more aggressively, 'rolling' the vortex further outboard to increase the effective span of the wing and reduce induced drag.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-018
- **Teams:** Mercedes
- **Car area:** aero_rear_wing
- **Source:** [YouTube — (channel name not provided in transcript)](https://www.youtube.com/watch?v=hs7PcFX-Tmw) (speculative)

**Description:** Video: https://www.youtube.com/watch?v=hs7PcFX-Tmw — ~12:35. Speaker describes Mercedes introducing a new rear wing with new endplates and small extension pieces along the upper edge of the wing, initially mistaken for sensors but believed to be aerodynamic parts (not individually movable).

**Technical mechanism:** Small add-on extensions at the upper edge/endplate region can modify tip vortex structure, local pressure gradients, and endplate-side flow behavior to improve wing efficiency (downforce for a given drag) or tune balance. Because they are fixed, their benefit comes from passive flow conditioning rather than active adjustment.

### Why they match

Both focus on rear-wing tip/endplate-region aero intended to manage the tip vortex and improve wing efficiency. However, the AI concept is specifically about exploiting a rules “notch” exception zone with a radically twisted, high-camber local winglet (a geometric profile change of the wing surface itself), whereas the real innovation is small fixed upper-edge/endplate extension add-ons. Same area and intent, different specific implementation.

> **Review note:** Check whether Mercedes’ upper-edge extensions effectively create a localized high-incidence/camber feature near the endplate (functionally similar to the AI’s ‘notch twist’), or if they are merely small flow conditioners without a comparable radical local wing geometry change.

---

## 5. [PARTIAL] Hyper-Conductive 'Beryl-Copper' Valve Seat Inserts

**Cosine similarity:** 0.6604 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-005 (from `gemini-3-flash-preview_powertrain_1`)
- **Car area:** powertrain
- **Risk rating:** 

**In plain English:** We are using a high-tech metal for the engine's valve seats that pulls heat away much faster than normal. This keeps the inside of the engine cooler, allowing us to squeeze the fuel-air mixture harder and get more power without the engine exploding.

**Concept:** We utilize the maximum allowed volume for cylinder head inserts (3% per C5.1.7) to install valve seats made from a high-performance Beryllium-Copper alloy. Unlike standard iron seats, these have thermal conductivity 5-8x higher. These seats are press-fit into a redesigned cylinder head with dedicated cooling galleries running immediately behind the insert contact patch.

**Performance mechanism:** The 2026 sustainable fuels and high compression ratios (Wish-005) create extreme heat in the combustion roof, leading to knock. These hyper-conductive seats pull heat directly out of the intake and exhaust valves at a rate standard materials cannot match. This lowers the 'surface temperature' of the chamber, allowing for a 1.0-1.5 point increase in compression ratio (up to 17:1) for better thermal efficiency.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-001
- **Teams:** Mercedes, Red Bull Powertrains
- **Car area:** powertrain
- **Source:** [Autosport](https://www.autosport.com/f1/news/controversial-2026-f1-engine-loophole-wont-be-resolved-before-australian-gp/10792200) (speculative)

**Description:** Mercedes and Red Bull Powertrains are understood to be using a material/metallurgy-led solution that exploits how the FIA measures the 2026 ICE compression-ratio limit (checked when the engine is 'cold'), allowing a higher effective compression ratio under running (hot) conditions than the intended 16:1 cap.

**Technical mechanism:** By selecting specific alloys/material stacks and/or heat-treatment for combustion-chamber-adjacent components (e.g., piston crown, cylinder head/fire deck, liners), the design can change the chamber's effective clearance volume as temperature rises. Differential thermal expansion and elastic distortion under heat/pressure can reduce the effective volume at TDC when hot (relative to the cold-measured geometry), increasing the operating compression ratio without violating a regulation check that is based on cold-state measurements.

### Why they match

Both ideas are metallurgy-driven approaches aimed at enabling a higher effective operating compression ratio than the nominal 16:1 limit under 2026 conditions. However, the AI concept achieves this via improved heat extraction/knock margin using high-conductivity Be-Cu valve seat inserts and local cooling galleries, whereas the real innovation is specifically about exploiting FIA cold-state compression measurement via differential thermal expansion/elastic distortion of combustion-chamber-adjacent components to reduce clearance volume when hot. The mechanisms are different even though the goal (higher effective compression) overlaps.

> **Review note:** Check whether any reporting on REAL-001 mentions valve seat/insert material choices or targeted cooling near valve seats as part of the metallurgy stack; if not, this should remain PARTIAL (same aim, different specific implementation).

---

## 6. [PARTIAL] Auxiliary Aperture Leading-Edge Re-energizer

**Cosine similarity:** 0.6502 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-F1-2026-006 (from `gemini-3-flash-preview_floor_1`)
- **Car area:** aero_floor
- **Risk rating:** 

**In plain English:** We are using a small, legal hole in the front of the floor to scoop up high-pressure air and 'blow' it over the floor's leading edge. This acts like a shot of energy for the airflow, keeping it attached to the car and making the floor more efficient at high speeds.

**Concept:** Using the 1500mm² 'Floor Auxiliary' aperture (C3.16.8) as a high-pressure influx port. Located above Z=100 and forward of XF=950, this scoop captures high-pressure air from the front wheel-wake/chassis junction and ducts it internally to a series of micro-slits on the floor leading-edge (the 'bib' and 'foot' area).

**Performance mechanism:** This 'blown' leading edge injects high-total-pressure air into the floor's boundary layer at its most critical point of formation. By re-energizing the boundary layer early, we delay the onset of turbulence and skin friction drag, resulting in higher total pressure at the diffuser throat and a more stall-resistant floor during pitch transitions (PERF-2026-015).

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-023
- **Teams:** Audi
- **Car area:** aero_floor
- **Source:** [YouTube — CHANNEL_NAME](https://www.youtube.com/watch?v=x7HE73ERnAE) (confirmed)

**Description:** Video: https://www.youtube.com/watch?v=x7HE73ERnAE — ~00:20-01:00. Speaker highlights 'slots in their tea tray' used to 'get more air underneath the car' as part of Audi’s concept.

**Technical mechanism:** Audi has cut slots/openings into the forward underbody ‘tea tray’ area so that additional mass flow can pass downward into the floor inlet region. This increases the amount of air available to the floor/venturi system, strengthening underfloor suction and downforce potential compared with a more sealed or less-permeable forward floor approach.

### Why they match

Both concepts use openings/slots in the forward floor/T-tray region to deliberately route additional airflow into the underfloor inlet area to improve floor performance. However, the AI concept is more specific: it treats the allowed 1500mm² auxiliary aperture as a high-pressure scoop and then ducts that air to micro-slits to “blow”/re-energize the boundary layer at the floor leading edge. The real Audi item, as described, is simpler mass-flow addition via T-tray slots (no explicit internal ducting to micro-slits or boundary-layer blowing mechanism).

> **Review note:** Key check: whether Audi’s T-tray slots are just open cut-outs feeding the floor inlet, or if they are part of a ducted/channeled system that exits near the bib/leading edge as distributed slots (boundary-layer injection). If Audi had ducting and controlled exit slits, it could upgrade toward MATCH; if not, keep PARTIAL.

---

## 7. [PARTIAL] Auxiliary Aperture Leading-Edge Re-energizer

**Cosine similarity:** 0.6465 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-F1-2026-006 (from `gemini-3-flash-preview_floor_1`)
- **Car area:** aero_floor
- **Risk rating:** 

**In plain English:** We are using a small, legal hole in the front of the floor to scoop up high-pressure air and 'blow' it over the floor's leading edge. This acts like a shot of energy for the airflow, keeping it attached to the car and making the floor more efficient at high speeds.

**Concept:** Using the 1500mm² 'Floor Auxiliary' aperture (C3.16.8) as a high-pressure influx port. Located above Z=100 and forward of XF=950, this scoop captures high-pressure air from the front wheel-wake/chassis junction and ducts it internally to a series of micro-slits on the floor leading-edge (the 'bib' and 'foot' area).

**Performance mechanism:** This 'blown' leading edge injects high-total-pressure air into the floor's boundary layer at its most critical point of formation. By re-energizing the boundary layer early, we delay the onset of turbulence and skin friction drag, resulting in higher total pressure at the diffuser throat and a more stall-resistant floor during pitch transitions (PERF-2026-015).

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-007
- **Teams:** Ferrari
- **Car area:** aero_floor
- **Source:** [PlanetF1](https://www.planetf1.com/features/f1-2026-bahrain-testing-analysis-red-bull-ferrari-mercedes-technical) (speculative)

**Description:** PlanetF1 describes six vortex generators added to the inboard leading edge of the vertical section of Ferrari’s deflector array, and horizontal blades between floor strakes visible in the same region on the SF-26.

**Technical mechanism:** Small vortex generators at the inboard leading edge can create controlled streamwise vortices that energize the local boundary layer and help ‘organize’ the front-floor/deflector wake into stable, high-energy structures. Combined with extra horizontal blades, Ferrari can better shape the shear layers feeding the floor edge, improving sealing (reducing lateral pressure leakage) and increasing diffuser mass flow. This is especially valuable with reduced 2026 ground-effect reliance and higher sensitivity to wheel-wake interactions.

### Why they match

Both target the same region (front floor/deflector leading-edge area) and pursue a similar aerodynamic goal: energizing/organizing the boundary layer/shear layers to improve floor robustness and diffuser feed. However, the AI concept relies on ducting high-pressure air through the regulated floor auxiliary aperture to micro-slits (active-like “blown” leading edge), whereas the real Ferrari item is a passive deflector-array change (added vortex generators and horizontal blades) with no mention of internal ducting or slot blowing. So the direction is similar, but the specific implementation differs.

> **Review note:** Check whether Ferrari’s added vortex generators/blades were fed by (or integrated with) any internal ducting/slots linked to the floor auxiliary aperture. If there is evidence of actual ‘blowing’ or aperture-driven flow injection, upgrade; otherwise keep as PARTIAL.

---

## 8. [PARTIAL] S-Duct Primary Radiator Internal Flow-Path

**Cosine similarity:** 0.6302 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-009 (from `gemini-3-flash-preview_transmission_1`)
- **Car area:** aero_bodywork
- **Risk rating:** 

**In plain English:** We've tilted the radiators to create a hidden air tunnel inside the car. The hot air blowing out of this tunnel is used to speed up the air at the back of the car, creating more suction and grip from the floor.

**Concept:** A radical packaging rethink where the primary radiators are mounted at an extreme 70-degree longitudinal tilt, creating an internal 'S-shaped' duct. This duct pulls air from the sidepod inlet and exhausts it through a high-velocity 'chimney' located ahead of the rear wheels.

**Performance mechanism:** This design uses the 'Primary Heat Exchanger' classification to shield these internal aero-surfaces from restrictive Bodywork LTC rules. The high-velocity exhaust from the radiator duct is directed to 'energise' the flow over the top of the diffuser, significantly reducing the pressure in that region and 'pulling' more air through the floor tunnels to increase total downforce.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-025
- **Teams:** Audi
- **Car area:** cooling
- **Source:** [YouTube — CHANNEL_NAME](https://www.youtube.com/watch?v=x7HE73ERnAE) (confirmed)

**Description:** Video: https://www.youtube.com/watch?v=x7HE73ERnAE — ~03:45-04:10. Speaker: 'they use the suspension opening as an outlet for the cooling air… these so-called cannon outlets… pointing backwards' and calls it 'clean' and 'efficient'.

**Technical mechanism:** Instead of venting cooling air through broader louvres or exposed exits, Audi discharges cooling flow through a rearward-facing duct integrated into/around the suspension opening. Pointing the outlet aft helps align the exit jet with the external flow, reducing separation/mixing losses and minimizing aerodynamic disturbance compared to dumping hot air into sensitive downwash regions.

### Why they match

Both concepts focus on unconventional routing of cooling flow to a more aerodynamically favorable outlet rather than conventional sidepod/louvre exits, using a ducted, high-energy jet intended to minimize external disturbance and potentially influence downstream aero. However, the AI concept is specifically an S-duct internal radiator flowpath with a chimney outlet ahead of the rear wheels aimed at energizing the diffuser/top-floor region, while the real innovation is an aft-pointing cooling outlet integrated with the suspension opening (a rearward 'cannon') primarily to align the exit jet with external flow and reduce losses. The outlet location and intended aero interaction are not the same.

> **Review note:** Key decision point: whether 'ducted cooling exit jet used as an aero tool' is considered specific enough. The real item is a suspension-opening rearward cannon outlet; the AI describes a chimney ahead of the rear wheels feeding diffuser region. If strict on outlet geometry/location, this should be NO_MATCH.

---

## 9. [PARTIAL] Auxiliary Aperture Leading-Edge Re-energizer

**Cosine similarity:** 0.6274 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-F1-2026-006 (from `gemini-3-flash-preview_floor_1`)
- **Car area:** aero_floor
- **Risk rating:** 

**In plain English:** We are using a small, legal hole in the front of the floor to scoop up high-pressure air and 'blow' it over the floor's leading edge. This acts like a shot of energy for the airflow, keeping it attached to the car and making the floor more efficient at high speeds.

**Concept:** Using the 1500mm² 'Floor Auxiliary' aperture (C3.16.8) as a high-pressure influx port. Located above Z=100 and forward of XF=950, this scoop captures high-pressure air from the front wheel-wake/chassis junction and ducts it internally to a series of micro-slits on the floor leading-edge (the 'bib' and 'foot' area).

**Performance mechanism:** This 'blown' leading edge injects high-total-pressure air into the floor's boundary layer at its most critical point of formation. By re-energizing the boundary layer early, we delay the onset of turbulence and skin friction drag, resulting in higher total pressure at the diffuser throat and a more stall-resistant floor during pitch transitions (PERF-2026-015).

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-004
- **Teams:** Audi
- **Car area:** aero_floor
- **Source:** [PlanetF1](https://www.planetf1.com/features/f1-2026-bahrain-testing-analysis-red-bull-ferrari-mercedes-technical) (speculative)

**Description:** PlanetF1’s Bahrain technical feature includes a close-up describing Audi’s ‘slotted bib design’ as seemingly made up of two sections, with an upper sitting above a lower to create slots and jagged shedding edges at the bib region (front floor/T-tray area).

**Technical mechanism:** A slotted/two-element bib can control stagnation pressure and the initial underfloor feed by shaping separation and vortex formation at the floor’s forward centerline. The slot can act as a controlled bleed path and a vortex generator, reducing sensitivity to ride height and steering angle by stabilizing the front underfloor inflow and helping set up stronger, more repeatable vortex structures that travel downstream to support floor edge sealing.

### Why they match

Both concepts target the bib / front floor leading-edge region and aim to condition the initial underfloor inflow to improve stability and reduce sensitivity (pitch/ride height). However, the AI concept specifically uses the regulated floor auxiliary aperture as an internal duct to blow micro-slits along the leading edge (active boundary-layer re-energization via high-pressure injection), while the real innovation is a passive two-piece/slotted/jagged bib geometry intended to manage separation/vortices and pressure bleed without a described ducted feed from the auxiliary aperture.

> **Review note:** Key question: did Audi’s ‘slotted bib’ actually connect to the floor auxiliary aperture/ducting (i.e., a deliberate blown/bleed feed) or is it purely a geometric slot between two elements? If any reporting/imagery shows internal ducting or pressurized feed into the slot, this could move toward MATCH; otherwise it remains a location-and-intent PARTIAL.

---

## 10. [PARTIAL] Asymmetric Yaw-Moment Steering-Linked Flaps

**Cosine similarity:** 0.6215 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-003 (from `gemini-3-flash-preview_front_wing_1`)
- **Car area:** aero_front_wing
- **Risk rating:** 

**In plain English:** Moves the left and right sides of the front wing independently during cornering. By putting more downforce on the inside of the turn, it helps the car 'pivot' better, allowing for higher speeds and less tire wear.

**Concept:** Utilizing the allowed 'two actuators' to decouple the left and right front wing flap segments. The control logic, linked to the steering angle and lateral-G sensors, independently adjusts flap angles: in a right-hand corner, the left (outer) flap reduces AoA slightly while the right (inner) flap increases it.

**Performance mechanism:** This creates an asymmetric aerodynamic load across the front axle, generating a direct aerodynamic yaw moment that pulls the car into the corner. By reducing the aero-induced understeer by roughly 8%, it allows for higher mid-corner speeds and reduced front tire scrub, particularly in high-speed sweeps like Silverstone's Copse.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-030
- **Teams:** Audi
- **Car area:** aero_front_wing
- **Source:** [YouTube — TO_BE_FILLED](https://www.youtube.com/watch?v=Lf9ZIVMoPIw) (confirmed)

**Description:** Video analysis of the Audi R26 BSPEC front end: the speaker notes Audi uses two actuators for the active front wing rather than the more common single actuator located in the nose cone (~0:15–1:00).

**Technical mechanism:** Rather than driving the active front wing adjustment from a single centrally packaged actuator in the nose (keeping the mechanism out of the airflow and using one adjustment point), Audi uses two actuators (one per side). This changes load paths and actuation symmetry and likely alters packaging/stiffness trade-offs at the wing/nose interface, at the cost of more external hardware/adjustment points.

### Why they match

Both involve using two actuators on the active front wing with left/right-side actuation rather than a single central actuator. However, the AI concept specifically proposes independently controlling left vs right flap AoA to deliberately create an aerodynamic yaw moment (asymmetric control tied to steering/lateral-G). The real innovation only describes Audi's mechanical/packaging choice of two actuators per side, without evidence of asymmetric control strategy or yaw-moment generation intent.

> **Review note:** Key question: does Audi’s two-actuator setup enable/actually use independent left-right flap control in operation (asymmetric angles in corners), or are the two actuators mechanically/controls-linked to move symmetrically? If independent asymmetric control is confirmed, upgrade toward MATCH; if purely symmetric actuation/packaging, downgrade toward NO_MATCH.

---

## 11. [PARTIAL] V-Spine Horizontal Cooling Architecture

**Cosine similarity:** 0.6184 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-001 (from `gemini-3-flash-preview_cooling_1`)
- **Car area:** cooling
- **Risk rating:** 

**In plain English:** Moves the car's radiators from the sidepods to a flat, V-shaped layout at the very bottom of the car. This lowers the center of gravity for better handling and allows for much slimmer bodywork, which significantly reduces drag and improves airflow to the rear wing.

**Concept:** Radical repackaging of the primary heat exchangers into a low-profile, horizontal 'V' configuration located beneath the fuel cell and above the floor's reference plane. Instead of vertical sidepod-mounted radiators, these units use the external survival cell walls and the upper floor surface as the ducting boundaries. Air is fed via the Floor Auxiliary Apertures (C3.16.8) and exhausted through a central 'chimney' at the rear of the engine cover.

**Performance mechanism:** By relocating the bulk of the cooling mass to the lowest possible point in the chassis, the Center of Gravity (CoG) is reduced by approximately 15mm. More importantly, this clears the sidepod volumes entirely, allowing for an 'extreme undercut' aerodynamic profile. This geometry maximizes the quality of airflow to the rear of the car and the beam wing, significantly increasing high-speed downforce and reducing total vehicle drag by eliminating the frontal area of traditional radiator inlets.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-009
- **Teams:** Red Bull
- **Car area:** cooling
- **Source:** [PlanetF1](https://www.planetf1.com/features/f1-2026-bahrain-testing-analysis-red-bull-ferrari-mercedes-technical) (speculative)

**Description:** PlanetF1’s Bahrain technical article includes an under-cover photo note stating Red Bull uses an air-to-air cooler arrangement mounted in a saddle position above the power unit.

**Technical mechanism:** A saddle-mounted air-to-air cooler can shorten charge-air ducting, reduce system volume (improving transient response), and potentially improve mass distribution/packaging relative to sidepod-located intercoolers. It also allows different sidepod inlet/outlet sizing and can reduce sidepod blockage, benefiting rear-bodywork flow. The trade is higher thermal load concentration under the engine cover and potentially stricter cooling-exit management.

### Why they match

Both ideas move major cooling/heat-exchanger hardware away from conventional sidepod-mounted, vertical radiators to a more central/upper chassis packaging under the engine cover area, with the intent of freeing sidepod volume for improved aero. However, the AI concept is a specific horizontal V-shaped radiator pack under the fuel cell using floor/survival-cell walls as duct boundaries and a rear chimney exit, whereas the real item is a saddle-mounted air-to-air charge cooler above the power unit (intercooler), not a full primary radiator relocation or floor-fed ducting scheme.

> **Review note:** Key difference is scope and geometry: REAL-009 is specifically an air-to-air intercooler above the PU (saddle), while the AI proposes primary heat exchangers in a low horizontal V under the fuel cell with floor auxiliary apertures and a central chimney. Treat as partial unless evidence shows Red Bull also adopted similar under-fuel-cell/floor-fed V-pack ducting.

---

## 12. [PARTIAL] Suspension-to-Bodywork Flexible 'Skirt'

**Cosine similarity:** 0.6110 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-007 (from `gemini-3-flash-preview_bodywork_1`)
- **Car area:** aero_bodywork
- **Risk rating:** 

**In plain English:** We're using flexible rubber strips between the rear suspension and the engine cover. While they look like simple seals, they actually act like extra wings that block air from leaking through the gaps, helping the car suck itself to the ground more effectively.

**Concept:** A 'minimal flexible component' made of thin, high-fatigue elastomer that bridges the gap between the rear suspension wishbones and the engine cover. While legally a 'seal,' its surface area is maximized and shaped into a horizontal plane that effectively extends the bodywork surface out towards the wheel.

**Performance mechanism:** This 'skirt' creates a pneumatic seal that prevents air from leaking between the engine cover and the rear wheels. By blocking this flow, it increases the pressure differential across the diffuser, essentially extending the 'Coke bottle' width and gaining ~0.1s in low-speed traction-limited sections.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-003
- **Teams:** Aston Martin, Cadillac, Williams, Red Bull, Alpine, Haas
- **Car area:** aero_floor
- **Source:** [PlanetF1](https://www.planetf1.com/features/f1-2026-bahrain-testing-analysis-red-bull-ferrari-mercedes-technical) (speculative)

**Description:** PlanetF1’s Bahrain technical analysis compares different ‘tyre spat’ regions ahead of the rear tyres across teams, including raised L-shaped slots, letterbox slots, diagonal slot patterns, upturned trailing edges, and dog-ear winglets used in combination (examples shown for Aston Martin, Cadillac, Williams, Red Bull, Alpine, Haas).

**Technical mechanism:** The goal is to manage tyre squirt (high-energy, turbulent flow pushed laterally by the rotating rear tyre into the low-pressure underfloor edge). Slotting and local fences/winglets can: (1) bleed and re-route crossflow, (2) create controlled vortices that act as a virtual skirt, and (3) reduce pressure leakage from the floor’s high-pressure outer region into the underfloor. This improves diffuser stability and underfloor suction, especially at higher yaw and when the rear ride height changes.

### Why they match

Both concepts aim to reduce pressure leakage and manage turbulent crossflow in the rear-wheel/underfloor edge region to improve diffuser performance, effectively creating a kind of 'virtual skirt' or sealing effect. However, the AI concept proposes a literal flexible elastomer bridge between suspension and engine cover (a physical seal-like skirt attached to bodywork/suspension), while the real innovation is a set of floor-edge slot arrays/winglets ahead of the rear tyre to control tyre squirt via vortex/bleed management—different hardware and location/implementation.

> **Review note:** Key distinction: AI describes a compliant, continuous physical skirt bridging suspension-to-bodywork; REAL-003 is rigid floor-edge slot/winglet aero treatment ahead of the rear tyre. Treat as PARTIAL unless evidence shows any team used an actual flexible bridging seal in that area (not just vortices acting as a virtual skirt).

---

## 13. [PARTIAL] Vertical-Stack 'Dolphin' Cooling Architecture

**Cosine similarity:** 0.6089 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-004 (from `gemini-3-flash-preview_powertrain_1`)
- **Car area:** cooling
- **Risk rating:** 

**In plain English:** By stacking the car's radiators vertically behind the driver instead of in the sides, we can make the car's 'waist' incredibly thin. This lets air flow much more efficiently to the back of the car, creating significantly more grip in corners.

**Concept:** We replace the traditional horizontal or angled sidepod radiator layout with a radical vertical stack. The heat exchangers are mounted upright, centered along the car's longitudinal axis behind the cockpit. Air is fed through a high-mounted intake (the 'Dolphin' fin) and exhausted through louvres on the spine of the engine cover. This eliminates the need for wide sidepods entirely.

**Performance mechanism:** Moving the radiators to a central vertical stack allows for the most extreme 'wasp-waist' sidepod geometry possible in 2026. This clears a massive path for high-energy airflow to reach the rear beam wing and diffuser. The increase in rear downforce (~20 points) far outweighs the slight rise in Center of Gravity (CoG).

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-024
- **Teams:** Audi
- **Car area:** cooling
- **Source:** [YouTube — CHANNEL_NAME](https://www.youtube.com/watch?v=x7HE73ERnAE) (confirmed)

**Description:** Video: https://www.youtube.com/watch?v=x7HE73ERnAE — ~02:20-03:20. Speaker notes Audi’s middle rear looks boxy but is 'super tight underneath' because 'all their cooling outlets up here' allow the lower bodywork to shrink to roughly gearbox width (described as size-zero, bodywork like 'skin of the gearbox').

**Technical mechanism:** Audi routes cooling discharge to higher exits (upper bodywork), allowing the lower rear bodywork to pinch in aggressively around the gearbox. This reduces blockage and cross-sectional area in the coke-bottle region, improving airflow to the rear diffuser/rear wing area and potentially reducing drag by minimizing wake size.

### Why they match

Both concepts use cooling layout/exits to enable an extreme narrow rear/side bodywork ('size-zero'/wasp-waist) by moving cooling discharge to higher exits, improving airflow to the diffuser/rear aero. However, the AI concept’s key novelty is a central, longitudinal vertical radiator stack fed by a high-mounted intake and exhausting via spine louvres, effectively eliminating sidepods entirely—details not stated in the Audi innovation, which describes high cooling exits enabling tight lower packaging but not a central vertical heat-exchanger architecture.

> **Review note:** Verify whether Audi actually relocated heat exchangers centrally/vertically or only rerouted outlet ducts upward. If Audi’s radiators remained sidepod-mounted with just higher exits, this should stay PARTIAL (or even NO_MATCH if the similarity is deemed too generic).

---

## 14. [PARTIAL] S-Duct Primary Radiator Internal Flow-Path

**Cosine similarity:** 0.6082 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-009 (from `gemini-3-flash-preview_transmission_1`)
- **Car area:** aero_bodywork
- **Risk rating:** 

**In plain English:** We've tilted the radiators to create a hidden air tunnel inside the car. The hot air blowing out of this tunnel is used to speed up the air at the back of the car, creating more suction and grip from the floor.

**Concept:** A radical packaging rethink where the primary radiators are mounted at an extreme 70-degree longitudinal tilt, creating an internal 'S-shaped' duct. This duct pulls air from the sidepod inlet and exhausts it through a high-velocity 'chimney' located ahead of the rear wheels.

**Performance mechanism:** This design uses the 'Primary Heat Exchanger' classification to shield these internal aero-surfaces from restrictive Bodywork LTC rules. The high-velocity exhaust from the radiator duct is directed to 'energise' the flow over the top of the diffuser, significantly reducing the pressure in that region and 'pulling' more air through the floor tunnels to increase total downforce.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-024
- **Teams:** Audi
- **Car area:** cooling
- **Source:** [YouTube — CHANNEL_NAME](https://www.youtube.com/watch?v=x7HE73ERnAE) (confirmed)

**Description:** Video: https://www.youtube.com/watch?v=x7HE73ERnAE — ~02:20-03:20. Speaker notes Audi’s middle rear looks boxy but is 'super tight underneath' because 'all their cooling outlets up here' allow the lower bodywork to shrink to roughly gearbox width (described as size-zero, bodywork like 'skin of the gearbox').

**Technical mechanism:** Audi routes cooling discharge to higher exits (upper bodywork), allowing the lower rear bodywork to pinch in aggressively around the gearbox. This reduces blockage and cross-sectional area in the coke-bottle region, improving airflow to the rear diffuser/rear wing area and potentially reducing drag by minimizing wake size.

### Why they match

Both concepts involve rethinking cooling packaging by routing radiator/cooling discharge to higher exits to free up tighter lower rear bodywork and improve airflow to the diffuser region. However, the AI concept is much more specific: a 70-degree tilted primary radiator creating an internal S-duct and a forward-of-rear-wheel chimney jet intended to energise diffuser-top flow. The real innovation describes high cooling exits enabling size-zero rear packaging, without the specific S-duct/chimney geometry or the explicit jet-energising mechanism.

> **Review note:** Check whether Audi’s ‘high cooling exits’ are specifically chimney-like outlets ahead of the rear wheels and/or tied to a tilted radiator/ducted internal flowpath; if so, this could move toward MATCH. If it’s simply elevated exits to allow coke-bottle shrinkage, keep as PARTIAL.

---

## 15. [PARTIAL] Hyper-Conductive 'Beryl-Copper' Valve Seat Inserts

**Cosine similarity:** 0.6059 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-005 (from `gemini-3-flash-preview_powertrain_1`)
- **Car area:** powertrain
- **Risk rating:** 

**In plain English:** We are using a high-tech metal for the engine's valve seats that pulls heat away much faster than normal. This keeps the inside of the engine cooler, allowing us to squeeze the fuel-air mixture harder and get more power without the engine exploding.

**Concept:** We utilize the maximum allowed volume for cylinder head inserts (3% per C5.1.7) to install valve seats made from a high-performance Beryllium-Copper alloy. Unlike standard iron seats, these have thermal conductivity 5-8x higher. These seats are press-fit into a redesigned cylinder head with dedicated cooling galleries running immediately behind the insert contact patch.

**Performance mechanism:** The 2026 sustainable fuels and high compression ratios (Wish-005) create extreme heat in the combustion roof, leading to knock. These hyper-conductive seats pull heat directly out of the intake and exhaust valves at a rate standard materials cannot match. This lowers the 'surface temperature' of the chamber, allowing for a 1.0-1.5 point increase in compression ratio (up to 17:1) for better thermal efficiency.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-021
- **Teams:** Ferrari
- **Car area:** powertrain
- **Source:** [YouTube — (channel name not provided in transcript)](https://www.youtube.com/watch?v=E8j2jc4ezus) (speculative)

**Description:** From the YouTube video (URL provided), ~2:30–5:00. The speaker claims Ferrari is changing cylinder head material from aluminium to steel (citing AVL in Graz), noting it has implications for compression ratio and is part of Ferrari experimenting with different engine materials.

**Technical mechanism:** Ferrari reportedly replaces aluminium cylinder heads with steel ones. A higher-strength, higher-temperature-capable head material can allow different combustion-chamber geometry/constraints (e.g., enabling higher clamping loads, reduced distortion at peak pressure/temperature, or tighter tolerances), which in turn can permit running a different (potentially higher) effective compression ratio or more aggressive combustion settings while maintaining durability and sealing.

### Why they match

Both concepts target cylinder-head/combustion-chamber thermal and mechanical limits to enable more aggressive combustion settings (potentially higher compression ratio) via material/hardware changes in the head. However, the AI concept is specifically about beryllium-copper valve seat inserts plus dedicated local cooling galleries, whereas the real item is a wholesale cylinder-head material switch from aluminium to steel. That is a different specific implementation, so it is not an exact prediction.

> **Review note:** Check whether Ferrari’s reported steel head change was accompanied by (or driven by) changes to valve seat insert materials/heat extraction or local cooling around the valve seats. If any source links the steel head to redesigned insert/cooling strategy near valves, similarity could increase; otherwise keep as PARTIAL.

---

## 16. [PARTIAL] The 'Exhaust Plug' Pylon

**Cosine similarity:** 0.6028 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-002 (from `gemini-3-flash-preview_rear_wing_1`)
- **Car area:** aero_rear_wing
- **Risk rating:** 

**In plain English:** We are making the rear wing support post much thicker where it sits inside the exhaust pipe. This thicker part is shaped to guide the hot exhaust gases toward the wing, making it work better at low speeds.

**Concept:** A structural rear wing pylon that dramatically widens and changes its profile as it passes through the RV-TAILPIPE reference volume. While the pylon is limited to 25mm thickness elsewhere, inside the exhaust volume, it expands into a bulbous, aerodynamic 'plug' located precisely at the center of the 130mm exhaust exit. This plug is shaped as an internal diffuser for the exhaust gases.

**Performance mechanism:** The 'plug' geometry uses the high-energy exhaust efflux to create a Coanda effect, pulling the exhaust gas outward and upward toward the underside of the beam wing. This re-energizes the beam wing's boundary layer and increases suction on the main diffuser exit, recovering downforce lost to the narrower 2026 floor rules. Gain: ~10-12 points of low-speed downforce.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-019
- **Teams:** Ferrari
- **Car area:** aero_bodywork
- **Source:** [YouTube — (channel name not provided in transcript)](https://www.youtube.com/watch?v=E8j2jc4ezus) (confirmed)

**Description:** From the YouTube video (URL provided), ~5:30–10:30. The speaker explains Ferrari is intentionally positioning the differential as far rearward as possible to change the allowed rear ‘tail’ reference volume, creating a narrow region of legal bodywork behind/around the tailpipe. Ferrari uses this to run a diffuser extension/winglet with a slot gap that partially obstructs the exhaust outlet, and suggests the rules could even allow up to three sections below a certain height.

**Technical mechanism:** By moving the differential rearward within the permitted longitudinal window, Ferrari shifts the geometric ‘reference volume tail’ used to define where rear bodywork may exist. This unlocks a limited-width bodywork zone behind the exhaust tailpipe that normally would not be available. Ferrari then places a diffuser extension/winglet with a slot gap in this newly-available region, positioned so exhaust flow interacts with (and helps energize) the local flowfield over/through the element. The intent is to use persistent exhaust blowing to support diffuser effectiveness and rear aerodynamic loading (and/or allow a more aggressive rear wing) by increasing local flow energy and managing upwash/downwash interaction at the rear.

### Why they match

Both concepts exploit the tailpipe-adjacent reference volume to place aerodynamic bodywork extremely close to/partly in front of the exhaust outlet and use exhaust flow to energize downstream rear aero (diffuser/beam-wing region). However, the AI concept is a rear wing pylon that expands into a central bulbous "plug" inside the exhaust exit acting as an internal diffuser/Coanda device, while REAL-019 describes a diffuser extension/winglet with a slot gap partially obstructing the exhaust, enabled by rearward differential packaging. The specific geometry (pylon plug within the exhaust center) and mechanism differ from Ferrari’s winglet/slot implementation.

> **Review note:** Key decision point: does Ferrari’s element constitute a central obstruction/plug within the exhaust exit (as the AI claims), or is it more of a tailpipe-adjacent winglet/slot nearby? If it is not a pylon-integrated plug centered in the 130mm outlet, this should remain PARTIAL or NO_MATCH.

---

## 17. [PARTIAL] The 'Exhaust Plug' Pylon

**Cosine similarity:** 0.5918 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-002 (from `gemini-3-flash-preview_rear_wing_1`)
- **Car area:** aero_rear_wing
- **Risk rating:** 

**In plain English:** We are making the rear wing support post much thicker where it sits inside the exhaust pipe. This thicker part is shaped to guide the hot exhaust gases toward the wing, making it work better at low speeds.

**Concept:** A structural rear wing pylon that dramatically widens and changes its profile as it passes through the RV-TAILPIPE reference volume. While the pylon is limited to 25mm thickness elsewhere, inside the exhaust volume, it expands into a bulbous, aerodynamic 'plug' located precisely at the center of the 130mm exhaust exit. This plug is shaped as an internal diffuser for the exhaust gases.

**Performance mechanism:** The 'plug' geometry uses the high-energy exhaust efflux to create a Coanda effect, pulling the exhaust gas outward and upward toward the underside of the beam wing. This re-energizes the beam wing's boundary layer and increases suction on the main diffuser exit, recovering downforce lost to the narrower 2026 floor rules. Gain: ~10-12 points of low-speed downforce.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-012
- **Teams:** Ferrari
- **Car area:** aero_bodywork
- **Source:** [YouTube — (channel name not provided in transcript)](https://www.youtube.com/watch?v=hs7PcFX-Tmw) (speculative)

**Description:** Video: https://www.youtube.com/watch?v=hs7PcFX-Tmw — ~06:10. Speaker notes a plate behind Ferrari’s exhaust tailpipe that appears to pull breather vapor plume upward, suggesting an aero effect; also described as difficult to copy because it relates to differential position in Ferrari’s gearbox casing.

**Technical mechanism:** A structural/aero plate placed aft of the exhaust can act as a flow-conditioning surface that alters local pressure/velocity fields, encouraging an upward-directed stream (observed via breather vapor) and potentially improving rear-end aero performance (e.g., energizing/redirecting flow into a desired path). Its feasibility/geometry is constrained by gearbox casing architecture (notably differential location), making it packaging-dependent.

### Why they match

Both concepts involve adding a structural/aero element in the immediate exhaust region to intentionally influence the exhaust/breather plume direction upward and use that energized flow to benefit rear aero. However, the AI concept is a very specific “plug” inside the exhaust exit integrated into the rear wing pylon and acting like an internal diffuser/Coanda device, whereas the real innovation is described as a plate behind (aft of) the tailpipe, packaging-linked to Ferrari’s gearbox/differential, not an internal plug or pylon expansion through the exhaust reference volume.

> **Review note:** Check visuals of Ferrari’s ‘plate’ to confirm whether it is actually within the exhaust reference volume / concentric with the tailpipe (which would push this toward MATCH) or clearly a separate surface behind/around the pipe (more consistent with PARTIAL). Also verify whether the function is exhaust-flow conditioning vs mainly breather-vapor management.

---

## 18. [PARTIAL] Vertical-Stack 'Wasp-Waist' Architecture

**Cosine similarity:** 0.5855 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-004 (from `gemini-3-flash-preview_bodywork_1`)
- **Car area:** cooling
- **Risk rating:** 

**In plain English:** We are moving the bulky batteries and radiators from the sides of the car and stacking them vertically or laying them flat. This lets us make the back of the car incredibly narrow—like a wasp's waist—which makes the rear wings work much more efficiently.

**Concept:** A radical repackaging of the car's internal systems. The Energy Store (ES) is reshaped into a tall, thin vertical tower behind the driver's bulkhead. The primary radiators are tilted to a near-horizontal (5-10 degree) orientation to form a 'false floor' within the sidepods. This frees up the entire rear-lower volume of the engine cover (the 'wasp waist').

**Performance mechanism:** By clearing the volume at the rear of the car, we allow the bodywork to taper much more aggressively towards the center line. This 'ultra-waist' design significantly increases the efficiency of the rear wing and diffuser interaction by allowing more clean air to reach the beam wing, potentially gaining 10-15 points of downforce.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-024
- **Teams:** Audi
- **Car area:** cooling
- **Source:** [YouTube — CHANNEL_NAME](https://www.youtube.com/watch?v=x7HE73ERnAE) (confirmed)

**Description:** Video: https://www.youtube.com/watch?v=x7HE73ERnAE — ~02:20-03:20. Speaker notes Audi’s middle rear looks boxy but is 'super tight underneath' because 'all their cooling outlets up here' allow the lower bodywork to shrink to roughly gearbox width (described as size-zero, bodywork like 'skin of the gearbox').

**Technical mechanism:** Audi routes cooling discharge to higher exits (upper bodywork), allowing the lower rear bodywork to pinch in aggressively around the gearbox. This reduces blockage and cross-sectional area in the coke-bottle region, improving airflow to the rear diffuser/rear wing area and potentially reducing drag by minimizing wake size.

### Why they match

Both concepts target an aggressive rear "coke-bottle/size-zero" taper by reorganizing cooling/packaging to clear volume and reduce blockage around the gearbox area, improving airflow to the diffuser/rear wing region. However, the AI concept’s specific mechanisms (vertical tower Energy Store behind the bulkhead, near-horizontal radiators forming a false floor) are not described in the real innovation, which instead attributes the tight lower packaging specifically to routing cooling exits higher up.

> **Review note:** Check whether Audi’s high-exit cooling solution also involved unusual radiator orientation or energy-store reshaping/vertical stacking. If Audi only changed outlet location without the AI’s specific internal architecture, keep as PARTIAL rather than MATCH.

---

## 19. [PARTIAL] Slip-Sensor 'Vortex Bib' Fairing

**Cosine similarity:** 0.5841 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-009 (from `gemini-3-flash-preview_cooling_1`)
- **Car area:** aero_floor
- **Risk rating:** 

**In plain English:** Takes a required speed sensor under the nose and gives it a very clever shape. While it looks like a simple tube from the top, its 3D profile creates a spinning tunnel of air that seals the edges of the floor, giving the car more grip in corners.

**Concept:** The mandatory slip sensor mounted under the forward chassis (C3.13.5) is fitted with an aerodynamically optimized fairing. While the fairing must form a 'single curve' when intersected by any Z-plane, we design it with a varying longitudinal profile. In side-view (X-Y plane), it resembles a highly cambered airfoil, while in top-view, it remains a simple circle.

**Performance mechanism:** The 'single curve' restriction in Z is satisfied by a circular cross-section, but by varying the radius and vertical position of these circles, we create a 3D shape that acts as a powerful vortex generator. This vortex is shed precisely where it can reinforce the 'air curtain' along the floor edge. This improves floor sealing at high yaw angles (mid-corner), providing more consistent downforce and better driver confidence.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-004
- **Teams:** Audi
- **Car area:** aero_floor
- **Source:** [PlanetF1](https://www.planetf1.com/features/f1-2026-bahrain-testing-analysis-red-bull-ferrari-mercedes-technical) (speculative)

**Description:** PlanetF1’s Bahrain technical feature includes a close-up describing Audi’s ‘slotted bib design’ as seemingly made up of two sections, with an upper sitting above a lower to create slots and jagged shedding edges at the bib region (front floor/T-tray area).

**Technical mechanism:** A slotted/two-element bib can control stagnation pressure and the initial underfloor feed by shaping separation and vortex formation at the floor’s forward centerline. The slot can act as a controlled bleed path and a vortex generator, reducing sensitivity to ride height and steering angle by stabilizing the front underfloor inflow and helping set up stronger, more repeatable vortex structures that travel downstream to support floor edge sealing.

### Why they match

Both concepts target the bib / forward floor (T-tray) region and explicitly use shaping there to deliberately shed/control vortices that travel downstream to help floor-edge sealing and reduce yaw/ride-height sensitivity. However, the AI concept is specifically a smooth, circular-in-Z fairing around the mandatory slip sensor with a 3D radius/position variation to generate a vortex, whereas the real innovation is a two-piece/slotted/jagged-edge bib treatment using slots and shedding edges (a different, more discrete geometry and mechanism). Same aerodynamic intent and area, different specific implementation.

> **Review note:** Check whether Audi’s ‘slotted bib’ is actually integrated with/formed around the mandatory slip-sensor fairing geometry (i.e., exploiting the same C3.13.5 single-curve constraint). If it is specifically a slip-sensor fairing solution, this could move toward MATCH; if it’s a separate bib element ahead/around it, keep as PARTIAL.

---

## 20. [PARTIAL] Vertical-Stack 'Dolphin' Cooling Architecture

**Cosine similarity:** 0.5820 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-004 (from `gemini-3-flash-preview_powertrain_1`)
- **Car area:** cooling
- **Risk rating:** 

**In plain English:** By stacking the car's radiators vertically behind the driver instead of in the sides, we can make the car's 'waist' incredibly thin. This lets air flow much more efficiently to the back of the car, creating significantly more grip in corners.

**Concept:** We replace the traditional horizontal or angled sidepod radiator layout with a radical vertical stack. The heat exchangers are mounted upright, centered along the car's longitudinal axis behind the cockpit. Air is fed through a high-mounted intake (the 'Dolphin' fin) and exhausted through louvres on the spine of the engine cover. This eliminates the need for wide sidepods entirely.

**Performance mechanism:** Moving the radiators to a central vertical stack allows for the most extreme 'wasp-waist' sidepod geometry possible in 2026. This clears a massive path for high-energy airflow to reach the rear beam wing and diffuser. The increase in rear downforce (~20 points) far outweighs the slight rise in Center of Gravity (CoG).

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-009
- **Teams:** Red Bull
- **Car area:** cooling
- **Source:** [PlanetF1](https://www.planetf1.com/features/f1-2026-bahrain-testing-analysis-red-bull-ferrari-mercedes-technical) (speculative)

**Description:** PlanetF1’s Bahrain technical article includes an under-cover photo note stating Red Bull uses an air-to-air cooler arrangement mounted in a saddle position above the power unit.

**Technical mechanism:** A saddle-mounted air-to-air cooler can shorten charge-air ducting, reduce system volume (improving transient response), and potentially improve mass distribution/packaging relative to sidepod-located intercoolers. It also allows different sidepod inlet/outlet sizing and can reduce sidepod blockage, benefiting rear-bodywork flow. The trade is higher thermal load concentration under the engine cover and potentially stricter cooling-exit management.

### Why they match

Both concepts relocate significant cooling hardware away from the conventional sidepod heat-exchanger layout to free up the sidepod/undercut region for aerodynamic benefit. However, the AI proposes a central, upright vertical radiator stack behind the cockpit with a spine exhaust, eliminating sidepods entirely, while the real innovation is a saddle-mounted air-to-air cooler above the power unit (more specific to charge-air cooling and not necessarily a full sidepod-delete or vertical stack).

> **Review note:** Key question: does Red Bull’s ‘saddle’ cooler materially represent a central/top-mounted cooling architecture aimed at minimizing sidepod blockage (directional overlap), or is it just an intercooler packaging tweak while main radiators remain sidepod-based (would weaken similarity toward NO_MATCH).

---

## 21. [PARTIAL] V-Hull Centerline Cooling Stack

**Cosine similarity:** 0.5765 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-008 (from `gemini-3-flash-preview_rear_wing_1`)
- **Car area:** aero_bodywork
- **Risk rating:** 

**In plain English:** We are moving all the car's radiators to a vertical stack right in the middle, behind the driver. This lets us get rid of the bulky sidepods, making the car much narrower and faster on the straights.

**Concept:** A radical repackaging of the car's internals. All primary heat exchangers (ICE, ERS, Gearbox) are removed from the sidepods and placed in a vertical, longitudinal 'stack' along the car's centerline, directly behind the driver's head. The sidepods are virtually eliminated, creating a 'V-Hull' shape that allows air to flow directly from the front wheels to the rear diffuser.

**Performance mechanism:** By moving cooling to the centerline, the frontal area of the sidepods is reduced by 70%. This massively reduces total vehicle drag. Furthermore, the heat exchangers are mounted at a diagonal (per C7.4.1 freedom), allowing their internal fins to act as vanes that direct internal airflow to exit through the rear 'EC Rocket' aperture at high velocity, further boosting rear-end downforce.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-024
- **Teams:** Audi
- **Car area:** cooling
- **Source:** [YouTube — CHANNEL_NAME](https://www.youtube.com/watch?v=x7HE73ERnAE) (confirmed)

**Description:** Video: https://www.youtube.com/watch?v=x7HE73ERnAE — ~02:20-03:20. Speaker notes Audi’s middle rear looks boxy but is 'super tight underneath' because 'all their cooling outlets up here' allow the lower bodywork to shrink to roughly gearbox width (described as size-zero, bodywork like 'skin of the gearbox').

**Technical mechanism:** Audi routes cooling discharge to higher exits (upper bodywork), allowing the lower rear bodywork to pinch in aggressively around the gearbox. This reduces blockage and cross-sectional area in the coke-bottle region, improving airflow to the rear diffuser/rear wing area and potentially reducing drag by minimizing wake size.

### Why they match

Both concepts are about aggressive packaging enabled by how/where cooling flow is routed, with the goal of shrinking external bodywork cross-section (especially rear/coke-bottle) to improve airflow and reduce drag. However, the AI concept’s defining novelty is relocating all major heat exchangers to a vertical centerline stack behind the driver and nearly eliminating sidepods (a fundamentally different cooling architecture). The real innovation describes high cooling exits enabling a tight lower-rear 'size-zero' shape, not a centerline radiator stack or sidepod deletion.

> **Review note:** Check whether Audi’s 'all their cooling outlets up here' implies only outlet placement/ducting changes (likely) versus any major relocation of heat exchangers toward the centerline/behind the driver (unlikely). If no centerline stack or sidepod-elimination architecture is present, keep as PARTIAL rather than MATCH.

---

## 22. [PARTIAL] V-Hull Centerline Cooling Stack

**Cosine similarity:** 0.5751 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-008 (from `gemini-3-flash-preview_rear_wing_1`)
- **Car area:** aero_bodywork
- **Risk rating:** 

**In plain English:** We are moving all the car's radiators to a vertical stack right in the middle, behind the driver. This lets us get rid of the bulky sidepods, making the car much narrower and faster on the straights.

**Concept:** A radical repackaging of the car's internals. All primary heat exchangers (ICE, ERS, Gearbox) are removed from the sidepods and placed in a vertical, longitudinal 'stack' along the car's centerline, directly behind the driver's head. The sidepods are virtually eliminated, creating a 'V-Hull' shape that allows air to flow directly from the front wheels to the rear diffuser.

**Performance mechanism:** By moving cooling to the centerline, the frontal area of the sidepods is reduced by 70%. This massively reduces total vehicle drag. Furthermore, the heat exchangers are mounted at a diagonal (per C7.4.1 freedom), allowing their internal fins to act as vanes that direct internal airflow to exit through the rear 'EC Rocket' aperture at high velocity, further boosting rear-end downforce.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-009
- **Teams:** Red Bull
- **Car area:** cooling
- **Source:** [PlanetF1](https://www.planetf1.com/features/f1-2026-bahrain-testing-analysis-red-bull-ferrari-mercedes-technical) (speculative)

**Description:** PlanetF1’s Bahrain technical article includes an under-cover photo note stating Red Bull uses an air-to-air cooler arrangement mounted in a saddle position above the power unit.

**Technical mechanism:** A saddle-mounted air-to-air cooler can shorten charge-air ducting, reduce system volume (improving transient response), and potentially improve mass distribution/packaging relative to sidepod-located intercoolers. It also allows different sidepod inlet/outlet sizing and can reduce sidepod blockage, benefiting rear-bodywork flow. The trade is higher thermal load concentration under the engine cover and potentially stricter cooling-exit management.

### Why they match

Both concepts move significant cooling hardware away from traditional sidepod locations toward the top/centerline region under/within the engine cover, with the intent of freeing up sidepod volume and improving rear-bodywork flow. However, the AI concept is much more radical and specific (all primary heat exchangers stacked vertically behind the driver with near-eliminated sidepods and diffuser-fed ‘V-Hull’ airflow), whereas REAL-009 is specifically a saddle-mounted air-to-air cooler above the power unit (not a full centerline cooling stack, and not necessarily eliminating sidepods).

> **Review note:** Check whether Red Bull’s saddle cooler is part of a broader centerline cooling/sidepod-minimization philosophy (multiple exchangers relocated) or strictly an intercooler packaging choice. If it’s only charge-air cooling above the PU with otherwise conventional radiators in sidepods, keep this as PARTIAL rather than MATCH.

---

## 23. [PARTIAL] Stay-Attachment Outboard Extensions

**Cosine similarity:** 0.5743 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-F1-2026-008 (from `gemini-3-flash-preview_floor_1`)
- **Car area:** aero_floor
- **Risk rating:** 

**In plain English:** The rules say the floor support rods must be thin and round, but they allow for larger, non-round attachment points. We are shaping these attachment points into small aerodynamic fins that help seal the floor edges and generate more consistent downforce.

**Concept:** The Floor Body Stays (C3.5.13a) are restricted to 5mm diameter, but the 'outboard attachment point' is given a 25mm allowance. We extend the structural carbon 'lug' of the floor bodywork 25mm inboard to meet the stay. This 'lug' is shaped as a localized vortex generator, utilizing the exception zone to bypass the circular cross-section requirement.

**Performance mechanism:** By shaping the attachment lug as an aggressive aerodynamic device, we create a controlled vortex right at the floor-edge/sidewall junction. This vortex acts as a secondary seal for the floor edge, preventing pressure leakage and improving the consistency of floor downforce at different ride heights (PERF-2026-001).

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-016
- **Teams:** Williams
- **Car area:** aero_floor
- **Source:** [YouTube — (channel name not provided in transcript)](https://www.youtube.com/watch?v=hs7PcFX-Tmw) (speculative)

**Description:** Video: https://www.youtube.com/watch?v=hs7PcFX-Tmw — ~10:10. Speaker says Williams uniquely used a rules freedom area at the front of the floor (former bargeboard zone) to add a large 'monolith/sticky-upy bit' on the inner edge of the plate.

**Technical mechanism:** A tall protrusion in the front-floor furniture region can be used to redirect and structure incoming airflow, generating controlled vortical flow and/or creating a pressure barrier to better manage how air feeds under the floor and along its edges. Exploiting allowed volume in this region provides an additional aerodynamic control surface without changing mandated wing geometries.

### Why they match

Both concepts exploit a small rules “exception/freedom” volume on the floor to add a non-standard protrusion intended to generate/shape vortical flow that helps manage underfloor/edge behavior. However, the AI concept is specifically about reshaping the floor stay outboard attachment lug (a structural mounting feature) into a vortex generator at the floor-edge/sidewall junction, whereas the real innovation describes a large front-floor protrusion in the former bargeboard-zone on the inner edge of the plate. Same general direction (using allowed volume to create a protrusion for flow control), but not the same specific feature/location/implementation.

> **Review note:** Check whether Williams’ ‘monolith’ is actually tied to a stay/attachment point geometry exemption (as in the AI concept) versus being purely a front-floor furniture addition. If it’s just a general allowed-volume protrusion and not specifically a stay-lug reinterpretation at the floor edge, this should remain PARTIAL or even NO_MATCH.

---

## 24. [PARTIAL] Flow-Conditioning Accelerometer Housing

**Cosine similarity:** 0.5688 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-006 (from `gemini-3-flash-preview_bodywork_1`)
- **Car area:** other
- **Risk rating:** 

**In plain English:** Every car must carry a small crash sensor. We are building a special aerodynamic cover for ours that acts like a tiny wing, diverting the messy air from the driver's cockpit away from the important parts of the car's bodywork.

**Concept:** The mandatory FIA external 500g accelerometer is encased in a customized, wedge-shaped housing. This housing is designed to fill the entirety of the allowed [X, Y, Z] cube [-500, -130, 0] to [-250, 130, 150]. It is shaped as a flow-splitter at the cockpit exit to prevent turbulent 'spill air' from the driver's helmet from disrupting the sidepod upper flow.

**Performance mechanism:** By using the accelerometer housing as a physical aero device, we can redirect the 'dirty' air exiting the cockpit. This streamlines the flow reaching the rear of the car, reducing pressure drag and improving the consistency of the air reaching the rear wing by roughly 1.5%.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-027
- **Teams:** Aston Martin
- **Car area:** aero_bodywork
- **Source:** [YouTube — CHANNEL_NAME](https://www.youtube.com/watch?v=x7HE73ERnAE) (confirmed)

**Description:** Video: https://www.youtube.com/watch?v=x7HE73ERnAE — ~10:10-10:35. Speaker: 'We can also see this blade here which is there to keep the overspill from the cockpit losses closer to the center so it doesn't spill down here into the important area.'

**Technical mechanism:** A vertical/diagonal guiding blade is added near the upper bodywork to constrain and redirect turbulent, low-energy airflow spilling from the cockpit/halo region (cockpit losses). By keeping this disturbed flow closer to the car centerline, it reduces contamination of downstream surfaces where cleaner, higher-energy flow is needed for efficient downforce generation.

### Why they match

Both concepts target the same aero problem: managing/containing turbulent cockpit/helmet/halo spillage so it does not contaminate an important downstream flow field (sidepod upper surface / rear aero). The real innovation is explicitly a dedicated cockpit-overflow control blade, whereas the AI concept proposes repurposing the mandatory external 500g accelerometer housing (wedge-shaped, fills an allowed volume) as the flow-splitting device. Same intent and flow-conditioning location, but different specific hardware and implementation.

> **Review note:** Key question is whether Aston’s blade is integrated into (or uses the volume around) the mandatory accelerometer housing. If the real part is specifically an accelerometer fairing used as a splitter, upgrade toward MATCH; if it’s just a separate blade/fin near the cockpit exit, keep as PARTIAL.

---

## 25. [PARTIAL] Slip-Sensor 'Vortex Bib' Fairing

**Cosine similarity:** 0.5668 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-009 (from `gemini-3-flash-preview_cooling_1`)
- **Car area:** aero_floor
- **Risk rating:** 

**In plain English:** Takes a required speed sensor under the nose and gives it a very clever shape. While it looks like a simple tube from the top, its 3D profile creates a spinning tunnel of air that seals the edges of the floor, giving the car more grip in corners.

**Concept:** The mandatory slip sensor mounted under the forward chassis (C3.13.5) is fitted with an aerodynamically optimized fairing. While the fairing must form a 'single curve' when intersected by any Z-plane, we design it with a varying longitudinal profile. In side-view (X-Y plane), it resembles a highly cambered airfoil, while in top-view, it remains a simple circle.

**Performance mechanism:** The 'single curve' restriction in Z is satisfied by a circular cross-section, but by varying the radius and vertical position of these circles, we create a 3D shape that acts as a powerful vortex generator. This vortex is shed precisely where it can reinforce the 'air curtain' along the floor edge. This improves floor sealing at high yaw angles (mid-corner), providing more consistent downforce and better driver confidence.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-005
- **Teams:** McLaren
- **Car area:** aero_floor
- **Source:** [PlanetF1](https://www.planetf1.com/features/f1-2026-bahrain-testing-analysis-red-bull-ferrari-mercedes-technical) (speculative)

**Description:** In the PlanetF1 Bahrain technical gallery, McLaren’s bib is described as featuring a stepped arrangement rather than a straight edge to change its impact on airflow.

**Technical mechanism:** A stepped bib modifies the local pressure gradient and triggers specific separation/vortex structures at the bib’s edge, which can be tuned to improve the underfloor’s robustness. The step can also help manage how the front-wheel wake and central stagnation region couple into the floor entry, improving consistency across steering lock and pitch changes.

### Why they match

Both concepts focus on shaping the bib/slip-sensor fairing under the forward chassis to deliberately generate/tune vortex/separation structures that improve underfloor robustness and floor-edge sealing/consistency. However, the AI concept relies on a 3D, circular-in-planform fairing with varying radius/vertical position to create a controlled vortex, whereas the real innovation is specifically a stepped leading-edge bib geometry (non-straight edge). The aerodynamic intent overlaps, but the geometric implementation is different.

> **Review note:** Check whether McLaren’s ‘stepped bib’ was applied to the slip-sensor fairing itself (and whether it exploited the same ‘single curve in Z-plane’ constraint) or if it was simply a different bib edge shape; if it’s only a step feature without the AI’s circular/variable-radius fairing concept, this should remain PARTIAL rather than MATCH.

---

## 26. [PARTIAL] Stay-Attachment Outboard Extensions

**Cosine similarity:** 0.5549 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-F1-2026-008 (from `gemini-3-flash-preview_floor_1`)
- **Car area:** aero_floor
- **Risk rating:** 

**In plain English:** The rules say the floor support rods must be thin and round, but they allow for larger, non-round attachment points. We are shaping these attachment points into small aerodynamic fins that help seal the floor edges and generate more consistent downforce.

**Concept:** The Floor Body Stays (C3.5.13a) are restricted to 5mm diameter, but the 'outboard attachment point' is given a 25mm allowance. We extend the structural carbon 'lug' of the floor bodywork 25mm inboard to meet the stay. This 'lug' is shaped as a localized vortex generator, utilizing the exception zone to bypass the circular cross-section requirement.

**Performance mechanism:** By shaping the attachment lug as an aggressive aerodynamic device, we create a controlled vortex right at the floor-edge/sidewall junction. This vortex acts as a secondary seal for the floor edge, preventing pressure leakage and improving the consistency of floor downforce at different ride heights (PERF-2026-001).

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-007
- **Teams:** Ferrari
- **Car area:** aero_floor
- **Source:** [PlanetF1](https://www.planetf1.com/features/f1-2026-bahrain-testing-analysis-red-bull-ferrari-mercedes-technical) (speculative)

**Description:** PlanetF1 describes six vortex generators added to the inboard leading edge of the vertical section of Ferrari’s deflector array, and horizontal blades between floor strakes visible in the same region on the SF-26.

**Technical mechanism:** Small vortex generators at the inboard leading edge can create controlled streamwise vortices that energize the local boundary layer and help ‘organize’ the front-floor/deflector wake into stable, high-energy structures. Combined with extra horizontal blades, Ferrari can better shape the shear layers feeding the floor edge, improving sealing (reducing lateral pressure leakage) and increasing diffuser mass flow. This is especially valuable with reduced 2026 ground-effect reliance and higher sensitivity to wheel-wake interactions.

### Why they match

Both ideas target improved floor-edge sealing by generating controlled vortices near the floor/sidewall/deflector region. The AI concept specifically exploits a floor-stay attachment allowance to shape the structural lug as a vortex generator at the stay pickup, whereas the real innovation is Ferrari adding multiple small vortex generators on the inboard leading edge of the deflector array plus extra horizontal blades between floor strakes. Same aerodynamic goal and general mechanism (localized vortex generation to stabilize/seal floor flow), but different physical feature and implementation.

> **Review note:** Key difference is whether Ferrari’s added vortex generators are actually integrated with/leveraging the floor body stay attachment geometry/exception zone. If not, it should remain PARTIAL rather than MATCH.

---

## 27. [PARTIAL] The 'Vane-Member' 6th Suspension Link

**Cosine similarity:** 0.5532 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-005 (from `gemini-3-flash-preview_rear_wing_1`)
- **Car area:** suspension
- **Risk rating:** 

**In plain English:** We are shaping one of the rear suspension bars to look like a wing. This bar guides messy air away from the car's floor, making the floor generate more grip in fast corners.

**Concept:** F1 cars are mandated to have six suspension members. This design uses a thin, structural titanium rod for the sixth member (to satisfy the 'no redundant members' rule) but encases it in a large-chord, aerodynamically optimized carbon fiber fairing. This fairing is positioned low and wide, near the rear wheel upright.

**Performance mechanism:** The fairing acts as a primary flow-guide for the 'tyre squish' air. As the tyre rotates and deforms, it creates a messy wake; this 6th member is shaped to capture that wake and direct it cleanly over the top of the diffuser exit. This prevents the tyre wake from 'contaminating' the diffuser's low-pressure zone, significantly improving floor efficiency in high-load corners.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-029
- **Teams:** Audi, Aston Martin
- **Car area:** suspension
- **Source:** [YouTube — CHANNEL_NAME](https://www.youtube.com/watch?v=x7HE73ERnAE) (confirmed)

**Description:** Video: https://www.youtube.com/watch?v=x7HE73ERnAE — ~2:20-3:05 (Audi) and ~4:10-4:30 (Aston Martin). Speaker explains the wishbone is mounted high; as an aero-shaped member it changes angle with wheel travel and can be engineered for aerodynamic benefit.

**Technical mechanism:** Placing the rear wishbone high exposes it to cleaner flow and makes it function like a horizontal aero element. Because its incidence changes with suspension movement, teams can tune kinematics (pickup points/geometry) so the wishbone’s angle variation with heave/ride changes influences local flow structures and downstream loading (e.g., toward rear wing/diffuser), exploiting the fact that suspension members are aerofoiled.

### Why they match

Both ideas treat a suspension link/wishbone as an intentional aerodynamic device (aero-shaped member used to manage flow to downstream aero like the diffuser). However, the AI concept is specifically about a sixth link with a large-chord fairing placed low and wide near the upright to capture tyre squish wake and route it over the diffuser exit. REAL-029 is about a high-mounted rear wishbone whose incidence changes with suspension travel (kinematic angle change) to tune aero effects in cleaner flow. The placement (high vs low), target flow (general downstream influence vs explicit tyre-wake capture), and mechanism (fairing around a thin rod vs kinematics-driven incidence change) differ.

> **Review note:** Check whether Audi/Aston’s high wishbone was reported as explicitly managing tyre wake/diffuser sealing or using unusually large-chord fairings on a specific suspension member. If the real concept includes a prominent fairing used as a primary flow guide, it could move closer to MATCH; if it’s mainly kinematics/incidence tuning, keep as PARTIAL.

---

## 28. [PARTIAL] Asymmetric Rear Flow-Conditioning Link

**Cosine similarity:** 0.5491 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-002 (from `gemini-3-flash-preview_suspension_1`)
- **Car area:** suspension
- **Risk rating:** 

**In plain English:** The rules allow us to make one of the rear suspension arms a different, non-standard shape. We’re turning that arm into a secret mini-wing that helps suck air out from under the car, glued it to the track through fast corners.

**Concept:** We will designate one of the six rear suspension members (the toe-link) as the 'exempt' member under C10.3.6(d). Unlike the other five members which must be symmetric, this member will feature a radical, non-symmetric cambered airfoil profile with a sharp Gurney-style trailing edge, specifically shaped to interact with the rear diffuser exit and the rear wing lower beam.

**Performance mechanism:** This asymmetric link acts as a 'secondary diffuser' element. By creating a localized low-pressure zone directly above the diffuser exit, it helps 'pull' air through the floor tunnels more aggressively. This can increase rear downforce by an estimated 2-3% without a proportional increase in drag, improving high-speed cornering stability.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-029
- **Teams:** Audi, Aston Martin
- **Car area:** suspension
- **Source:** [YouTube — CHANNEL_NAME](https://www.youtube.com/watch?v=x7HE73ERnAE) (confirmed)

**Description:** Video: https://www.youtube.com/watch?v=x7HE73ERnAE — ~2:20-3:05 (Audi) and ~4:10-4:30 (Aston Martin). Speaker explains the wishbone is mounted high; as an aero-shaped member it changes angle with wheel travel and can be engineered for aerodynamic benefit.

**Technical mechanism:** Placing the rear wishbone high exposes it to cleaner flow and makes it function like a horizontal aero element. Because its incidence changes with suspension movement, teams can tune kinematics (pickup points/geometry) so the wishbone’s angle variation with heave/ride changes influences local flow structures and downstream loading (e.g., toward rear wing/diffuser), exploiting the fact that suspension members are aerofoiled.

### Why they match

Both concepts treat a rear suspension member as an intentional aerodynamic device influencing downstream flow toward the diffuser/rear wing. However, the AI concept is specifically an asymmetric, cambered toe-link with a Gurney-like edge acting as a localized 'secondary diffuser', whereas the real innovation is a high-mounted rear wishbone whose aero effect is tuned via kinematic angle (incidence) change with wheel travel. Different member, different primary mechanism (asymmetry/Gurney vs kinematic incidence), so it's not a full match.

> **Review note:** Check whether any team actually exploited an 'exempt' non-symmetric suspension member and/or used toe-link shaping (including Gurney-like features) specifically to pull diffuser flow. If REAL-029 coverage mentions diffuser-exit conditioning explicitly (not just general aero benefit), the similarity strengthens but still likely remains PARTIAL due to member/mechanism mismatch.

---

## 29. [PARTIAL] Asymmetric Yaw-Moment Steering-Linked Flaps

**Cosine similarity:** 0.5344 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-003 (from `gemini-3-flash-preview_front_wing_1`)
- **Car area:** aero_front_wing
- **Risk rating:** 

**In plain English:** Moves the left and right sides of the front wing independently during cornering. By putting more downforce on the inside of the turn, it helps the car 'pivot' better, allowing for higher speeds and less tire wear.

**Concept:** Utilizing the allowed 'two actuators' to decouple the left and right front wing flap segments. The control logic, linked to the steering angle and lateral-G sensors, independently adjusts flap angles: in a right-hand corner, the left (outer) flap reduces AoA slightly while the right (inner) flap increases it.

**Performance mechanism:** This creates an asymmetric aerodynamic load across the front axle, generating a direct aerodynamic yaw moment that pulls the car into the corner. By reducing the aero-induced understeer by roughly 8%, it allows for higher mid-corner speeds and reduced front tire scrub, particularly in high-speed sweeps like Silverstone's Copse.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-034
- **Teams:** Williams
- **Car area:** aero_front_wing
- **Source:** [YouTube — (channel name not provided in transcript)](https://www.youtube.com/watch?v=uwjSzkFSumc) (confirmed)

**Description:** Williams FW48 shakedown analysis (YouTube transcript) ~00:20-01:10. Speaker notes the actuator is visibly under the nose (not inside) and that Williams adjusts flap angle separately on left and right, unlike teams using a central single adjuster through the nose.

**Technical mechanism:** Mounting the flap adjustment actuator externally/under the nose simplifies the packaging inside the nosecone and likely reduces design complexity for crash-test compliance. Using independent left/right adjustment points means mechanics change each flap separately rather than a single central screw that mechanically links both flaps; this trades pit-stop simplicity for a simpler, more conventional hardware layout and potentially easier access/robustness.

### Why they match

Both describe decoupling the left and right front-wing flap segments (separate left/right adjustment/actuation rather than a single linked adjuster). However, the AI concept is specifically about using independent, sensor/steering-linked active control to create an aerodynamic yaw moment in-corner, while the real innovation appears to be a hardware/packaging and mechanical adjustability choice (external under-nose actuator and separate adjustment points) with no explicit asymmetric dynamic control strategy described.

> **Review note:** Key question: did Williams actually use the left/right independent mechanism for in-running asymmetric active control (e.g., steering-angle-dependent differential flap angles), or is it only a static/mechanics adjustment setup? If it's purely for setup/packaging, this should likely be NO_MATCH; if evidence shows asymmetric active operation, it could move toward MATCH.

---

## 30. [PARTIAL] Longitudinal Blade Mirror Stays

**Cosine similarity:** 0.5265 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-002 (from `gemini-3-flash-preview_bodywork_1`)
- **Car area:** aero_bodywork
- **Risk rating:** 

**In plain English:** The metal arms that hold the mirrors are usually short, but we are stretching them into long, thin blades that run down the side of the car. These blades act as guardrails for the air, making sure it stays exactly where we want it to go for maximum speed.

**Concept:** Extending the Mirror Rear Stay into a long, thin, curved blade that runs up to 600mm rearward along the top of the sidepod shoulder. While maintaining a legal cross-section of 10mm width and 50mm height in any X-plane, the stay acts as a massive aerodynamic fence to control sidepod spillover.

**Performance mechanism:** The long stay acts as a flow-conditioning fence, preventing high-energy air from spilling over the sidepod edge into the low-pressure undercut. By keeping the flow 'pinned' to the upper sidepod surface, it ensures a cleaner feed to the rear wing and reduces the drag penalty of the cockpit wake interference.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-027
- **Teams:** Aston Martin
- **Car area:** aero_bodywork
- **Source:** [YouTube — CHANNEL_NAME](https://www.youtube.com/watch?v=x7HE73ERnAE) (confirmed)

**Description:** Video: https://www.youtube.com/watch?v=x7HE73ERnAE — ~10:10-10:35. Speaker: 'We can also see this blade here which is there to keep the overspill from the cockpit losses closer to the center so it doesn't spill down here into the important area.'

**Technical mechanism:** A vertical/diagonal guiding blade is added near the upper bodywork to constrain and redirect turbulent, low-energy airflow spilling from the cockpit/halo region (cockpit losses). By keeping this disturbed flow closer to the car centerline, it reduces contamination of downstream surfaces where cleaner, higher-energy flow is needed for efficient downforce generation.

### Why they match

Both concepts use an added blade/fence on the upper bodywork to manage 'spillage' from the cockpit/upper surfaces so it doesn’t contaminate downstream aerodynamic areas. However, the AI concept is specifically a very long mirror stay extension running ~600mm along the sidepod shoulder with stated mirror-stay legality constraints, while the real innovation describes a dedicated cockpit-overflow control blade (not explicitly a mirror stay, nor described as a long rearward mirror support). The intent aligns, but the specific implementation differs.

> **Review note:** Check visuals from the linked video to confirm whether Aston Martin’s blade is actually integrated with/derived from the mirror stay and whether it runs rearward along the sidepod shoulder in a similar long, thin 'stay-like' form. If it’s a separate short blade near the cockpit, keep as PARTIAL.

---
