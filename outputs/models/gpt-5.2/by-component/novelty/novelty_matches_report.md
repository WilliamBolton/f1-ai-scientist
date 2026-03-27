# Novelty Matching Report

**Total pairs evaluated:** 263  
**Matches:** 0  
**Partial matches:** 35  
**No match:** 228

---

## 1. [PARTIAL] Near-parallel ‘knife’ floor auxiliary fairings that become effective in real rake/yaw without being visible from below

**Cosine similarity:** 0.7247 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-012 (from `gpt-5.2_floor_1`)
- **Car area:** aero_floor
- **Risk rating:** 

**In plain English:** Hide thin, blade-like auxiliary shapes in places that are ‘invisible from below’ in scrutineering, but that see the airflow once the car is actually pitched and yawed on track. They can help the floor edge and diffuser behave more consistently in real cornering conditions.

**Concept:** Shape permitted Floor Auxiliary Components (e.g., floor stays/hangers/brace fairings) with near-parallel surfaces to the prescribed ‘view from below’ direction so they remain legally fully obscured in the strict below view, but present a meaningful projected area at realistic on-track rake/roll/yaw. The geometry is a thin, knife-like fin embedded within the obscuration shadow of the floor, positioned to influence local pressure field at the floor edge/diffuser sidewall region. The fin is rigid and immobile; the design is a geometric exploitation of the visibility definition rather than a flexible seal.

**Performance mechanism:** Small, well-placed fins near the floor edge can condition local pressure gradients and reduce lateral leakage sensitivity in yaw (WISH-002) and improve diffuser sidewall guidance (WISH-003/008). By making them effective only when the car is at real attitudes (not perfectly level), we can target the exact conditions where the floor struggles—high-speed corner rake/roll and crosswind yaw—without adding prominent external appendages.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-003
- **Teams:** Aston Martin, Cadillac, Williams, Red Bull, Alpine, Haas
- **Car area:** aero_floor
- **Source:** [PlanetF1](https://www.planetf1.com/features/f1-2026-bahrain-testing-analysis-red-bull-ferrari-mercedes-technical) (speculative)

**Description:** PlanetF1’s Bahrain technical analysis compares different ‘tyre spat’ regions ahead of the rear tyres across teams, including raised L-shaped slots, letterbox slots, diagonal slot patterns, upturned trailing edges, and dog-ear winglets used in combination (examples shown for Aston Martin, Cadillac, Williams, Red Bull, Alpine, Haas).

**Technical mechanism:** The goal is to manage tyre squirt (high-energy, turbulent flow pushed laterally by the rotating rear tyre into the low-pressure underfloor edge). Slotting and local fences/winglets can: (1) bleed and re-route crossflow, (2) create controlled vortices that act as a virtual skirt, and (3) reduce pressure leakage from the floor’s high-pressure outer region into the underfloor. This improves diffuser stability and underfloor suction, especially at higher yaw and when the rear ride height changes.

### Why they match

Both concepts target the same aerodynamic problem area: managing underfloor edge leakage/tyre squirt effects near the rear tyre to improve diffuser/underfloor stability in yaw and varying ride attitudes, using small local geometry (fences/winglets/fins) to condition pressure gradients and crossflow. However, the AI concept is specifically about exploiting the 'view from below' legality definition with near-parallel, obscured knife-like auxiliary fairings that become effective only with rake/roll/yaw, whereas REAL-003 describes visible slot arrays and winglet combinations (tyre-spat slotting) ahead of the rear tyre. The implementation method differs materially (aux component obscuration trick vs slot/winglet layouts).

> **Review note:** Check whether any teams’ 2026 tyre-spat solutions included thin fence-like elements or hangers/fairings that were effectively hidden from strict below-view but worked in rake/yaw; if so, this could move toward MATCH. If the real parts are primarily slots/cutouts and obvious winglets, keep as PARTIAL/NO_MATCH.

---

## 2. [PARTIAL] ‘Venetian blind’ louvre box within 50 mm: vectored multi-jet cooling efflux without flux-direction policing

**Cosine similarity:** 0.7050 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-003 (from `gpt-5.2_cooling_1`)
- **Car area:** aero_bodywork
- **Risk rating:** 

**In plain English:** We turn the big engine-cover louvre opening into a carefully shaped set of small jets using internal ‘blinds’ hidden just under the skin. That lets the cooling air exit in a more useful way, improving rear-bodywork airflow and reducing drag sensitivity.

**Concept:** Behind the EC Louvre Cooling aperture, install a close-coupled internal baffle pack (multiple thin metallic vanes and shelves) all lying within 50 mm of the untrimmed engine cover surface. The outer skin still obscures RS-BW-APERTURE from above, but the baffle pack shapes the efflux into several high-momentum sheet jets at different azimuth angles (some slightly lateral, some slightly rearward, some upward). The baffles are structural and thermal shields as well as flow directors, and they integrate with the final cooling plenum to equalize flow distribution across the louvre area.

**Performance mechanism:** A distributed multi-jet efflux can be arranged to reduce local separation sensitivity around the engine cover/coke-bottle region and to manage where hot air reattaches, improving drag and stability under yaw/crosswind. Because the louvre aperture has no assessed flux direction, the internal vanes can intentionally create non-axial jets without having to satisfy a single-vector constraint. The net effect is better pressure recovery at the rear bodywork and less aero balance shift with cooling massflow variation.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-013
- **Teams:** Alpine
- **Car area:** cooling
- **Source:** [YouTube — (channel name not provided in transcript)](https://www.youtube.com/watch?v=hs7PcFX-Tmw) (confirmed)

**Description:** Video: https://www.youtube.com/watch?v=hs7PcFX-Tmw — ~07:25. Alpine is described as having effectively no central cooling exit (or a very small one), instead using thin slits on the engine cover plus interchangeable louvered panels atop the sidepods in multiple sizes during testing.

**Technical mechanism:** Redistributing cooling discharge from a large central outlet to smaller slits and configurable louver banks can reduce base drag by keeping the rear bodywork more closed, while still allowing heat rejection by selecting louver area to match conditions. Interchangeable louver panels provide a modular way to tune cooling-versus-drag without redesigning the whole engine cover.

### Why they match

Both concepts are about using louvered cooling exits on/near the engine cover to manage cooling discharge and its aero impact, rather than relying on a single large central outlet. However, the AI concept is specifically an internal close-coupled baffle/"venetian blind" pack that vectors the efflux into multiple sheet jets at different angles, whereas REAL-013 describes Alpine using thin slits and interchangeable external louver panels to vary total exit area/configuration (a modular cooling-versus-drag approach), not a multi-jet vectoring baffle mechanism.

> **Review note:** Check whether Alpine’s interchangeable louver panels included any internal vane/baffle structure intended to intentionally cant/aim the exiting flow (multi-azimuth jets). If it was purely area/placement tuning with conventional louvers, this should stay PARTIAL rather than MATCH.

---

## 3. [PARTIAL] Oil-as-thermal-mass relocation: forward oil tank geometry + engine-cover oil cooler exhausting to Rocket/Louvre

**Cosine similarity:** 0.6831 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-011 (from `gpt-5.2_cooling_1`)
- **Car area:** cooling
- **Risk rating:** 

**In plain English:** We reshape and position the oil system so it acts like a controlled heat buffer, and we reject more of that heat through engine-cover exits instead of the sidepods. That reduces cooling drag and frees sidepod shape for better airflow to the rear.

**Concept:** Within the allowed oil tank location box, use a tall, narrow oil tank with internal anti-slosh that increases effective thermal mass utilization (more uniform oil temperature, reduced peak spikes), and place the oil cooler(s) high and rearward but still within the oil-location constraints (no oil behind XDIF=150). The oil cooler is mounted in a dedicated duct that exhausts primarily through EC Rocket (high momentum rear jet) or EC louvres, shifting a portion of heat rejection away from sidepod exits. The oil circuit routing is topology-optimized for low pump power and fast transients, with smooth manifolds and minimized minor losses.

**Performance mechanism:** Using oil as a managed thermal buffer reduces peak cooling demand spikes, allowing smaller average inlet/exit sizes and lower drag. Moving oil heat rejection to engine cover exits can free sidepod volume and allow tighter sidepod undercut/waist shaping for better rear aero feed. Lower oil pump parasitics and tighter oil temperature control also help PU efficiency and consistency.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-024
- **Teams:** Audi
- **Car area:** cooling
- **Source:** [YouTube — CHANNEL_NAME](https://www.youtube.com/watch?v=x7HE73ERnAE) (confirmed)

**Description:** Video: https://www.youtube.com/watch?v=x7HE73ERnAE — ~02:20-03:20. Speaker notes Audi’s middle rear looks boxy but is 'super tight underneath' because 'all their cooling outlets up here' allow the lower bodywork to shrink to roughly gearbox width (described as size-zero, bodywork like 'skin of the gearbox').

**Technical mechanism:** Audi routes cooling discharge to higher exits (upper bodywork), allowing the lower rear bodywork to pinch in aggressively around the gearbox. This reduces blockage and cross-sectional area in the coke-bottle region, improving airflow to the rear diffuser/rear wing area and potentially reducing drag by minimizing wake size.

### Why they match

Both concepts focus on shifting cooling heat rejection/exhaust flow upward to high engine-cover/upper bodywork exits, with the downstream goal of freeing the lower sidepod/coke-bottle region for tighter packaging and better rear aero feed. However, the AI concept is specifically about oil-system thermal buffering plus relocating/ducting the oil cooler to engine-cover rocket/louvres, whereas the real innovation is a broader cooling-outlet strategy enabling size-zero rear bodywork, without specifically mentioning oil cooling or oil-tank geometry.

> **Review note:** Check whether Audi’s ‘cooling outlets up here’ includes oil-cooler discharge specifically (or a distinct oil-cooler-in-engine-cover solution). If it’s only general radiator/ERS cooling, this should likely be downgraded toward NO_MATCH; if Audi explicitly used engine-cover oil cooling/rocket-style exhaust to enable the tight lower bodywork, PARTIAL could move closer to MATCH.

---

## 4. [PARTIAL] RS-FLOOR-REF/STEP coincidence boundary used as a controlled ‘kink line’ for stable pressure recovery

**Cosine similarity:** 0.6801 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-009 (from `gpt-5.2_floor_1`)
- **Car area:** aero_floor
- **Risk rating:** 

**In plain English:** Use the boundary between FIA-mandated “must match the box” floor regions and free regions to place a subtle, repeatable step in the underfloor. That step can stabilise where pressure recovery begins, making the floor less snappy as ride height changes.

**Concept:** Design the underside geometry so that just outside the plan-projected regions where coincidence to RV-FLOOR-BODY is mandatory under RS-FLOOR-REF/STEP, we introduce a deliberate small step/shoulder in the underfloor contour (still within RV and curvature rules), aligned with that boundary line. The step acts like a controlled pressure recovery initiator: a predictable location for a mild compression/expansion sequence that stabilises downstream tunnel flow and reduces sensitivity to rear ride-height changes. The key is using the FIA-defined ‘locked’ coincidence region as a fixed datum so the step is always in the same legal relationship to reference surfaces and measurement zones, improving repeatability across builds and repairs.

**Performance mechanism:** A floor that’s near stall margin benefits from predictable, distributed pressure recovery rather than allowing recovery to occur wherever the flow decides (which can shift with ride height/yaw). A controlled kink line can anchor the start of recovery, reducing separation migration and making diffuser efficiency less ride-height-sensitive (WISH-001/003/009). It also reduces hysteresis after transients (WISH-006) by giving the flow a stable ‘reset’ feature.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-005
- **Teams:** McLaren
- **Car area:** aero_floor
- **Source:** [PlanetF1](https://www.planetf1.com/features/f1-2026-bahrain-testing-analysis-red-bull-ferrari-mercedes-technical) (speculative)

**Description:** In the PlanetF1 Bahrain technical gallery, McLaren’s bib is described as featuring a stepped arrangement rather than a straight edge to change its impact on airflow.

**Technical mechanism:** A stepped bib modifies the local pressure gradient and triggers specific separation/vortex structures at the bib’s edge, which can be tuned to improve the underfloor’s robustness. The step can also help manage how the front-wheel wake and central stagnation region couple into the floor entry, improving consistency across steering lock and pitch changes.

### Why they match

Both ideas introduce a deliberate step/kink feature on the underfloor/bib region to act as a controlled flow-conditioning point (managing pressure gradients and robustness to pitch/ride-height). However, the AI concept is specifically about placing a step along the RS-FLOOR-REF/STEP coincidence boundary as a fixed legal datum to anchor pressure recovery further downstream in the tunnels, whereas the real innovation is a stepped bib leading edge geometry affecting floor entry flow and vortex/separation structures. Same general technique (step to control flow), different specific location and regulatory/geometry rationale.

> **Review note:** Check whether McLaren’s ‘stepped bib’ was explicitly tied to the RS-FLOOR-REF/STEP coincidence boundary (or a similar mandated coincidence/measurement line). If the step is just a shaped bib leading edge without that boundary-anchoring intent, this should remain PARTIAL rather than MATCH.

---

## 5. [PARTIAL] Plan-view boundary “exception band” edge-wave floor to create weak-but-persistent sealing

**Cosine similarity:** 0.6782 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-002 (from `gpt-5.2_floor_1`)
- **Car area:** aero_floor
- **Risk rating:** 

**In plain English:** Instead of one aggressive floor-edge trick that can ‘break’, shape the floor edge as a series of small waves right where the rules allow tight curvature. This gives more consistent floor sealing in yaw and turbulence, so downforce drops off more gently.

**Concept:** Shape the Main Floor plan-view boundary deliberately (within RV limits) so that the 5mm boundary-adjacent region (where 25mm min radius is waived) overlays the exact longitudinal stations where we want aggressive edge geometry. In that 5mm band, implement a repeating ‘edge-wave’ profile: alternating micro-kicks and shallow scallops with tight local curvature, plus a local bump near the RV-FLOOR-SPHERE point (45mm exception zone) to anchor the wave phase. The resulting floor edge is not a single strong sealing feature; it is a distributed series of small curvature-induced pressure fences that can still function when one segment is weakened by yaw, turbulence, or ride-height change.

**Performance mechanism:** A single strong edge sealing structure can burst in yaw/dirty air, causing rapid lateral leakage and floor load collapse. A distributed edge-wave creates multiple small pressure barriers and local cross-flow resistance, so leakage increases gradually rather than catastrophically. The architecture is tuned to remain effective across 2–6° yaw and ride-height variation by avoiding reliance on one coherent structure; the performance goal matches WISH-002 and helps WISH-001 by making the inlet and throat less sensitive to side leakage-induced pressure changes.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-003
- **Teams:** Aston Martin, Cadillac, Williams, Red Bull, Alpine, Haas
- **Car area:** aero_floor
- **Source:** [PlanetF1](https://www.planetf1.com/features/f1-2026-bahrain-testing-analysis-red-bull-ferrari-mercedes-technical) (speculative)

**Description:** PlanetF1’s Bahrain technical analysis compares different ‘tyre spat’ regions ahead of the rear tyres across teams, including raised L-shaped slots, letterbox slots, diagonal slot patterns, upturned trailing edges, and dog-ear winglets used in combination (examples shown for Aston Martin, Cadillac, Williams, Red Bull, Alpine, Haas).

**Technical mechanism:** The goal is to manage tyre squirt (high-energy, turbulent flow pushed laterally by the rotating rear tyre into the low-pressure underfloor edge). Slotting and local fences/winglets can: (1) bleed and re-route crossflow, (2) create controlled vortices that act as a virtual skirt, and (3) reduce pressure leakage from the floor’s high-pressure outer region into the underfloor. This improves diffuser stability and underfloor suction, especially at higher yaw and when the rear ride height changes.

### Why they match

Both ideas target underfloor edge sealing stability by managing lateral leakage/crossflow near the rear tyre, especially in yaw/ride-height variation. The real innovation describes slot/winglet arrays ('tyre spat' geometries) ahead of the rear tyre to create controlled vortices/virtual skirts and reduce pressure leakage. The AI concept instead proposes a plan-view floor-edge 'edge-wave' curvature pattern within exception bands to create distributed pressure-fence effects. Same problem area and intent, but different specific implementation (edge curvature waves vs slot/winglet arrays).

> **Review note:** Check whether any 2026 cars actually used a repeating wavy/scalloped floor-edge planform (micro-kicks/scallops) as part of the tyre-squirt region treatment. If the real 'spat' solutions were purely slot/winglet based, this should stay PARTIAL rather than MATCH.

---

## 6. [PARTIAL] Oil-as-thermal-mass relocation: forward oil tank geometry + engine-cover oil cooler exhausting to Rocket/Louvre

**Cosine similarity:** 0.6665 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-011 (from `gpt-5.2_cooling_1`)
- **Car area:** cooling
- **Risk rating:** 

**In plain English:** We reshape and position the oil system so it acts like a controlled heat buffer, and we reject more of that heat through engine-cover exits instead of the sidepods. That reduces cooling drag and frees sidepod shape for better airflow to the rear.

**Concept:** Within the allowed oil tank location box, use a tall, narrow oil tank with internal anti-slosh that increases effective thermal mass utilization (more uniform oil temperature, reduced peak spikes), and place the oil cooler(s) high and rearward but still within the oil-location constraints (no oil behind XDIF=150). The oil cooler is mounted in a dedicated duct that exhausts primarily through EC Rocket (high momentum rear jet) or EC louvres, shifting a portion of heat rejection away from sidepod exits. The oil circuit routing is topology-optimized for low pump power and fast transients, with smooth manifolds and minimized minor losses.

**Performance mechanism:** Using oil as a managed thermal buffer reduces peak cooling demand spikes, allowing smaller average inlet/exit sizes and lower drag. Moving oil heat rejection to engine cover exits can free sidepod volume and allow tighter sidepod undercut/waist shaping for better rear aero feed. Lower oil pump parasitics and tighter oil temperature control also help PU efficiency and consistency.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-009
- **Teams:** Red Bull
- **Car area:** cooling
- **Source:** [PlanetF1](https://www.planetf1.com/features/f1-2026-bahrain-testing-analysis-red-bull-ferrari-mercedes-technical) (speculative)

**Description:** PlanetF1’s Bahrain technical article includes an under-cover photo note stating Red Bull uses an air-to-air cooler arrangement mounted in a saddle position above the power unit.

**Technical mechanism:** A saddle-mounted air-to-air cooler can shorten charge-air ducting, reduce system volume (improving transient response), and potentially improve mass distribution/packaging relative to sidepod-located intercoolers. It also allows different sidepod inlet/outlet sizing and can reduce sidepod blockage, benefiting rear-bodywork flow. The trade is higher thermal load concentration under the engine cover and potentially stricter cooling-exit management.

### Why they match

Both describe relocating a heat exchanger away from the sidepods and into the engine-cover/above-PU region to change cooling-exit management and free up sidepod volume for aero. However, the AI concept is specifically about oil thermal buffering via a forward/tall oil tank and oil coolers exhausting through engine-cover louvres/rocket, whereas the real item is an air-to-air (charge) cooler packaged in a saddle position above the power unit. Same general packaging direction (under-cover cooler to influence sidepod design), but different fluid/circuit and specific hardware.

> **Review note:** Check whether Red Bull’s ‘saddle’ cooler is strictly a charge-air intercooler or if any oil cooler/engine-cover exhaust concept is also part of that packaging. If it includes oil cooling routed/exhausted through the engine cover, similarity could increase; otherwise it stays a packaging-level partial match only.

---

## 7. [PARTIAL] Cooling efflux ‘rear jet’ architecture using EC Rocket + post-trim Coanda ramps to support diffuser/wing in SLM

**Cosine similarity:** 0.6564 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-009 (from `gpt-5.2_rear_wing_1`)
- **Car area:** cooling
- **Risk rating:** 

**In plain English:** Move and shape the cooling exits so the hot air leaves as a controlled rearward jet that helps the diffuser and rear wing work better, especially when the wing switches to low-drag mode. You get the cooling you need with less drag and a more stable rear end.

**Concept:** Radically re-architect rear cooling exits so a significant fraction of cooling mass flow exits through the Engine Cover Rocket apertures as a coherent, high-momentum rearward jet aimed into the pylon/beam-wing/diffuser-exit region. Use the allowed Tail-to-Upper-bodywork and Rear-Wing-to-Tail trimming + fillets to sculpt fixed Coanda ramps that turn and spread this jet into the exact region that tends to lose extraction when the rear wing switches to Straight-Line Mode.

**Performance mechanism:** In Straight-Line Mode the rear wing load reduces, often weakening rear-end flow structures and reducing diffuser pumping, which can destabilize the car and reduce the usable drag reduction window. A directed cooling jet can add momentum to the wake region and help maintain diffuser exit pressure recovery / extraction consistency across modes. If the same heat rejection is achieved with smaller inlets (because the exit is better ‘pulled’), overall cooling drag drops while rear aero stability improves—especially valuable in traffic where cooling and rear aero are both stressed.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-019
- **Teams:** Ferrari
- **Car area:** aero_bodywork
- **Source:** [YouTube — (channel name not provided in transcript)](https://www.youtube.com/watch?v=E8j2jc4ezus) (confirmed)

**Description:** From the YouTube video (URL provided), ~5:30–10:30. The speaker explains Ferrari is intentionally positioning the differential as far rearward as possible to change the allowed rear ‘tail’ reference volume, creating a narrow region of legal bodywork behind/around the tailpipe. Ferrari uses this to run a diffuser extension/winglet with a slot gap that partially obstructs the exhaust outlet, and suggests the rules could even allow up to three sections below a certain height.

**Technical mechanism:** By moving the differential rearward within the permitted longitudinal window, Ferrari shifts the geometric ‘reference volume tail’ used to define where rear bodywork may exist. This unlocks a limited-width bodywork zone behind the exhaust tailpipe that normally would not be available. Ferrari then places a diffuser extension/winglet with a slot gap in this newly-available region, positioned so exhaust flow interacts with (and helps energize) the local flowfield over/through the element. The intent is to use persistent exhaust blowing to support diffuser effectiveness and rear aerodynamic loading (and/or allow a more aggressive rear wing) by increasing local flow energy and managing upwash/downwash interaction at the rear.

### Why they match

Both concepts try to use a rearward-directed engine-related efflux to energize the diffuser/beam-wing/rear wake region to preserve diffuser extraction and rear stability when rear-wing load changes. However, the AI concept is specifically about re-routing cooling mass flow into a coherent ‘rear jet’ via engine-cover exits and shaping it with Coanda ramps, whereas REAL-019 is about exploiting a rules-volume loophole (via rearward differential packaging) to add a tailpipe-adjacent diffuser/winglet that partially obstructs the exhaust outlet and uses exhaust blowing through/around that element. Similar aerodynamic intent (blowing/energizing rear flow) but different flow source (cooling vs exhaust) and different hardware mechanism (exit architecture/ramps vs added winglet enabled by packaging).

> **Review note:** Key decision point: whether ‘cooling jet blown into diffuser/beam-wing region’ is considered close enough to ‘exhaust-blown tailpipe-adjacent winglet/diffuser extension’. They align on the concept of using power-unit efflux to support rear aero across modes, but the specific implementation and regulation exploitation differ.

---

## 8. [PARTIAL] Oil-as-thermal-mass relocation: forward oil tank geometry + engine-cover oil cooler exhausting to Rocket/Louvre

**Cosine similarity:** 0.6536 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-011 (from `gpt-5.2_cooling_1`)
- **Car area:** cooling
- **Risk rating:** 

**In plain English:** We reshape and position the oil system so it acts like a controlled heat buffer, and we reject more of that heat through engine-cover exits instead of the sidepods. That reduces cooling drag and frees sidepod shape for better airflow to the rear.

**Concept:** Within the allowed oil tank location box, use a tall, narrow oil tank with internal anti-slosh that increases effective thermal mass utilization (more uniform oil temperature, reduced peak spikes), and place the oil cooler(s) high and rearward but still within the oil-location constraints (no oil behind XDIF=150). The oil cooler is mounted in a dedicated duct that exhausts primarily through EC Rocket (high momentum rear jet) or EC louvres, shifting a portion of heat rejection away from sidepod exits. The oil circuit routing is topology-optimized for low pump power and fast transients, with smooth manifolds and minimized minor losses.

**Performance mechanism:** Using oil as a managed thermal buffer reduces peak cooling demand spikes, allowing smaller average inlet/exit sizes and lower drag. Moving oil heat rejection to engine cover exits can free sidepod volume and allow tighter sidepod undercut/waist shaping for better rear aero feed. Lower oil pump parasitics and tighter oil temperature control also help PU efficiency and consistency.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-013
- **Teams:** Alpine
- **Car area:** cooling
- **Source:** [YouTube — (channel name not provided in transcript)](https://www.youtube.com/watch?v=hs7PcFX-Tmw) (confirmed)

**Description:** Video: https://www.youtube.com/watch?v=hs7PcFX-Tmw — ~07:25. Alpine is described as having effectively no central cooling exit (or a very small one), instead using thin slits on the engine cover plus interchangeable louvered panels atop the sidepods in multiple sizes during testing.

**Technical mechanism:** Redistributing cooling discharge from a large central outlet to smaller slits and configurable louver banks can reduce base drag by keeping the rear bodywork more closed, while still allowing heat rejection by selecting louver area to match conditions. Interchangeable louver panels provide a modular way to tune cooling-versus-drag without redesigning the whole engine cover.

### Why they match

Both describe shifting cooling discharge away from traditional larger sidepod/rear outlets toward engine-cover exits (slits/louvres) to allow tighter bodywork and potentially reduce drag. However, the AI concept is specifically about oil-system thermal-mass management and routing oil-cooler exhaust through a rocket/louvre path, while the real innovation is a general rear cooling exit philosophy using thin slits plus interchangeable louver panels (not explicitly oil-cooler-specific or oil-tank-geometry-driven).

> **Review note:** Check whether Alpine’s thin slits/louver panels were explicitly tied to oil cooling (oil cooler placement/ducting) or to a broader coolant/radiator heat-rejection strategy. If it was general cooling modularity rather than oil-circuit relocation/thermal buffering, keep as PARTIAL rather than MATCH.

---

## 9. [PARTIAL] Double-skin forward floor plenum with post-aperture bleed to stabilise tunnel inlet

**Cosine similarity:** 0.6447 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-001 (from `gpt-5.2_floor_1`)
- **Car area:** aero_floor
- **Risk rating:** 

**In plain English:** Build a hollow, double-layer section inside the front floor and connect it to the outside only through the allowed apertures. That hidden volume smooths out pressure spikes and distortions, helping the floor keep working over bumps, yaw and dirty air instead of snapping into stall.

**Concept:** Create a double-skin structure in the forward Main Floor/Floor Bib region: an external legal floor surface and an internal “plenum skin” separated by a thin cavity. Pre-aperture, the cavity is sealed and every surface remains visible from either above or below as required; after Final Assembly definition, apply one (or more) C3.16 apertures to connect the plenum to either (a) the upper floor surface region or (b) a controlled inlet region, forming a tuned bleed/equalisation circuit. The circuit includes a long, shallow internal channel (high hydraulic resistance) and a local diffuser-like expansion pocket so the bleed acts like a pneumatic low-pass filter against inlet total-pressure distortion and transient ride-height events. The external geometry remains within RV-FLOOR volumes and section-count limits; the performance comes from the internal pressure management that conditions the tunnel entry pressure field.

**Performance mechanism:** Underfloor stall is often triggered by abrupt inlet pressure loss (dirty air) or transient over-expansion/pressure spikes (kerb heave/pitch). A small, resistive bleed from the forward low-pressure region into a controlled plenum dampens these pressure excursions: it reduces peak suction spikes at the leading part of the tunnel (lowering separation tendency), while maintaining average mass flow by keeping the inlet pressure distribution more uniform across yaw/ride height. The cavity volume + channel resistance acts like a Helmholtz/RC damper for pressure fluctuations, improving reattachment hysteresis and widening the stable operating window. Net effect targets WISH-001/005/006: reduced dCL/dh and less downforce loss in unsteady inflow, with a small peak-load trade for much higher lap-average usable floor load.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-004
- **Teams:** Audi
- **Car area:** aero_floor
- **Source:** [PlanetF1](https://www.planetf1.com/features/f1-2026-bahrain-testing-analysis-red-bull-ferrari-mercedes-technical) (speculative)

**Description:** PlanetF1’s Bahrain technical feature includes a close-up describing Audi’s ‘slotted bib design’ as seemingly made up of two sections, with an upper sitting above a lower to create slots and jagged shedding edges at the bib region (front floor/T-tray area).

**Technical mechanism:** A slotted/two-element bib can control stagnation pressure and the initial underfloor feed by shaping separation and vortex formation at the floor’s forward centerline. The slot can act as a controlled bleed path and a vortex generator, reducing sensitivity to ride height and steering angle by stabilizing the front underfloor inflow and helping set up stronger, more repeatable vortex structures that travel downstream to support floor edge sealing.

### Why they match

Both concepts target the forward floor/bib region and use some form of controlled bleed/pressure management to stabilise the underfloor inlet and reduce ride-height sensitivity. However, the AI concept is specifically an internal double-skin plenum with a tuned, high-resistance channel acting as a pneumatic low-pass/Helmholtz-style damper, whereas the real innovation is an external two-piece/slotted bib with jagged shedding edges primarily shaping separation/vortices (and only generically could provide bleed). The implementation details and intended mechanism are not the same.

> **Review note:** Check whether Audi’s ‘slotted bib’ was described as feeding an internal cavity/plenum or using internal ducting/resistive paths (beyond just an open slot and shedding-edge/vortex control). If it truly connects to a hidden volume for pressure equalisation, this could move toward MATCH; otherwise PARTIAL is appropriate.

---

## 10. [PARTIAL] RV-RW-NOTCH ‘tip pocket’ geometry for yaw-robust end behavior across both modes

**Cosine similarity:** 0.6417 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-005 (from `gpt-5.2_rear_wing_1`)
- **Car area:** aero_rear_wing
- **Risk rating:** 

**In plain English:** Use the special rear-wing ‘notch’ zone to add a locally more aggressive shape near the tip that stays stable in crosswinds and traffic. That keeps the rear end calmer and the drag more consistent when the wing switches modes.

**Concept:** Concentrate aggressive local curvature/camber (that would exceed the standard 20° normal limit) inside RV-RW-NOTCH to build a tip-region ‘pocket’ that controls the local pressure recovery and the end condition of the flap/mainplane. The pocket is designed to be mode-agnostic: it preserves a stable tip flow structure when the flap incidence changes, reducing yaw sensitivity and stabilizing induced drag characteristics in traffic/crosswind.

**Performance mechanism:** Yaw sensitivity at the rear wing often comes from tip-region flow breakdown when incidence changes or sidewash increases, causing a non-linear loss of load and a drag spike. The permitted higher normal angle (up to 45°) inside RV-RW-NOTCH allows a stronger, more compact pressure recovery feature that is harder to separate at yaw and during SLM transitions. Net effect: more stable rear balance at 3–8° yaw and more consistent straight-line drag, improving race pace and energy usage.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-018
- **Teams:** Mercedes
- **Car area:** aero_rear_wing
- **Source:** [YouTube — (channel name not provided in transcript)](https://www.youtube.com/watch?v=hs7PcFX-Tmw) (speculative)

**Description:** Video: https://www.youtube.com/watch?v=hs7PcFX-Tmw — ~12:35. Speaker describes Mercedes introducing a new rear wing with new endplates and small extension pieces along the upper edge of the wing, initially mistaken for sensors but believed to be aerodynamic parts (not individually movable).

**Technical mechanism:** Small add-on extensions at the upper edge/endplate region can modify tip vortex structure, local pressure gradients, and endplate-side flow behavior to improve wing efficiency (downforce for a given drag) or tune balance. Because they are fixed, their benefit comes from passive flow conditioning rather than active adjustment.

### Why they match

Both focus on rear-wing tip/endplate-region geometry intended to condition tip flow/vortex behavior and improve robustness/efficiency. However, the AI concept is specifically a regulated 'RV-RW-NOTCH' pocket using unusually high local camber/curvature (up to 45° normal angle) to stabilize pressure recovery across active-aero modes and yaw, whereas the real item is fixed small upper-edge endplate extensions with no mention of a notch pocket or high-angle curvature feature. So the overlap is only in the general area (tip flow control), not the specific implementation.

> **Review note:** Check whether Mercedes' upper-edge endplate extensions are actually integrated into/near an allowed rear-wing notch region and function as a pocket/cavity-like pressure-recovery device. If they are simply fences/strakes/extensions, it should remain PARTIAL/NO_MATCH.

---

## 11. [PARTIAL] Floor-board sculpted ‘legal undercut throat’ to de-sensitize sidepod in yaw (50mm stand-off corridor)

**Cosine similarity:** 0.6328 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-003 (from `gpt-5.2_bodywork_1`)
- **Car area:** aero_bodywork
- **Risk rating:** 

**In plain English:** Use the floor-board shape to ‘force’ the sidepod to leave a controlled channel underneath it. That channel stays more consistent in yaw, so rear downforce drops less in tricky conditions.

**Concept:** Intentionally shape the Floor Board upper surface (within RV-FLOOR-BOARD freedom) to create a 3D ‘exclusion corridor’ that forces the sidepod to stand off by >50mm in specific regions, effectively defining an undercut throat and downstream expansion without needing aggressive concave sidepod surfaces. Use this to create a more yaw-robust sidepod lower flank: the undercut throat area and diffuser-like expansion are defined by the floor-board topology and the mandated stand-off, not by razor concave sidepod curvature. The sidepod external skin can therefore remain within the larger minimum radius constraints while still achieving a controlled venturi-like passage toward the coke bottle.

**Performance mechanism:** By moving the critical throat geometry control to the floor-board/stand-off interface, we can design a less ‘peaky’ undercut that holds attached flow and maintains consistent mass flow toward the rear in yaw and steer. This improves rear downforce consistency and reduces snap balance changes in crosswinds/traffic, improving tyre life and driver confidence while retaining strong peak performance because the throat/expansion is still well-defined.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-033
- **Teams:** Audi
- **Car area:** aero_bodywork
- **Source:** [YouTube — TO_BE_FILLED](https://www.youtube.com/watch?v=Lf9ZIVMoPIw) (confirmed)

**Description:** Speaker notes Audi has effectively no undercut (straight side wall) and instead relies on a pronounced downwashing ‘water slide’ where the inner surface sits lower than the high sidewall to carry cleaner flow rearward (~5:30–8:30).

**Technical mechanism:** Rather than creating a classic undercut to pull flow inward and manage tyre wake, Audi keeps the sidepod flank as a straighter wall to help keep the front-wheel wake outboard for longer. Inboard of the high sidewall, the top/inner surface is lowered to create a channel-like downwashing ramp (“water slide”) that guides cleaner flow downward and rearward toward downforce-producing regions at the back of the car.

### Why they match

Both concepts aim to reduce reliance on an aggressive, highly concave sidepod undercut while still creating a controlled passage that feeds cleaner flow rearward (yaw-robustness/consistency). However, the AI concept’s specific mechanism is different: it uses floor-board upper-surface sculpting plus a mandated stand-off corridor to define an undercut throat/expansion without sidepod concavity, whereas Audi’s described solution is a straighter sidewall combined with an inner/top downwashing “water-slide” channel. The shared direction (de-emphasize classic undercut, manage rearward flow with alternative geometry) is similar, but the implementation is not the same.

> **Review note:** Key distinction: AI relies on floor-board/stand-off corridor to create a venturi-like throat; REAL-033 relies on a sidepod top/inner downwash channel with a straight sidewall. If Audi’s ‘water-slide’ is actually formed primarily by floor-board topography/stand-off rather than sidepod inner surface, the verdict could move toward MATCH; otherwise keep as PARTIAL.

---

## 12. [PARTIAL] Near-parallel ‘knife’ floor auxiliary fairings that become effective in real rake/yaw without being visible from below

**Cosine similarity:** 0.6325 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-012 (from `gpt-5.2_floor_1`)
- **Car area:** aero_floor
- **Risk rating:** 

**In plain English:** Hide thin, blade-like auxiliary shapes in places that are ‘invisible from below’ in scrutineering, but that see the airflow once the car is actually pitched and yawed on track. They can help the floor edge and diffuser behave more consistently in real cornering conditions.

**Concept:** Shape permitted Floor Auxiliary Components (e.g., floor stays/hangers/brace fairings) with near-parallel surfaces to the prescribed ‘view from below’ direction so they remain legally fully obscured in the strict below view, but present a meaningful projected area at realistic on-track rake/roll/yaw. The geometry is a thin, knife-like fin embedded within the obscuration shadow of the floor, positioned to influence local pressure field at the floor edge/diffuser sidewall region. The fin is rigid and immobile; the design is a geometric exploitation of the visibility definition rather than a flexible seal.

**Performance mechanism:** Small, well-placed fins near the floor edge can condition local pressure gradients and reduce lateral leakage sensitivity in yaw (WISH-002) and improve diffuser sidewall guidance (WISH-003/008). By making them effective only when the car is at real attitudes (not perfectly level), we can target the exact conditions where the floor struggles—high-speed corner rake/roll and crosswind yaw—without adding prominent external appendages.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-007
- **Teams:** Ferrari
- **Car area:** aero_floor
- **Source:** [PlanetF1](https://www.planetf1.com/features/f1-2026-bahrain-testing-analysis-red-bull-ferrari-mercedes-technical) (speculative)

**Description:** PlanetF1 describes six vortex generators added to the inboard leading edge of the vertical section of Ferrari’s deflector array, and horizontal blades between floor strakes visible in the same region on the SF-26.

**Technical mechanism:** Small vortex generators at the inboard leading edge can create controlled streamwise vortices that energize the local boundary layer and help ‘organize’ the front-floor/deflector wake into stable, high-energy structures. Combined with extra horizontal blades, Ferrari can better shape the shear layers feeding the floor edge, improving sealing (reducing lateral pressure leakage) and increasing diffuser mass flow. This is especially valuable with reduced 2026 ground-effect reliance and higher sensitivity to wheel-wake interactions.

### Why they match

Both are floor-area micro-aero additions intended to condition flow near the floor edge/deflector region to improve sealing and diffuser feeding, especially in yaw. However, the AI concept is specifically about exploiting the 'view from below' legality/obscuration with knife-like auxiliary fairings that become effective only at real rake/yaw, whereas REAL-007 describes conventional visible vortex generators and added horizontal blades on Ferrari’s deflector array without the legality/visibility-geometry trick.

> **Review note:** Key decision point: whether Ferrari’s added elements were merely standard vortex generators/blades (then only PARTIAL), or if any reporting/imagery indicates they were implemented as near-parallel/hidden-from-below auxiliary components designed to exploit the visibility definition (which would move it toward MATCH).

---

## 13. [PARTIAL] Forward-facing engine-cover ‘anti-spill’ cheeks outside the side-view normal-prohibition zone

**Cosine similarity:** 0.6278 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-006 (from `gpt-5.2_bodywork_1`)
- **Car area:** aero_bodywork
- **Risk rating:** 

**In plain English:** Add small engine-cover ‘cheeks’ high up that subtly face forward, acting like flow shields. They keep the rear bodywork flow cleaner and more stable in yaw and through aero mode changes.

**Concept:** Use the fact that the rearward-facing normal restriction only applies rearward of XR=-300 and below Z=350 to add local forward-facing ‘cheek’ surfaces (negative-X normal) above Z=350 and/or forward of XR=-300 on the engine cover shoulder. These cheeks act as anti-spill shields: they prevent high-energy external flow from spilling laterally into low-pressure pockets around cooling exits and instead guide it toward the intended path over the coke bottle and toward the rear wing. The cheeks also provide a sheltered region immediately downstream for controlled cooling efflux attachment to the body surface before mixing.

**Performance mechanism:** Shielding and guiding the outer flow reduces sensitivity to crosswind/yaw by maintaining a more stable pressure field around the engine cover shoulder, improving consistency of rear aero loading. It also reduces the chance that cooling efflux interacts unpredictably with the external stream, lowering drag variability and stabilizing balance during rear-wing mode transitions.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-027
- **Teams:** Aston Martin
- **Car area:** aero_bodywork
- **Source:** [YouTube — CHANNEL_NAME](https://www.youtube.com/watch?v=x7HE73ERnAE) (confirmed)

**Description:** Video: https://www.youtube.com/watch?v=x7HE73ERnAE — ~10:10-10:35. Speaker: 'We can also see this blade here which is there to keep the overspill from the cockpit losses closer to the center so it doesn't spill down here into the important area.'

**Technical mechanism:** A vertical/diagonal guiding blade is added near the upper bodywork to constrain and redirect turbulent, low-energy airflow spilling from the cockpit/halo region (cockpit losses). By keeping this disturbed flow closer to the car centerline, it reduces contamination of downstream surfaces where cleaner, higher-energy flow is needed for efficient downforce generation.

### Why they match

Both concepts add local bodywork features intended to prevent/limit lateral spillage of disturbed flow into a downstream-sensitive region, instead guiding it along a preferred path. However, the AI concept is specifically about forward-facing engine-cover shoulder 'cheeks' (negative-X normals) to shield cooling-exit/coke-bottle flow management, whereas the real innovation is a cockpit/halo overflow control blade keeping cockpit-loss spillage near the centerline. Same general goal (spillage control), different location and specific geometry/implementation.

> **Review note:** Check whether Aston’s blade is described/positioned as an engine-cover/shoulder anti-spill shield near cooling exits (would increase similarity). If it is strictly a cockpit-loss management vane, treat as only a broad conceptual overlap, not a specific prediction.

---

## 14. [PARTIAL] Bib-zone compliant ‘breathing lip’ to suppress kerb-induced stall hysteresis

**Cosine similarity:** 0.6245 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-004 (from `gpt-5.2_floor_1`)
- **Car area:** aero_floor
- **Risk rating:** 

**In plain English:** Build a small, intentionally flexible strip in the bib area at the front of the floor. It ‘gives’ during kerb hits to stop the floor inlet from stalling, then springs back immediately, so downforce returns faster after impacts.

**Concept:** Exploit the explicitly permitted compliant/thin-laminate sections in the bib-zone to create a controlled ‘breathing lip’ at the leading edge of the underfloor inlet (within plan view of RV-FLOOR-BIB and below Z=150, within RV-BIB-STAY). The lip is a narrow composite laminate with tailored layup that elastically deflects under rapid heave events: during a kerb strike or sudden heave, it slightly opens a local gap/relief path to prevent an abrupt pressure spike and separation; as the car settles, it returns to nominal shape. The rest of the floor remains rigid and within flexibility limits; the compliant region is localised and justified as accommodating the motion narrative from plank-ground contact.

**Performance mechanism:** Kerb events cause rapid ride-height changes that can over-accelerate the inlet flow then force sudden adverse pressure gradients, producing separation and long reattachment hysteresis. A controlled compliance ‘relief’ at the inlet reduces the peak pressure gradient and moderates instantaneous throat conditions, cutting the probability of full inlet stall and reducing recovery time after the transient. This directly targets WISH-006 and supports WISH-001 by broadening transient stall margin without needing to run a globally softer floor.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-004
- **Teams:** Audi
- **Car area:** aero_floor
- **Source:** [PlanetF1](https://www.planetf1.com/features/f1-2026-bahrain-testing-analysis-red-bull-ferrari-mercedes-technical) (speculative)

**Description:** PlanetF1’s Bahrain technical feature includes a close-up describing Audi’s ‘slotted bib design’ as seemingly made up of two sections, with an upper sitting above a lower to create slots and jagged shedding edges at the bib region (front floor/T-tray area).

**Technical mechanism:** A slotted/two-element bib can control stagnation pressure and the initial underfloor feed by shaping separation and vortex formation at the floor’s forward centerline. The slot can act as a controlled bleed path and a vortex generator, reducing sensitivity to ride height and steering angle by stabilizing the front underfloor inflow and helping set up stronger, more repeatable vortex structures that travel downstream to support floor edge sealing.

### Why they match

Both concepts target the bib-zone/front floor inlet to manage stagnation pressure and stabilize underfloor inflow, including the idea of providing a controlled relief/bleed path to reduce sensitivity to transients/ride height. However, the AI concept relies on an elastically deforming compliant laminate ('breathing lip') that changes gap under heave events, whereas the real item is a geometric two-piece/slotted bib with jagged shedding edges (a fixed aero feature). The specific implementation (compliance-driven transient response vs fixed slot/vortex shaping) is different.

> **Review note:** Check whether reports/photos suggest Audi’s two-piece slotted bib has any intentional flexibility or transient-opening behavior; if it is purely a rigid slot/jagged edge, this should stay PARTIAL rather than MATCH.

---

## 15. [PARTIAL] Bib-zone compliant ‘breathing lip’ to suppress kerb-induced stall hysteresis

**Cosine similarity:** 0.6244 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-004 (from `gpt-5.2_floor_1`)
- **Car area:** aero_floor
- **Risk rating:** 

**In plain English:** Build a small, intentionally flexible strip in the bib area at the front of the floor. It ‘gives’ during kerb hits to stop the floor inlet from stalling, then springs back immediately, so downforce returns faster after impacts.

**Concept:** Exploit the explicitly permitted compliant/thin-laminate sections in the bib-zone to create a controlled ‘breathing lip’ at the leading edge of the underfloor inlet (within plan view of RV-FLOOR-BIB and below Z=150, within RV-BIB-STAY). The lip is a narrow composite laminate with tailored layup that elastically deflects under rapid heave events: during a kerb strike or sudden heave, it slightly opens a local gap/relief path to prevent an abrupt pressure spike and separation; as the car settles, it returns to nominal shape. The rest of the floor remains rigid and within flexibility limits; the compliant region is localised and justified as accommodating the motion narrative from plank-ground contact.

**Performance mechanism:** Kerb events cause rapid ride-height changes that can over-accelerate the inlet flow then force sudden adverse pressure gradients, producing separation and long reattachment hysteresis. A controlled compliance ‘relief’ at the inlet reduces the peak pressure gradient and moderates instantaneous throat conditions, cutting the probability of full inlet stall and reducing recovery time after the transient. This directly targets WISH-006 and supports WISH-001 by broadening transient stall margin without needing to run a globally softer floor.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-005
- **Teams:** McLaren
- **Car area:** aero_floor
- **Source:** [PlanetF1](https://www.planetf1.com/features/f1-2026-bahrain-testing-analysis-red-bull-ferrari-mercedes-technical) (speculative)

**Description:** In the PlanetF1 Bahrain technical gallery, McLaren’s bib is described as featuring a stepped arrangement rather than a straight edge to change its impact on airflow.

**Technical mechanism:** A stepped bib modifies the local pressure gradient and triggers specific separation/vortex structures at the bib’s edge, which can be tuned to improve the underfloor’s robustness. The step can also help manage how the front-wheel wake and central stagnation region couple into the floor entry, improving consistency across steering lock and pitch changes.

### Why they match

Both ideas target the bib/underfloor leading-edge region to improve underfloor robustness by moderating local pressure gradients and separation behavior, particularly under pitch/heave disturbances. However, the AI concept relies on a deliberately compliant, elastically deflecting laminate “breathing lip” (a flexibility-based transient relief mechanism), while the real innovation is a purely geometric stepped bib leading edge (shape-based flow conditioning) with no compliant/moving feature described. So they align on area and intent but not on the specific implementation.

> **Review note:** Key distinction: compliance/elastic deflection vs fixed stepped geometry. If later reporting indicates McLaren’s step was also exploiting controlled flexibility in a thin bib laminate, this could move closer to MATCH; otherwise it should remain PARTIAL.

---

## 16. [PARTIAL] Cooling efflux ‘rear jet’ architecture using EC Rocket + post-trim Coanda ramps to support diffuser/wing in SLM

**Cosine similarity:** 0.6201 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-009 (from `gpt-5.2_rear_wing_1`)
- **Car area:** cooling
- **Risk rating:** 

**In plain English:** Move and shape the cooling exits so the hot air leaves as a controlled rearward jet that helps the diffuser and rear wing work better, especially when the wing switches to low-drag mode. You get the cooling you need with less drag and a more stable rear end.

**Concept:** Radically re-architect rear cooling exits so a significant fraction of cooling mass flow exits through the Engine Cover Rocket apertures as a coherent, high-momentum rearward jet aimed into the pylon/beam-wing/diffuser-exit region. Use the allowed Tail-to-Upper-bodywork and Rear-Wing-to-Tail trimming + fillets to sculpt fixed Coanda ramps that turn and spread this jet into the exact region that tends to lose extraction when the rear wing switches to Straight-Line Mode.

**Performance mechanism:** In Straight-Line Mode the rear wing load reduces, often weakening rear-end flow structures and reducing diffuser pumping, which can destabilize the car and reduce the usable drag reduction window. A directed cooling jet can add momentum to the wake region and help maintain diffuser exit pressure recovery / extraction consistency across modes. If the same heat rejection is achieved with smaller inlets (because the exit is better ‘pulled’), overall cooling drag drops while rear aero stability improves—especially valuable in traffic where cooling and rear aero are both stressed.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-012
- **Teams:** Ferrari
- **Car area:** aero_bodywork
- **Source:** [YouTube — (channel name not provided in transcript)](https://www.youtube.com/watch?v=hs7PcFX-Tmw) (speculative)

**Description:** Video: https://www.youtube.com/watch?v=hs7PcFX-Tmw — ~06:10. Speaker notes a plate behind Ferrari’s exhaust tailpipe that appears to pull breather vapor plume upward, suggesting an aero effect; also described as difficult to copy because it relates to differential position in Ferrari’s gearbox casing.

**Technical mechanism:** A structural/aero plate placed aft of the exhaust can act as a flow-conditioning surface that alters local pressure/velocity fields, encouraging an upward-directed stream (observed via breather vapor) and potentially improving rear-end aero performance (e.g., energizing/redirecting flow into a desired path). Its feasibility/geometry is constrained by gearbox casing architecture (notably differential location), making it packaging-dependent.

### Why they match

Both ideas involve manipulating rear-end efflux/jetting (from exhaust/breather/cooling-related outflow) with a downstream shaping surface to intentionally redirect/energize flow in the rear wing/diffuser region for aero benefit. However, the AI concept is specifically about re-architecting cooling exits into a coherent rearward cooling jet and using Coanda ramps tied to tail/wing trimming to maintain diffuser performance in Straight-Line Mode, while the real innovation is a Ferrari plate behind the exhaust that seems to pull a vapor plume upward and is constrained by gearbox/differential packaging. The flow source, direction, and operating objective are not the same in a specific, one-to-one way.

> **Review note:** Check whether Ferrari’s plate is interacting with cooling/breather flow in a way that effectively creates a directed ‘rear jet’ into the beam-wing/diffuser exit region (not just lifting an exhaust/breather plume upward). If evidence shows it’s explicitly used to sustain diffuser extraction during low-load/SLM conditions via a shaped efflux stream, upgrade toward MATCH; otherwise keep as PARTIAL.

---

## 17. [PARTIAL] Double-skin forward floor plenum with post-aperture bleed to stabilise tunnel inlet

**Cosine similarity:** 0.6143 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-001 (from `gpt-5.2_floor_1`)
- **Car area:** aero_floor
- **Risk rating:** 

**In plain English:** Build a hollow, double-layer section inside the front floor and connect it to the outside only through the allowed apertures. That hidden volume smooths out pressure spikes and distortions, helping the floor keep working over bumps, yaw and dirty air instead of snapping into stall.

**Concept:** Create a double-skin structure in the forward Main Floor/Floor Bib region: an external legal floor surface and an internal “plenum skin” separated by a thin cavity. Pre-aperture, the cavity is sealed and every surface remains visible from either above or below as required; after Final Assembly definition, apply one (or more) C3.16 apertures to connect the plenum to either (a) the upper floor surface region or (b) a controlled inlet region, forming a tuned bleed/equalisation circuit. The circuit includes a long, shallow internal channel (high hydraulic resistance) and a local diffuser-like expansion pocket so the bleed acts like a pneumatic low-pass filter against inlet total-pressure distortion and transient ride-height events. The external geometry remains within RV-FLOOR volumes and section-count limits; the performance comes from the internal pressure management that conditions the tunnel entry pressure field.

**Performance mechanism:** Underfloor stall is often triggered by abrupt inlet pressure loss (dirty air) or transient over-expansion/pressure spikes (kerb heave/pitch). A small, resistive bleed from the forward low-pressure region into a controlled plenum dampens these pressure excursions: it reduces peak suction spikes at the leading part of the tunnel (lowering separation tendency), while maintaining average mass flow by keeping the inlet pressure distribution more uniform across yaw/ride height. The cavity volume + channel resistance acts like a Helmholtz/RC damper for pressure fluctuations, improving reattachment hysteresis and widening the stable operating window. Net effect targets WISH-001/005/006: reduced dCL/dh and less downforce loss in unsteady inflow, with a small peak-load trade for much higher lap-average usable floor load.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-023
- **Teams:** Audi
- **Car area:** aero_floor
- **Source:** [YouTube — CHANNEL_NAME](https://www.youtube.com/watch?v=x7HE73ERnAE) (confirmed)

**Description:** Video: https://www.youtube.com/watch?v=x7HE73ERnAE — ~00:20-01:00. Speaker highlights 'slots in their tea tray' used to 'get more air underneath the car' as part of Audi’s concept.

**Technical mechanism:** Audi has cut slots/openings into the forward underbody ‘tea tray’ area so that additional mass flow can pass downward into the floor inlet region. This increases the amount of air available to the floor/venturi system, strengthening underfloor suction and downforce potential compared with a more sealed or less-permeable forward floor approach.

### Why they match

Both concepts involve adding apertures/slots in the forward floor/T-tray area to deliberately manage airflow/pressure feeding the floor inlet region. However, the AI concept is specifically about an internal double-skin plenum and a resistive bleed/low-pass (Helmholtz/RC) pressure-damping circuit to stabilize tunnel inlet pressure, whereas the real innovation described is straightforward slots to pass more mass flow under the car to increase underfloor feeding/downforce. Same area and broad idea of using openings to influence underfloor inlet conditions, but different primary mechanism and intent.

> **Review note:** Check the video/technical details for Audi: if the 'T-tray slots' connect into a covered cavity/plenum or are shaped/channeled to act as a controlled bleed/equalisation feature (not just open-through slots), this could move toward MATCH. As described in the list, it sounds like simple extra feeding mass flow, so PARTIAL is safer.

---

## 18. [PARTIAL] PU breather orifice integrated into rear cooling efflux mixing zone (thermal + flowfield management)

**Cosine similarity:** 0.6117 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-013 (from `gpt-5.2_cooling_1`)
- **Car area:** cooling
- **Risk rating:** 

**In plain English:** We place the mandatory engine breather outlet where it’s immediately carried away by the car’s main cooling exhaust stream. That reduces contamination on bodywork and keeps rear airflow more consistent over long runs.

**Concept:** Place the single mandated PU breather orifice within a controlled mixing pocket near the engine cover rear, positioned to inject into the cooling efflux stream (e.g., into the EC Rocket duct just upstream of the exit lip). The orifice is surrounded by a small shroud that prevents oil mist deposition on hot bodywork and encourages rapid mixing into the main efflux. This is not a second cooling outlet; it’s a placement choice for the mandatory vent to reduce contamination and to use the existing high-momentum cooling jet as a carrier.

**Performance mechanism:** Breather discharge (often warm and carrying mist) can contaminate surfaces and slightly disturb local flow if dumped into sensitive external regions. Mixing it into a controlled high-momentum cooling efflux reduces the chance of deposits on aerodynamic surfaces and keeps the local rear-body pressure field more repeatable. The performance gain is mainly robustness/consistency (less drift over a stint) rather than peak downforce.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-012
- **Teams:** Ferrari
- **Car area:** aero_bodywork
- **Source:** [YouTube — (channel name not provided in transcript)](https://www.youtube.com/watch?v=hs7PcFX-Tmw) (speculative)

**Description:** Video: https://www.youtube.com/watch?v=hs7PcFX-Tmw — ~06:10. Speaker notes a plate behind Ferrari’s exhaust tailpipe that appears to pull breather vapor plume upward, suggesting an aero effect; also described as difficult to copy because it relates to differential position in Ferrari’s gearbox casing.

**Technical mechanism:** A structural/aero plate placed aft of the exhaust can act as a flow-conditioning surface that alters local pressure/velocity fields, encouraging an upward-directed stream (observed via breather vapor) and potentially improving rear-end aero performance (e.g., energizing/redirecting flow into a desired path). Its feasibility/geometry is constrained by gearbox casing architecture (notably differential location), making it packaging-dependent.

### Why they match

Both involve managing/leveraging the PU breather discharge plume in the rear of the car to reduce unwanted effects and/or influence the local flowfield. The AI concept proposes placing the mandated breather outlet within the cooling efflux mixing zone via a shrouded pocket, mainly for robustness/consistency. REAL-012 instead describes a Ferrari plate behind the exhaust that appears to pull the breather vapor plume upward, implying an aero-flow-conditioning surface tied to gearbox/differential packaging. They align on the theme (breather plume control as part of rear flow management) but differ in the specific implementation (orifice placement into cooling jet vs an external plate shaping the plume).

> **Review note:** Key distinction: AI is about relocating/integrating the breather orifice into cooling efflux (a packaging/ducting choice with a shroud), while Ferrari’s innovation is a downstream plate behind the exhaust that manipulates the plume. If Ferrari’s plate is actually part of a system that routes the breather outlet into a specific mixing zone, it could be closer to MATCH; otherwise it remains only directionally similar.

---

## 19. [PARTIAL] Front Floor Auxiliary aperture used as a legal inlet to a sealed ‘floor-edge pressure fence’ duct

**Cosine similarity:** 0.6036 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-006 (from `gpt-5.2_floor_1`)
- **Car area:** aero_floor
- **Risk rating:** 

**In plain English:** Use the permitted floor auxiliary opening as a deliberate inlet to a hidden duct inside the floor. That duct feeds a pressure ‘fence’ near the floor edge, helping the floor keep its mass flow and downforce in yaw and dirty air.

**Concept:** Use the C3.16.8 Floor Auxiliary aperture (above Z=100, forward of XF=950, front-influx) as a controlled inlet feeding an internal duct that runs along the forward Floor Board Brace / forward chassis junction and then discharges (internally) into a distributed slot cavity near the inboard side of the floor edge architecture. The duct remains within floor bodywork volumes and is sealed except for the defined aperture; it is designed so net flux is unequivocally front-to-rear into the car (front influx). The internal discharge creates a pressure fence effect: raising static pressure on the inboard side of the edge region to reduce lateral leakage into the tunnels in yaw/dirty air, without needing a fragile external sealing feature.

**Performance mechanism:** Yaw and dirty air increase cross-flow and promote lateral leakage under the floor, reducing mass flow and downforce (WISH-002/005). A small, controlled internal supply of higher-energy air to a fence cavity can oppose cross-flow and keep the effective inlet distribution more uniform, increasing yaw-resilient floor load. Because the duct is internal and fed by a legal aperture, the effect is robust to turbulence (it adds energy where the floor is most vulnerable) and can be tuned via duct resistance for different circuits.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-023
- **Teams:** Audi
- **Car area:** aero_floor
- **Source:** [YouTube — CHANNEL_NAME](https://www.youtube.com/watch?v=x7HE73ERnAE) (confirmed)

**Description:** Video: https://www.youtube.com/watch?v=x7HE73ERnAE — ~00:20-01:00. Speaker highlights 'slots in their tea tray' used to 'get more air underneath the car' as part of Audi’s concept.

**Technical mechanism:** Audi has cut slots/openings into the forward underbody ‘tea tray’ area so that additional mass flow can pass downward into the floor inlet region. This increases the amount of air available to the floor/venturi system, strengthening underfloor suction and downforce potential compared with a more sealed or less-permeable forward floor approach.

### Why they match

Both concepts involve adding a deliberate inlet/opening in the forward underbody (T-tray / forward floor auxiliary aperture region) to route additional airflow into underfloor volumes rather than relying purely on external flow over the floor edge. However, the AI concept is specifically about using a legal auxiliary aperture to feed a sealed internal duct that discharges near the inboard floor edge as a 'pressure fence' to resist yaw-induced lateral leakage, whereas the Audi item describes slots primarily to get more air underneath and increase underfloor mass flow for stronger venturi suction, not an internal edge-fence ducting/sealing strategy.

> **Review note:** Check whether Audi’s T-tray slots were merely increasing general underfloor feed (more mass flow to tunnels) or if they were ducted/targeted to a specific internal cavity near the floor edge to manage crossflow/leakage in yaw. A targeted edge-pressure-fence implementation would move this toward MATCH; otherwise it remains only a directional similarity.

---

## 20. [PARTIAL] Altitude-ready stacked intercooler with passive two-path bypass (low Δp / high effectiveness modes)

**Cosine similarity:** 0.6036 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-005 (from `gpt-5.2_cooling_1`)
- **Car area:** cooling
- **Risk rating:** 

**In plain English:** We give the intercooler two hardware paths: one very low restriction for normal conditions and one that cools much harder when the turbo is working hardest. That keeps power consistent across hot and high-altitude races without oversized inlets and drag everywhere else.

**Concept:** Implement a stacked charge-air cooling module with two parallel flow paths from compressor outlet to plenum: (A) a low-restriction path through a single-pass core sized for typical tracks; (B) a high-effectiveness path through a denser, multi-pass core (or two small cores in series) engaged via passive pressure-actuated check-valves (cracking pressure tuned) so that at high compressor pressure ratios/temperatures the flow proportion increases through path B. Both paths are fixed hardware, no driver actuation. Place the high-effectiveness core high in the sidepod/engine cover trunk to shorten ducting to EC louvres/rocket exits.

**Performance mechanism:** At altitude/hot ambient, compressor discharge temperatures rise and knock margin tightens; routing more flow through the high-effectiveness path reduces charge temperature (10–20°C target) without committing to the pressure drop penalty on normal tracks. Lower charge temperature improves charge density and combustion robustness, allowing more aggressive ignition/lean strategies within safe limits and reducing turbine temperature stress. On cool tracks, most flow stays in the low-Δp path to maximize qualifying power and reduce pumping losses.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-009
- **Teams:** Red Bull
- **Car area:** cooling
- **Source:** [PlanetF1](https://www.planetf1.com/features/f1-2026-bahrain-testing-analysis-red-bull-ferrari-mercedes-technical) (speculative)

**Description:** PlanetF1’s Bahrain technical article includes an under-cover photo note stating Red Bull uses an air-to-air cooler arrangement mounted in a saddle position above the power unit.

**Technical mechanism:** A saddle-mounted air-to-air cooler can shorten charge-air ducting, reduce system volume (improving transient response), and potentially improve mass distribution/packaging relative to sidepod-located intercoolers. It also allows different sidepod inlet/outlet sizing and can reduce sidepod blockage, benefiting rear-bodywork flow. The trade is higher thermal load concentration under the engine cover and potentially stricter cooling-exit management.

### Why they match

Both describe charge-air cooling (air-to-air intercooler) packaged high/above the power unit/under the engine cover to shorten ducting and manage cooling exits. However, the AI concept’s defining novelty is a dual parallel-path intercooler with passive pressure-actuated check-valves to vary flow between low-Δp and high-effectiveness cores, which is not mentioned in the real innovation. The real item is primarily about the ‘saddle’ packaging location rather than a two-path/bypass mechanism.

> **Review note:** Check whether Red Bull’s saddle cooler also incorporates any internal bypass/dual-core or pressure-activated flow-splitting features. If it’s purely a packaging change, this should remain PARTIAL (shared packaging direction only), not MATCH.

---

## 21. [PARTIAL] Forward-facing engine-cover ‘anti-spill’ cheeks outside the side-view normal-prohibition zone

**Cosine similarity:** 0.6020 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-006 (from `gpt-5.2_bodywork_1`)
- **Car area:** aero_bodywork
- **Risk rating:** 

**In plain English:** Add small engine-cover ‘cheeks’ high up that subtly face forward, acting like flow shields. They keep the rear bodywork flow cleaner and more stable in yaw and through aero mode changes.

**Concept:** Use the fact that the rearward-facing normal restriction only applies rearward of XR=-300 and below Z=350 to add local forward-facing ‘cheek’ surfaces (negative-X normal) above Z=350 and/or forward of XR=-300 on the engine cover shoulder. These cheeks act as anti-spill shields: they prevent high-energy external flow from spilling laterally into low-pressure pockets around cooling exits and instead guide it toward the intended path over the coke bottle and toward the rear wing. The cheeks also provide a sheltered region immediately downstream for controlled cooling efflux attachment to the body surface before mixing.

**Performance mechanism:** Shielding and guiding the outer flow reduces sensitivity to crosswind/yaw by maintaining a more stable pressure field around the engine cover shoulder, improving consistency of rear aero loading. It also reduces the chance that cooling efflux interacts unpredictably with the external stream, lowering drag variability and stabilizing balance during rear-wing mode transitions.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-038
- **Teams:** Williams
- **Car area:** aero_bodywork
- **Source:** [YouTube — (channel name not provided in transcript)](https://www.youtube.com/watch?v=uwjSzkFSumc) (confirmed)

**Description:** Bodywork flow-control detail (~5:55–6:15). Speaker describes a small vane at the side intended to stop 'cockpit losses' spilling down into the downwashing area, keeping them higher and guiding flow under the rear wing to the back of the car.

**Technical mechanism:** A side vane acts as a flow fence/guide to control separated/low-energy cockpit-edge flow (“losses”), preventing it from dropping into the sidepod downwash stream where it would contaminate it. Instead it keeps the disturbed flow on a controlled path toward the rear so it exits without interfering with critical aero surfaces.

### Why they match

Both concepts describe adding a local bodywork flow-control feature that acts like a fence/shield to prevent low-energy/disturbed flow from spilling laterally/down into a more critical stream, and instead guides it along a controlled path toward the rear of the car. However, the AI concept is specifically about forward-facing (negative-X normal) 'cheek' surfaces on the engine-cover shoulder used to manage cooling-exit/outer-flow interaction, whereas REAL-038 is a small cockpit-side vane managing cockpit-edge losses and keeping them out of the downwash region. Same general goal (anti-spill guidance), different location and specific implementation.

> **Review note:** Key question: is Williams' vane effectively an engine-cover/shoulder anti-spill cheek (geometry/orientation similar to a forward-facing surface), or is it clearly a cockpit-edge flow fence? If the latter, keep as PARTIAL/NO_MATCH; only upgrade to MATCH if the real part is also a forward-facing cheek/shield solving cooling-exit spill in the same area.

---

## 22. [PARTIAL] Final drive axis ‘anchor’ optimisation to bias downstream tail/RIS outlet legality placement

**Cosine similarity:** 0.6009 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-008 (from `gpt-5.2_transmission_1`)
- **Car area:** transmission
- **Risk rating:** 

**In plain English:** Place the final drive slightly differently within the allowed window so some rear bodywork reference points shift with it. That can let us position required rear openings in a more aerodynamically favourable spot for lower drag.

**Concept:** Choose the final drive axis position deliberately within the permitted XR and Z window (and within the fore-aft relationship to the forward-most gear face) to shift the XDIF coordinate system. Then design the tail/RIS outlet and surrounding tail bodywork to take advantage of the resulting reference placement, targeting improved interaction between the mandated outlet location and rear wing/beam-wing environment. The physical change is the gearbox/diff packaging that sets final drive axis and the consequent tail outlet geometry integration.

**Performance mechanism:** Small shifts in the coordinate anchor can change where mandated apertures/outlets and tail features land relative to the rear wing structures and local pressure field. If the efflux outlet can be located in a slightly more favourable pressure region, cooling flow can be achieved with less penalty (or with better targeting), reducing drag and improving rear-end aero consistency. The effect is modest but can compound with packaging and cooling choices.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-019
- **Teams:** Ferrari
- **Car area:** aero_bodywork
- **Source:** [YouTube — (channel name not provided in transcript)](https://www.youtube.com/watch?v=E8j2jc4ezus) (confirmed)

**Description:** From the YouTube video (URL provided), ~5:30–10:30. The speaker explains Ferrari is intentionally positioning the differential as far rearward as possible to change the allowed rear ‘tail’ reference volume, creating a narrow region of legal bodywork behind/around the tailpipe. Ferrari uses this to run a diffuser extension/winglet with a slot gap that partially obstructs the exhaust outlet, and suggests the rules could even allow up to three sections below a certain height.

**Technical mechanism:** By moving the differential rearward within the permitted longitudinal window, Ferrari shifts the geometric ‘reference volume tail’ used to define where rear bodywork may exist. This unlocks a limited-width bodywork zone behind the exhaust tailpipe that normally would not be available. Ferrari then places a diffuser extension/winglet with a slot gap in this newly-available region, positioned so exhaust flow interacts with (and helps energize) the local flowfield over/through the element. The intent is to use persistent exhaust blowing to support diffuser effectiveness and rear aerodynamic loading (and/or allow a more aggressive rear wing) by increasing local flow energy and managing upwash/downwash interaction at the rear.

### Why they match

Both concepts involve deliberately repositioning transmission/differential hardware within a permitted regs window to shift a rear reference/legality volume and thereby change what rear tail/outlet-adjacent bodywork is possible and how it interacts with the local pressure/aero environment. However, the AI concept frames it mainly as optimizing mandated outlet placement and cooling/drag via coordinate-anchor shifts, whereas REAL-019 is specifically about enabling a narrow legal bodywork zone behind/around the tailpipe to add a diffuser extension/winglet with a slot gap that interacts with exhaust blowing. Same general lever (diff/final drive placement affects legal rear volume), but different specific implementation and aerodynamic device.

> **Review note:** Key question: does the AI's 'tail/RIS outlet legality placement' correspond to the same regulatory tail reference volume shift described for Ferrari (rearward differential to unlock bodywork behind the tailpipe)? If yes, it may be closer to MATCH, but the AI does not explicitly predict the diffuser/winglet/slot-gap exhaust-blowing element, so PARTIAL is safer.

---

## 23. [PARTIAL] Distributed, high-mounted split charge-air cooling (multi-core + short cold-side) to enable slim sidepods

**Cosine similarity:** 0.5957 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-004 (from `gpt-5.2_powertrain_1`)
- **Car area:** cooling
- **Risk rating:** 

**In plain English:** Split the intercooler into several smaller cores placed where the airflow and packaging are best, then keep the plumbing short. You get colder charge air with less pressure loss, and the sidepods can be tighter.

**Concept:** Adopt a radical charge-air cooling architecture: two or three smaller charge-air cooler cores placed high and central (e.g., one in the roll-hoop/upper sidepod shoulder region, one inboard above the gearbox line), plumbed in parallel on the cold side with a very short outlet run to the intake collectors. Use a ‘pressure-led’ duct system: a single mandated intake inlet plane feeds an internal plenum that splits into multiple cooler ducts, then recombines into a controlled engine-cover exit. Keep it air-to-air (or liquid-to-air with a secondary loop) without any latent heat tricks.

**Performance mechanism:** Shorter, straighter cold-side plumbing reduces system volume and pressure drop, improving boost response (WISH-001) and compressor operating margin (WISH-006). Multiple cores in parallel can reduce ΔP for the same heat rejection, supporting higher knock margin and lean/advanced spark operation (WISH-002) while enabling smaller external inlets and a narrower coke-bottle body (WISH-012). Net: more consistent power in traffic/hot races and less aero penalty for cooling.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-009
- **Teams:** Red Bull
- **Car area:** cooling
- **Source:** [PlanetF1](https://www.planetf1.com/features/f1-2026-bahrain-testing-analysis-red-bull-ferrari-mercedes-technical) (speculative)

**Description:** PlanetF1’s Bahrain technical article includes an under-cover photo note stating Red Bull uses an air-to-air cooler arrangement mounted in a saddle position above the power unit.

**Technical mechanism:** A saddle-mounted air-to-air cooler can shorten charge-air ducting, reduce system volume (improving transient response), and potentially improve mass distribution/packaging relative to sidepod-located intercoolers. It also allows different sidepod inlet/outlet sizing and can reduce sidepod blockage, benefiting rear-bodywork flow. The trade is higher thermal load concentration under the engine cover and potentially stricter cooling-exit management.

### Why they match

Both describe moving the charge-air (intercooler) hardware up high/central (above the PU) to shorten charge-air ducting and free up sidepod volume for a slimmer body. However, the AI concept is specifically a distributed multi-core (2–3) parallel cooler architecture with a plenum that splits/recombines, whereas REAL-009 only reports a single “saddle” air-to-air cooler mounted above the power unit without the multi-core/parallel plumbing detail.

> **Review note:** Key check: whether Red Bull’s ‘saddle’ arrangement is actually multiple smaller cores/paths (or a split core) fed from a plenum and recombining, versus simply one cooler mounted above the PU. If it’s genuinely multi-core/parallel, upgrade to MATCH; if not, PARTIAL stands.

---

## 24. [PARTIAL] Ultra-short charge-air path with low/central intercooler fed from rotated sidepod inlet RV

**Cosine similarity:** 0.5927 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-002 (from `gpt-5.2_bodywork_1`)
- **Car area:** powertrain
- **Risk rating:** 

**In plain English:** Move the intercooler to a low, central position and make the pipes much shorter. The engine responds faster out of slow corners and power stays more consistent in hot or high-altitude conditions.

**Concept:** Repackage the compressor outlet and intercooler so the charge-air cooler core sits low and near the car’s CoG (at the forward end of the sidepod / around the survival cell flank), with very short compressor-to-core and core-to-plenum pipes. Use the extreme rotation freedoms of the sidepod inlet aperture RV to create an inlet that ‘faces’ the best local stagnation region for the intercooler duct (not necessarily a conventional forward-facing mouth). Internally, route a near-straight, large-radius duct from the inlet to a compact, thick intercooler core; exhaust the intercooler air through a dedicated internal chimney toward engine-cover exits to avoid contaminating the coke bottle outer flow.

**Performance mechanism:** Shorter duct length and lower internal volume reduces boost filling time and improves transient torque delivery (especially important without MGU-H), improving corner-exit acceleration and drivability. A low/central core improves mass distribution and reduces rear packaging bulk, allowing tighter rear bodywork taper. Better charge cooling at altitude/hot races stabilizes knock margin and reduces power fade, while the controlled exit prevents hot air from degrading rear aero.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-009
- **Teams:** Red Bull
- **Car area:** cooling
- **Source:** [PlanetF1](https://www.planetf1.com/features/f1-2026-bahrain-testing-analysis-red-bull-ferrari-mercedes-technical) (speculative)

**Description:** PlanetF1’s Bahrain technical article includes an under-cover photo note stating Red Bull uses an air-to-air cooler arrangement mounted in a saddle position above the power unit.

**Technical mechanism:** A saddle-mounted air-to-air cooler can shorten charge-air ducting, reduce system volume (improving transient response), and potentially improve mass distribution/packaging relative to sidepod-located intercoolers. It also allows different sidepod inlet/outlet sizing and can reduce sidepod blockage, benefiting rear-bodywork flow. The trade is higher thermal load concentration under the engine cover and potentially stricter cooling-exit management.

### Why they match

Both concepts target reduced charge-air duct length/volume to improve transient response (notably without MGU-H) via unconventional intercooler packaging. However, the AI concept specifies a low/central intercooler near the survival cell/sidepod forward area with a rotated sidepod inlet feeding it and a dedicated internal chimney exit, whereas the real innovation is a saddle-mounted air-to-air cooler above the power unit. Same objective and general idea (packaging to shorten ducting), but different physical location and inlet/exit concept.

> **Review note:** Key decision point: whether REAL-009’s ‘saddle’ cooler is actually part of a similarly short, centrally located charge-air path (as the AI describes) or is materially distinct (above-PU vs low/forward sidepod). If Red Bull’s saddle cooler also uses a special inlet/duct/chimney management, similarity could increase; with current wording it’s only directionally similar.

---

## 25. [PARTIAL] Mirror rear-stay as a legal micro-fence to protect sidepod inlet capture stream

**Cosine similarity:** 0.5882 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-008 (from `gpt-5.2_bodywork_1`)
- **Car area:** aero_bodywork
- **Risk rating:** 

**In plain English:** Turn the required mirror stay into a tiny flow divider that keeps messy air away from the sidepod inlet. Cooling becomes more efficient and the rear of the car is more consistent in dirty air.

**Concept:** Shape the Mirror Rear Stay (within its tight X-plane dimensions) as a thin, cambered fence aligned with the local flow approaching the sidepod inlet/shoulder. Because it must intersect the Sidepod, it can be positioned to ‘split’ the oncoming flow: keeping mirror/cockpit-side disturbed flow from being ingested by the sidepod inlet, while feeding cleaner streamlines to the inlet lip and undercut. The mirror body itself incorporates the mandatory lateral safety light coincident surface, subtly canted via the ±5° Z-rotation allowance to pre-condition the approach flow into the stay/fence.

**Performance mechanism:** Reducing inlet distortion improves cooling pressure recovery and reduces the need for larger inlets, cutting drag. Cleaner inlet approach flow also reduces unsteady separation around the inlet lip in yaw, stabilizing both cooling and sidepod shoulder pressures—helping rear aero stability and tyre degradation in traffic.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-038
- **Teams:** Williams
- **Car area:** aero_bodywork
- **Source:** [YouTube — (channel name not provided in transcript)](https://www.youtube.com/watch?v=uwjSzkFSumc) (confirmed)

**Description:** Bodywork flow-control detail (~5:55–6:15). Speaker describes a small vane at the side intended to stop 'cockpit losses' spilling down into the downwashing area, keeping them higher and guiding flow under the rear wing to the back of the car.

**Technical mechanism:** A side vane acts as a flow fence/guide to control separated/low-energy cockpit-edge flow (“losses”), preventing it from dropping into the sidepod downwash stream where it would contaminate it. Instead it keeps the disturbed flow on a controlled path toward the rear so it exits without interfering with critical aero surfaces.

### Why they match

Both concepts use a small bodywork element acting as a fence/vane to manage disturbed cockpit-side flow so it doesn’t contaminate a critical downstream flow region. The AI concept specifically proposes shaping the mirror rear stay as the fence to protect sidepod inlet capture flow (cooling/shoulder region), whereas REAL-038 describes a dedicated cockpit-side vane to keep “cockpit losses” from spilling into the downwash region and instead guide them rearward under/around the rear wing. Similar flow-control intent and mechanism (fencing/redirecting low-energy cockpit flow), but different component (mirror stay vs vane) and target region (sidepod inlet vs rear downwash/exit path).

> **Review note:** Key decision point: whether Williams’ vane is actually implemented using/near the mirror stay area (or interacts with sidepod inlet approach flow). If it’s a separate vane aimed at rear downwash management, it’s only directionally similar, not the same specific innovation.

---

## 26. [PARTIAL] Front Floor Auxiliary aperture used as a legal inlet to a sealed ‘floor-edge pressure fence’ duct

**Cosine similarity:** 0.5813 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-006 (from `gpt-5.2_floor_1`)
- **Car area:** aero_floor
- **Risk rating:** 

**In plain English:** Use the permitted floor auxiliary opening as a deliberate inlet to a hidden duct inside the floor. That duct feeds a pressure ‘fence’ near the floor edge, helping the floor keep its mass flow and downforce in yaw and dirty air.

**Concept:** Use the C3.16.8 Floor Auxiliary aperture (above Z=100, forward of XF=950, front-influx) as a controlled inlet feeding an internal duct that runs along the forward Floor Board Brace / forward chassis junction and then discharges (internally) into a distributed slot cavity near the inboard side of the floor edge architecture. The duct remains within floor bodywork volumes and is sealed except for the defined aperture; it is designed so net flux is unequivocally front-to-rear into the car (front influx). The internal discharge creates a pressure fence effect: raising static pressure on the inboard side of the edge region to reduce lateral leakage into the tunnels in yaw/dirty air, without needing a fragile external sealing feature.

**Performance mechanism:** Yaw and dirty air increase cross-flow and promote lateral leakage under the floor, reducing mass flow and downforce (WISH-002/005). A small, controlled internal supply of higher-energy air to a fence cavity can oppose cross-flow and keep the effective inlet distribution more uniform, increasing yaw-resilient floor load. Because the duct is internal and fed by a legal aperture, the effect is robust to turbulence (it adds energy where the floor is most vulnerable) and can be tuned via duct resistance for different circuits.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-016
- **Teams:** Williams
- **Car area:** aero_floor
- **Source:** [YouTube — (channel name not provided in transcript)](https://www.youtube.com/watch?v=hs7PcFX-Tmw) (speculative)

**Description:** Video: https://www.youtube.com/watch?v=hs7PcFX-Tmw — ~10:10. Speaker says Williams uniquely used a rules freedom area at the front of the floor (former bargeboard zone) to add a large 'monolith/sticky-upy bit' on the inner edge of the plate.

**Technical mechanism:** A tall protrusion in the front-floor furniture region can be used to redirect and structure incoming airflow, generating controlled vortical flow and/or creating a pressure barrier to better manage how air feeds under the floor and along its edges. Exploiting allowed volume in this region provides an additional aerodynamic control surface without changing mandated wing geometries.

### Why they match

Both concepts target the same front-floor freedom zone (former bargeboard area) and aim to create a pressure/vorticity barrier that improves floor-edge/tunnel feeding and yaw robustness. However, the AI concept is specifically an internal duct fed by a legal auxiliary aperture to pressurize a sealed floor-edge cavity (“pressure fence”), whereas the real innovation described is an external geometric protrusion/monolith used to redirect/structure flow. Same aerodynamic goal/region, different implementation (ducted internal pressurization vs external monolithic furniture).

> **Review note:** Check whether Williams’ ‘monolith’ is purely an external flow-redirecting feature or if it actually incorporates an internal duct/slot/cavity fed from a defined inlet. If any evidence of internal blowing/pressurization exists, this could move toward MATCH; if it’s just a solid protrusion, PARTIAL is appropriate.

---

## 27. [PARTIAL] Floor Winglet as a circuit-tunable diffuser ‘pre-swirler’ using ±5° / ±10mm Z freedoms

**Cosine similarity:** 0.5804 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-008 (from `gpt-5.2_floor_1`)
- **Car area:** aero_floor
- **Risk rating:** 

**In plain English:** The rules let the floor winglet be rotated and moved up/down by a defined amount. Use that to make it a real setup tool: one position for maximum stability and diffuser feed, another for low drag and cleaner mode transitions.

**Concept:** Exploit the explicit Floor Winglet post-definition adjustments to make the winglet a true diffuser-feed tuning device. Develop two winglet ‘operating points’ within the allowed ±5° rotation and ±10mm Z translation: (A) a higher-incidence, slightly lower-Z setting that adds turning/energisation to the flow approaching the diffuser in Corner Mode stability trims; (B) a lower-incidence, higher-Z setting that reduces drag and prevents overloading/interaction during Straight-Line Mode or low-drag circuits. Use trimming below TRIM-SURFACE to tailor the winglet’s effective trailing edge and gap to adjacent floor surfaces so that the same physical part can be set to different behaviours without changing bodywork shape outside the permitted operations.

**Performance mechanism:** Rear ride-height sensitivity and aero-mode transitions can induce a ‘double stall’ where rear wing pressure field change also collapses diffuser extraction (WISH-007), and diffuser stability can depend strongly on upstream incidence/turning. A tunable winglet provides a legal geometric way to tune diffuser feed and local pressure field coupling for different tracks and for active aero transition robustness, aiming to keep diffuser mass flow stable while controlling drag. It also supports WISH-004 by providing a setup lever to shift rear floor load without big total CL loss.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-002
- **Teams:** Ferrari, McLaren, Mercedes, Red Bull, Racing Bulls
- **Car area:** aero_floor
- **Source:** [PlanetF1](https://www.planetf1.com/features/f1-2026-bahrain-testing-analysis-red-bull-ferrari-mercedes-technical) (speculative)

**Description:** PlanetF1’s technical photo deep-dive highlights multiple teams using add-on diffuser ‘extensions’ beside the rear crash structure and small winglets mounted near/above the crash structure, described as helping work the diffuser’s central section more effectively. The article explicitly calls out McLaren and Ferrari, and shows similar treatment on Mercedes/Red Bull imagery as part of the rear-end concepts discussion.

**Technical mechanism:** These small rear-end appendages condition the flow feeding the diffuser exit and beam-wing/diffuser interaction region. By generating local streamwise vorticity and/or accelerating flow inboard of the rear wheel wake, they can help maintain diffuser attachment, improve pressure recovery at the diffuser exit, and reduce sensitivity to yaw/ride-height changes. Net effect: more stable underbody load and better load consistency across Corner vs Straight active-aero states.

### Why they match

Both concepts target conditioning the flow into/around the diffuser exit region using small winglet-like appendages to improve diffuser stability and reduce sensitivity across corner/straight aero states. However, the AI concept is specifically about a circuit-tunable floor winglet using allowed ±5° rotation and ±10mm Z translation (a setup/adjustment mechanism), whereas REAL-002 describes added diffuser extensions and fixed winglets near/above the rear crash structure without mentioning tunable operating points or using those specific adjustment freedoms.

> **Review note:** Key question: did any team actually use the 2026 floor-winglet adjustment freedoms (angle/Z) as a deliberate two-state diffuser pre-swirler/tuning device? If REAL-002 hardware is fixed add-ons near the crash structure rather than an adjustable floor winglet, it should remain PARTIAL rather than MATCH.

---

## 28. [PARTIAL] Modular event-specific sidepod skins over a fixed internal cooling spine (architecture rethink)

**Cosine similarity:** 0.5697 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-011 (from `gpt-5.2_bodywork_1`)
- **Car area:** aero_bodywork
- **Risk rating:** 

**In plain English:** Build the cooling hardware as a fixed module and swap the outside sidepod/engine cover ‘skins’ for different tracks. You keep reliable temperatures while chasing lower drag or more stability depending on the circuit.

**Concept:** Architect the sidepod/engine cover as: (A) a fixed internal ‘cooling spine’ module (cores, plenum, ducting, drains, thermal shielding) designed to meet worst-case thermal limits and (B) a set of interchangeable outer skins (sidepod + engine cover outer surfaces) that bolt to repeatable survival-cell register features and maintain identical internal interfaces. Skins differ in inlet lip geometry (within C3.16.9 and the 25mm curvature exception) and in exit strategy (louvre-heavy vs rocket-heavy) while the internal cooling hardware stays unchanged. Use the rear bodywork assembly trimming/combination process to design overlaps that only become the final continuous external surface after trimming, allowing aggressive external forms without retooling internals.

**Performance mechanism:** Decoupling internals from externals allows much more aggressive, track-specific drag/downforce optimization while keeping validated thermal performance and correlation stable. It improves development velocity and reduces risk of ‘one-size-fits-all’ conservative bodywork. The fixed spine also enables tighter coke-bottle packaging because the outer skin can be thinned without relocating heat exchangers each time.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-013
- **Teams:** Alpine
- **Car area:** cooling
- **Source:** [YouTube — (channel name not provided in transcript)](https://www.youtube.com/watch?v=hs7PcFX-Tmw) (confirmed)

**Description:** Video: https://www.youtube.com/watch?v=hs7PcFX-Tmw — ~07:25. Alpine is described as having effectively no central cooling exit (or a very small one), instead using thin slits on the engine cover plus interchangeable louvered panels atop the sidepods in multiple sizes during testing.

**Technical mechanism:** Redistributing cooling discharge from a large central outlet to smaller slits and configurable louver banks can reduce base drag by keeping the rear bodywork more closed, while still allowing heat rejection by selecting louver area to match conditions. Interchangeable louver panels provide a modular way to tune cooling-versus-drag without redesigning the whole engine cover.

### Why they match

Both describe modularity in the cooling/bodywork surfaces to tune cooling-versus-drag without redesigning the underlying package: the AI proposes interchangeable outer sidepod/engine-cover skins (including different exit strategies like louvre-heavy vs rocket-heavy) over a fixed internal cooling spine, while Alpine used interchangeable louver panels and a minimal rear exit strategy. However, Alpine’s reported innovation is specifically about configurable louver panels/thin slits rather than fully interchangeable sidepod/engine-cover skins with a fixed internal spine architecture and trimming-based assembly concept.

> **Review note:** Key question: does Alpine’s system amount to true modular bodywork/skins with fixed internal cooling hardware, or is it just swapping louver panels (a narrower implementation)? If only louver inserts change, this should stay PARTIAL, not MATCH.

---

## 29. [PARTIAL] Distributed, high-mounted split charge-air cooling (multi-core + short cold-side) to enable slim sidepods

**Cosine similarity:** 0.5652 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-004 (from `gpt-5.2_powertrain_1`)
- **Car area:** cooling
- **Risk rating:** 

**In plain English:** Split the intercooler into several smaller cores placed where the airflow and packaging are best, then keep the plumbing short. You get colder charge air with less pressure loss, and the sidepods can be tighter.

**Concept:** Adopt a radical charge-air cooling architecture: two or three smaller charge-air cooler cores placed high and central (e.g., one in the roll-hoop/upper sidepod shoulder region, one inboard above the gearbox line), plumbed in parallel on the cold side with a very short outlet run to the intake collectors. Use a ‘pressure-led’ duct system: a single mandated intake inlet plane feeds an internal plenum that splits into multiple cooler ducts, then recombines into a controlled engine-cover exit. Keep it air-to-air (or liquid-to-air with a secondary loop) without any latent heat tricks.

**Performance mechanism:** Shorter, straighter cold-side plumbing reduces system volume and pressure drop, improving boost response (WISH-001) and compressor operating margin (WISH-006). Multiple cores in parallel can reduce ΔP for the same heat rejection, supporting higher knock margin and lean/advanced spark operation (WISH-002) while enabling smaller external inlets and a narrower coke-bottle body (WISH-012). Net: more consistent power in traffic/hot races and less aero penalty for cooling.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-024
- **Teams:** Audi
- **Car area:** cooling
- **Source:** [YouTube — CHANNEL_NAME](https://www.youtube.com/watch?v=x7HE73ERnAE) (confirmed)

**Description:** Video: https://www.youtube.com/watch?v=x7HE73ERnAE — ~02:20-03:20. Speaker notes Audi’s middle rear looks boxy but is 'super tight underneath' because 'all their cooling outlets up here' allow the lower bodywork to shrink to roughly gearbox width (described as size-zero, bodywork like 'skin of the gearbox').

**Technical mechanism:** Audi routes cooling discharge to higher exits (upper bodywork), allowing the lower rear bodywork to pinch in aggressively around the gearbox. This reduces blockage and cross-sectional area in the coke-bottle region, improving airflow to the rear diffuser/rear wing area and potentially reducing drag by minimizing wake size.

### Why they match

Both talk about cooling architecture changes enabling slimmer bodywork/coke-bottle packaging. The AI concept proposes distributing charge-air cooler cores high/central with short plumbing to allow slim sidepods and controlled exits. REAL-024 describes Audi achieving very tight lower rear packaging by routing cooling discharge to higher exits. However, REAL-024 is about where cooling air exits (overall heat exchanger discharge routing) and resultant rear bodywork shrinkage, not specifically a split/multi-core high-mounted charge-air cooler layout or short cold-side plumbing.

> **Review note:** Key check: does the Audi observation refer specifically to charge-air cooling (intercooler/charge cooler) being split and mounted high, or is it just general radiator/cooling exit placement? If it’s only general high cooling exits enabling size-zero, keep as PARTIAL rather than MATCH.

---

## 30. [PARTIAL] Ultra-short charge-air path with low/central intercooler fed from rotated sidepod inlet RV

**Cosine similarity:** 0.5544 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-002 (from `gpt-5.2_bodywork_1`)
- **Car area:** powertrain
- **Risk rating:** 

**In plain English:** Move the intercooler to a low, central position and make the pipes much shorter. The engine responds faster out of slow corners and power stays more consistent in hot or high-altitude conditions.

**Concept:** Repackage the compressor outlet and intercooler so the charge-air cooler core sits low and near the car’s CoG (at the forward end of the sidepod / around the survival cell flank), with very short compressor-to-core and core-to-plenum pipes. Use the extreme rotation freedoms of the sidepod inlet aperture RV to create an inlet that ‘faces’ the best local stagnation region for the intercooler duct (not necessarily a conventional forward-facing mouth). Internally, route a near-straight, large-radius duct from the inlet to a compact, thick intercooler core; exhaust the intercooler air through a dedicated internal chimney toward engine-cover exits to avoid contaminating the coke bottle outer flow.

**Performance mechanism:** Shorter duct length and lower internal volume reduces boost filling time and improves transient torque delivery (especially important without MGU-H), improving corner-exit acceleration and drivability. A low/central core improves mass distribution and reduces rear packaging bulk, allowing tighter rear bodywork taper. Better charge cooling at altitude/hot races stabilizes knock margin and reduces power fade, while the controlled exit prevents hot air from degrading rear aero.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-024
- **Teams:** Audi
- **Car area:** cooling
- **Source:** [YouTube — CHANNEL_NAME](https://www.youtube.com/watch?v=x7HE73ERnAE) (confirmed)

**Description:** Video: https://www.youtube.com/watch?v=x7HE73ERnAE — ~02:20-03:20. Speaker notes Audi’s middle rear looks boxy but is 'super tight underneath' because 'all their cooling outlets up here' allow the lower bodywork to shrink to roughly gearbox width (described as size-zero, bodywork like 'skin of the gearbox').

**Technical mechanism:** Audi routes cooling discharge to higher exits (upper bodywork), allowing the lower rear bodywork to pinch in aggressively around the gearbox. This reduces blockage and cross-sectional area in the coke-bottle region, improving airflow to the rear diffuser/rear wing area and potentially reducing drag by minimizing wake size.

### Why they match

Both describe routing heated cooling flow to higher/upper exits (the AI concept’s intercooler air ‘chimney’ to engine-cover exits) in order to keep the coke-bottle/lower rear outer flow clean and enable tighter rear bodywork taper. However, the AI concept is primarily about intercooler placement and ultra-short charge-air plumbing for transient response, whereas REAL-024 is specifically about overall rear packaging being ‘size-zero’ because all cooling outlets are high, not a low/central intercooler or rotated inlet feeding it.

> **Review note:** Check whether Audi’s ‘all cooling outlets up here’ includes a distinct internal chimney-style discharge path (as opposed to just general high louvres/exits) and whether it was enabled by a specific intercooler/charge-air cooler packaging change. If it’s only generic high cooling exits without the low/central intercooler/short charge path aspect, this should be downgraded toward NO_MATCH.

---

## 31. [PARTIAL] Modular event-specific sidepod skins over a fixed internal cooling spine (architecture rethink)

**Cosine similarity:** 0.5544 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-011 (from `gpt-5.2_bodywork_1`)
- **Car area:** aero_bodywork
- **Risk rating:** 

**In plain English:** Build the cooling hardware as a fixed module and swap the outside sidepod/engine cover ‘skins’ for different tracks. You keep reliable temperatures while chasing lower drag or more stability depending on the circuit.

**Concept:** Architect the sidepod/engine cover as: (A) a fixed internal ‘cooling spine’ module (cores, plenum, ducting, drains, thermal shielding) designed to meet worst-case thermal limits and (B) a set of interchangeable outer skins (sidepod + engine cover outer surfaces) that bolt to repeatable survival-cell register features and maintain identical internal interfaces. Skins differ in inlet lip geometry (within C3.16.9 and the 25mm curvature exception) and in exit strategy (louvre-heavy vs rocket-heavy) while the internal cooling hardware stays unchanged. Use the rear bodywork assembly trimming/combination process to design overlaps that only become the final continuous external surface after trimming, allowing aggressive external forms without retooling internals.

**Performance mechanism:** Decoupling internals from externals allows much more aggressive, track-specific drag/downforce optimization while keeping validated thermal performance and correlation stable. It improves development velocity and reduces risk of ‘one-size-fits-all’ conservative bodywork. The fixed spine also enables tighter coke-bottle packaging because the outer skin can be thinned without relocating heat exchangers each time.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-024
- **Teams:** Audi
- **Car area:** cooling
- **Source:** [YouTube — CHANNEL_NAME](https://www.youtube.com/watch?v=x7HE73ERnAE) (confirmed)

**Description:** Video: https://www.youtube.com/watch?v=x7HE73ERnAE — ~02:20-03:20. Speaker notes Audi’s middle rear looks boxy but is 'super tight underneath' because 'all their cooling outlets up here' allow the lower bodywork to shrink to roughly gearbox width (described as size-zero, bodywork like 'skin of the gearbox').

**Technical mechanism:** Audi routes cooling discharge to higher exits (upper bodywork), allowing the lower rear bodywork to pinch in aggressively around the gearbox. This reduces blockage and cross-sectional area in the coke-bottle region, improving airflow to the rear diffuser/rear wing area and potentially reducing drag by minimizing wake size.

### Why they match

The AI concept argues for decoupling cooling internals from external sidepod/engine-cover skins so teams can swap to different exit strategies (including more "rocket"/upper exits) and achieve tighter coke-bottle packaging without moving heat exchangers. REAL-024 describes Audi achieving very tight rear packaging specifically by routing cooling outlets to higher exits, enabling the lower bodywork to shrink around the gearbox. They overlap on the idea that higher exits can free up tighter rear packaging, but the AI's core novelty is modular, interchangeable outer skins over a fixed cooling spine, which is not stated in REAL-024.

> **Review note:** Check whether Audi (or any team) explicitly used interchangeable/bolt-on bodywork skins or a fixed internal cooling 'spine' architecture; if not, this should stay PARTIAL because the only clear commonality is the 'high cooling exits enable size-zero rear' direction.

---

## 32. [PARTIAL] Breather-orifice nozzle shaping and oil-mist management to reduce pumping loss and rear-end contamination

**Cosine similarity:** 0.5511 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-013 (from `gpt-5.2_powertrain_1`)
- **Car area:** powertrain
- **Risk rating:** 

**In plain English:** Make the breather outlet and separator work better so the engine can run with steadier crankcase vacuum without spraying oil mist around the rear of the car. That cuts friction losses and keeps cooling performance consistent.

**Concept:** Design the single permitted breather vent as a carefully shaped nozzle (multi-hole or Coandă-lipped slot within the allowed single-orifice interpretation) located within the permitted geometric box. Combine with an internal oil-mist separator/coalescer upstream so the breather flow is predominantly gas, enabling lower crankcase pressure (more vacuum) without oil carryover. Add a small shielding pocket in tail packaging so discharge avoids coating hot surfaces and avoids re-ingestion into cooling exits.

**Performance mechanism:** Cleaner breather discharge allows more aggressive crankcase depression, reducing windage and pumping losses (supports WISH-008) while improving oil control under high-G (WISH-007). Reducing oil mist also protects intercooler and cooling duct effectiveness over a race distance (WISH-006/WISH-010) by avoiding fouling, maintaining consistent heat transfer and pressure drop.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-012
- **Teams:** Ferrari
- **Car area:** aero_bodywork
- **Source:** [YouTube — (channel name not provided in transcript)](https://www.youtube.com/watch?v=hs7PcFX-Tmw) (speculative)

**Description:** Video: https://www.youtube.com/watch?v=hs7PcFX-Tmw — ~06:10. Speaker notes a plate behind Ferrari’s exhaust tailpipe that appears to pull breather vapor plume upward, suggesting an aero effect; also described as difficult to copy because it relates to differential position in Ferrari’s gearbox casing.

**Technical mechanism:** A structural/aero plate placed aft of the exhaust can act as a flow-conditioning surface that alters local pressure/velocity fields, encouraging an upward-directed stream (observed via breather vapor) and potentially improving rear-end aero performance (e.g., energizing/redirecting flow into a desired path). Its feasibility/geometry is constrained by gearbox casing architecture (notably differential location), making it packaging-dependent.

### Why they match

Both discuss managing/conditioning the breather vapor plume at the rear of the car to avoid undesirable effects and potentially influence rear-end flow. However, the AI concept is primarily a powertrain-side breather/nozzle and oil-mist separation strategy (reducing pumping loss and contamination), whereas the real innovation is an external plate behind the exhaust that appears to use the visible breather vapor to indicate an aero flow-conditioning effect, tied to gearbox/differential packaging. The overlap is in breather plume management/interaction with rear-end flow, not the specific internal breather-orifice/nozzle and separator implementation.

> **Review note:** Key question: did Ferrari actually modify the breather outlet geometry/oil separation (which would be closer to the AI concept), or is it purely an external aero plate using existing plume as a tracer? If only the latter, this should likely be NO_MATCH rather than PARTIAL.

---

## 33. [PARTIAL] Three “kink permits” on Floor Board to build a staged anti-choke diffuser feed

**Cosine similarity:** 0.5446 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-003 (from `gpt-5.2_floor_1`)
- **Car area:** aero_floor
- **Risk rating:** 

**In plain English:** Use the rules’ three local exemption zones to add three deliberate ‘kinks’ in the floor board that pre-condition the flow before it reaches the diffuser. That reduces the chance the diffuser chokes or separates when the rear ride height changes.

**Concept:** Use the C3.5.5(e) exemption (within 35mm of up to three points forward of XF=1100) to introduce three discrete high-curvature/locally reverse-facing ‘kinks’ on the Floor Board, positioned to (1) pre-turn and energise the flow entering the rear tunnel/diffuser, (2) create a controlled mid-floor pressure recovery shelf, and (3) form a sidewall-guidance feature that prevents lateral ingress at high rear ride height. These are not external add-on elements; they are local geometric discontinuities in the Floor Board’s side-visible surfaces that would otherwise be constrained by the +X normal / tangent angle / concave RoC rules.

**Performance mechanism:** Diffuser choke and separation are often caused by the diffuser having to do too much turning/pressure recovery too quickly, especially when rear ride height varies. By creating staged pre-conditioning upstream—small controlled turning and a pressure recovery ‘shelf’—we can run a higher effective expansion ratio without tipping into choke when the platform changes. The three discrete stations allow us to tune for different ride heights and yaw: one station can support low ride height mass flow; another stabilises when rear ride height rises under traction/braking pitch. Targets WISH-003 (anti-choke diffuser) and supports WISH-001/006 by widening stall margin.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-008
- **Teams:** Red Bull
- **Car area:** aero_floor
- **Source:** [PlanetF1](https://www.planetf1.com/features/f1-2026-bahrain-testing-analysis-red-bull-ferrari-mercedes-technical) (speculative)

**Description:** PlanetF1 highlights Red Bull’s tyre-squirt region including raised diagonal slots, an upturned trailing edge, a deep swage line ‘to help drive airflow into a more specific location’, and also notes a ‘mouse hole’ cut into the diffuser sidewall and roof section.

**Technical mechanism:** The combined geometry suggests Red Bull is using a controlled leakage/bleed and vortex system to manage pressure equalization and rear floor edge sealing. The ‘mouse hole’ can act as a pressure-relief or controlled-jet feature, influencing diffuser sidewall separation and feeding a vortex that helps keep the diffuser’s edge flow attached. The swage line can act like a flow guide that biases the boundary layer and shear layer direction, improving diffuser pumping and reducing the disruptive influence of tyre squirt.

### Why they match

Both concepts operate in the rear floor/diffuser region and use localized floor/diffuser-side geometry to condition/manage the flow to improve diffuser robustness (reduce separation/stall sensitivity) under varying conditions. However, the AI concept is specifically about using three allowed high-curvature 'kinks' on the floor board side-visible surfaces to create staged turning/pressure-recovery shelves upstream (anti-choke feed), whereas the real innovation is a diffuser 'mouse hole' cut-out and tyre-squirt-region swage/slots aimed at controlled leakage/vortex generation and tyre-squirt management. Same general problem area and intent, but different specific implementation and mechanism.

> **Review note:** Check whether Red Bull’s swage line/slots effectively create discrete curvature discontinuities (‘kinks’) in permitted floor-board zones upstream of the diffuser (staged pre-conditioning), versus being primarily a cut-out/bleed feature at the diffuser/sidewall. If it’s mainly a sidewall hole and local flow-driving line, it should stay PARTIAL, not MATCH.

---

## 34. [PARTIAL] Nose–pylon–SLM linkage structural bridge: ultra-stiff load path with locally compliant flap supports

**Cosine similarity:** 0.5057 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-009 (from `gpt-5.2_front_wing_1`)
- **Car area:** aero_front_wing
- **Risk rating:** 

**In plain English:** Build a very stiff ‘spine’ from the wing into the nose, then let only carefully chosen parts flex a little in a controlled way. You get a wing that holds its intended angle at speed while still being forgiving in messy conditions.

**Concept:** Architect the front wing mounting so the primary bending load path goes from Front Wing Profiles into a stiff pylon box that intersects the Nose only where explicitly permitted, and into internal nose structures that tie back to the FIS attachments. Then deliberately decouple the flap-supporting structure from this primary box using internal hangers/aux webs so the flap can have controlled torsion modes without corrupting the global mount stiffness. The result is a ‘stiff backbone + tuned appendages’ wing: high stiffness where balance repeatability needs it, and tailored compliance where aero robustness benefits.

**Performance mechanism:** This targets the core problem of keeping achieved AoA equal to commanded AoA at high load (WISH-003) by preventing the whole wing from twisting relative to the chassis. Simultaneously, allowing controlled local deformation in non-critical directions can improve robustness to yaw/ride-height and mode-change transients (WISH-002/WISH-004) without relying on test-gaming—because the design goal is repeatable elastic response, not defeating a deflection test. A stiffer, cleaner load path also reduces hysteresis, improving driver confidence and enabling more aggressive active-aero usage.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-014
- **Teams:** Mercedes
- **Car area:** aero_front_wing
- **Source:** [YouTube — (channel name not provided in transcript)](https://www.youtube.com/watch?v=hs7PcFX-Tmw) (confirmed)

**Description:** Video: https://www.youtube.com/watch?v=hs7PcFX-Tmw — ~08:25. Speaker says some teams (e.g., Mercedes; also Aston Martin mentioned) chose to move only the rearmost front-wing element and mount the nose to the middle element rather than the leading edge, despite rules allowing the two rearmost elements to be adjustable.

**Technical mechanism:** Constraining actuation to a single rearward element reduces mechanical complexity and compliance issues while still enabling a controllable change in front-wing camber/load. Mounting the nose to the middle element (instead of the front element) changes structural load transfer and can preserve the aerodynamic integrity of the leading element while the trailing element actuates.

### Why they match

Both discuss front-wing mounting/structural load-path choices that decouple aerodynamic elements from the primary nose/pylon load transfer to control stiffness vs compliance. The real innovation is specifically about actuation strategy (only rearmost element moves) and the nose being mounted to the middle element, which inherently changes the structural load path and can isolate the leading element while another element moves. The AI concept is broader (stiff backbone pylon box + locally compliant flap supports) and not specifically about which element is actuated or the exact 'nose-to-middle-element' mounting choice.

> **Review note:** Key question: does Mercedes' 'nose mounted to middle element' effectively implement the AI's idea of a stiff primary load path with decoupled, more-compliant flap/actuated element supports? If the Mercedes solution includes deliberate compliance tuning/decoupled supports, it could move toward MATCH; if it's mainly an actuation simplification with different mounting point, keep as PARTIAL.

---

## 35. [PARTIAL] Nose–pylon–SLM linkage structural bridge: ultra-stiff load path with locally compliant flap supports

**Cosine similarity:** 0.5046 | **Confidence:** medium

### AI-Generated Idea

- **ID:** IDEA-009 (from `gpt-5.2_front_wing_1`)
- **Car area:** aero_front_wing
- **Risk rating:** 

**In plain English:** Build a very stiff ‘spine’ from the wing into the nose, then let only carefully chosen parts flex a little in a controlled way. You get a wing that holds its intended angle at speed while still being forgiving in messy conditions.

**Concept:** Architect the front wing mounting so the primary bending load path goes from Front Wing Profiles into a stiff pylon box that intersects the Nose only where explicitly permitted, and into internal nose structures that tie back to the FIS attachments. Then deliberately decouple the flap-supporting structure from this primary box using internal hangers/aux webs so the flap can have controlled torsion modes without corrupting the global mount stiffness. The result is a ‘stiff backbone + tuned appendages’ wing: high stiffness where balance repeatability needs it, and tailored compliance where aero robustness benefits.

**Performance mechanism:** This targets the core problem of keeping achieved AoA equal to commanded AoA at high load (WISH-003) by preventing the whole wing from twisting relative to the chassis. Simultaneously, allowing controlled local deformation in non-critical directions can improve robustness to yaw/ride-height and mode-change transients (WISH-002/WISH-004) without relying on test-gaming—because the design goal is repeatable elastic response, not defeating a deflection test. A stiffer, cleaner load path also reduces hysteresis, improving driver confidence and enabling more aggressive active-aero usage.

**Engineering feasibility:** 

### Real Innovation

- **ID:** REAL-030
- **Teams:** Audi
- **Car area:** aero_front_wing
- **Source:** [YouTube — TO_BE_FILLED](https://www.youtube.com/watch?v=Lf9ZIVMoPIw) (confirmed)

**Description:** Video analysis of the Audi R26 BSPEC front end: the speaker notes Audi uses two actuators for the active front wing rather than the more common single actuator located in the nose cone (~0:15–1:00).

**Technical mechanism:** Rather than driving the active front wing adjustment from a single centrally packaged actuator in the nose (keeping the mechanism out of the airflow and using one adjustment point), Audi uses two actuators (one per side). This changes load paths and actuation symmetry and likely alters packaging/stiffness trade-offs at the wing/nose interface, at the cost of more external hardware/adjustment points.

### Why they match

Both address the front wing/nose interface architecture in a way that affects load paths and stiffness. The AI concept proposes a stiff central pylon/nose structural backbone with decoupled, locally compliant flap supports (tuned compliance vs global stiffness). REAL-030 is specifically about Audi using two active-front-wing actuators (one per side) rather than a single central nose actuator, which also changes load paths/structural symmetry and packaging/stiffness trade-offs. However, the AI concept is primarily a passive structural/compliance-tuning scheme, not a specific dual-actuator actuation layout, so it does not fully predict the same implementation.

> **Review note:** Check whether Audi’s two-actuator setup was explicitly motivated by (or required) a split load path / increased global stiffness with more local compliance at the flap supports. If Audi also redesigned the pylon/nose structure to create a stiff backbone with decoupled flap mounts, the verdict could move toward MATCH; if it’s simply actuation redundancy/packaging, keep as PARTIAL/NO_MATCH.

---
