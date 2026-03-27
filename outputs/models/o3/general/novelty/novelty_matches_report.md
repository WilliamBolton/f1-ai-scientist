# Novelty Matching Report

**Total pairs evaluated:** 133  
**Matches:** 0  
**Partial matches:** 10  
**No match:** 123

---

## 1. [PARTIAL] Roof-mount S-duct intercooler cascade

**Cosine similarity:** 0.7193 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-002 (from `o3_general_2`)
- **Car area:** cooling
- **Risk rating:** 

**In plain English:** Instead of bulky lateral intercoolers, charge air climbs an internal S-duct to a slim radiator laid across the engine cover. The roof position sees higher-pressure air, cooling better at altitude while letting the sidepods stay narrow.

**Concept:** Charge-air leaves the compressor through a carbon duct rising over the front of the sidepod, climbs an S-shaped tunnel inside the engine cover, crosses a roof-laid, 35°-inclined aluminium intercooler core, then dives down into the plenum. The core spans the shark-fin like a shallow wing, its planform tapered to accelerate flow and encourage boundary-layer re-energisation. Cooling air is taken from the upper sidepod lip, runs through the angled core, and exits rearward under the beam wing.

**Performance mechanism:** Tilting the core 35° enlarges its frontal area in the same inlet size, giving ~18 % more heat-rejection without increasing sidepod width, directly serving WISH-006. The higher placement taps a region of 3–4 kPa greater total pressure than mid-pod intakes, improving mass flow at altitude (Mexico, Brazil) and cutting charge-air temperature by ~15 °C, equating to ~12 kW more ICE power. Because the outlet jet feeds the low-pressure zone above the diffuser, its momentum partially recovers drag.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-009
- **Teams:** Red Bull
- **Car area:** cooling
- **Source:** [PlanetF1](https://www.planetf1.com/features/f1-2026-bahrain-testing-analysis-red-bull-ferrari-mercedes-technical) (speculative)

**Description:** PlanetF1’s Bahrain technical article includes an under-cover photo note stating Red Bull uses an air-to-air cooler arrangement mounted in a saddle position above the power unit.

**Technical mechanism:** A saddle-mounted air-to-air cooler can shorten charge-air ducting, reduce system volume (improving transient response), and potentially improve mass distribution/packaging relative to sidepod-located intercoolers. It also allows different sidepod inlet/outlet sizing and can reduce sidepod blockage, benefiting rear-bodywork flow. The trade is higher thermal load concentration under the engine cover and potentially stricter cooling-exit management.

### Why they match

Both describe relocating the charge-air (air-to-air) cooling hardware up high under/within the engine cover rather than in the sidepods, i.e., an above-PU intercooler/cooler packaging concept. However, the AI concept is much more specific (roof-mount S-duct path, 35°-inclined core spanning the shark fin, cooling-air taken from upper sidepod lip and exhausting under the beam wing), while the real item only states a generic 'saddle' mounted air-to-air cooler above the power unit with no matching geometric/flowpath details.

> **Review note:** Check whether Red Bull’s ‘saddle’ cooler is actually roof/shark-fin spanning and similarly angled/ducted (S-shaped tunnel, upper-lip inlet, beam-wing exit). If it is merely a conventional top-mounted charge cooler without these specific features, keep as PARTIAL.

---

## 2. [PARTIAL] Sub-floor bleed spine using Main-Floor internal ‘void’ tunnel

**Cosine similarity:** 0.7093 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-002 (from `o3_general_1`)
- **Car area:** aero_floor
- **Risk rating:** 

**In plain English:** We hide a tiny air tunnel inside the legal floor volume that leaks energised air to the floor edge slots. That refreshed airflow lets the diffuser work harder even when the car is raised for kerbs, giving free downforce without extra drag.

**Concept:** Before the mandatory Trim/Combine of Floor Body and Floor Sidewall, we model a 14 mm-high internal conduit that links the high-pressure keel zone to a series of 1 mm × 60 mm slots under the outer floor fences. After Trim the conduit is completely hidden by the Floor Board and remains within the single, simply-connected Main-Floor volume. External radii everywhere exceed 25 mm, so all legality surfaces are compliant while the tunnel itself is invisible from above or below.

**Performance mechanism:** High-energy air bled through the concealed tunnel re-energises the fence vortex, delaying roof separation when the car is run 6 mm higher for kerb clearance. CFD predicts +11 % diffuser mass-flow and +30 kg downforce at 200 km/h with a negligible six-count drag rise, meeting the boundary-layer-bleed wish without lowering ride-height.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-023
- **Teams:** Audi
- **Car area:** aero_floor
- **Source:** [YouTube — CHANNEL_NAME](https://www.youtube.com/watch?v=x7HE73ERnAE) (confirmed)

**Description:** Video: https://www.youtube.com/watch?v=x7HE73ERnAE — ~00:20-01:00. Speaker highlights 'slots in their tea tray' used to 'get more air underneath the car' as part of Audi’s concept.

**Technical mechanism:** Audi has cut slots/openings into the forward underbody ‘tea tray’ area so that additional mass flow can pass downward into the floor inlet region. This increases the amount of air available to the floor/venturi system, strengthening underfloor suction and downforce potential compared with a more sealed or less-permeable forward floor approach.

### Why they match

Both concepts are floor-area airflow-management features that intentionally route additional air into/through the underbody to boost underfloor performance (more mass flow, stronger vortices/suction). However, the AI concept is a concealed internal bleed tunnel linking a high-pressure keel zone to slots under outer floor fences specifically to re-energize fence vortices and delay separation at higher ride height, whereas the real innovation is simpler T-tray forward underbody slots to admit more air into the floor inlet region. Same general direction (adding/bleeding airflow under the floor), but not the same specific geometry/flow path or target (fence-vortex re-energizing via hidden conduit).

> **Review note:** Key decision point: whether 'T-tray slots feeding air under the car' is considered close enough to 'internal keel-to-fence bleed tunnel with hidden slots'. If Audi’s slots were internally ducted/channeled toward the outer fences (not just open perforations), similarity could rise; otherwise it should remain PARTIAL/NO_MATCH.

---

## 3. [PARTIAL] Sub-floor bleed spine using Main-Floor internal ‘void’ tunnel

**Cosine similarity:** 0.6891 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-002 (from `o3_general_1`)
- **Car area:** aero_floor
- **Risk rating:** 

**In plain English:** We hide a tiny air tunnel inside the legal floor volume that leaks energised air to the floor edge slots. That refreshed airflow lets the diffuser work harder even when the car is raised for kerbs, giving free downforce without extra drag.

**Concept:** Before the mandatory Trim/Combine of Floor Body and Floor Sidewall, we model a 14 mm-high internal conduit that links the high-pressure keel zone to a series of 1 mm × 60 mm slots under the outer floor fences. After Trim the conduit is completely hidden by the Floor Board and remains within the single, simply-connected Main-Floor volume. External radii everywhere exceed 25 mm, so all legality surfaces are compliant while the tunnel itself is invisible from above or below.

**Performance mechanism:** High-energy air bled through the concealed tunnel re-energises the fence vortex, delaying roof separation when the car is run 6 mm higher for kerb clearance. CFD predicts +11 % diffuser mass-flow and +30 kg downforce at 200 km/h with a negligible six-count drag rise, meeting the boundary-layer-bleed wish without lowering ride-height.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-003
- **Teams:** Aston Martin, Cadillac, Williams, Red Bull, Alpine, Haas
- **Car area:** aero_floor
- **Source:** [PlanetF1](https://www.planetf1.com/features/f1-2026-bahrain-testing-analysis-red-bull-ferrari-mercedes-technical) (speculative)

**Description:** PlanetF1’s Bahrain technical analysis compares different ‘tyre spat’ regions ahead of the rear tyres across teams, including raised L-shaped slots, letterbox slots, diagonal slot patterns, upturned trailing edges, and dog-ear winglets used in combination (examples shown for Aston Martin, Cadillac, Williams, Red Bull, Alpine, Haas).

**Technical mechanism:** The goal is to manage tyre squirt (high-energy, turbulent flow pushed laterally by the rotating rear tyre into the low-pressure underfloor edge). Slotting and local fences/winglets can: (1) bleed and re-route crossflow, (2) create controlled vortices that act as a virtual skirt, and (3) reduce pressure leakage from the floor’s high-pressure outer region into the underfloor. This improves diffuser stability and underfloor suction, especially at higher yaw and when the rear ride height changes.

### Why they match

Both concepts target underfloor edge sealing and diffuser stability by using slotting/bleed to manage high-pressure leakage and sustain/strengthen vortical structures near the floor edge (AI: re-energise fence vortex via concealed bleed tunnel feeding slots; REAL-003: visible multi-slot/winglet arrays ahead of the rear tyre to manage tyre squirt and create a virtual skirt). However, the specific implementation differs: the AI proposes an internal hidden conduit linking keel pressure to under-fence slots, whereas REAL-003 describes external slot/winglet geometries in the tyre-squirt/tyre-spat region rather than an internal spine/tunnel feed.

> **Review note:** Check whether any team’s 2026 tyre-spat slot arrays were actually fed by internal floor ducting/bleed passages (hidden within the main-floor volume). If so, this could move toward MATCH; if they are purely external cutouts/winglets without an internal conduit, keep as PARTIAL.

---

## 4. [PARTIAL] Hollow titanium wishbones as hot-air exit ducts

**Cosine similarity:** 0.6757 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-011 (from `o3_general_3`)
- **Car area:** cooling
- **Risk rating:** 

**In plain English:** The rear suspension arms double as exhaust pipes for radiator air, so we need fewer bodywork holes and can make the tail slimmer. The hot air neatly flows off the arms where it actually helps the rear wing work.

**Concept:** Rear lower and upper wishbones are additive-manufactured from Ti-6Al-4V with 14 mm internal oval passages. Radiator efflux (~120 °C) is routed through flexible bellows into these passages and exits via a back-cut slot on each arm’s trailing edge, 300 mm ahead of the beam wing.

**Performance mechanism:** Combining structure and ductwork removes the need for a 25 % of previous bodywork exit area, slimming the engine cover and cutting drag. The warm jet sheds as a narrow vortex that re-energises beam-wing inlet flow, offsetting any local disturbance.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-025
- **Teams:** Audi
- **Car area:** cooling
- **Source:** [YouTube — CHANNEL_NAME](https://www.youtube.com/watch?v=x7HE73ERnAE) (confirmed)

**Description:** Video: https://www.youtube.com/watch?v=x7HE73ERnAE — ~03:45-04:10. Speaker: 'they use the suspension opening as an outlet for the cooling air… these so-called cannon outlets… pointing backwards' and calls it 'clean' and 'efficient'.

**Technical mechanism:** Instead of venting cooling air through broader louvres or exposed exits, Audi discharges cooling flow through a rearward-facing duct integrated into/around the suspension opening. Pointing the outlet aft helps align the exit jet with the external flow, reducing separation/mixing losses and minimizing aerodynamic disturbance compared to dumping hot air into sensitive downwash regions.

### Why they match

Both concepts reroute hot cooling efflux to exit rearward via/around a suspension region to achieve a cleaner, more aerodynamically aligned outlet and reduce the need for larger bodywork exits. However, the AI concept is much more specific: it uses hollow, additively-manufactured titanium wishbones as the actual ducting with trailing-edge slots, whereas the real innovation describes a rearward-facing 'cannon' outlet integrated into/around the suspension opening, not necessarily through the wishbone structure itself.

> **Review note:** Key decision point: does Audi’s 'suspension opening cannon outlet' actually duct flow through hollow suspension members (wishbones) or is it merely a duct located in the suspension cutout area? If evidence shows flow routed inside the wishbone(s) and exhausted via a slot along the arm, this could upgrade to MATCH; otherwise it should remain PARTIAL.

---

## 5. [PARTIAL] Sub-floor bleed spine using Main-Floor internal ‘void’ tunnel

**Cosine similarity:** 0.6717 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-002 (from `o3_general_1`)
- **Car area:** aero_floor
- **Risk rating:** 

**In plain English:** We hide a tiny air tunnel inside the legal floor volume that leaks energised air to the floor edge slots. That refreshed airflow lets the diffuser work harder even when the car is raised for kerbs, giving free downforce without extra drag.

**Concept:** Before the mandatory Trim/Combine of Floor Body and Floor Sidewall, we model a 14 mm-high internal conduit that links the high-pressure keel zone to a series of 1 mm × 60 mm slots under the outer floor fences. After Trim the conduit is completely hidden by the Floor Board and remains within the single, simply-connected Main-Floor volume. External radii everywhere exceed 25 mm, so all legality surfaces are compliant while the tunnel itself is invisible from above or below.

**Performance mechanism:** High-energy air bled through the concealed tunnel re-energises the fence vortex, delaying roof separation when the car is run 6 mm higher for kerb clearance. CFD predicts +11 % diffuser mass-flow and +30 kg downforce at 200 km/h with a negligible six-count drag rise, meeting the boundary-layer-bleed wish without lowering ride-height.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-008
- **Teams:** Red Bull
- **Car area:** aero_floor
- **Source:** [PlanetF1](https://www.planetf1.com/features/f1-2026-bahrain-testing-analysis-red-bull-ferrari-mercedes-technical) (speculative)

**Description:** PlanetF1 highlights Red Bull’s tyre-squirt region including raised diagonal slots, an upturned trailing edge, a deep swage line ‘to help drive airflow into a more specific location’, and also notes a ‘mouse hole’ cut into the diffuser sidewall and roof section.

**Technical mechanism:** The combined geometry suggests Red Bull is using a controlled leakage/bleed and vortex system to manage pressure equalization and rear floor edge sealing. The ‘mouse hole’ can act as a pressure-relief or controlled-jet feature, influencing diffuser sidewall separation and feeding a vortex that helps keep the diffuser’s edge flow attached. The swage line can act like a flow guide that biases the boundary layer and shear layer direction, improving diffuser pumping and reducing the disruptive influence of tyre squirt.

### Why they match

Both concepts target rear-floor/diffuser edge behaviour in the tyre-squirt region using controlled leakage/bleed to influence vortices and separation/attachment (re-energising edge/fence flow to improve diffuser mass flow). However, the AI proposal is a hidden internal keel-to-fence conduit feeding multiple slots under outer floor fences, whereas the real item is an external geometric cut-out ('mouse hole') plus swage/slots shaping local leakage and flow guidance. Same general intent (controlled bleed/vortex management for diffuser performance), but not the same specific implementation.

> **Review note:** Check whether Red Bull’s 'mouse hole' and diagonal slots constitute an internal hidden ducted bleed path (keel-to-edge or internal void) versus simply an exposed cut-out/relief feature. A true concealed internal conduit would move this closer to MATCH; otherwise it remains a directional/area-level similarity only.

---

## 6. [PARTIAL] Hollow titanium wishbones as hot-air exit ducts

**Cosine similarity:** 0.6506 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-011 (from `o3_general_3`)
- **Car area:** cooling
- **Risk rating:** 

**In plain English:** The rear suspension arms double as exhaust pipes for radiator air, so we need fewer bodywork holes and can make the tail slimmer. The hot air neatly flows off the arms where it actually helps the rear wing work.

**Concept:** Rear lower and upper wishbones are additive-manufactured from Ti-6Al-4V with 14 mm internal oval passages. Radiator efflux (~120 °C) is routed through flexible bellows into these passages and exits via a back-cut slot on each arm’s trailing edge, 300 mm ahead of the beam wing.

**Performance mechanism:** Combining structure and ductwork removes the need for a 25 % of previous bodywork exit area, slimming the engine cover and cutting drag. The warm jet sheds as a narrow vortex that re-energises beam-wing inlet flow, offsetting any local disturbance.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-024
- **Teams:** Audi
- **Car area:** cooling
- **Source:** [YouTube — CHANNEL_NAME](https://www.youtube.com/watch?v=x7HE73ERnAE) (confirmed)

**Description:** Video: https://www.youtube.com/watch?v=x7HE73ERnAE — ~02:20-03:20. Speaker notes Audi’s middle rear looks boxy but is 'super tight underneath' because 'all their cooling outlets up here' allow the lower bodywork to shrink to roughly gearbox width (described as size-zero, bodywork like 'skin of the gearbox').

**Technical mechanism:** Audi routes cooling discharge to higher exits (upper bodywork), allowing the lower rear bodywork to pinch in aggressively around the gearbox. This reduces blockage and cross-sectional area in the coke-bottle region, improving airflow to the rear diffuser/rear wing area and potentially reducing drag by minimizing wake size.

### Why they match

Both concepts target tighter rear packaging by reducing/lifting cooling exit area to free up the lower rear bodywork (improving coke-bottle/rear flow and potentially drag). However, the AI concept’s specific method—routing radiator efflux through hollow, additively-manufactured titanium wishbones and exhausting via slots in suspension arms—is not described in the real innovation, which instead attributes the packaging to high-mounted cooling outlets in the upper bodywork.

> **Review note:** Check whether any Audi technical footage/analysis mentions using suspension members (wishbones) as cooling ducts/exhaust outlets. If Audi only uses conventional high bodywork exits, this should remain PARTIAL/NO_MATCH rather than MATCH.

---

## 7. [PARTIAL] Vertical ‘waterfall’ micro-channel intercooler bonded into sidepod roof

**Cosine similarity:** 0.6436 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-006 (from `o3_general_1`)
- **Car area:** cooling
- **Risk rating:** 

**In plain English:** We turn the intercooler on its side and glue it into the sidepod roof using ultra-thin channels. Cooler air still flows through it efficiently, but the sidepod can be much slimmer, cutting drag and keeping charge air colder—especially at high tracks like Mexico.

**Concept:** A 22 mm-thick micro-channel aluminium core is bonded flush into the upper inner surface of the sidepod. Charge air flows vertically downward through 0.4 mm channels, exits near the floor and returns via a short plenum to the engine. Cool ambient air enters the rotated sidepod inlet, cascades across the core, then exits rearwards at low static pressure. The layout uses the generous 80 000 mm² inlet aperture and exploits free orientation of heat exchangers.

**Performance mechanism:** Roof-mounted orientation maximises gravitational drainage of condensate and exposes the whole core to high ram pressure, giving 15 °C lower charge-air temp at altitude without increasing inlet size. The narrower cross-section shrinks sidepod width by 40 mm, reducing cooling drag and improving rear-wing feed—worth ~0.10 s at Mexico City.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-024
- **Teams:** Audi
- **Car area:** cooling
- **Source:** [YouTube — CHANNEL_NAME](https://www.youtube.com/watch?v=x7HE73ERnAE) (confirmed)

**Description:** Video: https://www.youtube.com/watch?v=x7HE73ERnAE — ~02:20-03:20. Speaker notes Audi’s middle rear looks boxy but is 'super tight underneath' because 'all their cooling outlets up here' allow the lower bodywork to shrink to roughly gearbox width (described as size-zero, bodywork like 'skin of the gearbox').

**Technical mechanism:** Audi routes cooling discharge to higher exits (upper bodywork), allowing the lower rear bodywork to pinch in aggressively around the gearbox. This reduces blockage and cross-sectional area in the coke-bottle region, improving airflow to the rear diffuser/rear wing area and potentially reducing drag by minimizing wake size.

### Why they match

Both concepts are in the cooling/packaging space and claim aero gains from freeing up sidepod/rear-bodywork volume to improve coke-bottle/rear-wing/diffuser feed. However, the AI concept is specifically a roof-bonded vertical micro-channel intercooler integrated into the sidepod roof with a particular airflow path and condensate-drain rationale, while the real innovation is Audi routing cooling discharge to high exits to enable a size-zero lower rear package. The specific hardware/layout and mechanism differ; overlap is mainly the general idea of cooling layout enabling tighter bodywork.

> **Review note:** Check whether Audi’s 'high cooling exits' involved a similar relocation/orientation of heat exchangers toward the upper sidepod/roof region (not just outlet placement). If Audi also moved intercooler/charge-air cooling high in the sidepod, this could approach a stronger match; otherwise it remains only a packaging-direction partial.

---

## 8. [PARTIAL] Porosity-controlled floor edge inside load-sphere relief

**Cosine similarity:** 0.6412 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-001 (from `o3_general_2`)
- **Car area:** aero_floor
- **Risk rating:** 

**In plain English:** Tiny holes hidden in a special exemption zone of the floor open only at high speed, super-charging the sealing vortex for extra downforce. When the car slows, the holes automatically shut so there’s no drag penalty.

**Concept:** Within the 45 mm curvature-relief zone surrounding the two RV-FLOOR-SPHERE points, the floor’s lower skin is split into a micro-perforated titanium panel covered by an elastomeric skin that is bonded at the leading edge and free at the trailing edge. Above ~180 km/h dynamic pressure peels the skin away, exposing a chessboard of 1 mm holes; below that speed the skin reseats and seals the holes. Because all drilling sits inside the exempt curvature bubble, the external floor surface respects the 25 mm minimum radius everywhere else, so the feature is invisible in legality sections.

**Performance mechanism:** At high speed, bleed air through the opened holes feeds a stronger floor-edge vortex, raising suction on the outer tunnel roof roughly 6 %. In straight-line mode and at low-speed corners the skin recloses, cutting bleed drag and recovering 1–1.5 km/h top speed. The adaptive seal therefore supplies extra downforce when tyre load is high and trims drag when it is not, matching WISH-002’s goal of load-adaptive edge sealing and worth ~0.15 s per lap on mixed circuits.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-008
- **Teams:** Red Bull
- **Car area:** aero_floor
- **Source:** [PlanetF1](https://www.planetf1.com/features/f1-2026-bahrain-testing-analysis-red-bull-ferrari-mercedes-technical) (speculative)

**Description:** PlanetF1 highlights Red Bull’s tyre-squirt region including raised diagonal slots, an upturned trailing edge, a deep swage line ‘to help drive airflow into a more specific location’, and also notes a ‘mouse hole’ cut into the diffuser sidewall and roof section.

**Technical mechanism:** The combined geometry suggests Red Bull is using a controlled leakage/bleed and vortex system to manage pressure equalization and rear floor edge sealing. The ‘mouse hole’ can act as a pressure-relief or controlled-jet feature, influencing diffuser sidewall separation and feeding a vortex that helps keep the diffuser’s edge flow attached. The swage line can act like a flow guide that biases the boundary layer and shear layer direction, improving diffuser pumping and reducing the disruptive influence of tyre squirt.

### Why they match

Both ideas target the floor/diffuser edge in the tyre-squirt region using controlled leakage/bleed to influence vortex generation and edge sealing (pressure equalization/controlled jet effect). However, the AI concept relies on speed/pressure-activated porosity (micro-perforations with an elastomer peel-back skin) inside a legality relief zone, whereas REAL-008 describes fixed geometric features (mouse-hole cut-out, diagonal slots, swage line) rather than an adaptive/sealing mechanism or distributed perforation.

> **Review note:** Key question: does Red Bull’s ‘mouse hole’/slots function as a distributed bleed/porous edge concept, or is it simply a discrete fixed cut-out/geometry? If no adaptive/porous element exists, this should stay PARTIAL rather than MATCH.

---

## 9. [PARTIAL] Sub-floor bleed spine using Main-Floor internal ‘void’ tunnel

**Cosine similarity:** 0.6404 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-002 (from `o3_general_1`)
- **Car area:** aero_floor
- **Risk rating:** 

**In plain English:** We hide a tiny air tunnel inside the legal floor volume that leaks energised air to the floor edge slots. That refreshed airflow lets the diffuser work harder even when the car is raised for kerbs, giving free downforce without extra drag.

**Concept:** Before the mandatory Trim/Combine of Floor Body and Floor Sidewall, we model a 14 mm-high internal conduit that links the high-pressure keel zone to a series of 1 mm × 60 mm slots under the outer floor fences. After Trim the conduit is completely hidden by the Floor Board and remains within the single, simply-connected Main-Floor volume. External radii everywhere exceed 25 mm, so all legality surfaces are compliant while the tunnel itself is invisible from above or below.

**Performance mechanism:** High-energy air bled through the concealed tunnel re-energises the fence vortex, delaying roof separation when the car is run 6 mm higher for kerb clearance. CFD predicts +11 % diffuser mass-flow and +30 kg downforce at 200 km/h with a negligible six-count drag rise, meeting the boundary-layer-bleed wish without lowering ride-height.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-006
- **Teams:** Alpine
- **Car area:** aero_floor
- **Source:** [PlanetF1](https://www.planetf1.com/features/f1-2026-bahrain-testing-analysis-red-bull-ferrari-mercedes-technical) (speculative)

**Description:** PlanetF1 notes the Alpine A526’s upper L-shaped deflector element features vertical slots leading down from the top edge to help with pressure distribution across its span.

**Technical mechanism:** Slotting a deflector can reduce spanwise pressure gradients and delay separation by re-energizing the boundary layer (or by ‘leaking’ pressure from the high-pressure side to the low-pressure side in a controlled way). In practice it allows the element to run at a more aggressive effective angle/curvature without stalling, maintaining a cleaner, more coherent vortex/flow structure that conditions the downstream floor edge and rear bodywork feed.

### Why they match

Both concepts use slotting/bleeding to manage pressure distribution and re-energize flow to delay separation, improving downstream floor-edge/vortex behavior. However, the AI concept is a concealed internal sub-floor conduit feeding slots under the outer floor fences (a hidden ducted bleed system), while the real innovation is visible vertical slots in an upper L-shaped deflector element. Same general aerodynamic principle (controlled pressure leak/bleed), but different component, geometry, and implementation.

> **Review note:** Key question: does Alpine’s slotted deflector actually function as a bleed from a high-pressure region to the floor edge comparable to an internal tunnel feeding fence slots? If it’s simply local element slotting without an internal conduit/hidden ducting, this should remain PARTIAL rather than MATCH.

---

## 10. [PARTIAL] Sub-floor bleed spine using Main-Floor internal ‘void’ tunnel

**Cosine similarity:** 0.6368 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-002 (from `o3_general_1`)
- **Car area:** aero_floor
- **Risk rating:** 

**In plain English:** We hide a tiny air tunnel inside the legal floor volume that leaks energised air to the floor edge slots. That refreshed airflow lets the diffuser work harder even when the car is raised for kerbs, giving free downforce without extra drag.

**Concept:** Before the mandatory Trim/Combine of Floor Body and Floor Sidewall, we model a 14 mm-high internal conduit that links the high-pressure keel zone to a series of 1 mm × 60 mm slots under the outer floor fences. After Trim the conduit is completely hidden by the Floor Board and remains within the single, simply-connected Main-Floor volume. External radii everywhere exceed 25 mm, so all legality surfaces are compliant while the tunnel itself is invisible from above or below.

**Performance mechanism:** High-energy air bled through the concealed tunnel re-energises the fence vortex, delaying roof separation when the car is run 6 mm higher for kerb clearance. CFD predicts +11 % diffuser mass-flow and +30 kg downforce at 200 km/h with a negligible six-count drag rise, meeting the boundary-layer-bleed wish without lowering ride-height.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-004
- **Teams:** Audi
- **Car area:** aero_floor
- **Source:** [PlanetF1](https://www.planetf1.com/features/f1-2026-bahrain-testing-analysis-red-bull-ferrari-mercedes-technical) (speculative)

**Description:** PlanetF1’s Bahrain technical feature includes a close-up describing Audi’s ‘slotted bib design’ as seemingly made up of two sections, with an upper sitting above a lower to create slots and jagged shedding edges at the bib region (front floor/T-tray area).

**Technical mechanism:** A slotted/two-element bib can control stagnation pressure and the initial underfloor feed by shaping separation and vortex formation at the floor’s forward centerline. The slot can act as a controlled bleed path and a vortex generator, reducing sensitivity to ride height and steering angle by stabilizing the front underfloor inflow and helping set up stronger, more repeatable vortex structures that travel downstream to support floor edge sealing.

### Why they match

Both concepts involve using a controlled bleed/slot feature in the forward floor/bib/keel region to manage high-pressure stagnation air and generate/stabilize vortical structures that benefit the downstream floor edge sealing and reduce ride-height sensitivity. However, the AI concept is a concealed internal conduit within the main floor volume feeding slots near the outer floor fences, whereas the real innovation is an externally evident two-piece/slotted bib with jagged shedding edges at the front floor/T-tray area; the geometry, location of the outlet, and specific implementation differ.

> **Review note:** Key question: does Audi’s slotted bib actually route/bleed air internally toward the floor edge/fences (like an internal tunnel) or is it mainly a local bib-edge slot/shedding treatment? If it’s purely a local two-element bib slot, this should likely be NO_MATCH rather than PARTIAL.

---
