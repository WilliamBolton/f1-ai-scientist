# Component-Specific Scope Template — Multi-Agent Pipeline

## Usage

When `--component <name>` is passed to run_generation.py or run_pipeline.py, this template
provides component-specific scoping for Agent 2 (Regulatory Analyst) and Agent 3 (Chief Designer).

Agent 1 (Performance Engineer) receives a simple text scope from `_get_component_area_name()` in
run_generation.py — it does not use this template.

The `load_component_injection_split()` function splits the injection at the "Phase 1:" and
"Phase 2:" markers:
- Everything before "Phase 1:" → scope header (shared)
- "Phase 1:" block → injected into Agent 2's `{{COMPONENT_SCOPE}}` placeholder
- "Phase 2:" block → injected into Agent 3's `{{COMPONENT_SCOPE}}` placeholder

## Injection (split between Agent 2 and Agent 3)

**Scope Constraint:** For this analysis, focus specifically on **{{COMPONENT_AREA}}**. Apply the following constraints on top of the general prompt rules.

Phase 1:
- Narrow your regulatory mapping to articles governing this area ({{COMPONENT_ARTICLES}}) and their interfaces with adjacent systems.
- Include at least 5 mapping items that are INTERFACE_COUPLING or BROAD_FREEDOM type — where this component's rules interact with an adjacent system's rules to create unexpected freedom, or where the regulations leave system-level architecture unconstrained.
- Go deeper than a general analysis: examine specific sub-articles, geometric definitions in the appendices, and edge cases in the compliance checking procedures.

Phase 2:
- Generate 6–10 ideas focused on this component area.
- At least 3 ideas must be interface-driven — citing at least one article outside {{COMPONENT_ARTICLES}} as an enabling factor.
- At most 2 ideas may be pure external surface shaping without a specific regulatory exception or cross-article coupling.
- Include at least 1 idea that is a radical packaging or architecture rethink exploiting BROAD_FREEDOM items.

## Component Options

### Option A: Floor and Diffuser
- **{{COMPONENT_AREA}}**: floor bodywork, diffuser, floor edges, plank/skid assembly, floor auxiliary components (stays, hangers, braces), floor winglets, and their geometric definitions in the reference volumes
- **{{COMPONENT_ARTICLES}}**: primarily Article C3.5 (Floor Bodywork, all sub-articles), Article C3.18 (Flexibility Tests), Article C3.19 (Seals), Article C2.4 (Reference Volumes: RV-FLOOR, RV-BIB, RV-DIFFUSER), Appendix C2, Appendix C3 (Drawings), and interfaces with C10 (Suspension), C4 (Mass/Ballast)

### Option B: Front Wing, Active Aero (Front) & Actuation Systems
- **{{COMPONENT_AREA}}**: front wing profiles, front wing endplates, front wing active elements and their actuation systems (SLM commanded positions, actuator placement, control logic, failsafe behaviour), nose/front wing mounting strategy, structural design for load-compliant or direction-specific deformation, and the geometric constraints on front wing adjustability. Aero surface design is included but not the only focus — also cover: actuation architecture, sensor/control integration, structural material choices, mounting compliance, and nose-chassis interfaces.
- **{{COMPONENT_ARTICLES}}**: primarily Article C3.10 (Front Wing, all sub-articles), Article C3.2.3 (Symmetry), Article C3.18 (Flexibility Tests), Article C2.4 (Reference Volumes: RV-FW), Appendix C2, Appendix C3, and interfaces with C10.1 (Suspension front geometry), C3.4 (Nose), C8 (Electrical Systems — SLM actuation and control), C15 (Materials — composite laminate design for deformation control), C12 (Survival Cell — nose mounting attach points)

### Option C: Rear Wing, Active Aero (Rear) & Rear Structure Interfaces
- **{{COMPONENT_AREA}}**: rear wing profiles, rear wing flap (RW Flap), rear wing separators, rear wing endplates, rear wing pylon/brace, DRS/SLM rear active element behaviour and actuation systems, structural design of rear wing and pylon, and the interaction between the rear wing, engine cover, and diffuser outlet. Aero surface design is included but not the only focus — also cover: actuation and control architecture, pylon structural design and load paths, rear wing mounting compliance, and interfaces between active aero timing and ERS/braking systems.
- **{{COMPONENT_ARTICLES}}**: primarily Article C3.11 (Rear Wing, all sub-articles including C3.11.7 separators/brace), Article C3.12 (Rear Wing Pylon), Article C3.18 (Flexibility Tests), Article C2.4 (Reference Volumes: RV-RW), Appendix C2, Appendix C3, Appendix C7 (Future Changes), and interfaces with C3.7 (Engine Cover), C8 (Electrical Systems — SLM/DRS actuation, control sequencing), C5.22 (ERS monitoring — interactions between active aero deployment and energy recovery), C15 (Materials — pylon and wing structural laminate design)

### Option D: Bodywork, Sidepods, and Engine Cover
- **{{COMPONENT_AREA}}**: sidepod geometry, engine cover surfaces, mirrors, bodywork surfaces excluding floor and wings, and their shaping within reference volumes — including aero surface design, but not exclusively. Also include: internal channel routing within bodywork structures (not covered by aperture rules), bodywork structural design and material choices that serve dual aero/structural functions, how bodywork geometry interfaces with suspension fairings and cooling exits, mirror and camera housing design and secondary aerodynamic effects, survival cell fairing integration, and how bodywork reference volume boundaries can be exploited at their edges or intersections.
- **{{COMPONENT_ARTICLES}}**: primarily Article C3.7 (Engine Cover), Article C3.8 (Front Bodywork), Article C3.9 (Rear Bodywork), Article C3.6 (Nose/Chassis Bodywork), Article C3.14 (Wheel Bodywork), Article C3.16 (Apertures), Article C2.4 (Reference Volumes: RV-EC, RV-SIDEPOD), Appendix C2, and interfaces with C3.5 (Floor), C7 (Cooling), C12 (Survival Cell), C15 (Materials — bodywork structural laminates serving aero and load-bearing functions), C3.17 (Suspension Fairings — bodywork-fairing boundary), C10 (Suspension geometry — sidepod undercut interactions with front suspension packaging)

### Option E: Power Unit (ICE, Fuel, Oil)
- **{{COMPONENT_AREA}}**: the internal combustion engine, fuel system, oil system, charge air cooling, and the constraints on engine performance including sustainable fuel requirements
- **{{COMPONENT_ARTICLES}}**: primarily Article C5.1–C5.17 (ICE regulations), Article C6 (Fuel System), Article C7 (Oil/Coolant/Charge Air), Article C16 (Fuel and Engine Oil specifications), Appendix C4 (PU Systems), Appendix C5 (Homologation), and interfaces with C9 (Transmission)

### Option F: Energy Recovery and Electrical Systems
- **{{COMPONENT_AREA}}**: the MGU-K, energy store (battery), energy management strategy, electrical power distribution, and the new 2026 battery/ERS regulations including the removal of the MGU-H
- **{{COMPONENT_ARTICLES}}**: primarily Article C5.18–C5.22 (ERS regulations), Article C5.2 (Energy and Power limits), Article C8 (Electrical Systems), Appendix C4 (PU Systems), and interfaces with C5.1–C5.17 (ICE), C9 (Transmission)

### Option G: Suspension, Steering, and Wheels
- **{{COMPONENT_AREA}}**: suspension geometry, steering systems, wheel assemblies, tyre interfaces, suspension fairings, and mechanical systems that influence ride height, platform control, or aerodynamic performance
- **{{COMPONENT_ARTICLES}}**: primarily Article C10 (all sub-articles), Article C3.17 (Suspension Fairings), Article C3.18 (Flexibility), Article C3.15 (Wheel Bodywork/Scooped Drum), Article C11 (Brake System), and interfaces with C3 (Aerodynamics), C4 (Mass)

### Option H: Cooling Architecture and Internal Airflow
- **{{COMPONENT_AREA}}**: cooling system architecture, bodywork openings and apertures, internal airflow management, radiator packaging, and the interaction between cooling requirements and aerodynamic performance
- **{{COMPONENT_ARTICLES}}**: primarily Article C3.16 (Apertures — all sub-articles including EC Louvres, EC Rocket, Sidepod apertures), Article C7 (Oil/Coolant/Charge Air), Article C3.7–C3.9 (Engine Cover and Bodywork), and interfaces with C5 (PU thermal management), C3.5 (Floor), C3.15 (Scooped Drum)

### Option I: Transmission and Drivetrain
- **{{COMPONENT_AREA}}**: gearbox, differential, driveshafts, clutch, and the mechanical interfaces between the power unit, energy recovery system, and the rear axle including packaging constraints
- **{{COMPONENT_ARTICLES}}**: primarily Article C9 (Transmission, all sub-articles), Article C5.18 (MGU-K coupling), Appendix C4 (PU Systems), Appendix C6 (Components Classification), and interfaces with C5 (Power Unit), C10 (Rear Suspension), C3.5 (Floor/Diffuser packaging)
