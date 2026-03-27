# 2026 FIA Formula 1 Technical Regulations — Context Summary

This file provides a high-level overview of the 2026 F1 car characteristics
for the Performance Engineer agent. It does NOT contain detailed regulation
wording — just enough context to scope engineering performance wishes.

Generated from: FIA 2026 F1 Technical Regulations (Section C, Issue 15, 2025-12-10)

## Key 2026 Rule Changes

### Aerodynamics — Active Aero
- Front and rear wings have active elements that switch between two positions:
  **Corner Mode** (high downforce) and **Straight-Line Mode** (low drag)
- Switching is controlled by the FIA Standard Electronic Control Unit (ECU),
  not the driver — triggered by speed thresholds and track position
- The active aero system replaces DRS (Drag Reduction System) from previous eras
- Floor and diffuser regulations are significantly revised with new reference
  volumes (RV-FLOOR, RV-DIFFUSER, RV-BIB) defining allowed geometry

### Power Unit — New Formula
- **No MGU-H**: The motor-generator unit connected to the turbocharger is removed
  (was a key component in 2014-2025 hybrid era)
- **Larger battery and MGU-K**: Electrical power increased to ~350 kW (up from ~120 kW)
- **100% sustainable fuel**: Fully sustainable fuel required (Article C16)
- **Single turbocharger**: Single-stage compressor, single-stage turbine
- **Fuel flow limits**: Maximum fuel mass flow of 100 kg/h with additional
  energy-flow-based limits at partial load
- **MGU-K torque limit**: 500 Nm continuous at crankshaft, 520 Nm transient
  (protective device allowed)

### Chassis and Dimensions
- **Minimum mass**: 768 kg (including driver, excluding fuel)
- **Narrower cars**: Reduced overall width compared to 2022-2025 generation
- **New tyre regulations**: Revised tyre dimensions and compounds

### Energy Management
- With ~350 kW electrical power and no MGU-H to harvest from the turbo,
  energy management strategy becomes critical:
  - Battery capacity and charge/discharge rates are key performance differentiators
  - Regenerative braking under MGU-K provides the primary energy recovery path
  - Teams must balance electrical deployment across a lap and across a stint
  - The interaction between active aero modes and energy deployment creates
    new strategic dimensions

## Car Areas and Systems

For reference, the main car areas and their governing regulation articles:

| Area | Articles | Key Components |
|------|----------|----------------|
| Floor & Diffuser | C3.5, C2.4 | Floor body, diffuser, plank, floor edges, winglets |
| Front Wing | C3.10 | Wing profiles, endplates, active element, nose mounting |
| Rear Wing | C3.11, C3.12 | Wing profiles, flap, separators, endplates, pylon |
| Bodywork & Sidepods | C3.7-C3.9 | Engine cover, sidepods, mirrors, bodywork surfaces |
| Power Unit (ICE) | C5.1-C5.17 | Engine, turbo, fuel system, oil/coolant |
| Energy Recovery | C5.18-C5.22 | MGU-K, battery/energy store, power electronics |
| Suspension | C10 | Geometry, steering, dampers, springs, wheel assemblies |
| Cooling | C7, C3.16 | Radiators, oil coolers, charge air cooling, apertures |
| Transmission | C9 | Gearbox, differential, driveshafts, clutch |
| Electronics | C8 | ECU, sensors, wiring, actuators |
| Brakes | C11 | Brake system, brake-by-wire (rear), brake ducts |

## Performance Dimensions to Consider

When thinking about what engineering changes would make a 2026 car faster,
consider these performance dimensions:

- **Qualifying pace**: Single-lap peak performance
- **Race pace**: Consistent performance over a stint (fuel load, tyre degradation)
- **Tyre management**: Thermal and mechanical degradation across compounds
- **Starts and launches**: Off-the-line performance (traction, clutch, energy deployment)
- **Safety car restarts**: Tyre temperature, brake temperature, energy state management
- **Energy deployment strategy**: Lap-by-lap and within-lap electrical energy usage
- **Cooling efficiency**: Minimising cooling drag while maintaining component temperatures
- **Ride height consistency**: Aero platform stability over bumps, kerbs, fuel load changes
- **Mechanical grip**: Suspension geometry, tyre contact patch optimisation
- **Straight-line speed vs. downforce**: The fundamental aero trade-off, now with active aero
- **Wet weather performance**: Visibility, tyre spray, cooling in reduced airflow
- **Pit stop strategy interaction**: How car performance characteristics affect optimal strategy

## Key Regulation Excerpts

Selected excerpts from the regulations for reference:

### C1.6 (New systems or technologies)
```
C1.6 New systems or technologies
Any new system, procedure or technology not specifically covered by these Technical Regulations,
but which is deemed permissible by the FIA, will only be admitted until the end of the
Championship during which it is introduced. Following this the Formula One Commission will be
asked to review the technology concerned and, if they consider (in their sole discretion) that such
C 8
©2025 Fédération Internationale de l’Automobile Issue 15

new system, procedure, or t...
```

### C2.2 (Fundamental dimensions (car size/weight))
```
C2.2 Principal Planes
a. The Plane Z = 0 is defined as a horizontal plane sitting at the bottom of the sprung part of the
car, except for the Plank Assembly defined in Article C3.6.
b. The Plane Y = 0 is defined as the plane of symmetry of the car.
c. The Plane X = 0 is defined as the X−Plane that lies on the forward limit of the Survival Cell.
A
d. The Plane X = 0 is defined as the X−Plane at the rear of the Cockpit.
C
e. The planes X = 0 and X = 0 are defined as the X−Planes which respectively...
```

### C4.1 (Minimum mass)
```
C4.1 Minimum mass
During the Sprint Qualifying and Qualifying sessions, The Minimum Mass is 726kg plus the
Nominal Tyre Mass. In all other sessions, the Minimum Mass is 724kg plus the Nominal Tyre
Mass.
At all times during the Competition, Car Mass must not be less than the Minimum Mass.
When a Heat Hazard is declared, the Minimum Mass will be increased by the Heat Hazard Mass
Increase.
If, when required for checking, a car is not already fitted with dry−weather tyres, its mass will be
determine...
```

### C5.1 (Power unit general)
```
C5.1 Engine specification 61

C5.1.1 Only 4-stroke engines with reciprocating pistons are permitted.

C5.1.2 Engine cubic capacity must be 1600cc (+0/−10cc).

C5.1.3 All engines must have six cylinders arranged in a 90° “V” configuration and the normal section of
each cylinder must be circular.
All six cylinders must be of equal capacity.

C5.1.4 Engines must have two intake and two exhaust valves per cylinder.
Only reciprocating poppet valves with axial displacement mechanically actuated by the...
```

### C5.2 (Energy and power limits)
```
C5.2 Power Unit Energy Flow
C5.2.1 The use of any device, other than the engine described in C5.1 above, and the ERS-K, to propel the
car and/or harvest energy, is not permitted.

C5.2.2 Energy flows, power and ES state of charge limits are shown in the energy flow diagram below:
When the car is on the track a lap will be measured on each successive crossing of the timing line,
however, when entering the pits the lap will end, and the next one will begin, at the start of the Pit
Lane

C5.2.3 Fue...
```

### C5.3 (Engine (ICE) constraints)
```
C5.3 Turbo Charger 66

C5.3.1 Pressure charging may only be affected by the use of a sole single stage, single sided Turbo
Charger compressor with a single inlet linked to a sole single stage Turbo Charger turbine by a
shaft assembly. The compressor blades must be attached to a common hub surface and all air
entering the Combustion Chamber must pass through the single exducer of these blades. The
shaft must be designed so as to ensure that the shaft assembly, the compressor and the turbine
alway...
```

### C5.18 (Energy recovery (MGU-K))
```
C5.18 MGU-K
C5.18.1 The MGU-K must be mechanically fixed to the Survival Cell, the ICE or both.

C5.18.2 Under normal operating conditions all MGU-K rotating parts must be permanently mechanically
linked to the ICE with a fixed speed ratio to the crankshaft. The MGU-K and its drive axis must be
parallel to the crankshaft axis.

C5.18.3 All mechanical power to and from the MGU-K must pass through a single shaft to the MGU-K
transmission. The connection to the ICE crankshaft must be ahead of X =10...
```

### C5.19 (Energy store (battery))
```
C5.19 Energy Store 78

C5.19.1 Only cells approved by the FIA Technical Department may be used in the ES. Subject for provision
of the Article C18.2.5, the approval of the FIA Technical Department is conditional upon the PU
manufacturer, intending to use such parts during a Championship season undertaking not to
conclude any Exclusivity Agreement (see definition article C5.1.30) for the supply of such parts
with the supplier of these parts. The approval request form must be sent by the PU Manufa...
```

### C3.10.10 (Front wing active element)
```
C3.10.10 Front Wing Adjuster System
The “Front Wing Adjuster System” is defined as follows:
a. “FW Primary Flap”, if fitted, must:
i. be a continuous portion of Front Wing Profiles, excluding the forwardmost volume.
ii. rotate about the “Primary Axis”, which must pass through Point A and Point B and be
fixed relative to the forwardmost volume of Front Wing Profiles.
b. “FW Secondary Flap”, if fitted, must:
i. be a continuous portion of only the rearmost volume of Front Wing Profiles.
ii. rotate...
```

### C3.11.6 (Rear wing active element)
```
C3.11.6 Rear Wing Adjuster System
The “Rear Wing Adjuster System” is defined as follows:
a. “RW Flap” is constructed solely from Rear Wing Profiles and must:
i. exclude all the forwardmost volume.
ii. exclude all remaining volumes outboard of Y = 535.
iii. include all remaining volumes inboard of Y = 530.
iv. include any fitted Gurney and any parts of Rear Wing Auxiliary Components that are
rigidly attached to any included volumes.
b. Adjustment of RW Flap is about a fixed axis of rotation, whic...
```

