# Novelty Matching Report

**Total pairs evaluated:** 127  
**Matches:** 0  
**Partial matches:** 14  
**No match:** 113

---

## 1. [PARTIAL] Trailing Edge Cone 'Gurneys'

**Cosine similarity:** 0.6721 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-015 (from `gemini-3-flash-preview_general_2`)
- **Car area:** aero_rear_wing
- **Risk rating:** 

**In plain English:** We're adding tiny cone-shaped bumps to the edges of the back wing. These bumps help the air flow more smoothly off the wing, reducing drag and making the car faster on the straights without losing grip in the corners.

**Concept:** A series of small, 3D-printed 'Acute Circular Cones' are placed along the trailing edges of the rear wing beam wing. These cones are positioned immediately behind areas where the fillet radius between the wing and the endplate creates a tangency discontinuity.

**Performance mechanism:** These cones function as localized shedding devices, similar to a Gurney flap but with three-dimensional flow characteristics. They help to 'vortex-wrap' the flow around the rear wing tip, significantly increasing the effective span of the wing and reducing the drag-inducing 'tip vortices.' This improves the lift-to-drag ratio of the rear wing assembly by ~1.5%.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-018
- **Teams:** Mercedes
- **Car area:** aero_rear_wing
- **Source:** [YouTube — (channel name not provided in transcript)](https://www.youtube.com/watch?v=hs7PcFX-Tmw) (speculative)

**Description:** Video: https://www.youtube.com/watch?v=hs7PcFX-Tmw — ~12:35. Speaker describes Mercedes introducing a new rear wing with new endplates and small extension pieces along the upper edge of the wing, initially mistaken for sensors but believed to be aerodynamic parts (not individually movable).

**Technical mechanism:** Small add-on extensions at the upper edge/endplate region can modify tip vortex structure, local pressure gradients, and endplate-side flow behavior to improve wing efficiency (downforce for a given drag) or tune balance. Because they are fixed, their benefit comes from passive flow conditioning rather than active adjustment.

### Why they match

Both concepts target rear-wing tip/endplate-region efficiency by adding small, fixed appendages intended to condition the flow and influence tip-vortex behavior. However, the AI concept is a very specific geometry and placement (3D-printed conical 'micro-gurneys' along the beam-wing trailing edge at fillet tangency discontinuities), whereas the real innovation is described more generally as small upper-edge/endplate extension pieces on a new rear wing, with no indication of cone-like vortex-shedding devices or beam-wing trailing-edge placement.

> **Review note:** Check imagery/video to confirm whether Mercedes’ upper-edge extensions are discrete small protrusions/teeth-like devices (potentially analogous to micro vortex generators) or simply planar endplate edge extensions. If they are smooth planar extensions, similarity drops toward NO_MATCH; if they are small repeated protrusions near the tip designed to break up/reshape the vortex, PARTIAL is appropriate but still unlikely to be a full MATCH due to different geometry and stated location.

---

## 2. [PARTIAL] Floor Stay Vortex-Generator Hub

**Cosine similarity:** 0.6652 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-009 (from `gemini-3-flash-preview_general_1`)
- **Car area:** aero_floor
- **Risk rating:** 

**In plain English:** We've reshaped the supports that hold the floor in place, making them wider where they touch the bottom of the car. These shapes create a mini-whirlwind that seals the air under the car, sucking it closer to the ground for more grip.

**Concept:** The floor body stay is designed with a localized 'bulge' at the point where it intersects the floor. This bulge increases the cross-section from the standard 5mm diameter to 10mm and is shaped as a conical vortex-stabilizing hub.

**Performance mechanism:** The intersection of the stay and the floor is a sensitive zone for flow separation. By expanding the diameter to 10mm and shaping it correctly, we create a powerful localized vortex that rolls along the floor edge. This vortex acts as a fluid 'skirt,' sealing the underfloor low pressure from the high-pressure ambient air, effectively increasing floor downforce by 3-4% without moving parts.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-003
- **Teams:** Aston Martin, Cadillac, Williams, Red Bull, Alpine, Haas
- **Car area:** aero_floor
- **Source:** [PlanetF1](https://www.planetf1.com/features/f1-2026-bahrain-testing-analysis-red-bull-ferrari-mercedes-technical) (speculative)

**Description:** PlanetF1’s Bahrain technical analysis compares different ‘tyre spat’ regions ahead of the rear tyres across teams, including raised L-shaped slots, letterbox slots, diagonal slot patterns, upturned trailing edges, and dog-ear winglets used in combination (examples shown for Aston Martin, Cadillac, Williams, Red Bull, Alpine, Haas).

**Technical mechanism:** The goal is to manage tyre squirt (high-energy, turbulent flow pushed laterally by the rotating rear tyre into the low-pressure underfloor edge). Slotting and local fences/winglets can: (1) bleed and re-route crossflow, (2) create controlled vortices that act as a virtual skirt, and (3) reduce pressure leakage from the floor’s high-pressure outer region into the underfloor. This improves diffuser stability and underfloor suction, especially at higher yaw and when the rear ride height changes.

### Why they match

Both concepts target sealing the underfloor edge by creating controlled vortices that act like a “virtual skirt” to reduce pressure leakage and improve diffuser/floor suction. However, the real innovation is specifically multi-slot/winglet ‘tyre spat’ arrays ahead of the rear tyre to manage tyre squirt, whereas the AI concept is a shaped floor stay/floor-intersection bulge acting as a vortex generator. Same aerodynamic objective and general method (vortex-based sealing), but different hardware location and implementation.

> **Review note:** Check whether any 2026 cars actually used a thickened/contoured floor stay (or stay-foot fairing) as a vortex generator at the floor interface; if not, this should remain PARTIAL because REAL-003 is about slot/winglet arrays near the rear tyre rather than a floor-stay hub.

---

## 3. [PARTIAL] Floor Stay Vortex-Generator Hub

**Cosine similarity:** 0.6413 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-009 (from `gemini-3-flash-preview_general_1`)
- **Car area:** aero_floor
- **Risk rating:** 

**In plain English:** We've reshaped the supports that hold the floor in place, making them wider where they touch the bottom of the car. These shapes create a mini-whirlwind that seals the air under the car, sucking it closer to the ground for more grip.

**Concept:** The floor body stay is designed with a localized 'bulge' at the point where it intersects the floor. This bulge increases the cross-section from the standard 5mm diameter to 10mm and is shaped as a conical vortex-stabilizing hub.

**Performance mechanism:** The intersection of the stay and the floor is a sensitive zone for flow separation. By expanding the diameter to 10mm and shaping it correctly, we create a powerful localized vortex that rolls along the floor edge. This vortex acts as a fluid 'skirt,' sealing the underfloor low pressure from the high-pressure ambient air, effectively increasing floor downforce by 3-4% without moving parts.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-007
- **Teams:** Ferrari
- **Car area:** aero_floor
- **Source:** [PlanetF1](https://www.planetf1.com/features/f1-2026-bahrain-testing-analysis-red-bull-ferrari-mercedes-technical) (speculative)

**Description:** PlanetF1 describes six vortex generators added to the inboard leading edge of the vertical section of Ferrari’s deflector array, and horizontal blades between floor strakes visible in the same region on the SF-26.

**Technical mechanism:** Small vortex generators at the inboard leading edge can create controlled streamwise vortices that energize the local boundary layer and help ‘organize’ the front-floor/deflector wake into stable, high-energy structures. Combined with extra horizontal blades, Ferrari can better shape the shear layers feeding the floor edge, improving sealing (reducing lateral pressure leakage) and increasing diffuser mass flow. This is especially valuable with reduced 2026 ground-effect reliance and higher sensitivity to wheel-wake interactions.

### Why they match

Both concepts aim to improve underfloor sealing by generating/controlling vortices in the forward floor/deflector region to stabilize shear layers and reduce lateral pressure leakage. However, the AI concept is a very specific implementation (a conical bulged floor stay at the stay–floor intersection acting as a vortex hub), while the real innovation is a deflector-array change (six inboard leading-edge vortex generators plus added horizontal blades). Same aerodynamic objective and general method (vortex management), different hardware and location details.

> **Review note:** Check whether Ferrari’s added vortex generators/blades are anywhere near floor stay attachments or create a similar localized ‘hub’ vortex at a structural intersection. If the real parts are purely on the deflector array leading edge and not related to floor stays, this should remain PARTIAL rather than MATCH.

---

## 4. [PARTIAL] Floor Stay Vortex-Generator Hub

**Cosine similarity:** 0.6403 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-009 (from `gemini-3-flash-preview_general_1`)
- **Car area:** aero_floor
- **Risk rating:** 

**In plain English:** We've reshaped the supports that hold the floor in place, making them wider where they touch the bottom of the car. These shapes create a mini-whirlwind that seals the air under the car, sucking it closer to the ground for more grip.

**Concept:** The floor body stay is designed with a localized 'bulge' at the point where it intersects the floor. This bulge increases the cross-section from the standard 5mm diameter to 10mm and is shaped as a conical vortex-stabilizing hub.

**Performance mechanism:** The intersection of the stay and the floor is a sensitive zone for flow separation. By expanding the diameter to 10mm and shaping it correctly, we create a powerful localized vortex that rolls along the floor edge. This vortex acts as a fluid 'skirt,' sealing the underfloor low pressure from the high-pressure ambient air, effectively increasing floor downforce by 3-4% without moving parts.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-016
- **Teams:** Williams
- **Car area:** aero_floor
- **Source:** [YouTube — (channel name not provided in transcript)](https://www.youtube.com/watch?v=hs7PcFX-Tmw) (speculative)

**Description:** Video: https://www.youtube.com/watch?v=hs7PcFX-Tmw — ~10:10. Speaker says Williams uniquely used a rules freedom area at the front of the floor (former bargeboard zone) to add a large 'monolith/sticky-upy bit' on the inner edge of the plate.

**Technical mechanism:** A tall protrusion in the front-floor furniture region can be used to redirect and structure incoming airflow, generating controlled vortical flow and/or creating a pressure barrier to better manage how air feeds under the floor and along its edges. Exploiting allowed volume in this region provides an additional aerodynamic control surface without changing mandated wing geometries.

### Why they match

Both ideas target front-floor flow conditioning via a protruding feature intended to generate/shape vortical flow and improve floor sealing/pressure management. However, the AI concept is specifically a thickened floor stay intersection (5mm to 10mm conical hub) acting as a localized vortex generator at the stay/floor junction, while the real innovation is a large monolithic protrusion in the former bargeboard-zone volume on the inner edge of the front-floor plate, not described as a stay modification.

> **Review note:** Check whether Williams' 'monolith' is actually integrated with a floor stay/mounting point (or clearly a separate floor furniture element). If it’s tied to a stay/boss/hardpoint geometry, similarity could increase; if it’s purely an added floor protrusion, keep as PARTIAL/NO_MATCH.

---

## 5. [PARTIAL] Secondary Heat Exchanger 'Vane' Architecture

**Cosine similarity:** 0.6179 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-002 (from `gemini-3-flash-preview_general_3`)
- **Car area:** cooling
- **Risk rating:** 

**In plain English:** We are turning our cooling radiators into aerodynamic wings. By using 'secondary' cooling systems that have fewer design rules, we can shape them to guide air through the car more effectively, allowing for much smaller and sleeker sidepods.

**Concept:** A radical packaging rethink that moves the ERS and gearbox cooling loads from primary sidepod radiators to 'Secondary Heat Exchangers' (fluid-to-fluid or air-to-fluid) shaped as thin, high-aspect-ratio metallic fins. These are positioned deep within the sidepod internals to act as structural airflow guide-vanes.

**Performance mechanism:** Primary heat exchangers have rigid geometry rules. Secondary units do not. By shaping them as aerodynamic elements, we can turn and accelerate internal airflow to improve diffuser extraction or energize the beam wing, while simultaneously reducing the volume of the primary radiators. This enables a more aggressive 'zero-pod' undercut for cleaner floor-edge flow, worth an estimated 4% increase in total downforce.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-024
- **Teams:** Audi
- **Car area:** cooling
- **Source:** [YouTube — CHANNEL_NAME](https://www.youtube.com/watch?v=x7HE73ERnAE) (confirmed)

**Description:** Video: https://www.youtube.com/watch?v=x7HE73ERnAE — ~02:20-03:20. Speaker notes Audi’s middle rear looks boxy but is 'super tight underneath' because 'all their cooling outlets up here' allow the lower bodywork to shrink to roughly gearbox width (described as size-zero, bodywork like 'skin of the gearbox').

**Technical mechanism:** Audi routes cooling discharge to higher exits (upper bodywork), allowing the lower rear bodywork to pinch in aggressively around the gearbox. This reduces blockage and cross-sectional area in the coke-bottle region, improving airflow to the rear diffuser/rear wing area and potentially reducing drag by minimizing wake size.

### Why they match

Both concepts are about cooling-driven packaging changes to enable a very tight/size-zero rear bodywork and improve airflow to the diffuser/rear wing region. However, the AI concept’s specific novelty is using secondary heat exchangers shaped as internal guide-vanes/fins to manipulate internal airflow and reduce primary radiator volume, whereas the real innovation is specifically routing cooling discharge to high exits to allow the lower rear bodywork to shrink around the gearbox. The implementation details do not match.

> **Review note:** Key difference: AI proposes fin-like secondary heat exchangers acting as aerodynamic vanes inside sidepods; REAL-024 is about high-position cooling exits enabling tight lower rear packaging. If Audi also used internal secondary exchangers/guide-vane coolers (not stated here), the verdict could move closer to MATCH; otherwise keep as PARTIAL.

---

## 6. [PARTIAL] Exception-Zone Floor Vortex Generators

**Cosine similarity:** 0.6007 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-007 (from `gemini-3-flash-preview_general_3`)
- **Car area:** aero_floor
- **Risk rating:** 

**In plain English:** We are putting three sharp 'corners' on the edge of the floor in very specific spots allowed by the rules. These create mini-tornadoes of air that seal the floor to the ground, giving us massive grip.

**Concept:** At the three specific coordinate points forward of XF=1100 allowed by the regulations, the floor edge transitions from a smooth curve to a sharp, 90-degree step with a radius of less than 1mm.

**Performance mechanism:** These sharp steps act as powerful vortex generators at the front of the floor. These vortices travel down the floor edge, creating a 'virtual skirt' that seals the under-floor from ambient air. This maintains high downforce levels even at higher ride heights or in high-yaw corners, worth roughly 0.3s per lap in technical sectors.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-003
- **Teams:** Aston Martin, Cadillac, Williams, Red Bull, Alpine, Haas
- **Car area:** aero_floor
- **Source:** [PlanetF1](https://www.planetf1.com/features/f1-2026-bahrain-testing-analysis-red-bull-ferrari-mercedes-technical) (speculative)

**Description:** PlanetF1’s Bahrain technical analysis compares different ‘tyre spat’ regions ahead of the rear tyres across teams, including raised L-shaped slots, letterbox slots, diagonal slot patterns, upturned trailing edges, and dog-ear winglets used in combination (examples shown for Aston Martin, Cadillac, Williams, Red Bull, Alpine, Haas).

**Technical mechanism:** The goal is to manage tyre squirt (high-energy, turbulent flow pushed laterally by the rotating rear tyre into the low-pressure underfloor edge). Slotting and local fences/winglets can: (1) bleed and re-route crossflow, (2) create controlled vortices that act as a virtual skirt, and (3) reduce pressure leakage from the floor’s high-pressure outer region into the underfloor. This improves diffuser stability and underfloor suction, especially at higher yaw and when the rear ride height changes.

### Why they match

Both concepts target underfloor edge sealing via deliberately generated vortices that function as a “virtual skirt,” improving robustness in yaw/ride-height variation. However, the AI concept is specifically about sharp 90-degree micro-steps at front-floor edge points (a front-of-floor vortex generator geometry), while REAL-003 describes slot arrays/winglets ahead of the rear tyre to manage tyre squirt and edge leakage. Same aerodynamic objective and vortex-sealing mechanism, but different location and specific hardware implementation.

> **Review note:** Key question: did any 2026 cars actually use sharp stepped floor-edge features at the front (not rear tyre-squirt slots/winglets)? If REAL-003 evidence includes front-edge step geometries (not just rear tyre-squirt devices), verdict could move toward MATCH; otherwise keep as PARTIAL.

---

## 7. [PARTIAL] Sharp-Edge Floor Board Vortex Points

**Cosine similarity:** 0.5951 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-013 (from `gemini-3-flash-preview_general_1`)
- **Car area:** aero_floor
- **Risk rating:** 

**In plain English:** We've found a loophole that lets us put three sharp 'teeth' on the front of the floor. These teeth create powerful air spirals that keep the car sucked to the ground even when it's bouncing over bumps or tilted forward.

**Concept:** The floor board leading edge is designed with three distinct, 'knifed' sharp points where the radius of curvature is reduced to near-zero (approx 0.5mm). These points are located specifically at XF = 1050, within the 35mm radius zones allowed for radius exemptions.

**Performance mechanism:** By creating 'sharp' points in a regulation that normally mandates 100mm radii, we can generate extremely high-energy, stable vortices. These vortices are shed directly into the floor tunnels, energizing the boundary layer and allowing the car to run at higher ride heights or more aggressive rake angles without the floor stalling. This makes the car much more 'driveable' and less prone to sudden downforce loss in bumpy sections.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-016
- **Teams:** Williams
- **Car area:** aero_floor
- **Source:** [YouTube — (channel name not provided in transcript)](https://www.youtube.com/watch?v=hs7PcFX-Tmw) (speculative)

**Description:** Video: https://www.youtube.com/watch?v=hs7PcFX-Tmw — ~10:10. Speaker says Williams uniquely used a rules freedom area at the front of the floor (former bargeboard zone) to add a large 'monolith/sticky-upy bit' on the inner edge of the plate.

**Technical mechanism:** A tall protrusion in the front-floor furniture region can be used to redirect and structure incoming airflow, generating controlled vortical flow and/or creating a pressure barrier to better manage how air feeds under the floor and along its edges. Exploiting allowed volume in this region provides an additional aerodynamic control surface without changing mandated wing geometries.

### Why they match

Both ideas exploit a permissive/exception zone at the front of the floor to deliberately create/manage vortical flow that conditions the inlet to the floor tunnels. However, the AI concept is specifically about near-zero-radius "knife" points on the floor leading edge to shed strong vortices, while the real innovation describes a large 3D protruding "monolith" in the front-floor (former bargeboard) volume. Same general aerodynamic aim/region, different specific geometry and mechanism.

> **Review note:** Check whether Williams' 'monolith' includes or relies on extremely sharp leading-edge radii/points at a specific station (like the AI’s knifed points in a radius-exemption zone). If it’s purely a tall protrusion with normal radii, this should stay PARTIAL/NO_MATCH.

---

## 8. [PARTIAL] Aero-Profiled FW Adjuster Linkages

**Cosine similarity:** 0.5876 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-003 (from `gemini-3-flash-preview_general_2`)
- **Car area:** aero_front_wing
- **Risk rating:** 

**In plain English:** The mechanisms used to move the front wing are usually hidden, but we've moved them outside and shaped them like small sails. These sails help push turbulent air away from the front tires, which makes the floor and rear of the car work much better.

**Concept:** The mechanical linkages and hydraulic actuator housings for the active front wing are moved from the internal nose structure to the external junction between the wing profiles and the endplate. These components are then shaped as aggressive, high-aspect-ratio vertical vanes (diverters).

**Performance mechanism:** Conventional wing profiles are restricted by strict geometric volumes (RV-FW-PROFILES). However, by characterizing these vertical vanes as 'minimal parts related to the operation' of the adjustable wing, they can exist outside these volumes. They are shaped to generate an outwash effect, pushing the front-wheel wake further outboard and reducing the blockage at the floor leading edge.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-030
- **Teams:** Audi
- **Car area:** aero_front_wing
- **Source:** [YouTube — TO_BE_FILLED](https://www.youtube.com/watch?v=Lf9ZIVMoPIw) (confirmed)

**Description:** Video analysis of the Audi R26 BSPEC front end: the speaker notes Audi uses two actuators for the active front wing rather than the more common single actuator located in the nose cone (~0:15–1:00).

**Technical mechanism:** Rather than driving the active front wing adjustment from a single centrally packaged actuator in the nose (keeping the mechanism out of the airflow and using one adjustment point), Audi uses two actuators (one per side). This changes load paths and actuation symmetry and likely alters packaging/stiffness trade-offs at the wing/nose interface, at the cost of more external hardware/adjustment points.

### Why they match

Both involve relocating/adding active front wing actuation hardware away from a single centrally packaged nose-cone actuator and closer to the wing’s outer regions, increasing the amount of mechanism potentially exposed to airflow. However, the AI concept specifically turns the actuator/linkage housings into deliberately aero-shaped vertical vanes to exploit regulatory volume exemptions and create outwash, whereas the real innovation is about using two actuators (one per side) for actuation symmetry/load paths and packaging, not explicitly about vane-shaped external diverters.

> **Review note:** Check any Audi imagery/video for whether the two actuators are externally visible near the wing/endplate junction and whether their housings are aerodynamically profiled like vanes. If Audi’s hardware is purely internal or not used as an outwash device, this should be downgraded to NO_MATCH.

---

## 9. [PARTIAL] Sharp-Edge Floor Board Vortex Points

**Cosine similarity:** 0.5845 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-013 (from `gemini-3-flash-preview_general_1`)
- **Car area:** aero_floor
- **Risk rating:** 

**In plain English:** We've found a loophole that lets us put three sharp 'teeth' on the front of the floor. These teeth create powerful air spirals that keep the car sucked to the ground even when it's bouncing over bumps or tilted forward.

**Concept:** The floor board leading edge is designed with three distinct, 'knifed' sharp points where the radius of curvature is reduced to near-zero (approx 0.5mm). These points are located specifically at XF = 1050, within the 35mm radius zones allowed for radius exemptions.

**Performance mechanism:** By creating 'sharp' points in a regulation that normally mandates 100mm radii, we can generate extremely high-energy, stable vortices. These vortices are shed directly into the floor tunnels, energizing the boundary layer and allowing the car to run at higher ride heights or more aggressive rake angles without the floor stalling. This makes the car much more 'driveable' and less prone to sudden downforce loss in bumpy sections.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-004
- **Teams:** Audi
- **Car area:** aero_floor
- **Source:** [PlanetF1](https://www.planetf1.com/features/f1-2026-bahrain-testing-analysis-red-bull-ferrari-mercedes-technical) (speculative)

**Description:** PlanetF1’s Bahrain technical feature includes a close-up describing Audi’s ‘slotted bib design’ as seemingly made up of two sections, with an upper sitting above a lower to create slots and jagged shedding edges at the bib region (front floor/T-tray area).

**Technical mechanism:** A slotted/two-element bib can control stagnation pressure and the initial underfloor feed by shaping separation and vortex formation at the floor’s forward centerline. The slot can act as a controlled bleed path and a vortex generator, reducing sensitivity to ride height and steering angle by stabilizing the front underfloor inflow and helping set up stronger, more repeatable vortex structures that travel downstream to support floor edge sealing.

### Why they match

Both concepts target the forward floor/bib region to deliberately create stronger, more stable vortical structures that condition the underfloor inlet flow and reduce ride-height sensitivity. However, the AI concept is specifically about three near-zero-radius “knife points” on the floor leading edge within radius-exemption zones, whereas the real innovation is a two-piece slotted/jagged bib arrangement that uses slots and shedding edges (a different geometric implementation and likely different flow-control mechanism via bleed/slotting rather than purely sharp-point radii).

> **Review note:** Check whether Audi’s ‘jagged shedding-edge’ bib actually uses discrete sharp tips/points at the leading edge (functionally similar to the AI’s knife points) versus primarily slot/step geometry. If it includes pronounced point-like serrations intended as vortex generators, this could move closer to MATCH; if it’s mainly a slotted two-element bib/bleed concept, PARTIAL is appropriate.

---

## 10. [PARTIAL] Aero-Sealing Pullrod Gaskets

**Cosine similarity:** 0.5827 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-011 (from `gemini-3-flash-preview_general_2`)
- **Car area:** aero_floor
- **Risk rating:** 

**In plain English:** We're using the flexible seals around the suspension bars to act as 'curtains' for the car's floor. As the car moves up and down, these curtains stay in place to keep 'bad' air from getting under the car and ruining our downforce.

**Concept:** Large, flexible rubber-carbon composite 'gaskets' are fitted at the junction where the rear suspension pullrods exit the bodywork to meet the floor. These gaskets utilize the 30mm fillet allowance to create a wide, curved vertical fence.

**Performance mechanism:** This 'gasket' functions as a flexible aerodynamic fence that remains in close proximity to the floor edge as the car's ride height changes. It helps 'seal' the diffuser by blocking ambient air from being sucked into the low-pressure floor tunnels from the side, preserving the 'ground effect' seal across a wider range of suspension travel.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-003
- **Teams:** Aston Martin, Cadillac, Williams, Red Bull, Alpine, Haas
- **Car area:** aero_floor
- **Source:** [PlanetF1](https://www.planetf1.com/features/f1-2026-bahrain-testing-analysis-red-bull-ferrari-mercedes-technical) (speculative)

**Description:** PlanetF1’s Bahrain technical analysis compares different ‘tyre spat’ regions ahead of the rear tyres across teams, including raised L-shaped slots, letterbox slots, diagonal slot patterns, upturned trailing edges, and dog-ear winglets used in combination (examples shown for Aston Martin, Cadillac, Williams, Red Bull, Alpine, Haas).

**Technical mechanism:** The goal is to manage tyre squirt (high-energy, turbulent flow pushed laterally by the rotating rear tyre into the low-pressure underfloor edge). Slotting and local fences/winglets can: (1) bleed and re-route crossflow, (2) create controlled vortices that act as a virtual skirt, and (3) reduce pressure leakage from the floor’s high-pressure outer region into the underfloor. This improves diffuser stability and underfloor suction, especially at higher yaw and when the rear ride height changes.

### Why they match

Both concepts target the same underfloor-edge leakage problem near the rear tyre/suspension region and aim to improve diffuser/ground-effect sealing across ride-height changes by using local fences/virtual-skirt effects. However, the real innovation is specifically slot/winglet arrays ahead of the rear tyre to manage tyre squirt, whereas the AI concept proposes flexible composite gaskets at the pullrod/bodywork-floor junction acting as a physical flexible fence. Same aerodynamic objective and area, different specific implementation.

> **Review note:** Check whether any 2026 cars actually used flexible/pliant sealing pieces (gasket-like fences) near suspension exits/floor edge. If REAL-003 coverage includes deformable elements or suspension-junction fences (not just slots/winglets), it could move closer to MATCH; otherwise it remains only a thematic overlap.

---

## 11. [PARTIAL] Exception-Zone Floor Vortex Generators

**Cosine similarity:** 0.5590 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-007 (from `gemini-3-flash-preview_general_3`)
- **Car area:** aero_floor
- **Risk rating:** 

**In plain English:** We are putting three sharp 'corners' on the edge of the floor in very specific spots allowed by the rules. These create mini-tornadoes of air that seal the floor to the ground, giving us massive grip.

**Concept:** At the three specific coordinate points forward of XF=1100 allowed by the regulations, the floor edge transitions from a smooth curve to a sharp, 90-degree step with a radius of less than 1mm.

**Performance mechanism:** These sharp steps act as powerful vortex generators at the front of the floor. These vortices travel down the floor edge, creating a 'virtual skirt' that seals the under-floor from ambient air. This maintains high downforce levels even at higher ride heights or in high-yaw corners, worth roughly 0.3s per lap in technical sectors.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-016
- **Teams:** Williams
- **Car area:** aero_floor
- **Source:** [YouTube — (channel name not provided in transcript)](https://www.youtube.com/watch?v=hs7PcFX-Tmw) (speculative)

**Description:** Video: https://www.youtube.com/watch?v=hs7PcFX-Tmw — ~10:10. Speaker says Williams uniquely used a rules freedom area at the front of the floor (former bargeboard zone) to add a large 'monolith/sticky-upy bit' on the inner edge of the plate.

**Technical mechanism:** A tall protrusion in the front-floor furniture region can be used to redirect and structure incoming airflow, generating controlled vortical flow and/or creating a pressure barrier to better manage how air feeds under the floor and along its edges. Exploiting allowed volume in this region provides an additional aerodynamic control surface without changing mandated wing geometries.

### Why they match

Both concepts exploit a front-floor rules-freedom/exception region to deliberately create/shape vortical flow that helps manage underfloor sealing and airflow feeding the floor edges. However, the AI concept is specifically about tiny sharp 90-degree step features at three coordinate points acting as vortex generators along the floor edge, while the real innovation is a large tall inner-edge protrusion/"monolith" in the former bargeboard-zone volume. Same general goal and region, different specific geometry and implementation.

> **Review note:** Check whether Williams’ "monolith" includes deliberate sharp-step/knife-edge features or discrete point-like vortex generators on the floor edge. If it’s purely a big inner-edge fence/protrusion rather than small 90° steps at specific coordinates, keep as PARTIAL.

---

## 12. [PARTIAL] Internal Louvre Turning Vanes

**Cosine similarity:** 0.5528 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-007 (from `gemini-3-flash-preview_general_1`)
- **Car area:** cooling
- **Risk rating:** 

**In plain English:** Inside the cooling vents on the engine cover, we've hidden tiny fins that straighten out the hot air as it leaves the car. This stops the exhaust air from making the rear wing less effective, giving us more downforce.

**Concept:** Integration of aerodynamically contoured heat shields within the engine cover's cooling louvre apertures. These shields, made of ceramic-coated metallic foil, are shaped as vanes and sit within the 50mm depth allowance permitted for visible surfaces inside an aperture.

**Performance mechanism:** Standard cooling efflux exits the car in a chaotic, turbulent state, which disrupts the airflow to the rear wing. These internal 'insulation' vanes pre-condition the hot air, turning it to match the external stream's vector. This reduces the 'blockage' effect of the cooling exit and allows for a more aggressive rear wing angle of attack without stalling, worth significant lap time in high-downforce configurations.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-038
- **Teams:** Williams
- **Car area:** aero_bodywork
- **Source:** [YouTube — (channel name not provided in transcript)](https://www.youtube.com/watch?v=uwjSzkFSumc) (confirmed)

**Description:** Bodywork flow-control detail (~5:55–6:15). Speaker describes a small vane at the side intended to stop 'cockpit losses' spilling down into the downwashing area, keeping them higher and guiding flow under the rear wing to the back of the car.

**Technical mechanism:** A side vane acts as a flow fence/guide to control separated/low-energy cockpit-edge flow (“losses”), preventing it from dropping into the sidepod downwash stream where it would contaminate it. Instead it keeps the disturbed flow on a controlled path toward the rear so it exits without interfering with critical aero surfaces.

### Why they match

Both ideas use small vane-like bodywork features to manage low-energy/disturbed airflow so it doesn’t contaminate the flow feeding the rear of the car/under the rear wing. However, the AI concept is specifically internal vanes within cooling louvre apertures to straighten/turn hot cooling efflux, while REAL-038 is an external cockpit-side flow-control vane dealing with cockpit-edge separation losses, not cooling exit flow or internal louvre geometry.

> **Review note:** Key distinction is internal cooling-louvre efflux conditioning vs an external cockpit-side flow fence. If Williams’ vane is actually integrated into/near cooling exits (not stated here), similarity could increase; otherwise it’s only a directional/common-purpose overlap (rear-flow quality management).

---

## 13. [PARTIAL] Exception-Zone Floor Vortex Generators

**Cosine similarity:** 0.5452 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-007 (from `gemini-3-flash-preview_general_3`)
- **Car area:** aero_floor
- **Risk rating:** 

**In plain English:** We are putting three sharp 'corners' on the edge of the floor in very specific spots allowed by the rules. These create mini-tornadoes of air that seal the floor to the ground, giving us massive grip.

**Concept:** At the three specific coordinate points forward of XF=1100 allowed by the regulations, the floor edge transitions from a smooth curve to a sharp, 90-degree step with a radius of less than 1mm.

**Performance mechanism:** These sharp steps act as powerful vortex generators at the front of the floor. These vortices travel down the floor edge, creating a 'virtual skirt' that seals the under-floor from ambient air. This maintains high downforce levels even at higher ride heights or in high-yaw corners, worth roughly 0.3s per lap in technical sectors.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-007
- **Teams:** Ferrari
- **Car area:** aero_floor
- **Source:** [PlanetF1](https://www.planetf1.com/features/f1-2026-bahrain-testing-analysis-red-bull-ferrari-mercedes-technical) (speculative)

**Description:** PlanetF1 describes six vortex generators added to the inboard leading edge of the vertical section of Ferrari’s deflector array, and horizontal blades between floor strakes visible in the same region on the SF-26.

**Technical mechanism:** Small vortex generators at the inboard leading edge can create controlled streamwise vortices that energize the local boundary layer and help ‘organize’ the front-floor/deflector wake into stable, high-energy structures. Combined with extra horizontal blades, Ferrari can better shape the shear layers feeding the floor edge, improving sealing (reducing lateral pressure leakage) and increasing diffuser mass flow. This is especially valuable with reduced 2026 ground-effect reliance and higher sensitivity to wheel-wake interactions.

### Why they match

Both concepts target front-floor sealing by deliberately generating vortices near the forward floor/deflector region to create more stable structures that reduce lateral leakage (“virtual skirt” effect). However, the AI concept is specifically about using ultra-sharp 90-degree floor-edge steps at three regulation exception points as the vortex generator mechanism, while the real innovation is Ferrari adding multiple small vortex generators on the inboard leading edge of the deflector array plus extra horizontal blades between strakes. Same aerodynamic goal and general approach (vortex-driven sealing), different specific geometry/location/implementation.

> **Review note:** Key question: do Ferrari’s added VGs/blades correspond to exploiting specific permitted ‘exception-zone’ floor-edge features (sharp steps) as described by the AI? If not, keep as PARTIAL rather than MATCH.

---

## 14. [PARTIAL] Aero-Profiled FW Adjuster Linkages

**Cosine similarity:** 0.5268 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-003 (from `gemini-3-flash-preview_general_2`)
- **Car area:** aero_front_wing
- **Risk rating:** 

**In plain English:** The mechanisms used to move the front wing are usually hidden, but we've moved them outside and shaped them like small sails. These sails help push turbulent air away from the front tires, which makes the floor and rear of the car work much better.

**Concept:** The mechanical linkages and hydraulic actuator housings for the active front wing are moved from the internal nose structure to the external junction between the wing profiles and the endplate. These components are then shaped as aggressive, high-aspect-ratio vertical vanes (diverters).

**Performance mechanism:** Conventional wing profiles are restricted by strict geometric volumes (RV-FW-PROFILES). However, by characterizing these vertical vanes as 'minimal parts related to the operation' of the adjustable wing, they can exist outside these volumes. They are shaped to generate an outwash effect, pushing the front-wheel wake further outboard and reducing the blockage at the floor leading edge.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-034
- **Teams:** Williams
- **Car area:** aero_front_wing
- **Source:** [YouTube — (channel name not provided in transcript)](https://www.youtube.com/watch?v=uwjSzkFSumc) (confirmed)

**Description:** Williams FW48 shakedown analysis (YouTube transcript) ~00:20-01:10. Speaker notes the actuator is visibly under the nose (not inside) and that Williams adjusts flap angle separately on left and right, unlike teams using a central single adjuster through the nose.

**Technical mechanism:** Mounting the flap adjustment actuator externally/under the nose simplifies the packaging inside the nosecone and likely reduces design complexity for crash-test compliance. Using independent left/right adjustment points means mechanics change each flap separately rather than a single central screw that mechanically links both flaps; this trades pit-stop simplicity for a simpler, more conventional hardware layout and potentially easier access/robustness.

### Why they match

Both describe relocating active front-wing adjustment hardware from inside the nose to an external/visible position (AI: at the wing/endplate junction as vane-like housings; REAL-034: actuator mounted externally under the nose, plus separate L/R adjusters). However, the AI concept’s key novelty is using the external linkage/housings as tall vertical aerodynamic vanes to create outwash and exploit ‘minimal parts’ volume exemptions, which is not stated in the real innovation.

> **Review note:** Verify whether Williams’ under-nose actuator/adjusters were intentionally shaped/positioned to act as vertical vanes/diverters near the endplate junction (as opposed to simply being exposed hardware under the nose). If there’s evidence of vane-like aero profiling or an outwash intent, this could move toward MATCH; otherwise it remains only a general ‘externalized actuator’ similarity.

---
