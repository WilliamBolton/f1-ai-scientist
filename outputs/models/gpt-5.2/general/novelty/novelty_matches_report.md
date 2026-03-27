# Novelty Matching Report

**Total pairs evaluated:** 143  
**Matches:** 0  
**Partial matches:** 26  
**No match:** 117

---

## 1. [PARTIAL] Floor-winglet hanger as a near-invisible diffuser fence (directional visibility edge case)

**Cosine similarity:** 0.7271 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-006 (from `gpt-5.2_general_1`)
- **Car area:** aero_floor
- **Risk rating:** 

**In plain English:** Turn the floor winglet’s required support strut into a carefully shaped mini-fence that helps keep the diffuser flow organised. That makes underfloor downforce more consistent when the car is yawed or riding bumps and kerbs.

**Concept:** Use the Floor Winglet’s single Hanger (within RV-HANGER, freely positioned) as a very thin, tall strake-like element placed to influence the underfloor/diffuser-side shear layer. Shape the hanger surfaces to be nearly parallel to the ‘view from below’ direction, using infinitesimal angular offsets so that in digital visibility it is fully obscured from below by RS-FLOOR-WINGLET, while still presenting a meaningful side-area to the local flow. The hanger is rigidly fixed where it intersects, and its main purpose is to act as a fence controlling crossflow into/out of the diffuser feed region.

**Performance mechanism:** A robust floor needs controlled crossflow management; a small fence in the right place can stabilise diffuser feed and reduce sensitivity to yaw and ride height. This can improve downforce consistency in pitch/kerb events (WISH-002) and help maintain rear stability when the rear wing changes state (WISH-001) by keeping the underfloor contribution steadier.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-003
- **Teams:** Aston Martin, Cadillac, Williams, Red Bull, Alpine, Haas
- **Car area:** aero_floor
- **Source:** [PlanetF1](https://www.planetf1.com/features/f1-2026-bahrain-testing-analysis-red-bull-ferrari-mercedes-technical) (speculative)

**Description:** PlanetF1’s Bahrain technical analysis compares different ‘tyre spat’ regions ahead of the rear tyres across teams, including raised L-shaped slots, letterbox slots, diagonal slot patterns, upturned trailing edges, and dog-ear winglets used in combination (examples shown for Aston Martin, Cadillac, Williams, Red Bull, Alpine, Haas).

**Technical mechanism:** The goal is to manage tyre squirt (high-energy, turbulent flow pushed laterally by the rotating rear tyre into the low-pressure underfloor edge). Slotting and local fences/winglets can: (1) bleed and re-route crossflow, (2) create controlled vortices that act as a virtual skirt, and (3) reduce pressure leakage from the floor’s high-pressure outer region into the underfloor. This improves diffuser stability and underfloor suction, especially at higher yaw and when the rear ride height changes.

### Why they match

Both the AI concept and REAL-003 target underfloor edge/diffuser-feed crossflow control near the rear of the floor to stabilize diffuser performance (especially in yaw/ride-height changes) using small fence/strake/winglet-type geometry. However, the AI concept is specifically about exploiting a rules-defined 'hanger' to create a near-invisible vertical strake/fence via a visibility loophole, whereas REAL-003 describes tyre-squirt slot arrays and winglet combinations ahead of the rear tyre (bleeds/slots/vortex devices) rather than a hidden hanger-strake implementation.

> **Review note:** Check whether any teams’ 2026 'tyre spat' solutions explicitly used a tall strake/fence element (possibly as a support/hanger or near-invisible legality trick) rather than primarily slot arrays/winglets. If the real parts include a hanger-like vertical fence used as a diffuser-edge strake, the verdict could move toward MATCH; otherwise it stays PARTIAL.

---

## 2. [PARTIAL] High-altitude intercooler ‘pressure-differential driven’ ducting using EC louvre extraction

**Cosine similarity:** 0.7073 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-005 (from `gpt-5.2_general_2`)
- **Car area:** cooling
- **Risk rating:** 

**In plain English:** Use the engine-cover louvres to help ‘pull’ air through the intercooler, so it cools better without needing bigger sidepod inlets. Cooler charge air means more consistent power, especially at high-altitude tracks.

**Concept:** Design the charge-air cooler as a high-effectiveness, moderate-pressure-drop core located where it can be pulled by an extraction path: sidepod inlet → sealed plenum → intercooler → dedicated duct to an engine-cover louvre cavity that acts as an ejector/extractor. The louvre cavity is shaped to create a low static pressure at the cooler outlet across a range of yaw/ride heights, increasing mass flow without enlarging inlet area. Internal duct surfaces are shaped (not externally visible before apertures) to maintain pressure recovery and avoid separation.

**Performance mechanism:** At low air density circuits, the limiting factor is often cooler mass flow for a given inlet size. Increasing the pressure differential across the intercooler raises mass flow and heat rejection, cutting compressor outlet-to-manifold temperature (target ~15°C) and improving knock margin and charge density. That supports more consistent torque and reduces the need to open bodywork cooling, which helps both straight-line drag and corner-mode aero consistency in traffic.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-013
- **Teams:** Alpine
- **Car area:** cooling
- **Source:** [YouTube — (channel name not provided in transcript)](https://www.youtube.com/watch?v=hs7PcFX-Tmw) (confirmed)

**Description:** Video: https://www.youtube.com/watch?v=hs7PcFX-Tmw — ~07:25. Alpine is described as having effectively no central cooling exit (or a very small one), instead using thin slits on the engine cover plus interchangeable louvered panels atop the sidepods in multiple sizes during testing.

**Technical mechanism:** Redistributing cooling discharge from a large central outlet to smaller slits and configurable louver banks can reduce base drag by keeping the rear bodywork more closed, while still allowing heat rejection by selecting louver area to match conditions. Interchangeable louver panels provide a modular way to tune cooling-versus-drag without redesigning the whole engine cover.

### Why they match

Both focus on using engine-cover/sidepod louvre-type exits to manage cooling flow while keeping external openings small, aiming to control drag and cooling performance. However, the AI concept is specifically about creating a low-static-pressure extractor/ejector cavity to increase pressure differential across an intercooler (a particular internal ducting and suction mechanism), whereas the real innovation is mainly about relocating and modularizing cooling exits via thin slits and interchangeable louver panels, without explicitly describing an ejector-driven pressure-differential intercooler extraction path.

> **Review note:** Key decision point: does the Alpine solution function as a deliberate low-pressure extraction/ejector for a specific heat exchanger (intercooler) as described by the AI, or is it simply a packaging/modularity change in outlet placement/area? If no explicit pressure-differential extractor mechanism is reported, this should remain PARTIAL rather than MATCH.

---

## 3. [PARTIAL] Floor-winglet hanger as a near-invisible diffuser fence (directional visibility edge case)

**Cosine similarity:** 0.6979 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-006 (from `gpt-5.2_general_1`)
- **Car area:** aero_floor
- **Risk rating:** 

**In plain English:** Turn the floor winglet’s required support strut into a carefully shaped mini-fence that helps keep the diffuser flow organised. That makes underfloor downforce more consistent when the car is yawed or riding bumps and kerbs.

**Concept:** Use the Floor Winglet’s single Hanger (within RV-HANGER, freely positioned) as a very thin, tall strake-like element placed to influence the underfloor/diffuser-side shear layer. Shape the hanger surfaces to be nearly parallel to the ‘view from below’ direction, using infinitesimal angular offsets so that in digital visibility it is fully obscured from below by RS-FLOOR-WINGLET, while still presenting a meaningful side-area to the local flow. The hanger is rigidly fixed where it intersects, and its main purpose is to act as a fence controlling crossflow into/out of the diffuser feed region.

**Performance mechanism:** A robust floor needs controlled crossflow management; a small fence in the right place can stabilise diffuser feed and reduce sensitivity to yaw and ride height. This can improve downforce consistency in pitch/kerb events (WISH-002) and help maintain rear stability when the rear wing changes state (WISH-001) by keeping the underfloor contribution steadier.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-002
- **Teams:** Ferrari, McLaren, Mercedes, Red Bull, Racing Bulls
- **Car area:** aero_floor
- **Source:** [PlanetF1](https://www.planetf1.com/features/f1-2026-bahrain-testing-analysis-red-bull-ferrari-mercedes-technical) (speculative)

**Description:** PlanetF1’s technical photo deep-dive highlights multiple teams using add-on diffuser ‘extensions’ beside the rear crash structure and small winglets mounted near/above the crash structure, described as helping work the diffuser’s central section more effectively. The article explicitly calls out McLaren and Ferrari, and shows similar treatment on Mercedes/Red Bull imagery as part of the rear-end concepts discussion.

**Technical mechanism:** These small rear-end appendages condition the flow feeding the diffuser exit and beam-wing/diffuser interaction region. By generating local streamwise vorticity and/or accelerating flow inboard of the rear wheel wake, they can help maintain diffuser attachment, improve pressure recovery at the diffuser exit, and reduce sensitivity to yaw/ride-height changes. Net effect: more stable underbody load and better load consistency across Corner vs Straight active-aero states.

### Why they match

Both concepts target improving diffuser/underfloor performance by adding small, strake/winglet-like appendages near the rear/diffuser region to condition flow (stabilize attachment, manage crossflow/vorticity, reduce yaw/ride-height sensitivity). However, the AI concept is specifically about exploiting a rules/visibility edge case by shaping a floor-winglet hanger to act as a near-invisible diffuser fence, whereas REAL-002 describes explicit diffuser extensions and winglets near/above the rear crash structure working the central diffuser zone. Same aerodynamic intent/region, but different specific implementation and location.

> **Review note:** Check whether any team’s REAL-002 hardware was actually a thin, fence-like vertical element integrated as a structural 'hanger' or strut for a floor winglet (as opposed to add-on winglets/extensions near the crash structure). If it was truly a disguised/structural element acting as a diffuser fence, this could move toward MATCH; otherwise it stays PARTIAL.

---

## 4. [PARTIAL] Floor-winglet hanger as a near-invisible diffuser fence (directional visibility edge case)

**Cosine similarity:** 0.6936 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-006 (from `gpt-5.2_general_1`)
- **Car area:** aero_floor
- **Risk rating:** 

**In plain English:** Turn the floor winglet’s required support strut into a carefully shaped mini-fence that helps keep the diffuser flow organised. That makes underfloor downforce more consistent when the car is yawed or riding bumps and kerbs.

**Concept:** Use the Floor Winglet’s single Hanger (within RV-HANGER, freely positioned) as a very thin, tall strake-like element placed to influence the underfloor/diffuser-side shear layer. Shape the hanger surfaces to be nearly parallel to the ‘view from below’ direction, using infinitesimal angular offsets so that in digital visibility it is fully obscured from below by RS-FLOOR-WINGLET, while still presenting a meaningful side-area to the local flow. The hanger is rigidly fixed where it intersects, and its main purpose is to act as a fence controlling crossflow into/out of the diffuser feed region.

**Performance mechanism:** A robust floor needs controlled crossflow management; a small fence in the right place can stabilise diffuser feed and reduce sensitivity to yaw and ride height. This can improve downforce consistency in pitch/kerb events (WISH-002) and help maintain rear stability when the rear wing changes state (WISH-001) by keeping the underfloor contribution steadier.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-007
- **Teams:** Ferrari
- **Car area:** aero_floor
- **Source:** [PlanetF1](https://www.planetf1.com/features/f1-2026-bahrain-testing-analysis-red-bull-ferrari-mercedes-technical) (speculative)

**Description:** PlanetF1 describes six vortex generators added to the inboard leading edge of the vertical section of Ferrari’s deflector array, and horizontal blades between floor strakes visible in the same region on the SF-26.

**Technical mechanism:** Small vortex generators at the inboard leading edge can create controlled streamwise vortices that energize the local boundary layer and help ‘organize’ the front-floor/deflector wake into stable, high-energy structures. Combined with extra horizontal blades, Ferrari can better shape the shear layers feeding the floor edge, improving sealing (reducing lateral pressure leakage) and increasing diffuser mass flow. This is especially valuable with reduced 2026 ground-effect reliance and higher sensitivity to wheel-wake interactions.

### Why they match

Both ideas target underfloor/diffuser-feed flow conditioning via small floor/deflector-region elements that manage shear layers and crossflow to improve sealing/stability. However, the AI concept is specifically a rules/visibility-driven use of a floor-winglet hanger as a thin, tall diffuser-fence/strake placed to be effectively hidden from below, whereas the real innovation is an explicit deflector-array change: added inboard leading-edge vortex generators plus horizontal blades between floor strakes. The mechanisms (fence/strake vs vortex-generator array/blades) and the specific implementation differ.

> **Review note:** Check whether Ferrari’s added horizontal blades/strake-like pieces effectively function as a fence controlling lateral crossflow into the diffuser feed region. If they are materially similar to a tall thin strake/fence in the same area, this could approach MATCH; if they are primarily vortex generators and small blades without the ‘hanger-as-hidden-fence’ aspect, keep as PARTIAL.

---

## 5. [PARTIAL] Tailpipe-bracket strake to condition diffuser-exit shear layer and rear stability

**Cosine similarity:** 0.6916 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-013 (from `gpt-5.2_general_1`)
- **Car area:** aero_bodywork
- **Risk rating:** 

**In plain English:** Shape the required exhaust support bracket so it also acts like a tiny aero strake right where the diffuser flow exits. That helps the rear stay more stable in yaw and can improve overall rear downforce efficiency.

**Concept:** Use the mandated tailpipe support within the freely oriented RV-TAILPIPE-BRACKET as a thin, cambered strake placed precisely at the tail/diffuser exit junction. The bracket intersects both tailpipe and tail as required, but its external shape is optimised as a flow conditioner: a narrow ‘keel’ that guides the hot exhaust plume and local external flow so the diffuser exit remains attached over a wider yaw range. The bracket is treated as a structural support first (stiffness and fatigue), but its geometry is chosen to do useful aero work in a highly sensitive region.

**Performance mechanism:** Diffuser performance and rear stability are sensitive to the exit shear layer and plume interaction. A small strake at the right location can improve pressure recovery consistency and reduce yaw-induced rear downforce loss, helping WISH-010 stability and giving a more predictable rear platform that complements rear wing loading (also supporting WISH-012 efficiency). This is a small part with potentially high leverage because it sits at the diffuser’s ‘closing conditions’.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-002
- **Teams:** Ferrari, McLaren, Mercedes, Red Bull, Racing Bulls
- **Car area:** aero_floor
- **Source:** [PlanetF1](https://www.planetf1.com/features/f1-2026-bahrain-testing-analysis-red-bull-ferrari-mercedes-technical) (speculative)

**Description:** PlanetF1’s technical photo deep-dive highlights multiple teams using add-on diffuser ‘extensions’ beside the rear crash structure and small winglets mounted near/above the crash structure, described as helping work the diffuser’s central section more effectively. The article explicitly calls out McLaren and Ferrari, and shows similar treatment on Mercedes/Red Bull imagery as part of the rear-end concepts discussion.

**Technical mechanism:** These small rear-end appendages condition the flow feeding the diffuser exit and beam-wing/diffuser interaction region. By generating local streamwise vorticity and/or accelerating flow inboard of the rear wheel wake, they can help maintain diffuser attachment, improve pressure recovery at the diffuser exit, and reduce sensitivity to yaw/ride-height changes. Net effect: more stable underbody load and better load consistency across Corner vs Straight active-aero states.

### Why they match

Both concepts target the same aero problem and region: conditioning flow at/around the diffuser exit and central rear-end zone to improve attachment/pressure recovery and reduce yaw/ride-height sensitivity (rear stability). However, the AI concept is specifically about shaping the mandated tailpipe support bracket as a cambered strake/keel interacting with the exhaust plume at the tail/diffuser junction, whereas REAL-002 describes added diffuser extensions and winglets near the rear crash structure (appendages) without the tailpipe-bracket-specific implementation. So the intent and flow mechanism are aligned, but the hardware/interpretation differs.

> **Review note:** Key question: did any team explicitly aero-shape the tailpipe support bracket itself as a diffuser-exit strake/flow conditioner? REAL-002 is about add-on extensions/winglets near the crash structure; if those parts are actually the tailpipe bracket in practice, this could move toward MATCH, otherwise it remains PARTIAL.

---

## 6. [PARTIAL] Floor-winglet hanger as a near-invisible diffuser fence (directional visibility edge case)

**Cosine similarity:** 0.6904 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-006 (from `gpt-5.2_general_1`)
- **Car area:** aero_floor
- **Risk rating:** 

**In plain English:** Turn the floor winglet’s required support strut into a carefully shaped mini-fence that helps keep the diffuser flow organised. That makes underfloor downforce more consistent when the car is yawed or riding bumps and kerbs.

**Concept:** Use the Floor Winglet’s single Hanger (within RV-HANGER, freely positioned) as a very thin, tall strake-like element placed to influence the underfloor/diffuser-side shear layer. Shape the hanger surfaces to be nearly parallel to the ‘view from below’ direction, using infinitesimal angular offsets so that in digital visibility it is fully obscured from below by RS-FLOOR-WINGLET, while still presenting a meaningful side-area to the local flow. The hanger is rigidly fixed where it intersects, and its main purpose is to act as a fence controlling crossflow into/out of the diffuser feed region.

**Performance mechanism:** A robust floor needs controlled crossflow management; a small fence in the right place can stabilise diffuser feed and reduce sensitivity to yaw and ride height. This can improve downforce consistency in pitch/kerb events (WISH-002) and help maintain rear stability when the rear wing changes state (WISH-001) by keeping the underfloor contribution steadier.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-016
- **Teams:** Williams
- **Car area:** aero_floor
- **Source:** [YouTube — (channel name not provided in transcript)](https://www.youtube.com/watch?v=hs7PcFX-Tmw) (speculative)

**Description:** Video: https://www.youtube.com/watch?v=hs7PcFX-Tmw — ~10:10. Speaker says Williams uniquely used a rules freedom area at the front of the floor (former bargeboard zone) to add a large 'monolith/sticky-upy bit' on the inner edge of the plate.

**Technical mechanism:** A tall protrusion in the front-floor furniture region can be used to redirect and structure incoming airflow, generating controlled vortical flow and/or creating a pressure barrier to better manage how air feeds under the floor and along its edges. Exploiting allowed volume in this region provides an additional aerodynamic control surface without changing mandated wing geometries.

### Why they match

Both concepts use a tall, strake/monolith-like vertical element in a permitted floor furniture volume to manage crossflow and structure airflow feeding the underfloor/diffuser (i.e., acting like a pressure barrier/fence). However, the AI concept is specifically a near-invisible, rule-visibility-exploit "hanger" used as a thin diffuser-side fence, whereas the real innovation is described as a large front-floor protrusion in the former bargeboard zone with no mention of visibility edge-case intent or diffuser-side placement.

> **Review note:** Key check: location and intent. If Williams' monolith is actually a narrow fence-like element positioned to control diffuser-side shear/crossflow (not just general front-floor furniture/vortex generation), similarity increases. If it's simply a big front-floor block/turning vane with conventional visibility, then this should likely be NO_MATCH rather than PARTIAL.

---

## 7. [PARTIAL] Radical cooling architecture: high-pressure micro-inlet sidepods feeding roof/engine-cover exits

**Cosine similarity:** 0.6900 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-010 (from `gpt-5.2_general_1`)
- **Car area:** cooling
- **Risk rating:** 

**In plain English:** Run tiny sidepod inlets and do most of the cooling out of big engine-cover exits instead. That lets the sidepods and rear bodywork be much tighter, cutting drag and helping the rear aero work better.

**Concept:** Adopt a split-core cooling layout with very small Sidepod Inlet apertures placed for highest local stagnation pressure, feeding narrow, high-velocity internal ducts (kept non-visible per the X-axis visibility rule) to inclined radiators stacked close to the survival cell. Most heat rejection exits through Engine Cover Louvre Cooling (large area) and rear ‘EC Rocket’ apertures, with internal diffusers designed to maintain pressure recovery before the exit. The engine cover is shaped around this architecture to permit an extreme rear-end shrink and clean coke-bottle, because the bulky sidepod outlet plumbing is largely removed.

**Performance mechanism:** Smaller inlets reduce cooling drag and free external bodywork shaping. Moving the main exits to controlled engine-cover louvres/rockets creates better extraction in traffic (more reliable Δp), and the concentrated rearward efflux can be oriented to reduce base pressure loss and improve rear aero consistency. This directly supports WISH-008 (lower cooling drag, controlled exits) and enables WISH-010 (rear-end shrink for diffuser/rear wing efficiency).

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-013
- **Teams:** Alpine
- **Car area:** cooling
- **Source:** [YouTube — (channel name not provided in transcript)](https://www.youtube.com/watch?v=hs7PcFX-Tmw) (confirmed)

**Description:** Video: https://www.youtube.com/watch?v=hs7PcFX-Tmw — ~07:25. Alpine is described as having effectively no central cooling exit (or a very small one), instead using thin slits on the engine cover plus interchangeable louvered panels atop the sidepods in multiple sizes during testing.

**Technical mechanism:** Redistributing cooling discharge from a large central outlet to smaller slits and configurable louver banks can reduce base drag by keeping the rear bodywork more closed, while still allowing heat rejection by selecting louver area to match conditions. Interchangeable louver panels provide a modular way to tune cooling-versus-drag without redesigning the whole engine cover.

### Why they match

Both focus on reallocating cooling discharge away from big sidepod outlets and toward engine-cover/upper-bodywork exits (louvres/slits) to reduce drag and allow a tighter rear-end/coke-bottle. However, the AI concept is specifically about a high-pressure micro-inlet sidepod architecture feeding roof/engine-cover exits with stacked radiators and rear 'rocket' apertures, whereas the real innovation is primarily a minimal central exit plus thin slits and modular/interchangeable louver panels. The overlap is directionally similar (engine-cover louvre-based cooling exit strategy), but not the same specific implementation.

> **Review note:** Check whether Alpine’s ‘thin slits’/louver panels were part of a broader micro-inlet + internal ducting concept (small inlets, split-core routing, shrink-wrapped rear packaging). If evidence shows Alpine also used notably reduced sidepod inlets and relied heavily on engine-cover extraction, this could move toward MATCH; otherwise it remains PARTIAL.

---

## 8. [PARTIAL] Rear-end packaging rethink using gearbox-case freedom + X-translation to unlock tighter tail and cleaner diffuser exits

**Cosine similarity:** 0.6900 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-009 (from `gpt-5.2_general_2`)
- **Car area:** transmission
- **Risk rating:** 

**In plain English:** Redesign the gearbox casing and rear packaging so the whole tail of the car can be tighter and cleaner. That helps the diffuser and rear wing work better and reduces drag without sacrificing cooling.

**Concept:** Use gearbox-case modification freedom to repackage rear suspension pickups, hydraulics, and cooling manifolds around a narrower, higher ‘spine’ gearbox casing while translating the internal driveline layout as a group in X to improve crash structure length allocation and diffuser volume usage. The external gearbox case becomes a tighter aerodynamic/structural node that allows a more aggressive engine-cover waist and more room for controlled cooling exits (louvres, tail-adjacent) without contaminating diffuser shoulders.

**Performance mechanism:** A tighter rear package reduces blockage and improves the pressure recovery region behind the floor, increasing diffuser effectiveness and stability—especially important when rear wing goes to low-drag mode. It also reduces cooling drag by enabling better-defined exit paths and can lower CoG if auxiliaries are repositioned. The benefit compounds: cleaner rear flow improves both Corner Mode load and straight-line efficiency.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-019
- **Teams:** Ferrari
- **Car area:** aero_bodywork
- **Source:** [YouTube — (channel name not provided in transcript)](https://www.youtube.com/watch?v=E8j2jc4ezus) (confirmed)

**Description:** From the YouTube video (URL provided), ~5:30–10:30. The speaker explains Ferrari is intentionally positioning the differential as far rearward as possible to change the allowed rear ‘tail’ reference volume, creating a narrow region of legal bodywork behind/around the tailpipe. Ferrari uses this to run a diffuser extension/winglet with a slot gap that partially obstructs the exhaust outlet, and suggests the rules could even allow up to three sections below a certain height.

**Technical mechanism:** By moving the differential rearward within the permitted longitudinal window, Ferrari shifts the geometric ‘reference volume tail’ used to define where rear bodywork may exist. This unlocks a limited-width bodywork zone behind the exhaust tailpipe that normally would not be available. Ferrari then places a diffuser extension/winglet with a slot gap in this newly-available region, positioned so exhaust flow interacts with (and helps energize) the local flowfield over/through the element. The intent is to use persistent exhaust blowing to support diffuser effectiveness and rear aerodynamic loading (and/or allow a more aggressive rear wing) by increasing local flow energy and managing upwash/downwash interaction at the rear.

### Why they match

Both ideas hinge on using transmission/differential packaging freedom at the rear to unlock aerodynamic gains in the tail/diffuser region. The AI concept describes repackaging the gearbox/diffuser-adjacent hardware to create a tighter tail and cleaner diffuser exits; the real Ferrari innovation specifically moves the differential rearward to manipulate the legal tail reference volume and then exploits the newly-legal region with a tailpipe-adjacent diffuser extension/winglet interacting with exhaust flow. The underlying theme (rear driveline packaging enabling more aero volume at the diffuser/tail) aligns, but the AI does not predict Ferrari’s specific regulatory-volume trick or the exhaust/slot-gap winglet implementation.

> **Review note:** Check whether the AI’s 'X-translation of driveline layout' is close enough to Ferrari’s 'rearward differential positioning' to be considered essentially the same packaging move. Also note the AI focuses on cooling exits/waisting and generic diffuser cleanliness, while REAL-019 is specifically about creating a narrow legal bodywork zone and adding a tailpipe-adjacent diffuser/winglet with exhaust interaction—likely too specific for a full MATCH.

---

## 9. [PARTIAL] Floor-winglet hanger as a near-invisible diffuser fence (directional visibility edge case)

**Cosine similarity:** 0.6873 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-006 (from `gpt-5.2_general_1`)
- **Car area:** aero_floor
- **Risk rating:** 

**In plain English:** Turn the floor winglet’s required support strut into a carefully shaped mini-fence that helps keep the diffuser flow organised. That makes underfloor downforce more consistent when the car is yawed or riding bumps and kerbs.

**Concept:** Use the Floor Winglet’s single Hanger (within RV-HANGER, freely positioned) as a very thin, tall strake-like element placed to influence the underfloor/diffuser-side shear layer. Shape the hanger surfaces to be nearly parallel to the ‘view from below’ direction, using infinitesimal angular offsets so that in digital visibility it is fully obscured from below by RS-FLOOR-WINGLET, while still presenting a meaningful side-area to the local flow. The hanger is rigidly fixed where it intersects, and its main purpose is to act as a fence controlling crossflow into/out of the diffuser feed region.

**Performance mechanism:** A robust floor needs controlled crossflow management; a small fence in the right place can stabilise diffuser feed and reduce sensitivity to yaw and ride height. This can improve downforce consistency in pitch/kerb events (WISH-002) and help maintain rear stability when the rear wing changes state (WISH-001) by keeping the underfloor contribution steadier.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-008
- **Teams:** Red Bull
- **Car area:** aero_floor
- **Source:** [PlanetF1](https://www.planetf1.com/features/f1-2026-bahrain-testing-analysis-red-bull-ferrari-mercedes-technical) (speculative)

**Description:** PlanetF1 highlights Red Bull’s tyre-squirt region including raised diagonal slots, an upturned trailing edge, a deep swage line ‘to help drive airflow into a more specific location’, and also notes a ‘mouse hole’ cut into the diffuser sidewall and roof section.

**Technical mechanism:** The combined geometry suggests Red Bull is using a controlled leakage/bleed and vortex system to manage pressure equalization and rear floor edge sealing. The ‘mouse hole’ can act as a pressure-relief or controlled-jet feature, influencing diffuser sidewall separation and feeding a vortex that helps keep the diffuser’s edge flow attached. The swage line can act like a flow guide that biases the boundary layer and shear layer direction, improving diffuser pumping and reducing the disruptive influence of tyre squirt.

### Why they match

Both are diffuser-side / rear floor-edge flow-control ideas aimed at managing tyre-squirt-driven crossflow and stabilizing the diffuser shear layer (edge sealing / attachment) to improve consistency in yaw/ride-height changes. However, the AI concept is specifically a thin, tall strake/fence made from a floor-winglet hanger with a visibility/legality edge-case orientation, whereas REAL-008 is a diffuser 'mouse hole' cut-out and swage-line/slot geometry creating controlled leakage/bleed and vortex guidance. Same aerodynamic target region and intent, different specific implementation.

> **Review note:** Check whether Red Bull’s 'mouse hole' and swage/slots effectively behave like a fence/strake (i.e., a physical vertical divider controlling crossflow) versus being primarily a bleed/jet feature. Also note the AI’s key novelty is the hanger-as-hidden strake legality trick, which is not described in REAL-008.

---

## 10. [PARTIAL] Radical cooling architecture: high-pressure micro-inlet sidepods feeding roof/engine-cover exits

**Cosine similarity:** 0.6824 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-010 (from `gpt-5.2_general_1`)
- **Car area:** cooling
- **Risk rating:** 

**In plain English:** Run tiny sidepod inlets and do most of the cooling out of big engine-cover exits instead. That lets the sidepods and rear bodywork be much tighter, cutting drag and helping the rear aero work better.

**Concept:** Adopt a split-core cooling layout with very small Sidepod Inlet apertures placed for highest local stagnation pressure, feeding narrow, high-velocity internal ducts (kept non-visible per the X-axis visibility rule) to inclined radiators stacked close to the survival cell. Most heat rejection exits through Engine Cover Louvre Cooling (large area) and rear ‘EC Rocket’ apertures, with internal diffusers designed to maintain pressure recovery before the exit. The engine cover is shaped around this architecture to permit an extreme rear-end shrink and clean coke-bottle, because the bulky sidepod outlet plumbing is largely removed.

**Performance mechanism:** Smaller inlets reduce cooling drag and free external bodywork shaping. Moving the main exits to controlled engine-cover louvres/rockets creates better extraction in traffic (more reliable Δp), and the concentrated rearward efflux can be oriented to reduce base pressure loss and improve rear aero consistency. This directly supports WISH-008 (lower cooling drag, controlled exits) and enables WISH-010 (rear-end shrink for diffuser/rear wing efficiency).

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-024
- **Teams:** Audi
- **Car area:** cooling
- **Source:** [YouTube — CHANNEL_NAME](https://www.youtube.com/watch?v=x7HE73ERnAE) (confirmed)

**Description:** Video: https://www.youtube.com/watch?v=x7HE73ERnAE — ~02:20-03:20. Speaker notes Audi’s middle rear looks boxy but is 'super tight underneath' because 'all their cooling outlets up here' allow the lower bodywork to shrink to roughly gearbox width (described as size-zero, bodywork like 'skin of the gearbox').

**Technical mechanism:** Audi routes cooling discharge to higher exits (upper bodywork), allowing the lower rear bodywork to pinch in aggressively around the gearbox. This reduces blockage and cross-sectional area in the coke-bottle region, improving airflow to the rear diffuser/rear wing area and potentially reducing drag by minimizing wake size.

### Why they match

Both describe a cooling concept that relocates the main cooling exits to higher/upper bodywork (engine cover/top exits) specifically to enable extreme rear-end shrink/size-zero coke-bottle packaging around the gearbox. The AI adds extra specifics (micro-inlet sidepods, split-core stacked radiators, louvres/rocket apertures, internal diffusers), but the core idea aligns with Audi’s ‘high cooling exits enable very tight rear packaging’.

> **Review note:** Key check: REAL-024 only states high cooling exits enabling tight lower rear bodywork; it does not confirm micro-inlets, split-core layout, or louvre/rocket-style exits. If Audi’s implementation is just generic high exits without the AI’s specific inlet/duct architecture, this should stay PARTIAL rather than MATCH.

---

## 11. [PARTIAL] Tailpipe-bracket aero-structural ‘strake’ with free spatial orientation to stabilise rear load in low-drag mode

**Cosine similarity:** 0.6809 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-010 (from `gpt-5.2_general_2`)
- **Car area:** aero_rear_wing
- **Risk rating:** 

**In plain English:** Turn the required tailpipe support into a carefully shaped aerodynamic strake. It helps the rear stay stable when the wing switches to low-drag, protecting diffuser performance and braking confidence.

**Concept:** Design the exhaust tailpipe support bracket (within RV-TAILPIPE-BRACKET, free orientation) as a stiff, aerodynamically profiled strake that intersects both the tailpipe and tail, positioned to condition the flow approaching the beam-wing/lower rear wing region and to protect diffuser mass flow when the rear wing transitions to low-drag mode. The bracket cross-section is chosen to be structurally efficient (high stiffness) while presenting a controlled aerodynamic signature, effectively acting like a legal rear-flow conditioner tied to a mandated structural element.

**Performance mechanism:** Rear wing low-drag mode can reduce rear suction and disrupt the downstream pressure field that supports diffuser flow. A strategically placed, aero-shaped bracket can reduce sensitivity by guiding the local flow and helping maintain diffuser feeding and rear stability during and after mode transitions. This targets driver confidence at the end of straights (later braking) and in partial-throttle high-speed corners.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-002
- **Teams:** Ferrari, McLaren, Mercedes, Red Bull, Racing Bulls
- **Car area:** aero_floor
- **Source:** [PlanetF1](https://www.planetf1.com/features/f1-2026-bahrain-testing-analysis-red-bull-ferrari-mercedes-technical) (speculative)

**Description:** PlanetF1’s technical photo deep-dive highlights multiple teams using add-on diffuser ‘extensions’ beside the rear crash structure and small winglets mounted near/above the crash structure, described as helping work the diffuser’s central section more effectively. The article explicitly calls out McLaren and Ferrari, and shows similar treatment on Mercedes/Red Bull imagery as part of the rear-end concepts discussion.

**Technical mechanism:** These small rear-end appendages condition the flow feeding the diffuser exit and beam-wing/diffuser interaction region. By generating local streamwise vorticity and/or accelerating flow inboard of the rear wheel wake, they can help maintain diffuser attachment, improve pressure recovery at the diffuser exit, and reduce sensitivity to yaw/ride-height changes. Net effect: more stable underbody load and better load consistency across Corner vs Straight active-aero states.

### Why they match

Both concepts target the same aerodynamic region (central diffuser/beam-wing/lower rear wing interaction near the rear crash structure) and use small, local appendage-like surfaces to condition flow and stabilize diffuser performance across straight/active-aero state changes. However, the AI concept is specifically an aero-shaped exhaust tailpipe support bracket repurposed as a strake, whereas REAL-002 describes dedicated diffuser extensions and winglets around the rear crash structure; it does not mention using the tailpipe bracket as the device or tying the aero function to a mandated structural element.

> **Review note:** Check whether any 2026 cars were observed using an exhaust/tailpipe support bracket (or similar mandated rear structure) with a clearly aero-profiled strake function. If REAL-002 imagery/notes include such a tailpipe-bracket strake, this could upgrade to MATCH; otherwise keep as PARTIAL since the shared element is the general rear-end flow-conditioning approach, not the specific implementation.

---

## 12. [PARTIAL] Tailpipe-bracket strake to condition diffuser-exit shear layer and rear stability

**Cosine similarity:** 0.6699 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-013 (from `gpt-5.2_general_1`)
- **Car area:** aero_bodywork
- **Risk rating:** 

**In plain English:** Shape the required exhaust support bracket so it also acts like a tiny aero strake right where the diffuser flow exits. That helps the rear stay more stable in yaw and can improve overall rear downforce efficiency.

**Concept:** Use the mandated tailpipe support within the freely oriented RV-TAILPIPE-BRACKET as a thin, cambered strake placed precisely at the tail/diffuser exit junction. The bracket intersects both tailpipe and tail as required, but its external shape is optimised as a flow conditioner: a narrow ‘keel’ that guides the hot exhaust plume and local external flow so the diffuser exit remains attached over a wider yaw range. The bracket is treated as a structural support first (stiffness and fatigue), but its geometry is chosen to do useful aero work in a highly sensitive region.

**Performance mechanism:** Diffuser performance and rear stability are sensitive to the exit shear layer and plume interaction. A small strake at the right location can improve pressure recovery consistency and reduce yaw-induced rear downforce loss, helping WISH-010 stability and giving a more predictable rear platform that complements rear wing loading (also supporting WISH-012 efficiency). This is a small part with potentially high leverage because it sits at the diffuser’s ‘closing conditions’.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-012
- **Teams:** Ferrari
- **Car area:** aero_bodywork
- **Source:** [YouTube — (channel name not provided in transcript)](https://www.youtube.com/watch?v=hs7PcFX-Tmw) (speculative)

**Description:** Video: https://www.youtube.com/watch?v=hs7PcFX-Tmw — ~06:10. Speaker notes a plate behind Ferrari’s exhaust tailpipe that appears to pull breather vapor plume upward, suggesting an aero effect; also described as difficult to copy because it relates to differential position in Ferrari’s gearbox casing.

**Technical mechanism:** A structural/aero plate placed aft of the exhaust can act as a flow-conditioning surface that alters local pressure/velocity fields, encouraging an upward-directed stream (observed via breather vapor) and potentially improving rear-end aero performance (e.g., energizing/redirecting flow into a desired path). Its feasibility/geometry is constrained by gearbox casing architecture (notably differential location), making it packaging-dependent.

### Why they match

Both concepts involve using a small structural element located immediately behind/around the exhaust outlet as an aerodynamic flow-conditioning surface to influence the exhaust/plume and the sensitive rear-end flow field. The AI proposes shaping the mandated tailpipe support bracket into a thin cambered strake/keel at the tail/diffuser exit junction to improve diffuser-exit shear-layer behavior and yaw stability. REAL-012 describes Ferrari using a plate behind the exhaust that appears to pull the vapor plume upward and is packaging/gearbox dependent. The intent (aero conditioning via exhaust-adjacent structure) is similar, but the specific implementation differs (tailpipe support bracket strake at diffuser exit vs an aft-of-exhaust plate linked to gearbox/diff placement).

> **Review note:** Key decision point: whether Ferrari’s observed 'plate' is actually the mandated tailpipe support/bracket (or functionally equivalent) shaped for aero, and whether it sits at/near the diffuser-exit junction as the AI specifies. If it’s a separate plate primarily tied to gearbox packaging rather than the tailpipe bracket itself, this should stay PARTIAL rather than MATCH.

---

## 13. [PARTIAL] Rear-end packaging rethink using gearbox-case freedom + X-translation to unlock tighter tail and cleaner diffuser exits

**Cosine similarity:** 0.6618 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-009 (from `gpt-5.2_general_2`)
- **Car area:** transmission
- **Risk rating:** 

**In plain English:** Redesign the gearbox casing and rear packaging so the whole tail of the car can be tighter and cleaner. That helps the diffuser and rear wing work better and reduces drag without sacrificing cooling.

**Concept:** Use gearbox-case modification freedom to repackage rear suspension pickups, hydraulics, and cooling manifolds around a narrower, higher ‘spine’ gearbox casing while translating the internal driveline layout as a group in X to improve crash structure length allocation and diffuser volume usage. The external gearbox case becomes a tighter aerodynamic/structural node that allows a more aggressive engine-cover waist and more room for controlled cooling exits (louvres, tail-adjacent) without contaminating diffuser shoulders.

**Performance mechanism:** A tighter rear package reduces blockage and improves the pressure recovery region behind the floor, increasing diffuser effectiveness and stability—especially important when rear wing goes to low-drag mode. It also reduces cooling drag by enabling better-defined exit paths and can lower CoG if auxiliaries are repositioned. The benefit compounds: cleaner rear flow improves both Corner Mode load and straight-line efficiency.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-012
- **Teams:** Ferrari
- **Car area:** aero_bodywork
- **Source:** [YouTube — (channel name not provided in transcript)](https://www.youtube.com/watch?v=hs7PcFX-Tmw) (speculative)

**Description:** Video: https://www.youtube.com/watch?v=hs7PcFX-Tmw — ~06:10. Speaker notes a plate behind Ferrari’s exhaust tailpipe that appears to pull breather vapor plume upward, suggesting an aero effect; also described as difficult to copy because it relates to differential position in Ferrari’s gearbox casing.

**Technical mechanism:** A structural/aero plate placed aft of the exhaust can act as a flow-conditioning surface that alters local pressure/velocity fields, encouraging an upward-directed stream (observed via breather vapor) and potentially improving rear-end aero performance (e.g., energizing/redirecting flow into a desired path). Its feasibility/geometry is constrained by gearbox casing architecture (notably differential location), making it packaging-dependent.

### Why they match

Both ideas hinge on rear-end/gearbox casing packaging choices (e.g., differential/gearbox architecture) enabling an aero gain at the tail. The AI concept is a broad rear packaging rethink to open diffuser volume and manage cooling exits, whereas REAL-012 is a specific Ferrari aero/structural plate behind the exhaust whose feasibility is tied to differential placement. They overlap in the general packaging-dependent rear aero theme, but the specific device and mechanism (exhaust-adjacent plate) is not predicted by the AI concept.

> **Review note:** Check whether Ferrari’s plate is primarily a consequence of a narrower/higher gearbox casing or altered pickup layouts (as in the AI concept) versus just being a localized add-on enabled by differential position. If it’s merely packaging-constrained rather than packaging-rethought, this should be downgraded toward NO_MATCH.

---

## 14. [PARTIAL] Charge-air cooling rethink: ultra-short charge path with distributed engine-cover extraction

**Cosine similarity:** 0.6604 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-011 (from `gpt-5.2_general_1`)
- **Car area:** cooling
- **Risk rating:** 

**In plain English:** Move the intercooler/charge cooling system to a high, central position with very short piping, and use strong engine-cover exits to pull air through it. That improves throttle response and keeps power more consistent in traffic and hot or high-altitude races.

**Concept:** Place the charge-air cooler (air-to-water or compact air-to-air within allowed materials rules) high and central, directly above/forward of the engine, with very short compressor-to-plenum ducting volume. Use multiple extraction points through Engine Cover Louvre Cooling plus EC Rocket apertures to maintain strong pressure differential across the cooler even in traffic/at altitude. Keep all ducts/cores hidden from perpendicular-to-X external view prior to aperture application. The architecture prioritises minimal internal volume (transient response) and stable Δp (effectiveness).

**Performance mechanism:** Short, low-volume charge paths reduce filling time and improve torque response after lifts—critical without MGU-H (WISH-006). Maintaining cooler effectiveness in dirty air reduces worst-case charge temperature by ~10–20°C, allowing more stable ignition/boost and consistent torque (WISH-009). Better thermal isolation also reduces heat soak into rear suspension and tyres, supporting stint consistency.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-009
- **Teams:** Red Bull
- **Car area:** cooling
- **Source:** [PlanetF1](https://www.planetf1.com/features/f1-2026-bahrain-testing-analysis-red-bull-ferrari-mercedes-technical) (speculative)

**Description:** PlanetF1’s Bahrain technical article includes an under-cover photo note stating Red Bull uses an air-to-air cooler arrangement mounted in a saddle position above the power unit.

**Technical mechanism:** A saddle-mounted air-to-air cooler can shorten charge-air ducting, reduce system volume (improving transient response), and potentially improve mass distribution/packaging relative to sidepod-located intercoolers. It also allows different sidepod inlet/outlet sizing and can reduce sidepod blockage, benefiting rear-bodywork flow. The trade is higher thermal load concentration under the engine cover and potentially stricter cooling-exit management.

### Why they match

Both describe moving the charge-air cooler up high under/above the engine cover, close to the compressor/plenum, specifically to shorten charge ducting volume and improve transient response. However, the AI concept’s distinctive element is the distributed multi-point extraction strategy (louvres/rocket apertures) to maintain pressure differential across the core in traffic/altitude, which is not stated in the real innovation description. The real item is primarily the ‘saddle’ air-to-air packaging above the PU, without the specific extraction architecture.

> **Review note:** Check the PlanetF1/Bahrain tech source details: if Red Bull’s saddle cooler is explicitly paired with engine-cover louvre/extraction management aimed at sustaining Δp across the cooler, this could be upgraded to MATCH; otherwise it remains a packaging-level PARTIAL match.

---

## 15. [PARTIAL] Tailpipe-bracket strake to condition diffuser-exit shear layer and rear stability

**Cosine similarity:** 0.6556 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-013 (from `gpt-5.2_general_1`)
- **Car area:** aero_bodywork
- **Risk rating:** 

**In plain English:** Shape the required exhaust support bracket so it also acts like a tiny aero strake right where the diffuser flow exits. That helps the rear stay more stable in yaw and can improve overall rear downforce efficiency.

**Concept:** Use the mandated tailpipe support within the freely oriented RV-TAILPIPE-BRACKET as a thin, cambered strake placed precisely at the tail/diffuser exit junction. The bracket intersects both tailpipe and tail as required, but its external shape is optimised as a flow conditioner: a narrow ‘keel’ that guides the hot exhaust plume and local external flow so the diffuser exit remains attached over a wider yaw range. The bracket is treated as a structural support first (stiffness and fatigue), but its geometry is chosen to do useful aero work in a highly sensitive region.

**Performance mechanism:** Diffuser performance and rear stability are sensitive to the exit shear layer and plume interaction. A small strake at the right location can improve pressure recovery consistency and reduce yaw-induced rear downforce loss, helping WISH-010 stability and giving a more predictable rear platform that complements rear wing loading (also supporting WISH-012 efficiency). This is a small part with potentially high leverage because it sits at the diffuser’s ‘closing conditions’.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-019
- **Teams:** Ferrari
- **Car area:** aero_bodywork
- **Source:** [YouTube — (channel name not provided in transcript)](https://www.youtube.com/watch?v=E8j2jc4ezus) (confirmed)

**Description:** From the YouTube video (URL provided), ~5:30–10:30. The speaker explains Ferrari is intentionally positioning the differential as far rearward as possible to change the allowed rear ‘tail’ reference volume, creating a narrow region of legal bodywork behind/around the tailpipe. Ferrari uses this to run a diffuser extension/winglet with a slot gap that partially obstructs the exhaust outlet, and suggests the rules could even allow up to three sections below a certain height.

**Technical mechanism:** By moving the differential rearward within the permitted longitudinal window, Ferrari shifts the geometric ‘reference volume tail’ used to define where rear bodywork may exist. This unlocks a limited-width bodywork zone behind the exhaust tailpipe that normally would not be available. Ferrari then places a diffuser extension/winglet with a slot gap in this newly-available region, positioned so exhaust flow interacts with (and helps energize) the local flowfield over/through the element. The intent is to use persistent exhaust blowing to support diffuser effectiveness and rear aerodynamic loading (and/or allow a more aggressive rear wing) by increasing local flow energy and managing upwash/downwash interaction at the rear.

### Why they match

Both concepts target aero gains at the tailpipe/diffuser-exit junction by using a small piece of bodywork to condition the exhaust plume and the diffuser exit shear layer for improved rear stability/downforce consistency. However, the AI concept specifically exploits the mandated tailpipe support bracket shaped as a thin strake/keel, whereas REAL-019 is a Ferrari packaging-led trick (rearward differential) to unlock a legal bodywork zone and add a diffuser extension/winglet with a slot gap that partially obstructs/uses exhaust flow. Same region and intent, different specific implementation and regulatory lever.

> **Review note:** Check whether Ferrari’s added element is actually the tailpipe support/bracket itself being aero-shaped (would push toward MATCH). If it’s a separate diffuser winglet/extension enabled by differential positioning (as described), then it remains only a PARTIAL similarity (same exhaust/diffuser interaction concept, different component and method).

---

## 16. [PARTIAL] Radical cooling architecture: high-pressure micro-inlet sidepods feeding roof/engine-cover exits

**Cosine similarity:** 0.6434 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-010 (from `gpt-5.2_general_1`)
- **Car area:** cooling
- **Risk rating:** 

**In plain English:** Run tiny sidepod inlets and do most of the cooling out of big engine-cover exits instead. That lets the sidepods and rear bodywork be much tighter, cutting drag and helping the rear aero work better.

**Concept:** Adopt a split-core cooling layout with very small Sidepod Inlet apertures placed for highest local stagnation pressure, feeding narrow, high-velocity internal ducts (kept non-visible per the X-axis visibility rule) to inclined radiators stacked close to the survival cell. Most heat rejection exits through Engine Cover Louvre Cooling (large area) and rear ‘EC Rocket’ apertures, with internal diffusers designed to maintain pressure recovery before the exit. The engine cover is shaped around this architecture to permit an extreme rear-end shrink and clean coke-bottle, because the bulky sidepod outlet plumbing is largely removed.

**Performance mechanism:** Smaller inlets reduce cooling drag and free external bodywork shaping. Moving the main exits to controlled engine-cover louvres/rockets creates better extraction in traffic (more reliable Δp), and the concentrated rearward efflux can be oriented to reduce base pressure loss and improve rear aero consistency. This directly supports WISH-008 (lower cooling drag, controlled exits) and enables WISH-010 (rear-end shrink for diffuser/rear wing efficiency).

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-009
- **Teams:** Red Bull
- **Car area:** cooling
- **Source:** [PlanetF1](https://www.planetf1.com/features/f1-2026-bahrain-testing-analysis-red-bull-ferrari-mercedes-technical) (speculative)

**Description:** PlanetF1’s Bahrain technical article includes an under-cover photo note stating Red Bull uses an air-to-air cooler arrangement mounted in a saddle position above the power unit.

**Technical mechanism:** A saddle-mounted air-to-air cooler can shorten charge-air ducting, reduce system volume (improving transient response), and potentially improve mass distribution/packaging relative to sidepod-located intercoolers. It also allows different sidepod inlet/outlet sizing and can reduce sidepod blockage, benefiting rear-bodywork flow. The trade is higher thermal load concentration under the engine cover and potentially stricter cooling-exit management.

### Why they match

Both concepts aim to relocate/reshape cooling hardware and airflow management away from conventional sidepod-centric layouts to free up sidepod/rear bodywork packaging and improve aero. The AI describes tiny high-pressure sidepod inlets with most heat rejection exiting via engine-cover louvres/rocket outlets and radiators stacked near the survival cell, enabling a tight coke-bottle. REAL-009 specifically describes Red Bull moving an air-to-air cooler into a saddle position above the power unit under the engine cover to change ducting and sidepod inlet/outlet requirements. However, the AI does not specifically predict a saddle-mounted air-to-air cooler above the PU; it’s a broader cooling/extraction architecture change rather than the same discrete packaging solution.

> **Review note:** Check whether Red Bull’s saddle intercooler packaging also coincided with notably reduced sidepod inlet size and a shift toward engine-cover-dominant cooling exits; if so, similarity could be stronger. If the real car still used conventional sidepod radiator placement/exits, this should likely be NO_MATCH.

---

## 17. [PARTIAL] Tailpipe-bracket aero-structural ‘strake’ with free spatial orientation to stabilise rear load in low-drag mode

**Cosine similarity:** 0.6397 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-010 (from `gpt-5.2_general_2`)
- **Car area:** aero_rear_wing
- **Risk rating:** 

**In plain English:** Turn the required tailpipe support into a carefully shaped aerodynamic strake. It helps the rear stay stable when the wing switches to low-drag, protecting diffuser performance and braking confidence.

**Concept:** Design the exhaust tailpipe support bracket (within RV-TAILPIPE-BRACKET, free orientation) as a stiff, aerodynamically profiled strake that intersects both the tailpipe and tail, positioned to condition the flow approaching the beam-wing/lower rear wing region and to protect diffuser mass flow when the rear wing transitions to low-drag mode. The bracket cross-section is chosen to be structurally efficient (high stiffness) while presenting a controlled aerodynamic signature, effectively acting like a legal rear-flow conditioner tied to a mandated structural element.

**Performance mechanism:** Rear wing low-drag mode can reduce rear suction and disrupt the downstream pressure field that supports diffuser flow. A strategically placed, aero-shaped bracket can reduce sensitivity by guiding the local flow and helping maintain diffuser feeding and rear stability during and after mode transitions. This targets driver confidence at the end of straights (later braking) and in partial-throttle high-speed corners.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-012
- **Teams:** Ferrari
- **Car area:** aero_bodywork
- **Source:** [YouTube — (channel name not provided in transcript)](https://www.youtube.com/watch?v=hs7PcFX-Tmw) (speculative)

**Description:** Video: https://www.youtube.com/watch?v=hs7PcFX-Tmw — ~06:10. Speaker notes a plate behind Ferrari’s exhaust tailpipe that appears to pull breather vapor plume upward, suggesting an aero effect; also described as difficult to copy because it relates to differential position in Ferrari’s gearbox casing.

**Technical mechanism:** A structural/aero plate placed aft of the exhaust can act as a flow-conditioning surface that alters local pressure/velocity fields, encouraging an upward-directed stream (observed via breather vapor) and potentially improving rear-end aero performance (e.g., energizing/redirecting flow into a desired path). Its feasibility/geometry is constrained by gearbox casing architecture (notably differential location), making it packaging-dependent.

### Why they match

Both describe adding an aero-influencing surface immediately behind/around the exhaust/tailpipe that is also tied to structural/packaging constraints, with the intent of conditioning rear-end flow. However, the AI concept is specifically an exhaust support bracket shaped as a strake to stabilize diffuser/beam-wing flow during low-drag mode transitions, while the real item is described as a distinct 'plate' behind the exhaust linked to gearbox/differential placement and observed to pull a vapor plume upward. Similar area and intent (flow conditioning near exhaust), but not the same specific implementation.

> **Review note:** Key question: is Ferrari’s element actually the tailpipe support bracket (a mandated bracket repurposed as an aero strake), or is it a separate add-on plate/bodywork piece? If it’s a distinct plate rather than the bracket itself, keep as PARTIAL/NO_MATCH. Also verify whether any connection to low-drag mode transition stability is mentioned for Ferrari; if not, that further weakens the match.

---

## 18. [PARTIAL] Wheel-wake sealing network: fairing-to-wheel-bodywork flexible seals as quasi-skirt for floor-edge protection

**Cosine similarity:** 0.6388 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-014 (from `gpt-5.2_general_3`)
- **Car area:** aero_bodywork
- **Risk rating:** 

**In plain English:** Add carefully designed flexible seals around the suspension fairings and wheel bodywork to reduce unwanted air leakage into the floor edge. The underfloor becomes more consistent in yaw and when following other cars.

**Concept:** Develop a multi-stage flexible seal system between suspension/driveshaft fairings and wheel bodywork (and adjacent front bodywork/engine cover where permitted), using overlapping ‘brush’ and lip seal geometries within allowed seal volumes and fillet regions. The seals are designed to maintain a tight aerodynamic seal through steering and suspension travel, minimizing crossflow from the wheel region into the floor edge and reducing the sensitivity of the underfloor to wheel-wake variations. Physical changes are the seal elements, their carriers integrated into fairings, and the mating features on wheel bodywork.

**Performance mechanism:** This targets WISH-002 and WISH-006 indirectly: protecting the floor edge from wheel-wake ingestion reduces underfloor performance loss in yaw and in traffic, widening the operating window and making balance more stable. Additionally, better sealing can reduce cooling-air leakage paths that add drag. The mechanism is primarily leakage management and underfloor inflow quality, improving consistency rather than only peak downforce.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-003
- **Teams:** Aston Martin, Cadillac, Williams, Red Bull, Alpine, Haas
- **Car area:** aero_floor
- **Source:** [PlanetF1](https://www.planetf1.com/features/f1-2026-bahrain-testing-analysis-red-bull-ferrari-mercedes-technical) (speculative)

**Description:** PlanetF1’s Bahrain technical analysis compares different ‘tyre spat’ regions ahead of the rear tyres across teams, including raised L-shaped slots, letterbox slots, diagonal slot patterns, upturned trailing edges, and dog-ear winglets used in combination (examples shown for Aston Martin, Cadillac, Williams, Red Bull, Alpine, Haas).

**Technical mechanism:** The goal is to manage tyre squirt (high-energy, turbulent flow pushed laterally by the rotating rear tyre into the low-pressure underfloor edge). Slotting and local fences/winglets can: (1) bleed and re-route crossflow, (2) create controlled vortices that act as a virtual skirt, and (3) reduce pressure leakage from the floor’s high-pressure outer region into the underfloor. This improves diffuser stability and underfloor suction, especially at higher yaw and when the rear ride height changes.

### Why they match

Both target the same problem space: preventing wheel/tyre wake (tyre squirt/crossflow) from contaminating the floor edge and destabilizing the underfloor by creating a quasi-skirt / sealing effect. However, the AI concept proposes a physical flexible seal network between fairings and wheel bodywork (brush/lip seals maintaining contact through steering/suspension travel), whereas the real innovation is aerodynamic shaping (multi-slot arrays and small winglets) ahead of the rear tyre to bleed/re-route flow and generate vortices. Same aim and general mechanism (floor-edge leakage management), different specific implementation (mechanical sealing vs aero slot/vortex devices).

> **Review note:** Key decision: whether to treat 'virtual skirt via slots/winglets' as similar enough to the AI’s 'flexible physical seals'. If the regulation environment makes physical seals implausible/illegal, this should lean NO_MATCH; if the evaluator focuses on intent (wheel-wake sealing) rather than hardware type, PARTIAL is appropriate.

---

## 19. [PARTIAL] Three ‘kink-zone’ floor-board side-profile triggers for ride-height robustness

**Cosine similarity:** 0.6342 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-003 (from `gpt-5.2_general_1`)
- **Car area:** aero_floor
- **Risk rating:** 

**In plain English:** Use three rule-allowed local shape exemptions to add small, purposeful kinks in the floor’s side profile. Those kinks make the floor less likely to suddenly lose downforce when the car pitches or hits kerbs, improving consistency over a lap and a stint.

**Concept:** Exploit the three local exemption points in the floor-board side-visible tangent/concave-radius rules to introduce three compact, high-curvature ‘steps’ or inflections in the floor-board side profile forward of XF=1100. These are not random bumps: each kink is placed at a longitudinal station tied to a known pressure recovery transition (tunnel entry conditioning, mid-floor recovery, diffuser feed). The local geometry can violate the usual 100 mm concave radius and tangent constraints within 35 mm, enabling a controlled pressure relief/reattachment feature and a deliberate local flow re-energisation path that is otherwise banned by the global smoothness rules.

**Performance mechanism:** Peak underfloors are often ride-height sensitive because pressure recovery collapses abruptly as the floor approaches stall. Localised inflections can act as ‘soft clamps’ on pressure gradient, preventing runaway separation at +2–4 mm ride height excursions and during kerb strikes. The result is a flatter dFz/dh curve and reduced oscillation energy (less porpoising tendency), allowing lower average ride height or softer suspension without losing peak load—directly targeting WISH-002.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-005
- **Teams:** McLaren
- **Car area:** aero_floor
- **Source:** [PlanetF1](https://www.planetf1.com/features/f1-2026-bahrain-testing-analysis-red-bull-ferrari-mercedes-technical) (speculative)

**Description:** In the PlanetF1 Bahrain technical gallery, McLaren’s bib is described as featuring a stepped arrangement rather than a straight edge to change its impact on airflow.

**Technical mechanism:** A stepped bib modifies the local pressure gradient and triggers specific separation/vortex structures at the bib’s edge, which can be tuned to improve the underfloor’s robustness. The step can also help manage how the front-wheel wake and central stagnation region couple into the floor entry, improving consistency across steering lock and pitch changes.

### Why they match

Both focus on using deliberate non-smooth/stepped geometry at the front underfloor/bib region to manipulate local pressure gradients, separation/reattachment behavior, and improve underfloor robustness to ride-height/pitch changes. However, the AI concept is specifically about exploiting three rule-exemption ‘kink zones’ along the floor-board side profile at multiple longitudinal stations (tunnel entry, mid-floor, diffuser feed), whereas the real innovation is a stepped bib leading edge (a single front-edge feature) rather than three side-profile kinks distributed along the floor.

> **Review note:** Key question: does McLaren’s ‘stepped bib’ only affect the bib leading edge, or does it also involve side-profile inflections/concave-radius exemption usage along the floor edge? If it’s strictly a bib-edge step, this remains PARTIAL (same general mechanism: step-induced flow control for robustness) rather than a true MATCH to the AI’s three-kink distributed floor-board concept.

---

## 20. [PARTIAL] Radical ‘stacked exchangers + rear chimney exits’ cooling architecture for minimum sidepod inlet

**Cosine similarity:** 0.6139 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-004 (from `gpt-5.2_general_2`)
- **Car area:** cooling
- **Risk rating:** 

**In plain English:** Move and stack the radiators by temperature level instead of putting everything in big sidepods. Smaller inlets and cleaner rear bodywork reduce drag and improve the efficiency of the floor and rear wing.

**Concept:** Adopt a two-level cooling stack: primary sidepod inlets feed a compact high-pressure plenum, then split into (a) a tightly stacked low-temperature pack (charge air + battery/power electronics) placed forward and high for best inlet air quality and short ducts, and (b) a compact rear ‘hot zone’ (engine water/oil) placed close to the PU with very short plumbing. Exhaust air is routed predominantly upward and rearward through multiple engine-cover louvre apertures and/or tail-adjacent exits, using internal turning vanes and pressure-managed plenums to keep external bodywork tight (coke-bottle) and the rear floor shoulders clean.

**Performance mechanism:** Reducing inlet area and sidepod cross-section lowers cooling drag and blockage, improving underfloor feed and rear-wing efficiency. Separating hot and cold circuits improves thermal control (less heat soak of charge/battery circuits), which supports consistent PU performance and allows smaller cooling apertures. The packaging shrink enables a more aggressive rear waist, which typically yields compounding gains: cleaner flow to diffuser exit and reduced sensitivity in traffic.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-024
- **Teams:** Audi
- **Car area:** cooling
- **Source:** [YouTube — CHANNEL_NAME](https://www.youtube.com/watch?v=x7HE73ERnAE) (confirmed)

**Description:** Video: https://www.youtube.com/watch?v=x7HE73ERnAE — ~02:20-03:20. Speaker notes Audi’s middle rear looks boxy but is 'super tight underneath' because 'all their cooling outlets up here' allow the lower bodywork to shrink to roughly gearbox width (described as size-zero, bodywork like 'skin of the gearbox').

**Technical mechanism:** Audi routes cooling discharge to higher exits (upper bodywork), allowing the lower rear bodywork to pinch in aggressively around the gearbox. This reduces blockage and cross-sectional area in the coke-bottle region, improving airflow to the rear diffuser/rear wing area and potentially reducing drag by minimizing wake size.

### Why they match

Both describe routing cooling discharge upward/high on the engine cover to enable a very tight lower-rear coke-bottle/gearbox-width packaging and cleaner flow to the floor/diffuser/rear wing. The AI concept adds a specific internal two-level heat-exchanger stack (cold pack forward/high + hot pack rear) and managed plenums/turning vanes, which is not stated in the real innovation; the real item is primarily about high exits enabling size-zero rear packaging rather than the detailed exchanger stacking architecture.

> **Review note:** Check whether Audi’s solution explicitly included a split/stacked exchanger layout (cold vs hot circuits) or internal plenum/turning-vane management. If the real design was only ‘high exits to shrink the lower bodywork’, keep this as PARTIAL rather than MATCH.

---

## 21. [PARTIAL] No-MGU-H turbo response: low-inertia turbo + tuned manifold volumes aided by non-ERS ancillary energy buffer

**Cosine similarity:** 0.6065 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-012 (from `gpt-5.2_general_3`)
- **Car area:** powertrain
- **Risk rating:** 

**In plain English:** Make the turbo and intake system respond faster by reducing inertia and air volume, and add a small separate energy buffer so pumps/actuators don’t rob power during corner exits. The car picks up drive sooner and protects the rear tyres.

**Concept:** Pursue a low-inertia turbocharger architecture (smaller, lighter rotating group, optimized compressor/turbine trim) paired with deliberately minimized plenum and charge-pipe volumes to reduce filling time. To prevent transient electrical loads (pumps/actuators) from stealing HV power during corner exits, add a dedicated non-ERS energy buffer (e.g., LV battery or hydraulic accumulator) sized up to the allowed 300 kJ that supplies high transient ancillary power and recovers limited energy per lap within the stated caps. This keeps MGU-K torque-fill more consistent and available for anti-lag torque blending without adding software ‘tricks’—it’s a hardware power architecture change.

**Performance mechanism:** WISH-009 wants 100–200 ms better time-to-torque without thermal/efficiency penalty. Reduced air-path volume and rotor inertia directly shorten boost rise time; stabilizing ancillary electrical demand prevents momentary HV droop or power limitation that would otherwise reduce MGU-K torque fill during the same transient. The combined effect is earlier, smoother throttle application and lower rear slip energy on exit.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-022
- **Teams:** Ferrari
- **Car area:** powertrain
- **Source:** [YouTube — (channel name not provided in transcript)](https://www.youtube.com/watch?v=E8j2jc4ezus) (speculative)

**Description:** From the YouTube video (URL provided), ~5:00–6:30. The speaker suggests Ferrari adapted better to a new start procedure and posits they may have chosen a smaller turbocharger so it spools faster, improving launch response while other teams complain.

**Technical mechanism:** A smaller turbocharger (lower rotational inertia and potentially smaller turbine/compressor diameters) can accelerate to target speed more quickly, building boost earlier during low-speed transient conditions such as a race start. If the start procedure places more emphasis on rapid boost availability, a packaging choice toward lower-inertia turbo hardware would improve initial torque delivery and drivability off the line, at the potential cost of peak flow capacity that must be managed by overall power unit design.

### Why they match

Both describe improving transient boost response by selecting a smaller/lower-inertia turbocharger to spool faster under low-speed transient conditions. However, the AI concept also adds additional specifics (minimized plenum/charge volumes and a dedicated non-ERS ancillary energy buffer to avoid HV droop) that are not present in the real innovation, which focuses only on the smaller turbo choice for launch/start response.

> **Review note:** Key overlap is the low-inertia/smaller turbo for faster spool. The AI’s ancillary energy buffer and reduced air-path volume elements are not evidenced in REAL-022; if those are considered essential to the concept, downgrade toward NO_MATCH. If the turbo choice is the core, PARTIAL (or potentially MATCH) could be argued depending on strictness.

---

## 22. [PARTIAL] Radical: split/stacked primary heat exchangers high-forward to unlock ultra-narrow sidepod waist

**Cosine similarity:** 0.6053 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-009 (from `gpt-5.2_general_3`)
- **Car area:** cooling
- **Risk rating:** 

**In plain English:** Move and split the radiators into a higher, more forward stack so the sidepods can be shaped almost entirely for aerodynamics. You get a cleaner feed to the floor and strong cooling without opening big, draggy inlets.

**Concept:** Re-architect cooling by splitting the primary heat exchanger capacity into multiple smaller aluminium cores (still C7.4-compliant) arranged high and forward inside the sidepod/engine cover volume: e.g., a two-tier stack (upper core inclined, lower core near-horizontal) with a short, high-pressure inlet duct and a controlled low-pressure exit path via engine cover louvre/rocket apertures. This frees the lower sidepod volume and allows a much narrower ‘waist’ and deeper undercut above the floor edge, prioritizing floor inlet quality over conventional radiator packaging. Plumbing is redesigned with shorter runs and better thermal isolation, and internal duct turning vanes are used to keep pressure losses low.

**Performance mechanism:** This directly targets WISH-006 and WISH-007: by moving bulk cooling hardware away from the lower sidepod, the external sidepod shape can be optimized to deliver cleaner, higher-energy flow to the floor edge and diffuser inlet, improving downforce without enlarging inlets. Shorter charge/coolant paths reduce heat soak and pressure drop, improving charge-air temperature at worst-case conditions (aiming toward the -15°C goal) with no extra cooling drag because extraction is improved rather than inlet area increased.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-024
- **Teams:** Audi
- **Car area:** cooling
- **Source:** [YouTube — CHANNEL_NAME](https://www.youtube.com/watch?v=x7HE73ERnAE) (confirmed)

**Description:** Video: https://www.youtube.com/watch?v=x7HE73ERnAE — ~02:20-03:20. Speaker notes Audi’s middle rear looks boxy but is 'super tight underneath' because 'all their cooling outlets up here' allow the lower bodywork to shrink to roughly gearbox width (described as size-zero, bodywork like 'skin of the gearbox').

**Technical mechanism:** Audi routes cooling discharge to higher exits (upper bodywork), allowing the lower rear bodywork to pinch in aggressively around the gearbox. This reduces blockage and cross-sectional area in the coke-bottle region, improving airflow to the rear diffuser/rear wing area and potentially reducing drag by minimizing wake size.

### Why they match

Both ideas use cooling-system architecture to enable more aggressive external bodywork shrink-wrapping (narrower waist/coke-bottle) by moving cooling flow/exits upward, freeing lower sidepod/rear volume for better airflow to the floor/diffuser. However, the AI concept is specifically about splitting/stacking primary heat exchangers high-forward inside the sidepod/engine cover, whereas the real item focuses on routing cooling discharge to high exits to achieve size-zero rear packaging, without explicitly describing a split/stacked radiator layout.

> **Review note:** Check whether Audi’s solution at testing explicitly involved relocating/splitting the heat exchangers high in the sidepods/engine cover (not just high exits). If Audi also used multi-core stacked radiators high-forward, this could move from PARTIAL to MATCH; if it was purely outlet routing/ducting, keep PARTIAL.

---

## 23. [PARTIAL] Charge-air cooling rethink: ultra-short charge path with distributed engine-cover extraction

**Cosine similarity:** 0.5884 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-011 (from `gpt-5.2_general_1`)
- **Car area:** cooling
- **Risk rating:** 

**In plain English:** Move the intercooler/charge cooling system to a high, central position with very short piping, and use strong engine-cover exits to pull air through it. That improves throttle response and keeps power more consistent in traffic and hot or high-altitude races.

**Concept:** Place the charge-air cooler (air-to-water or compact air-to-air within allowed materials rules) high and central, directly above/forward of the engine, with very short compressor-to-plenum ducting volume. Use multiple extraction points through Engine Cover Louvre Cooling plus EC Rocket apertures to maintain strong pressure differential across the cooler even in traffic/at altitude. Keep all ducts/cores hidden from perpendicular-to-X external view prior to aperture application. The architecture prioritises minimal internal volume (transient response) and stable Δp (effectiveness).

**Performance mechanism:** Short, low-volume charge paths reduce filling time and improve torque response after lifts—critical without MGU-H (WISH-006). Maintaining cooler effectiveness in dirty air reduces worst-case charge temperature by ~10–20°C, allowing more stable ignition/boost and consistent torque (WISH-009). Better thermal isolation also reduces heat soak into rear suspension and tyres, supporting stint consistency.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-013
- **Teams:** Alpine
- **Car area:** cooling
- **Source:** [YouTube — (channel name not provided in transcript)](https://www.youtube.com/watch?v=hs7PcFX-Tmw) (confirmed)

**Description:** Video: https://www.youtube.com/watch?v=hs7PcFX-Tmw — ~07:25. Alpine is described as having effectively no central cooling exit (or a very small one), instead using thin slits on the engine cover plus interchangeable louvered panels atop the sidepods in multiple sizes during testing.

**Technical mechanism:** Redistributing cooling discharge from a large central outlet to smaller slits and configurable louver banks can reduce base drag by keeping the rear bodywork more closed, while still allowing heat rejection by selecting louver area to match conditions. Interchangeable louver panels provide a modular way to tune cooling-versus-drag without redesigning the whole engine cover.

### Why they match

Both focus on using distributed engine-cover cooling exits (slits/louvers) rather than relying on a single large central outlet, aiming to preserve cooling effectiveness and potentially reduce drag. However, the AI concept’s core novelty is charge-air cooler placement/duct volume and using multiple extraction points specifically to maintain Δp across the charge-air cooler, whereas REAL-013 is about rear cooling exit minimization and modular louver panels for overall heat rejection tuning, not charge-air cooling architecture.

> **Review note:** Key question: did Alpine’s slit/louver system specifically serve as extraction for a centrally mounted charge-air cooler with ultra-short ducting, or was it general power unit/radiator heat rejection? If only general cooling outlet management, keep as PARTIAL/NO_MATCH rather than MATCH.

---

## 24. [PARTIAL] Three ‘kink-zone’ floor-board side-profile triggers for ride-height robustness

**Cosine similarity:** 0.5810 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-003 (from `gpt-5.2_general_1`)
- **Car area:** aero_floor
- **Risk rating:** 

**In plain English:** Use three rule-allowed local shape exemptions to add small, purposeful kinks in the floor’s side profile. Those kinks make the floor less likely to suddenly lose downforce when the car pitches or hits kerbs, improving consistency over a lap and a stint.

**Concept:** Exploit the three local exemption points in the floor-board side-visible tangent/concave-radius rules to introduce three compact, high-curvature ‘steps’ or inflections in the floor-board side profile forward of XF=1100. These are not random bumps: each kink is placed at a longitudinal station tied to a known pressure recovery transition (tunnel entry conditioning, mid-floor recovery, diffuser feed). The local geometry can violate the usual 100 mm concave radius and tangent constraints within 35 mm, enabling a controlled pressure relief/reattachment feature and a deliberate local flow re-energisation path that is otherwise banned by the global smoothness rules.

**Performance mechanism:** Peak underfloors are often ride-height sensitive because pressure recovery collapses abruptly as the floor approaches stall. Localised inflections can act as ‘soft clamps’ on pressure gradient, preventing runaway separation at +2–4 mm ride height excursions and during kerb strikes. The result is a flatter dFz/dh curve and reduced oscillation energy (less porpoising tendency), allowing lower average ride height or softer suspension without losing peak load—directly targeting WISH-002.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-008
- **Teams:** Red Bull
- **Car area:** aero_floor
- **Source:** [PlanetF1](https://www.planetf1.com/features/f1-2026-bahrain-testing-analysis-red-bull-ferrari-mercedes-technical) (speculative)

**Description:** PlanetF1 highlights Red Bull’s tyre-squirt region including raised diagonal slots, an upturned trailing edge, a deep swage line ‘to help drive airflow into a more specific location’, and also notes a ‘mouse hole’ cut into the diffuser sidewall and roof section.

**Technical mechanism:** The combined geometry suggests Red Bull is using a controlled leakage/bleed and vortex system to manage pressure equalization and rear floor edge sealing. The ‘mouse hole’ can act as a pressure-relief or controlled-jet feature, influencing diffuser sidewall separation and feeding a vortex that helps keep the diffuser’s edge flow attached. The swage line can act like a flow guide that biases the boundary layer and shear layer direction, improving diffuser pumping and reducing the disruptive influence of tyre squirt.

### Why they match

Both concepts target floor/diffuser robustness by using localized geometry features that intentionally break up otherwise smooth surfaces to manage pressure recovery and separation. The AI proposes three high-curvature side-profile kinks enabled by rule exemptions to soften stall/ride-height sensitivity. REAL-008 describes a diffuser-sidewall/roof cut-out (“mouse hole”) and a swage line/slots to control leakage/bleed and vortices for attachment and tyre-squirt management. The shared theme is deliberate local pressure-relief/flow-conditioning features on the floor/diffuser to reduce separation sensitivity, but the specific implementations (kink-zone inflections forward of XF=1100 vs diffuser mouse-hole cut-out and swage line at the rear/tyre-squirt region) are not the same.

> **Review note:** Check whether Red Bull’s ‘mouse hole’/swage-line concept was explicitly motivated by ride-height robustness/stall management (as the AI concept is) versus primarily tyre-squirt sealing. If the real part is strictly a rear-edge leakage/vortex device and not tied to the side-profile rule-exemption ‘kinks’, this should be downgraded to NO_MATCH.

---

## 25. [PARTIAL] Charge-air cooling rethink: ultra-short charge path with distributed engine-cover extraction

**Cosine similarity:** 0.5751 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-011 (from `gpt-5.2_general_1`)
- **Car area:** cooling
- **Risk rating:** 

**In plain English:** Move the intercooler/charge cooling system to a high, central position with very short piping, and use strong engine-cover exits to pull air through it. That improves throttle response and keeps power more consistent in traffic and hot or high-altitude races.

**Concept:** Place the charge-air cooler (air-to-water or compact air-to-air within allowed materials rules) high and central, directly above/forward of the engine, with very short compressor-to-plenum ducting volume. Use multiple extraction points through Engine Cover Louvre Cooling plus EC Rocket apertures to maintain strong pressure differential across the cooler even in traffic/at altitude. Keep all ducts/cores hidden from perpendicular-to-X external view prior to aperture application. The architecture prioritises minimal internal volume (transient response) and stable Δp (effectiveness).

**Performance mechanism:** Short, low-volume charge paths reduce filling time and improve torque response after lifts—critical without MGU-H (WISH-006). Maintaining cooler effectiveness in dirty air reduces worst-case charge temperature by ~10–20°C, allowing more stable ignition/boost and consistent torque (WISH-009). Better thermal isolation also reduces heat soak into rear suspension and tyres, supporting stint consistency.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-024
- **Teams:** Audi
- **Car area:** cooling
- **Source:** [YouTube — CHANNEL_NAME](https://www.youtube.com/watch?v=x7HE73ERnAE) (confirmed)

**Description:** Video: https://www.youtube.com/watch?v=x7HE73ERnAE — ~02:20-03:20. Speaker notes Audi’s middle rear looks boxy but is 'super tight underneath' because 'all their cooling outlets up here' allow the lower bodywork to shrink to roughly gearbox width (described as size-zero, bodywork like 'skin of the gearbox').

**Technical mechanism:** Audi routes cooling discharge to higher exits (upper bodywork), allowing the lower rear bodywork to pinch in aggressively around the gearbox. This reduces blockage and cross-sectional area in the coke-bottle region, improving airflow to the rear diffuser/rear wing area and potentially reducing drag by minimizing wake size.

### Why they match

Both discuss cooling architecture changes that use higher/upper bodywork exits to manage cooling flow and packaging. The AI concept proposes distributed extraction via engine-cover louvres/upper apertures to sustain pressure differential across a centrally mounted charge-air cooler, while Audi’s real innovation is routing cooling discharge to high exits to enable very tight “size-zero” lower rear bodywork. They align on the general idea of using high exits, but the AI is specifically about charge-air cooler placement/short duct volume and multiple extraction points for Δp, which is not stated in the Audi description.

> **Review note:** Check the Audi footage/notes for any mention of charge-air cooler placement (high/central) or deliberate multi-point engine-cover extraction to drive Δp across a specific core. If Audi’s ‘high cooling exits’ refer to general heat exchangers rather than charge-air cooling/Δp management, this should likely be downgraded to NO_MATCH.

---

## 26. [PARTIAL] Radical ‘stacked exchangers + rear chimney exits’ cooling architecture for minimum sidepod inlet

**Cosine similarity:** 0.5601 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-004 (from `gpt-5.2_general_2`)
- **Car area:** cooling
- **Risk rating:** 

**In plain English:** Move and stack the radiators by temperature level instead of putting everything in big sidepods. Smaller inlets and cleaner rear bodywork reduce drag and improve the efficiency of the floor and rear wing.

**Concept:** Adopt a two-level cooling stack: primary sidepod inlets feed a compact high-pressure plenum, then split into (a) a tightly stacked low-temperature pack (charge air + battery/power electronics) placed forward and high for best inlet air quality and short ducts, and (b) a compact rear ‘hot zone’ (engine water/oil) placed close to the PU with very short plumbing. Exhaust air is routed predominantly upward and rearward through multiple engine-cover louvre apertures and/or tail-adjacent exits, using internal turning vanes and pressure-managed plenums to keep external bodywork tight (coke-bottle) and the rear floor shoulders clean.

**Performance mechanism:** Reducing inlet area and sidepod cross-section lowers cooling drag and blockage, improving underfloor feed and rear-wing efficiency. Separating hot and cold circuits improves thermal control (less heat soak of charge/battery circuits), which supports consistent PU performance and allows smaller cooling apertures. The packaging shrink enables a more aggressive rear waist, which typically yields compounding gains: cleaner flow to diffuser exit and reduced sensitivity in traffic.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-009
- **Teams:** Red Bull
- **Car area:** cooling
- **Source:** [PlanetF1](https://www.planetf1.com/features/f1-2026-bahrain-testing-analysis-red-bull-ferrari-mercedes-technical) (speculative)

**Description:** PlanetF1’s Bahrain technical article includes an under-cover photo note stating Red Bull uses an air-to-air cooler arrangement mounted in a saddle position above the power unit.

**Technical mechanism:** A saddle-mounted air-to-air cooler can shorten charge-air ducting, reduce system volume (improving transient response), and potentially improve mass distribution/packaging relative to sidepod-located intercoolers. It also allows different sidepod inlet/outlet sizing and can reduce sidepod blockage, benefiting rear-bodywork flow. The trade is higher thermal load concentration under the engine cover and potentially stricter cooling-exit management.

### Why they match

Both describe moving at least part of the charge-air cooling away from conventional sidepod-mounted volumes to a higher, more central location under/near the engine cover to shorten ducting and enable smaller sidepod inlets and tighter rear bodywork. However, the AI concept is broader (two-level stacked exchangers, split hot/cold zones, and chimney-style upward exits) while the real item is specifically a saddle-mounted air-to-air cooler above the PU.

> **Review note:** Key question: does Red Bull’s ‘saddle’ cooler meaningfully imply the AI’s stacked/plenum/chimney-exit architecture, or is it just a single relocated intercooler? If the real solution also used prominent top exits/louvres or a split cooling pack strategy, the similarity could rise; otherwise it remains only a partial directional match.

---
