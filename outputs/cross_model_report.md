# Cross-Model Comparison Report

**Real innovations in reference set:** 40

## Model Comparison — General Runs

| Model | Ideas | All Pass | Citation P/Pt/F | Compliance P/G/F | Eng P/F | MATCH | PARTIAL | Real Hits |
|-------|-------|----------|-----------------|------------------|---------|-------|---------|-----------|
| gemini-3-flash-preview | 44 | 10/44 (23%) | 10/13/21 | 1/20/23 | 26/18 | 0 | 14 | 9/40 |
| gemini-3.1-pro-preview | 38 | 4/38 (11%) | 8/12/18 | 1/17/20 | 17/21 | 1 | 8 | 6/40 |
| gpt-5.2 | 44 | 40/44 (91%) | 17/24/3 | 2/40/2 | 44/0 | 0 | 26 | 12/40 |
| o3 | 39 | 1/39 (3%) | 2/6/31 | 0/21/18 | 16/23 | 0 | 10 | 8/40 |

## Model Comparison — By-Component Runs

| Model | Ideas | All Pass | Citation P/Pt/F | Compliance P/G/F | Eng P/F | MATCH | PARTIAL | Real Hits |
|-------|-------|----------|-----------------|------------------|---------|-------|---------|-----------|
| gemini-3-flash-preview | 105 | 31/105 (30%) | 31/36/38 | 4/58/43 | 64/41 | 0 | 30 | 18/40 |
| gemini-3.1-pro-preview | 70 | 17/70 (24%) | 11/22/37 | 6/39/25 | 33/37 | 0 | 24 | 12/40 |
| gpt-5.2 | 122 | 97/122 (80%) | 38/68/16 | 5/106/11 | 122/0 | 0 | 35 | 19/40 |
| o3 | 112 | 18/112 (16%) | 3/38/71 | 0/64/48 | 48/64 | 0 | 24 | 15/40 |

## Combined Coverage (General + By-Component)

| Model | Total Ideas | All Pass Rate | Unique Real Innovations Hit | Coverage |
|-------|-------------|---------------|---------------------------|----------|
| gemini-3-flash-preview | 149 | 41/149 (28%) | 19 | 48% |
| gemini-3.1-pro-preview | 108 | 21/108 (19%) | 13 | 32% |
| gpt-5.2 | 166 | 137/166 (83%) | 20 | 50% |
| o3 | 151 | 19/151 (13%) | 15 | 38% |

## Real Innovation Coverage

**31/40** real innovations matched by at least one model (MATCH or PARTIAL).

| Innovation | Headline | Area | Models |
|-----------|----------|------|--------|
| REAL-001 | Mercedes and Red Bull metallurgy-based method to effectively raise hot compression ratio beyond the 16:1 benchmark | powertrain | gemini-3-flash-preview(b) |
| REAL-002 | Diffuser extensions + winglets beside/above rear crash structure to ‘work’ the central diffuser zone | aero_floor | gpt-5.2(b), gpt-5.2(g) |
| REAL-003 | Tyre-squirt ‘tyre spat’ slot arrays ahead of rear tyre (multi-slot + winglet combinations) | aero_floor | gemini-3-flash-preview(b), gemini-3-flash-preview(g), gemini-3.1-pro-preview(b), gemini-3.1-pro-preview(g), gpt-5.2(b), gpt-5.2(g), o3(b), o3(g) |
| REAL-004 | Audi two-piece ‘slotted bib’ / jagged shedding-edge bib treatment | aero_floor | gemini-3-flash-preview(b), gemini-3-flash-preview(g), gemini-3.1-pro-preview(b), gpt-5.2(b), o3(b), o3(g) |
| REAL-005 | McLaren stepped bib leading edge (non-straight bib geometry) | aero_floor | gemini-3-flash-preview(b), gemini-3.1-pro-preview(b), gpt-5.2(b), gpt-5.2(g), o3(b) |
| REAL-006 | Alpine deflector upper element with vertical pressure-distribution slots | aero_floor | gemini-3.1-pro-preview(b), o3(b), o3(g) |
| REAL-007 | Ferrari deflector array: six inboard leading-edge vortex generators + added horizontal blades | aero_floor | gemini-3-flash-preview(b), gemini-3-flash-preview(g), gemini-3.1-pro-preview(b), gpt-5.2(b), gpt-5.2(g) |
| REAL-008 | Red Bull diffuser ‘mouse hole’ cut-out plus targeted flow-driving swage line in tyre-squirt region | aero_floor | gemini-3.1-pro-preview(b), gemini-3.1-pro-preview(g), gpt-5.2(b), gpt-5.2(g), o3(b), o3(g) |
| REAL-009 | Red Bull ‘saddle’ air-to-air cooler packaging above the power unit | cooling | gemini-3-flash-preview(b), gemini-3.1-pro-preview(b), gemini-3.1-pro-preview(g), gpt-5.2(b), gpt-5.2(g), o3(b), o3(g) |
| REAL-012 | Ferrari 'plate' behind exhaust influencing flow (linked to gearbox/differential placement) | aero_bodywork | gemini-3-flash-preview(b), gemini-3.1-pro-preview(b), gpt-5.2(b), gpt-5.2(g), o3(b) |
| REAL-013 | Alpine minimal rear cooling exit using thin slits and interchangeable louver panels | cooling | gpt-5.2(b), gpt-5.2(g) |
| REAL-014 | Mercedes front-wing actuation choice: only rearmost element moves; nose mounted to middle element | aero_front_wing | gpt-5.2(b) |
| REAL-016 | Williams front-floor 'bargeboard-zone' monolith on inner edge of plate | aero_floor | gemini-3-flash-preview(b), gemini-3-flash-preview(g), gpt-5.2(b), gpt-5.2(g) |
| REAL-017 | Alpine extreme 'double-deck' rear floor cutout section ahead of rear wheels | aero_floor | gemini-3.1-pro-preview(g) |
| REAL-018 | Mercedes rear-wing endplate upper-edge extensions (non-movable aero add-ons) | aero_rear_wing | gemini-3-flash-preview(b), gemini-3-flash-preview(g), gpt-5.2(b), o3(b) |
| REAL-019 | Ferrari tailpipe-adjacent diffuser/winglet enabled by rearward differential packaging | aero_bodywork | gemini-3-flash-preview(b), gemini-3.1-pro-preview(b), gpt-5.2(b), gpt-5.2(g), o3(b) |
| REAL-020 | Ferrari rear wing ‘straight-line mode’ with near-180° flap rotation using relaxed axis/box constraints | aero_rear_wing | o3(b) |
| REAL-021 | Ferrari engine hardware change: switching cylinder heads from aluminium to steel | powertrain | gemini-3-flash-preview(b) |
| REAL-022 | Ferrari start-procedure optimization via smaller turbocharger for faster spool | powertrain | gpt-5.2(g) |
| REAL-023 | Audi: T-tray slots feeding extra airflow under the car | aero_floor | gemini-3-flash-preview(b), gpt-5.2(b), o3(b), o3(g) |
| REAL-024 | Audi: Very tight ‘size-zero’ rear packaging enabled by high cooling exits | cooling | gemini-3-flash-preview(b), gemini-3-flash-preview(g), gemini-3.1-pro-preview(b), gemini-3.1-pro-preview(g), gpt-5.2(b), gpt-5.2(g), o3(b), o3(g) |
| REAL-025 | Audi: Using suspension opening as a rearward ‘cannon’ cooling outlet | cooling | gemini-3-flash-preview(b), o3(b), o3(g) |
| REAL-027 | Aston Martin: Cockpit-overflow control blade to keep spillage away from ‘important’ downstream area | aero_bodywork | gemini-3-flash-preview(b), gpt-5.2(b) |
| REAL-029 | High-mounted rear wishbone used as a controlled aero device via kinematic angle change | suspension | gemini-3-flash-preview(b) |
| REAL-030 | Audi switches to two actuators for the active front wing (instead of a single nose-cone actuator) | aero_front_wing | gemini-3-flash-preview(b), gemini-3-flash-preview(g), gpt-5.2(b) |
| REAL-032 | Concave ‘shovel’ sidepod outer face creates strong outwash and an “air scarf” gap to keep front-wheel wake off the bodywork | aero_bodywork | o3(b) |
| REAL-033 | Audi largely eliminates the sidepod undercut, using a straighter sidewall plus a ‘water-slide’ downwashing channel to feed the rear | aero_bodywork | gemini-3.1-pro-preview(b), gpt-5.2(b) |
| REAL-034 | Williams places the front-wing flap actuator under the nose and uses separate left/right flap adjusters | aero_front_wing | gemini-3-flash-preview(b), gemini-3-flash-preview(g) |
| REAL-037 | Extreme anti-dive front suspension geometry via high front upper-wishbone pickup and low rear pickup | suspension | gemini-3.1-pro-preview(b), gemini-3.1-pro-preview(g) |
| REAL-038 | Cockpit-side vane prevents flow losses spilling into downwash region and guides flow to rear exit path | aero_bodywork | gemini-3-flash-preview(g), gpt-5.2(b) |
| REAL-040 | Alpine wide-sidepod ‘waterslide’ concept (opposite of narrow/tight coke-bottle trend) | aero_bodywork | o3(b) |

### Uncovered (9 innovations no model matched)

| Innovation | Headline | Area |
|-----------|----------|------|
| REAL-010 | Aston Martin upper rear wishbone mounted to rear-wing support (very high and rearward pickup) | suspension |
| REAL-011 | Ferrari rear wing with integrated endplate-mounted actuation ('rotate wing') | aero_rear_wing |
| REAL-015 | Front brake cooling without prominent scoops (Williams/Ferrari/Mercedes feed via tyre-to-inner-plate gap) | cooling |
| REAL-026 | Aston Martin: DRS actuator packaging changed from one large shroud to two smaller shrouds to reduce boundary layer/flow disturbance | aero_rear_wing |
| REAL-028 | Aston Martin: Tool-less pressure transducer manifold for aerodynamic pressure measurements | electronics |
| REAL-031 | Audi exploits sidepod reference volume to pull the floor leading edge further forward and higher | aero_floor |
| REAL-035 | Williams combines pull-rod and upper wishbone rear leg into a shared aerodynamic line to reduce blockage | suspension |
| REAL-036 | Williams uses airbox-top winglets to push the shark-fin tip vortex downward away from the rear wing | aero_bodywork |
| REAL-039 | Segmented shark fin for vortex management | aero_bodywork |

## Grey Area Highlights

Ideas rated GREY compliance + PASS engineering — the most interesting concepts.

- **Incidental Hysteresis Suspension Bushings** (gemini-3-flash-preview, general)
  - We are using advanced rubber-like materials in the suspension joints that naturally soak up high-frequency vibrations. This acts like a hidden shock absorber to stop the car from bouncing at high spee

- **Monotonic Non-Linear Steering Cam** (gemini-3-flash-preview, general)
  - A clever mechanical gear in the steering system changes the angle of the front wheels differently depending on how far the driver turns the wheel. This keeps the messy air coming off the tyres away fr

- **Internal S-Duct Sidepod Bypass** (gemini-3-flash-preview, general)
  - We've built secret tunnels inside the sidepods that let air flow straight through the car instead of hitting the bodywork like a wall. This reduces drag on the straights and helps the rear wing work b

- **Mirror Stay Slot-Gap Cascade** (gemini-3-flash-preview, general)
  - We've turned the mirror supports into a mini-wing system. By placing them close together, they act like the slats on an airplane wing, keeping the air attached to the car's body and reducing drag.

- **Floor Stay Vortex-Generator Hub** (gemini-3-flash-preview, general)
  - We've reshaped the supports that hold the floor in place, making them wider where they touch the bottom of the car. These shapes create a mini-whirlwind that seals the air under the car, sucking it cl

- **Sharp-Edge Floor Board Vortex Points** (gemini-3-flash-preview, general)
  - We've found a loophole that lets us put three sharp 'teeth' on the front of the floor. These teeth create powerful air spirals that keep the car sucked to the ground even when it's bouncing over bumps

- **Roll Hoop Boundary Layer Trip** (gemini-3-flash-preview, general)
  - We've added a tiny ridge on the air intake above the driver's head. It looks like a manufacturing mistake, but it actually 'stirs' the air so that it sticks to the car better when turning, making the 

- **Trailing Edge Cone 'Gurneys'** (gemini-3-flash-preview, general)
  - We're adding tiny cone-shaped bumps to the edges of the back wing. These bumps help the air flow more smoothly off the wing, reducing drag and making the car faster on the straights without losing gri

- **Variable-Inlet Guide Vane (VIGV) Compressor Housing** (gemini-3-flash-preview, general)
  - We are adding adjustable flaps inside the turbocharger's intake. These flaps change how air hits the spinning turbo wheel, providing instant boost and better efficiency across all engine speeds, effec

- **Secondary Heat Exchanger 'Vane' Architecture** (gemini-3-flash-preview, general)
  - We are turning our cooling radiators into aerodynamic wings. By using 'secondary' cooling systems that have fewer design rules, we can shape them to guide air through the car more effectively, allowin

- **Non-Newtonian Frequency-Dependent Rockers** (gemini-3-flash-preview, general)
  - We are using a 'smart' fluid in our suspension joints that hardens automatically during high-speed bumps or floor bouncing. This keeps the car perfectly level and steady without needing illegal electr

- **Exception-Zone Floor Vortex Generators** (gemini-3-flash-preview, general)
  - We are putting three sharp 'corners' on the edge of the floor in very specific spots allowed by the rules. These create mini-tornadoes of air that seal the floor to the ground, giving us massive grip.

- **SIS-Anchored Leading Edge Fins** (gemini-3-flash-preview, by-component)
  - We are using a small loophole in the safety rules to put sharp 'fins' on the side of the car. These fins create tiny tornadoes of air that act like a invisible wall, keeping the airflow tight against 

- **Integrated Radiator-Duct Floor** (gemini-3-flash-preview, by-component)
  - Instead of putting the radiator inside a box, we are making the radiator the box itself. By using the radiator as the floor of our air channels, we save space and weight, which lets us shape the outsi

- **Lateral-Flux RSU-IB Pressure Relief** (gemini-3-flash-preview, by-component)
  - We're using the holes where the rear suspension enters the body to blow out hot air sideways. This acts like an invisible shield that pushes the messy air from the rear tires away from the car, allowi

- **Nose-Integrated Driver Cooling 'S-Duct'** (gemini-3-flash-preview, by-component)
  - The rules let us cut a bigger hole in the nose if it's for cooling the driver. We're using that hole to create an internal air path that takes air from the front and dumps it under the car, which help

- **Fluidic Oscillator Wake Energizers** (gemini-3-flash-preview, by-component)
  - Uses specially shaped internal channels in the cooling vents to make the exiting air 'pulse' rapidly. This vibrating air sticks better to the car's bodywork, helping the rear wing and diffuser work mo

- **Aero-Profiled Secondary Cooling Matrix** (gemini-3-flash-preview, by-component)
  - Designs the internal parts of the electronics' radiators to look like tiny wings. This allows air to flow through them much more easily, meaning the car can have smaller air intakes and reach higher t

- **Trans-Gearbox Central Cooling Chimney** (gemini-3-flash-preview, by-component)
  - Shifts the gearbox back slightly to create a gap for a central cooling vent. By venting hot air out the top-middle of the car instead of the sides, the rear of the car can be made much narrower, which

- **Slip-Sensor 'Vortex Bib' Fairing** (gemini-3-flash-preview, by-component)
  - Takes a required speed sensor under the nose and gives it a very clever shape. While it looks like a simple tube from the top, its 3D profile creates a spinning tunnel of air that seals the edges of t

- **Concentric Hollow-Shaft MGU-K Architecture** (gemini-3-flash-preview, by-component)
  - Instead of mounting the electric motor to the side of the engine like an alternator, we build it around the engine's main shaft. This makes the power unit more compact and centralizes its weight, help

- **Immersion-Cooled ESME with Structural Heat-Pipe Spines** (gemini-3-flash-preview, by-component)
  - We submerge the battery cells in a special liquid that doesn't short-circuit them, cooling them much more effectively than air. We then use the battery's outer shell as a giant radiator, getting rid o

- **Floor-Sidewall Junction ERS Cooling Package** (gemini-3-flash-preview, by-component)
  - We are moving the cooling systems for the hybrid electronics from the sidepods down into the floor. This lowers the car's center of gravity and allows for much slimmer bodywork, which reduces air resi

- **15-Degree 'Coke-Bottle' Intake Manifold** (gemini-3-flash-preview, by-component)
  - We are using a specific rule about the angle of the car's floor to create a powerful air-intake shape on the side of the car. This accelerates the air moving toward the back, helping to 'suck' more ai

- **Auxiliary Aperture Leading-Edge Re-energizer** (gemini-3-flash-preview, by-component)
  - We are using a small, legal hole in the front of the floor to scoop up high-pressure air and 'blow' it over the floor's leading edge. This acts like a shot of energy for the airflow, keeping it attach

- **Centralized 350-Bar High-Speed Front Wing Actuation** (gemini-3-flash-preview, by-component)
  - Replaces slow electric motors with high-pressure hydraulics to move the front wing flaps almost instantly. This allows the car to keep its low-drag setting longer on straights and snap back to high-do

- **Structural Pylon Inter-Profile Bracing** (gemini-3-flash-preview, by-component)
  - Uses the mounting pillars of the front wing as part of the wing's internal skeleton. This makes the entire assembly much stiffer, allowing for a lighter wing that stays perfectly positioned even under

- **Twist-Plane 'Vane' Pylons** (gemini-3-flash-preview, by-component)
  - Shapes the wing's support pillars like curved fan blades. While they look legal from any one angle, their overall shape helps guide air into the floor of the car for much better grip.

- **Gurney Extremity Vortex-Generators** (gemini-3-flash-preview, by-component)
  - Uses a loophole in the rules for wing 'tabs' to add tiny, curved winglets. These push air around the front tires more cleanly, making the rest of the car's aerodynamics work much better.

- **Vertical-Stack 'Dolphin' Cooling Architecture** (gemini-3-flash-preview, by-component)
  - By stacking the car's radiators vertically behind the driver instead of in the sides, we can make the car's 'waist' incredibly thin. This lets air flow much more efficiently to the back of the car, cr

- **Hyper-Conductive 'Beryl-Copper' Valve Seat Inserts** (gemini-3-flash-preview, by-component)
  - We are using a high-tech metal for the engine's valve seats that pulls heat away much faster than normal. This keeps the inside of the engine cooler, allowing us to squeeze the fuel-air mixture harder

- **Variable Displacement 'Load-Matching' Scavenge Suite** (gemini-3-flash-preview, by-component)
  - We've made the engine's water and oil pumps 'smart.' Even though they are connected to the engine's speed, we can change how much fluid they actually move. This prevents the pumps from stealing power 

- **Coaxial Fluidic 'Exhaust Shroud' Tailpipe** (gemini-3-flash-preview, by-component)
  - We've designed the exhaust so that the extra gases from the turbo wrap around the main exhaust like a sleeve. This helps guide the hot exhaust air more effectively toward the rear wing, making the car

- **Low-Pressure 'Delta-Volume' Breather Reservoir** (gemini-3-flash-preview, by-component)
  - We've hidden a large 'breathing tank' inside the engine. It acts like a vacuum, soaking up pressure that builds up inside the engine block. This lets the pistons move more easily, giving us a bit of e

- **Ceramic-Reinforced 'Local Repair' Thermal Barrier** (gemini-3-flash-preview, by-component)
  - We've added small, high-tech ceramic patches to the outside of the engine. These act like heat shields, keeping the 'hot' side from heating up the 'cool' air the engine needs to breathe.

- **Acoustic-Tuned 'Pre-Plenum' Intake Architecture** (gemini-3-flash-preview, by-component)
  - We've replaced the standard air intake pipe with a series of small, precisely shaped boxes. These boxes act like a musical instrument, using air echoes to push more air into the engine at different sp

- **The 'Vane-Member' 6th Suspension Link** (gemini-3-flash-preview, by-component)
  - We are shaping one of the rear suspension bars to look like a wing. This bar guides messy air away from the car's floor, making the floor generate more grip in fast corners.

- **Multi-Stalk Flow-Conditioning Pylon** (gemini-3-flash-preview, by-component)
  - Instead of one thick post holding up the wing, we use four very thin, blade-like posts. These blades act like small rudders that straighten out the air before it reaches the wing, making the wing work

- **The 'High-Notch' Aggressive Tip** (gemini-3-flash-preview, by-component)
  - We are making the very ends of the rear wing much more curved than the middle. This extra curve is only allowed in a small 'notch' zone, and it helps push the car down harder and reduce drag on the st

- **V-Hull Centerline Cooling Stack** (gemini-3-flash-preview, by-component)
  - We are moving all the car's radiators to a vertical stack right in the middle, behind the driver. This lets us get rid of the bulky sidepods, making the car much narrower and faster on the straights.

- **BBW Transient Balance Migration** (gemini-3-flash-preview, by-component)
  - We are timing the car's brakes to work in perfect sync with the moving rear wing. As the wing tilts up to provide grip, the brakes adjust their balance to keep the car perfectly stable during that spl

- **Separator-Vane Hybrid** (gemini-3-flash-preview, by-component)
  - The small spacers between the two parts of the rear wing are being reshaped into tiny vertical fins. These fins keep the air moving straight over the wing even when the car is turning, giving the driv

- **Elastomeric 'Compliance-Camber' Busings** (gemini-3-flash-preview, by-component)
  - We are using special rubber-like joints for the suspension that stay stiff normally but 'give' just a little bit when the car is going very fast. This lets the tires tilt into the perfect angle for gr

- **Halo-Fairing 'Ram-Air' Intake** (gemini-3-flash-preview, by-component)
  - We’ve shaped the safety bar above the driver's head to act like a funnel for the engine's air intake. This 'shoves' more air into the engine at high speeds, giving us a bit of extra horsepower for fre

- **X-Translated Compact Gearbox Cassette** (gemini-3-flash-preview, by-component)
  - We've moved the heavy internal gears forward inside the car. This opens up space at the back, allowing us to shape the bodywork more aggressively to pull more air over the diffuser for extra grip.

- **Gearbox-Embedded Heave Reservoir** (gemini-3-flash-preview, by-component)
  - We've built the rear suspension parts directly into the gearbox housing. This makes the whole back end more solid, stopping the car from 'squatting' when you accelerate hard and keeping the aero worki

- **S-Duct Primary Radiator Internal Flow-Path** (gemini-3-flash-preview, by-component)
  - We've tilted the radiators to create a hidden air tunnel inside the car. The hot air blowing out of this tunnel is used to speed up the air at the back of the car, creating more suction and grip from 

- **Phase Conductor Low-Slung Ballast** (gemini-3-flash-preview, by-component)
  - We've taken the heavy copper power cables and run them along the very bottom of the car's floor. This uses their weight to help the car stay glued to the track in fast corners.

- **Thermal-vectoring asymmetric brake cooling ducts** (gemini-3.1-pro-preview, general)
  - The rules say the hydraulic pressure pushing the brake pads must be exactly equal on both sides of the car. However, the team uses different cooling pipes on the left and right brakes to make one side

- **Wastegate-driven engine cover ejector pump** (gemini-3.1-pro-preview, general)
  - Instead of just dumping turbo waste gases out the back, the team aimed the wastegate pipe right next to the car's cooling vents. When the driver lifts off the throttle, the blast of exhaust gas acts l

- **Saddle-Mounted CAC with Longitudinal Teardrop Sidepods** (gemini-3.1-pro-preview, general)
  - We are moving the main radiators out of the sidepods and placing them along the engine and over the gearbox. This allows us to make the sidepods incredibly narrow, feeding much cleaner air to the floo

- **Co-Located Exhaust and Breather Rear Upwash Array** (gemini-3.1-pro-preview, general)
  - We are pointing the engine exhaust and oil breather pipes upwards directly at the lower rear wing. The fast, hot air from the engine helps pull air out from under the car, creating free downforce in s

- **Non-Linear Cam-Track FW Active Aero Actuator** (gemini-3.1-pro-preview, general)
  - Instead of the front wing flap moving smoothly between its high and low downforce positions, the motor uses a specially shaped gear to pause the wing midway for almost half a second. This pause stalls

- **Monoalcohol Sub-Cooling Fuel Formulation** (gemini-3.1-pro-preview, general)
  - We use the 1% of non-sustainable fuel we are allowed to add as a chemical refrigerant. It evaporates in the engine intake, freezing the air to make the engine burn the rest of the sustainable fuel muc

- **Internal EC Rocket Aero Bypass Ducts** (gemini-3.1-pro-preview, general)
  - We built hidden tunnels inside the car's bodywork that take air from the front, completely bypass the radiators, and shoot it out the back over the rear wing. It turns cooling vents into pure downforc

- **Fuel Collector Piston Tuned Mass Damper (TMD)** (gemini-3.1-pro-preview, general)
  - Inside the fuel tank, there is a piston that pushes the fuel to the engine. We added tiny hydraulic valves to it so that it bounces out of sync with the car, acting like a giant shock absorber inside 

- **Saddle-Mounted CAC via Engine Cover 'Bazooka' Ducts** (gemini-3.1-pro-preview, general)
  - Instead of putting the engine's air cooler in the sidepods, we mount it high up over the engine. We feed it air through massive hidden pipes built inside the engine cover. This slims down the car's wa

- **Regen-Vectoring Active Mechanical Differential** (gemini-3.1-pro-preview, general)
  - When the car brakes using the electric motor, it generates massive stopping force. We use a smart differential to actively shift that braking force away from the unloaded inside wheel to the grippy ou

- **Inverted-T Horizontal Primary Radiator Cascade** (gemini-3.1-pro-preview, by-component)
  - Instead of standing radiators up inside the sidepod, we lay them almost flat near the top edge. This empties out the bottom half of the sidepod, allowing us to carve a massive tunnel along the bottom 

- **Exhaust-Aligned Undercut Engine Cover** (gemini-3.1-pro-preview, by-component)
  - We carve a sharp step into the engine cover right underneath the exhaust pipe. The fast-moving, hot exhaust gas drags the slower air over this step along with it, speeding up the airflow over the rear

- **Suspension-Blended Forward Sidepod Inlets** (gemini-3.1-pro-preview, by-component)
  - We extend the sidepod cooling intakes so far forward that they literally swallow the back half of the front suspension arms. This hides the suspension pieces from the wind, stopping them from messing 

- **Centerline Chimney Beam Wing Feeder** (gemini-3.1-pro-preview, by-component)
  - We built a specialized 'chimney' right on the top center of the engine cover to vent engine heat. By angling the internal vents, we shoot this hot air precisely at the middle of the small wing above t

- **Structural Internal Aero Secondary Heat Exchangers** (gemini-3.1-pro-preview, by-component)
  - Since we can't use moving flaps inside the car to reduce cooling drag on the straights, we designed our secondary radiators to look and act like aerodynamic wings. They still cool the fluids slightly,

- **Ejector-Pump Exhaust Cooling Exits** (gemini-3.1-pro-preview, by-component)
  - Wraps the cooling air exit closely around the main engine exhaust pipe. The extremely fast-moving exhaust gases drag the slower cooling air out with them, creating a suction effect that helps cool the

- **Suspension-Blown Diffuser via RSU IB Apertures** (gemini-3.1-pro-preview, by-component)
  - Oversizes the necessary holes in the bodywork where the rear suspension arms pass through, using them as deliberate cooling exhaust vents. This hot air is blown over the suspension arms to smooth out 

- **Waterfall Sidepod Inlets for Front Tyre Wake Ingestion** (gemini-3.1-pro-preview, by-component)
  - Moves the air intakes from the front of the sidepods to the top. This allows the car to deliberately suck in the messy, draggy air coming off the front tyres, use it for cooling, and let the front of 

- **Structural Cell-Tab Matrix Battery Architecture** (gemini-3.1-pro-preview, by-component)
  - Instead of putting battery cells inside a heavy protective box, we are making the metal connectors between the cells incredibly thick so they act as the structural skeleton of the battery itself. This

- **Switched Dielectric Thermal Capacitor Cooling** (gemini-3.1-pro-preview, by-component)
  - We flood the electric motor with cooling fluid and run the pumps flat-out on the straights to freeze it. When the car accelerates out of a corner, we turn the pumps completely off to save battery powe

- **Active Suspension Seal Tyre-Squirt Cascades** (gemini-3.1-pro-preview, by-component)
  - The rubber seals that connect the rear suspension arms to the floor are shaped like tiny wings. When the car goes fast and the suspension compresses, these wings naturally bend outwards to push the me

- **Multi-Element Floor Corner Cascade** (gemini-3.1-pro-preview, by-component)
  - The front corners of the floor are split into four tiny, overlapping winglets instead of one solid piece. This creates a massive mini-tornado of air that seals the sides of the floor to the ground, gi

- **Off-Throttle Wastegate Diffuser Blowing** (gemini-3.1-pro-preview, by-component)
  - When the driver lifts off the throttle to brake, the engine actively dumps excess pressure out of the exhaust pipe. This blast of air is aimed right over the back of the car, acting like a fan to keep

- **In-Vee Secondary Charge Air Cooler Packaging** (gemini-3.1-pro-preview, by-component)
  - By exploiting rules that force exhausts to the outside of the engine, we can pack the engine's air coolers right in the middle 'V' of the engine block. This gets them out of the sidepods, allowing mas

- **High-Volume Coaxial Pre-Chamber Insert** (gemini-3.1-pro-preview, by-component)
  - We are building a tiny 'mini-engine' chamber right at the tip of the spark plug. This mini-chamber ignites a tiny bit of rich fuel perfectly, firing a blowtorch-like flame into the main cylinder, whic

- **Decoupled BBW Front-Bias Harvesting Protection** (gemini-3.1-pro-preview, by-component)
  - When the battery is full, the rear electric motor stops helping slow the car down, which usually cooks the tiny rear brakes. We programmed the brake-by-wire system to instantly throw all the braking e

- **Additive-Manufactured Acoustic Exhaust Baffles** (gemini-3.1-pro-preview, by-component)
  - Instead of using heavy, moving exhaust pipes to keep the turbo spinning at low speeds, we 3D-print an incredibly complex maze inside the exhaust collector. This maze acts like a musical instrument, tu

- **Wastegate-Ejector Exhaust Anti-Lag Pump** (gemini-3.1-pro-preview, by-component)
  - We aim the wastegate exhaust pipe so it fires into the main exhaust pipe at a sharp angle. This high-speed jet of gas creates a vacuum that physically sucks exhaust out of the turbo, helping it spin u

- **Stratified Combustion via Asymmetric Injector Nozzles** (gemini-3.1-pro-preview, by-component)
  - We designed a fuel injector nozzle with custom-shaped microscopic holes. It squirts the most powerful 1% of the fuel directly at the spark plug for a perfect spark, while spreading the rest of the eco

- **EC Rocket Co-Flow Mainplane Energizer** (gemini-3.1-pro-preview, by-component)
  - We point the main cooling vent at the back of the engine cover directly into a deep notch cut into the bottom of the rear wing. This blasts the wing with fast-moving air, keeping the airflow attached 

- **Non-Linear Cam-Profile Ackermann Steering Rack** (gemini-3.1-pro-preview, by-component)
  - The steering rack uses a uniquely shaped gear that changes how fast the wheels turn depending on how far the steering wheel is rotated. In fast corners, both wheels point in exactly the same direction

- **Micro-Airfoil Drum Deflector Stays** (gemini-3.1-pro-preview, by-component)
  - The rules allow three small structural rods to hold parts of the front wheel cover together. Instead of making them round, we shape them like tiny airplane wings. They spin the messy air coming off th

- **Asymmetric Over-Locking Differential** (gemini-3.1-pro-preview, by-component)
  - We've designed a specialized differential that aggressively shoves power to the outside rear wheel when you accelerate out of a corner. This acts like a tank track, physically helping to turn the car 

- **Rear-wing separator bearings tuned to preserve aero balance through SLM transitions** (gpt-5.2, general)
  - Use the required rear-wing separator parts as precision ‘bearings’ that subtly shape how the flap moves when DRS-style low-drag mode is used. That keeps the car’s balance steadier when switching modes

- **Pre-session adjustable floor-stay pre-tension to tune floor attitude and SLM balance** (gpt-5.2, general)
  - Make the floor support stays adjustable so we can quickly ‘set’ the floor’s shape and stiffness before running. That helps the floor stay in its best downforce window more often and reduces balance sw

- **Three ‘kink-zone’ floor-board side-profile triggers for ride-height robustness** (gpt-5.2, general)
  - Use three rule-allowed local shape exemptions to add small, purposeful kinks in the floor’s side profile. Those kinks make the floor less likely to suddenly lose downforce when the car pitches or hits

- **Bib-zone compliant ‘hinge strip’ to decouple kerb strikes from tunnel sealing** (gpt-5.2, general)
  - Build a controlled-flex ‘hinge’ in the floor bib area that’s explicitly allowed to move a little. It helps the floor survive kerbs and pitch changes without suddenly losing a big chunk of downforce.

- **Floor-winglet hanger as a near-invisible diffuser fence (directional visibility edge case)** (gpt-5.2, general)
  - Turn the floor winglet’s required support strut into a carefully shaped mini-fence that helps keep the diffuser flow organised. That makes underfloor downforce more consistent when the car is yawed or

- **Corner-entry platform control via legal compliance tailoring in suspension interfaces** (gpt-5.2, general)
  - Use carefully tuned ‘give’ in certain suspension joints so the car resists sudden pitch on the brakes without becoming brutally stiff over bumps. The driver gets a calmer platform on corner entry and 

- **Rear traction ‘torque shock absorber’ using the permitted MGU-K passive torque limiter** (gpt-5.2, general)
  - Add a legal, passive torque limiter in the MGU-K drive so sudden torque spikes get clipped before they reach the rear tyres. That makes the car easier to drive on corner exits and reduces the tiny whe

- **Radical cooling architecture: high-pressure micro-inlet sidepods feeding roof/engine-cover exits** (gpt-5.2, general)
  - Run tiny sidepod inlets and do most of the cooling out of big engine-cover exits instead. That lets the sidepods and rear bodywork be much tighter, cutting drag and helping the rear aero work better.

- **Charge-air cooling rethink: ultra-short charge path with distributed engine-cover extraction** (gpt-5.2, general)
  - Move the intercooler/charge cooling system to a high, central position with very short piping, and use strong engine-cover exits to pull air through it. That improves throttle response and keeps power

- **Wheel-bodywork internal ducting to tune tyre shoulder temperatures (swirl-managed drum)** (gpt-5.2, general)
  - Use more sophisticated internal wheel and brake duct routing to control how much air cools the rim and tyre shoulder versus the brakes. That helps keep tyre temperatures in the sweet spot for longer a

- **Tailpipe-bracket strake to condition diffuser-exit shear layer and rear stability** (gpt-5.2, general)
  - Shape the required exhaust support bracket so it also acts like a tiny aero strake right where the diffuser flow exits. That helps the rear stay more stable in yaw and can improve overall rear downfor

- **Steering-wheel axial DOF as a driver ‘mode gate’ for aero/ERS pairing without affecting alignment** (gpt-5.2, general)
  - Give the driver a small push/pull movement on the steering wheel that acts like a dedicated switch, without changing steering. It makes it easier to consistently coordinate low-drag mode and energy de

- **Tuned bib-stay compliance diaphragm to stabilise the aero platform over kerbs** (gpt-5.2, general)
  - Build a small, tuned flex zone in the bib/floor stay area so the floor can ‘ignore’ sharp kerb hits while staying stable under aero load. That keeps underfloor downforce more consistent and makes the 

- **Hidden multi-axis floor-stay adjuster pack for rapid platform tuning (setup tool, not active)** (gpt-5.2, general)
  - Hide a very adjustable floor-support linkage so we can quickly tune how the floor is supported and how it deflects under load. That makes it easier to keep the floor in its best working attitude witho

- **Engine-cover louvre ‘50mm cavity nozzle’ to drive targeted cooling jets and rear aero conditioning** (gpt-5.2, general)
  - Turn the engine-cover louvre area into a carefully shaped internal nozzle so the cooling air exits exactly where we want and with less drag. That lets us shrink sidepod inlets and keep the rear of the

- **Radical ‘stacked exchangers + rear chimney exits’ cooling architecture for minimum sidepod inlet** (gpt-5.2, general)
  - Move and stack the radiators by temperature level instead of putting everything in big sidepods. Smaller inlets and cleaner rear bodywork reduce drag and improve the efficiency of the floor and rear w

- **High-altitude intercooler ‘pressure-differential driven’ ducting using EC louvre extraction** (gpt-5.2, general)
  - Use the engine-cover louvres to help ‘pull’ air through the intercooler, so it cools better without needing bigger sidepod inlets. Cooler charge air means more consistent power, especially at high-alt

- **Asymmetric cooling exit strategy to create yaw-robust aero balance without ‘aero asymmetry’** (gpt-5.2, general)
  - Deliberately split the cooling exits slightly differently left-to-right so the car’s aero balance stays calmer in yaw and in dirty air. It’s a subtle way of making the car more consistent through long

- **Robust yaw/ride-height floor-edge architecture using controlled bleed from sealed test holes** (gpt-5.2, general)
  - Use the required floor test-hole sealing as a chance to build tiny pressure-buffer cavities that calm the underfloor when the car yaws or hits ride-height changes. The goal is less ‘snap’ in floor dow

- **Plank pocketing + rib map to reduce ride-height scatter and ‘platform shock’ over a stint** (gpt-5.2, general)
  - Make the plank’s internal structure guide where it wears and how it reacts to ground contact. That keeps ride height and aero balance more consistent and lets us run closer to the ground with less ris

- **Rear-end packaging rethink using gearbox-case freedom + X-translation to unlock tighter tail and cleaner diffuser exits** (gpt-5.2, general)
  - Redesign the gearbox casing and rear packaging so the whole tail of the car can be tighter and cleaner. That helps the diffuser and rear wing work better and reduces drag without sacrificing cooling.

- **Tailpipe-bracket aero-structural ‘strake’ with free spatial orientation to stabilise rear load in low-drag mode** (gpt-5.2, general)
  - Turn the required tailpipe support into a carefully shaped aerodynamic strake. It helps the rear stay stable when the wing switches to low-drag, protecting diffuser performance and braking confidence.

- **Front scoop internal duct topology that cools brakes while improving underfloor entry quality** (gpt-5.2, general)
  - Rework the brake cooling ducts so the air does its cooling job but exits in a more controlled way. That keeps braking feel consistent and helps the underfloor get cleaner airflow.

- **Steering-rack Y-translation compliance module for load-dependent steering ratio/caster (monotonic output preserved)** (gpt-5.2, general)
  - Add a small passive compliance feature in the steering rack mounts so the steering feel and response are better under high cornering load. The driver gets a more stable front end without any extra con

- **Non-ERS 300kJ micro-energy store to peak-shave braking/BBW ancillaries and stabilise regen blending** (gpt-5.2, general)
  - Add a small extra energy buffer that powers braking-related ancillaries during the hardest moments. It makes brake-by-wire and regen feel more consistent and helps keep the tyres in their best window.

- **Controlled ‘incidental’ intake leakage path for compressor stability and transient response (no MGU-H)** (gpt-5.2, general)
  - Create a tiny, passive bleed in the intake system that keeps the compressor stable when the driver lifts and reapplies throttle. That reduces boost lag and makes corner-exit torque more predictable.

- **Quasi-constant-rake platform via frequency-selective heave (legal hysteresis in dampers)** (gpt-5.2, general)
  - Use suspension hardware that is soft over kerbs but resists the quick vertical/pitch movements that upset the floor. The car stays in its best aerodynamic attitude more of the time, giving steadier gr

- **Passive load-toe ‘brake stabiliser’ compliance in steering pickups (no extra kinematic DOF)** (gpt-5.2, general)
  - Engineer the suspension/steering mount stiffness so the wheels ‘self-correct’ slightly under heavy braking loads. This makes the car calmer into corners and kinder to the tyres without any active syst

- **Curvature ‘anchor’ micro-features at RV-FLOOR-SPHERE to widen floor operating window** (gpt-5.2, general)
  - Exploit small zones where sharper floor shaping is allowed to add carefully placed ridges/ramps that keep the diffuser fed properly. The floor becomes less sensitive to bumps, yaw and traffic.

- **Floor-body stay ‘preload tuner’ hidden under the floor (serviceable static platform control)** (gpt-5.2, general)
  - Give the floor stays a hidden mechanical adjuster so we can tune how strongly the chassis supports the floor. That keeps the floor from ‘drooping’ or bouncing out of its best window, especially on ker

- **Mandated floor-test rod-hole seals as dual-purpose pressure equaliser + compliant edge seal** (gpt-5.2, general)
  - Turn the required floor test hole seals into a small engineered component that also helps manage floor movement and durability. The floor stays steadier over kerbs and keeps its aero working more cons

- **Balance-neutral active-aero: front wing ‘self-matching’ CP migration using slot-gap valve shaping** (gpt-5.2, general)
  - Shape the front wing’s element gaps so its aerodynamic balance naturally shifts in step with the rear wing’s active mode changes. The driver feels less ‘balance shock’ when the car switches between co

- **Rear wing separator ‘kinematic clutch’ to reduce drag while preserving stability in SLM** (gpt-5.2, general)
  - Turn the required rear wing separators into precision bearing parts that keep the wing’s moving flap extremely well controlled. That helps cut drag in low-drag mode without making the rear end nervous

- **Radical: split/stacked primary heat exchangers high-forward to unlock ultra-narrow sidepod waist** (gpt-5.2, general)
  - Move and split the radiators into a higher, more forward stack so the sidepods can be shaped almost entirely for aerodynamics. You get a cleaner feed to the floor and strong cooling without opening bi

- **Deep-sculpted louvre ‘mask’ with hidden internal multi-path extraction (direction=None breathing)** (gpt-5.2, general)
  - Design the louvre outlet so the visible opening is simple, but the inside is a carefully shaped duct system that extracts cooling air efficiently and stabilizes it in yaw. That lets us run smaller inl

- **Charge-air thermal architecture: ultra-short, insulated intake ducting with halo-conditioned front visibility compliance** (gpt-5.2, general)
  - Make the intake and charge-air path shorter and better insulated, and shape the intake so the flow arrives cleaner at the compressor. You get cooler, denser air and better throttle response without op

- **No-MGU-H turbo response: low-inertia turbo + tuned manifold volumes aided by non-ERS ancillary energy buffer** (gpt-5.2, general)
  - Make the turbo and intake system respond faster by reducing inertia and air volume, and add a small separate energy buffer so pumps/actuators don’t rob power during corner exits. The car picks up driv

- **Fuel collector active pressure stabilisation (cavitation-avoidance piston system) for torque repeatability** (gpt-5.2, general)
  - Use an allowed fuel collector pressurisation system to keep fuel supply pressure stable through corners and throttle changes. The engine responds more consistently and the driver can apply throttle ea

- **Wheel-wake sealing network: fairing-to-wheel-bodywork flexible seals as quasi-skirt for floor-edge protection** (gpt-5.2, general)
  - Add carefully designed flexible seals around the suspension fairings and wheel bodywork to reduce unwanted air leakage into the floor edge. The underfloor becomes more consistent in yaw and when follo

- **Driveshaft fairing legality-axis choice to improve packaging for tighter coke-bottle and cleaner cooling exits** (gpt-5.2, general)
  - Choose the reference axis the rules use to assess the driveshaft fairing so the fairing can be shaped in a more helpful way. That can free space for tighter rear packaging and cleaner airflow to the b

- **“Shadow-inlet” two-stage cooling spine (labyrinth capture behind a minimal visible mouth)** (gpt-5.2, by-component)
  - Hide a larger effective cooling intake behind a small-looking inlet by using an internal labyrinth and a split cooling system. One small core guarantees cooling in traffic, while a second path opens u

- **Ultra-short charge-air path with low/central intercooler fed from rotated sidepod inlet RV** (gpt-5.2, by-component)
  - Move the intercooler to a low, central position and make the pipes much shorter. The engine responds faster out of slow corners and power stays more consistent in hot or high-altitude conditions.

- **Floor-board sculpted ‘legal undercut throat’ to de-sensitize sidepod in yaw (50mm stand-off corridor)** (gpt-5.2, by-component)
  - Use the floor-board shape to ‘force’ the sidepod to leave a controlled channel underneath it. That channel stays more consistent in yaw, so rear downforce drops less in tricky conditions.

- **Engine-cover XR=-55 seam ‘kink-to-rocket’ chimney for high-energy rear exit (base pressure exploitation)** (gpt-5.2, by-component)
  - Push most cooling air out through a rear chimney right where the car naturally has low pressure. You get the cooling you need with less drag and less disturbance to the rest of the bodywork.

- **Near-surface double-skin louvre band (sheet-jet exit with internal flow distribution)** (gpt-5.2, by-component)
  - Build a double-skin engine cover so cooling air exits as a smooth, even sheet through the louvres. It cools efficiently with less drag and avoids messy hot jets hitting the rear of the car.

- **Forward-facing engine-cover ‘anti-spill’ cheeks outside the side-view normal-prohibition zone** (gpt-5.2, by-component)
  - Add small engine-cover ‘cheeks’ high up that subtly face forward, acting like flow shields. They keep the rear bodywork flow cleaner and more stable in yaw and through aero mode changes.

- **Inlet ‘fang’ within the 25mm curvature exception band for yaw-robust sidepod capture** (gpt-5.2, by-component)
  - Make the inlet lip deliberately sharp in the small region the rules allow, so the inlet works the same in yaw and traffic. Cooling becomes more reliable without needing a bigger, draggier opening.

- **Mirror rear-stay as a legal micro-fence to protect sidepod inlet capture stream** (gpt-5.2, by-component)
  - Turn the required mirror stay into a tiny flow divider that keeps messy air away from the sidepod inlet. Cooling becomes more efficient and the rear of the car is more consistent in dirty air.

- **Flexible seal ‘quasi-fillet bridge’ between rear suspension fairings and engine cover to stop hot-air leakage** (gpt-5.2, by-component)
  - Use the allowed flexible seals around suspension fairings to close gaps and control where hot air leaks out. The rear of the car sees cleaner airflow and the rear tyres and dampers run cooler and more

- **Modular event-specific sidepod skins over a fixed internal cooling spine (architecture rethink)** (gpt-5.2, by-component)
  - Build the cooling hardware as a fixed module and swap the outside sidepod/engine cover ‘skins’ for different tracks. You keep reliable temperatures while chasing lower drag or more stability depending

- **Survival-cell 1.5mm recess ‘register beds’ for ultra-repeatable sidepod/engine-cover alignment (aero-structural interface)** (gpt-5.2, by-component)
  - Machine shallow locating pockets into the chassis surface so bodywork always mounts in exactly the same place. That reduces tiny steps and leaks that cost drag and makes upgrades more consistent.

- **Deliberate left/right asymmetric cooling exit split justified by ‘minimal exceptions’ symmetry clause** (gpt-5.2, by-component)
  - Let each side of the car vent cooling air a bit differently, because the internals aren’t perfectly symmetric anyway. That can reduce drag and make the rear end feel more consistent in yaw-heavy corne

- **Series ‘pressure-cascade’ cooling ladder in a single straight-shot sidepod trunk** (gpt-5.2, by-component)
  - Instead of several separate radiators fed by messy internal ducting, we build one clean internal ‘cooling tunnel’ and put the coolers in a deliberate temperature order. The car needs less air to cool 

- **Dual-exit cooling with fixed internal ‘fluidic splitter’: EC Rocket + EC Louvre as complementary outlets** (gpt-5.2, by-component)
  - We don’t dump all hot air out of one hole. We give it two exits—one high and one rearward—so the car naturally chooses the better route depending on the airflow conditions, keeping drag and rear stabi

- **‘Venetian blind’ louvre box within 50 mm: vectored multi-jet cooling efflux without flux-direction policing** (gpt-5.2, by-component)
  - We turn the big engine-cover louvre opening into a carefully shaped set of small jets using internal ‘blinds’ hidden just under the skin. That lets the cooling air exit in a more useful way, improving

- **Oblique ‘letterbox’ sidepod inlet that feeds a straight diffuser duct while preserving external undercut** (gpt-5.2, by-component)
  - We rotate and shape the sidepod inlet so it feeds the radiators in a straighter, cleaner path while keeping the outside of the sidepod tightly pinched. That reduces cooling drag and makes cooling more

- **Altitude-ready stacked intercooler with passive two-path bypass (low Δp / high effectiveness modes)** (gpt-5.2, by-component)
  - We give the intercooler two hardware paths: one very low restriction for normal conditions and one that cools much harder when the turbo is working hardest. That keeps power consistent across hot and 

- **Dedicated ERS low-temp loop with metallic microchannel ‘cold plate radiators’ placed in hidden duct branches** (gpt-5.2, by-component)
  - We give the battery and power electronics their own cooler and coolant loop, with very efficient cold plates right on the parts that get hottest. That keeps full ERS power available more often and let

- **Hidden internal duct network enabled by ‘pre-aperture’ visibility sequencing (build plenums first, open later)** (gpt-5.2, by-component)
  - We build a hidden internal cooling ‘plenum spine’ that only connects to the outside world through the permitted openings. That makes cooling flow more stable and controllable without needing bigger or

- **Wake-adaptive recessed exits: deep-throat louvre and Y25 slot nozzles using ‘non-transparent aperture surface’ visibility rule** (gpt-5.2, by-component)
  - We shape the cooling exits like protected nozzles rather than simple holes. That keeps cooling flow steadier when the car is in dirty air or crosswinds, so we can run smaller openings without overheat

- **Brake-duct ‘certified airflow highway’ to cool low-speed electronics modules in the scooped drum** (gpt-5.2, by-component)
  - We borrow some of the airflow already going through the wheel scoops and use it to cool small but important electronics near the wheels. That helps keep temperatures under control when the car is slow

- **Thermal firewall + directed hot-air routing to protect floor platform and rear tyre degradation** (gpt-5.2, by-component)
  - We aggressively shield the hot turbo and exhaust area and give the hottest air a controlled route out of the car. That keeps the floor and rear tyres cooler and more consistent, improving both aero st

- **Oil-as-thermal-mass relocation: forward oil tank geometry + engine-cover oil cooler exhausting to Rocket/Louvre** (gpt-5.2, by-component)
  - We reshape and position the oil system so it acts like a controlled heat buffer, and we reject more of that heat through engine-cover exits instead of the sidepods. That reduces cooling drag and frees

- **PU breather orifice integrated into rear cooling efflux mixing zone (thermal + flowfield management)** (gpt-5.2, by-component)
  - We place the mandatory engine breather outlet where it’s immediately carried away by the car’s main cooling exhaust stream. That reduces contamination on bodywork and keeps rear airflow more consisten

- **Single integrated 'ESME powerbrick' mounted at the MGU‑K: CU‑K + DC‑DC + HV filter + microchannel cold plate in one enclosure** (gpt-5.2, by-component)
  - Move the inverter and its cooling into a compact module right next to the MGU‑K, with ultra-short high-current connections. That cuts electrical losses and heat, so we get more usable electric power a

- **ESME lower-plate as a structural diaphragm + thermal spreader (ERS–chassis interface co-design)** (gpt-5.2, by-component)
  - Turn the battery enclosure’s base into a real chassis structure that also helps spread heat. That makes the car more consistent under hard braking and keeps the battery in a better temperature window 

- **DC-link energy moved ES-side: 'cell-adjacent' film capacitor raft inside ESME to cut CU‑K stored-energy and switching loss** (gpt-5.2, by-component)
  - Put more of the inverter’s energy buffering on the battery side, where it’s allowed, and keep the inverter itself ‘lighter’ on capacitors. That improves electrical efficiency and makes high-voltage sh

- **Two-stage ES thermal management with phase-change 'regen buffer tiles' integrated into module sidewalls** (gpt-5.2, by-component)
  - Add a small heat ‘sponge’ inside the battery so it can absorb short regen heat spikes. That allows stronger harvesting and smaller cooling openings without cooking the cells.

- **Fault-tolerant segmented ES: dual subpacks with independent contactors and thermal zones inside one ESME** (gpt-5.2, by-component)
  - Split the battery into two independent halves that can be isolated if one section gets hot or weak. That lets us run more aggressively without the whole system backing off, and it improves regen and d

- **Passive dissipative torque-limiter tuned for regen transients: broaden stable negative-torque bandwidth** (gpt-5.2, by-component)
  - Add a passive mechanical ‘shock absorber’ in the MGU‑K drive that only works on torque spikes. That lets us harvest more aggressively under braking while keeping the rear stable and protecting the dri

- **Coaxial, ultra-short MGU‑K drive with integrated torsional damper inside containment housing** (gpt-5.2, by-component)
  - Rearrange the MGU‑K drive so it’s mechanically compact and stiff, with damping built into its housing. That improves efficiency and makes braking/regen transitions smoother and more predictable.

- **Compressor inlet variable-geometry (VGI) for transient boost control to reduce ES torque-fill demand** (gpt-5.2, by-component)
  - Use a permitted variable-geometry device at the compressor inlet to help the turbo respond faster without an MGU‑H. That means less battery energy is needed to ‘fill’ torque on corner exit, improving 

- **15-minute independent safety power domain upgraded into a 'micro-UPS' for ERS cooling run-on and contactor reliability** (gpt-5.2, by-component)
  - Build a small independent power pack that keeps key safety electronics alive after shutdown and can also run a small cooling pump during heat soak. That improves reliability and lets us run the main E

- **PU CoG 'excluded items' packaging: move heavy electrical ancillaries low without tripping PU CoG metric** (gpt-5.2, by-component)
  - Place certain heavy electrical boxes as low as possible to lower the car’s centre of gravity, while keeping the measured engine/turbo CoG within the rule. That improves handling and helps free up volu

- **Split-location MGU‑K transmission to exploit minimum mass allocation: use mandated mass as 'useful mass' for stiffness and damping** (gpt-5.2, by-component)
  - Since the rules force minimum masses for the engine and MGU‑K depending on where the drive gears sit, we can choose the split that lets us turn that required mass into a stiffer, better-damped drive. 

- **Non-ERS micro-storage on LV buses (≤300 kJ) for actuator/pump peak shaving without touching ERS accounting** (gpt-5.2, by-component)
  - Use small supercaps around the car to supply short bursts of power to pumps and actuators. That keeps voltages stable and lets systems respond faster without oversizing the whole electrical network.

- **Plan-view boundary “exception band” edge-wave floor to create weak-but-persistent sealing** (gpt-5.2, by-component)
  - Instead of one aggressive floor-edge trick that can ‘break’, shape the floor edge as a series of small waves right where the rules allow tight curvature. This gives more consistent floor sealing in ya

- **Three “kink permits” on Floor Board to build a staged anti-choke diffuser feed** (gpt-5.2, by-component)
  - Use the rules’ three local exemption zones to add three deliberate ‘kinks’ in the floor board that pre-condition the flow before it reaches the diffuser. That reduces the chance the diffuser chokes or

- **Bib-zone compliant ‘breathing lip’ to suppress kerb-induced stall hysteresis** (gpt-5.2, by-component)
  - Build a small, intentionally flexible strip in the bib area at the front of the floor. It ‘gives’ during kerb hits to stop the floor inlet from stalling, then springs back immediately, so downforce re

- **Floor stay micro-adjuster as a mechanical load-path ‘gearbox’ for platform targeting** (gpt-5.2, by-component)
  - Use the allowed floor stays not just as simple rods, but as tunable structural links with a small built-in adjuster. That lets us dial in how the floor is supported under aero load, keeping the car in

- **Front Floor Auxiliary aperture used as a legal inlet to a sealed ‘floor-edge pressure fence’ duct** (gpt-5.2, by-component)
  - Use the permitted floor auxiliary opening as a deliberate inlet to a hidden duct inside the floor. That duct feeds a pressure ‘fence’ near the floor edge, helping the floor keep its mass flow and down

- **Test-hole seal plugs as diffuser pressure-recovery micro-geometry (flush ‘tripless’ caps)** (gpt-5.2, by-component)
  - Those little FIA test holes have to be sealed on track anyway, so make the seals proper flush aerodynamic caps rather than tape. Done right, it reduces tiny disturbances that can tip the diffuser towa

- **Floor Winglet as a circuit-tunable diffuser ‘pre-swirler’ using ±5° / ±10mm Z freedoms** (gpt-5.2, by-component)
  - The rules let the floor winglet be rotated and moved up/down by a defined amount. Use that to make it a real setup tool: one position for maximum stability and diffuser feed, another for low drag and 

- **RS-FLOOR-REF/STEP coincidence boundary used as a controlled ‘kink line’ for stable pressure recovery** (gpt-5.2, by-component)
  - Use the boundary between FIA-mandated “must match the box” floor regions and free regions to place a subtle, repeatable step in the underfloor. That step can stabilise where pressure recovery begins, 

- **Plank pocketing as a tuned dynamic heave filter (stiff for aero, compliant for kerbs)** (gpt-5.2, by-component)
  - Machine the plank internally like a tuned structure rather than a uniform slab, using allowed pockets and light fillers. It helps the car hold a stable aero platform at speed while being less upset by

- **Near-parallel ‘knife’ floor auxiliary fairings that become effective in real rake/yaw without being visible from below** (gpt-5.2, by-component)
  - Hide thin, blade-like auxiliary shapes in places that are ‘invisible from below’ in scrutineering, but that see the airflow once the car is actually pitched and yawed on track. They can help the floor

- **Mass-and-stiffness co-design of floor reinforcements to hit qualifying axle limits with less ballast** (gpt-5.2, by-component)
  - Instead of adding dead ballast to meet weight distribution rules, put more of the car’s necessary mass into floor reinforcements exactly where stiffness helps the underfloor. You end up with a more st

- **Radical underfloor internal architecture: multi-layer “plenum + channel” floor concept within RVs** (gpt-5.2, by-component)
  - Keep the outside of the floor legal and simple, but make the inside of the floor a much more complex network of chambers and channels. That internal architecture helps the floor keep working across ri

- **Central twin-actuator + symmetric torque-tube front wing adjuster (outboard-mass minimised)** (gpt-5.2, by-component)
  - Move the active-aero hardware to the middle of the car and drive both sides through a shared shaft so the wing moves more cleanly and consistently. You get the same legal two-position wing, but with l

- **Corner-mode fail-safe by default: spring-biased latch + hydraulic/electric “release-to-Straight”** (gpt-5.2, by-component)
  - Make the wing naturally want to be in high-downforce mode, and only hold it in low-drag mode when everything is healthy. The mechanism itself smooths the movement so the driver doesn’t feel a sudden b

- **Labyrinth fishplate seal as a controlled bleed network (gap-leakage ‘aero resistor’ across deviation)** (gpt-5.2, by-component)
  - Build the hinge-region side plates like a labyrinth so the wing’s internal leakage is controlled and consistent as it moves. That makes the wing’s downforce change smoother and more predictable in rea

- **Pressure-activated flexible seal that doubles as a mode-dependent slot-gap stabiliser (non-test-gaming, repeatable compliance)** (gpt-5.2, by-component)
  - Use a smart flexible seal that closes more tightly when air loads rise, keeping the wing’s gaps behaving the same at different speeds and in dirty air. That makes both the low-drag and high-downforce 

- **Top-view ‘invisible’ micro-facets at the rearmost point to stabilise separation onset across mode changes** (gpt-5.2, by-component)
  - Add tiny hidden shaping right at the wing’s critical trailing region so the airflow ‘lets go’ more gently instead of suddenly. That makes the front end feel more consistent when the wing switches mode

- **Thickness>0.5mm pre-radius compliance used to create an effectively sharper ‘virtual’ leading edge for broader yaw window** (gpt-5.2, by-component)
  - Use the rules around how edge radii are checked to create a leading edge that behaves like a more advanced shape in the airflow. The result is a wing that’s less peaky and more consistent in yaw and r

- **Nose–pylon–SLM linkage structural bridge: ultra-stiff load path with locally compliant flap supports** (gpt-5.2, by-component)
  - Build a very stiff ‘spine’ from the wing into the nose, then let only carefully chosen parts flex a little in a controlled way. You get a wing that holds its intended angle at speed while still being 

- **Steering-load-coupled wing alignment trim using only ‘reasonable compliance’ in steering supports (small, beneficial, non-actuated)** (gpt-5.2, by-component)
  - Use tiny, well-controlled elastic movement in the steering support structure so the wing naturally lines up a bit better when the driver asks for big steering at turn-in. It’s a subtle way to make the

- **Predictive, corner-aware aero switching enabled by hard mechanical detents + ultra-low-hysteresis position sensing** (gpt-5.2, by-component)
  - Make the two-position wing mechanism extremely repeatable with precise stops and direct sensors on the moving parts. That lets the team time the switch earlier and more accurately, so the downforce ar

- **Compressor-housing variable-geometry pre-swirl (IGV ring) for 2-map turbo behaviour** (gpt-5.2, by-component)
  - Put adjustable guide vanes inside the compressor inlet so the turbo behaves like it has two different compressor maps. You get big-turbo top-end flow, but with small-turbo stability and response off t

- **Labyrinth multi-volume ‘non-plenum’ intake to shrink effective plenum and sharpen transient torque** (gpt-5.2, by-component)
  - Break the intake into several small chambers instead of one big plenum so boost pressure responds faster when the driver hits the throttle. It also helps keep each cylinder’s mixture more consistent w

- **Distributed, high-mounted split charge-air cooling (multi-core + short cold-side) to enable slim sidepods** (gpt-5.2, by-component)
  - Split the intercooler into several smaller cores placed where the airflow and packaging are best, then keep the plumbing short. You get colder charge air with less pressure loss, and the sidepods can 

- **Split-loop cooling with actively valved flow targeting to hold ‘best efficiency temps’ in traffic** (gpt-5.2, by-component)
  - Use separate cooling loops for different jobs and control the flows so each component sits at its ideal temperature. That reduces cooling drag and keeps power more consistent when you’re tucked up beh

- **FFM-adjacent inlet/outlet rigid-manifold conditioning to damp fuel pulsations and enable fast lambda switching** (gpt-5.2, by-component)
  - Use carefully shaped rigid plumbing around the fuel flow meter to smooth out fuel pressure pulses before they reach the high-pressure system. That makes rapid mixture changes cleaner and keeps torque 

- **Below-90% fuel-flow dynamic rail pressure architecture for clean transients (with hard lock above 90%)** (gpt-5.2, by-component)
  - Use hardware that lets fuel pressure move quickly at part throttle to keep injection accurate during fast transients, then automatically holds pressure steady when you’re near maximum fuel flow. That 

- **Collector pressurisation + dissolved-gas management module to prevent cavitation and stabilize injection** (gpt-5.2, by-component)
  - Pressurise and de-gas the fuel in the collector so the pumps always see bubble-free fuel. That keeps injection quantity consistent, especially during rapid throttle changes and high-G sections.

- **Ultra-deaerating multi-stage dry-sump with aggressive crankcase vacuum using permitted separators/catch tanks** (gpt-5.2, by-component)
  - Use a more sophisticated dry-sump and oil-air separation system so the oil never foams, even under huge cornering loads. That protects reliability and reduces friction losses for free performance.

- **Exhaust pulse-utilization manifold with AM 3-into-1 merge tuned for turbine drive at low backpressure** (gpt-5.2, by-component)
  - Use a highly optimized exhaust merge collector to feed the turbine with cleaner, stronger pressure pulses. That improves response and efficiency without needing high backpressure or extra heat.

- **Fuel spec exploitation via distillation/oxygenate blend design for lean knock robustness (within AS + impurity allowances)** (gpt-5.2, by-component)
  - Design the fuel blend and the combustion hardware as one system so the engine can run lean and efficient without knock. That keeps power more consistent over a stint and reduces the need to cool and p

- **Tail-integrated controlled cooling exits using intake-inlet visibility carve-out around secondary roll structure** (gpt-5.2, by-component)
  - Shape the airflow around the roll-hoop area so the engine and intercooler inlets see cleaner, higher-pressure air, then exhaust it through a controlled engine-cover exit. That lets you run smaller ope

- **Breather-orifice nozzle shaping and oil-mist management to reduce pumping loss and rear-end contamination** (gpt-5.2, by-component)
  - Make the breather outlet and separator work better so the engine can run with steadier crankcase vacuum without spraying oil mist around the rear of the car. That cuts friction losses and keeps coolin

- **Non-ERS ancillary micro-buffer for HV bus transient smoothing to extend MGU-K torque fill windows (interface concept)** (gpt-5.2, by-component)
  - Add a tiny electrical buffer that smooths power-electronics transients so the MGU-K can respond more cleanly when you ask for sudden torque. That helps traction and makes turbo-lag filling more consis

- **Separator-as-bearing architecture: kinematically defined, preloaded flap guidance (zero backlash)** (gpt-5.2, by-component)
  - Use the required rear wing separators as precision bearings that guide the flap with preload, so it always returns to exactly the same position. That makes DRS-like switching more repeatable and lets 

- **Fluidic single-actuator with integrated local accumulator for repeatable 400ms transitions** (gpt-5.2, by-component)
  - Put a compact hydraulic actuator right at the wing with its own tiny pressure reserve, so the flap moves quickly and lands exactly the same way every time. That improves both straight-line efficiency 

- **5mm flap-definition boundary rib: hinge-line stiffness and seal land in Y=530–535 ambiguity band** (gpt-5.2, by-component)
  - Add a very small structural rib right at the inboard/outboard flap boundary so the flap is stiffer and the sealing line is more consistent. That makes the rear wing more repeatable and more efficient 

- **Corner-Mode-only flexible seal as a tuned ‘leak governor’ for high-deflection efficiency** (gpt-5.2, by-component)
  - Use the permitted flexible seals as a purposeful aerodynamic seal in high-downforce mode, then let it ‘relax’ in low-drag mode in a controlled way. That improves peak rear grip while keeping the low-d

- **RV-RW-NOTCH ‘tip pocket’ geometry for yaw-robust end behavior across both modes** (gpt-5.2, by-component)
  - Use the special rear-wing ‘notch’ zone to add a locally more aggressive shape near the tip that stays stable in crosswinds and traffic. That keeps the rear end calmer and the drag more consistent when

- **Pylon ‘stiffness node’ inside tailpipe exception zone + thermal shielded hinge housing** (gpt-5.2, by-component)
  - Make the pylon much stiffer only where the rules allow it near the exhaust, and use that stiff zone to protect the wing hinge and actuator from heat distortion. The wing then holds its intended shape 

- **Rear wing brace as a topology-optimized structural beam + flow conditioner at endplate junction** (gpt-5.2, by-component)
  - Turn the allowed rear-wing brace into a highly efficient structural member that also smooths the airflow where the wing, endplate, and supports meet. That keeps the wing’s angle more stable and improv

- **Tailpipe support bracket as a hidden rear-structure strut to stabilize pylon base and wing modes** (gpt-5.2, by-component)
  - Use the exhaust support bracket—whose orientation is largely free—as a structural strut that also stiffens the tail region where the rear wing mounts. That reduces wing angle variation and makes the a

- **Cooling efflux ‘rear jet’ architecture using EC Rocket + post-trim Coanda ramps to support diffuser/wing in SLM** (gpt-5.2, by-component)
  - Move and shape the cooling exits so the hot air leaves as a controlled rearward jet that helps the diffuser and rear wing work better, especially when the wing switches to low-drag mode. You get the c

- **Non-assessed flux-direction apertures as lateral bleed network to condition pylon base and reduce base drag** (gpt-5.2, by-component)
  - Use allowed cooling openings to bleed a small, controlled stream of air into the low-pressure area around the wing supports. That can reduce drag and make the rear aero less sensitive to crosswinds an

- **Axis/hinge hardware packaged to be fully obscured from below: larger, stiffer hinge cartridge without aero penalty** (gpt-5.2, by-component)
  - Hide a larger, stiffer rear-wing hinge mechanism behind the flap so it doesn’t disturb airflow but massively improves how precisely the flap rotates. That makes the active wing more repeatable and dur

- **Balance-aware SLM transition system: actuator dynamics + ERS/brake blending synchronized to aero state** (gpt-5.2, by-component)
  - Design the rear wing actuator to move in a smoother, better-damped way and coordinate that with braking and energy recovery. The car stays more stable when the wing switches, so we can brake later and

- **Passive heave/roll decoupler using rocker-only topology (quasi-FRH via monotonic springs + velocity-shaped dampers)** (gpt-5.2, by-component)
  - This is a suspension layout that makes the car very stiff in the ‘aero’ direction (heave) but still compliant over kerbs. It keeps the floor at a consistent height for downforce, yet allows the wheels

- **Frequency-selective damping via passive hydraulic ‘mechanical low-pass’ inside the damper body (kerb compliance without aero-platform loss)** (gpt-5.2, by-component)
  - The damper is tuned to be ‘soft’ to quick bumps but ‘firm’ to slower body movements. That lets the wheels ride kerbs while the car’s floor stays steady for downforce.

- **Load-line steering of suspension fairing legality to unlock more aggressive fairing incidence without violating section rules** (gpt-5.2, by-component)
  - Instead of only reshaping the fairing, we also slightly change where the suspension joints sit so the fairing’s ‘legal’ orientation matches the real airflow. That unlocks a more aerodynamically effici

- **Junction ‘knuckle fairings’ using shared-attachment exception zones as local turning vanes** (gpt-5.2, by-component)
  - We sculpt the suspension fairing only where the rules relax—right near the joint where multiple arms meet. That cleans up a messy airflow region and makes the front aero more consistent when steering 

- **Flexible aero-seal ‘boot’ between trackrod fairing and front wheel bodywork to stabilize wheelhouse pressure and steering aero sensitivity** (gpt-5.2, by-component)
  - A flexible seal bridges the moving gap between suspension fairings and the wheel bodywork. It keeps the airflow around the front wheel more controlled as the suspension and steering move, improving co

- **Upright ‘bridge’ mount for wheel bodywork to place scoops/lips where aero wants them while staying off suspension members** (gpt-5.2, by-component)
  - We add a stiff structural ‘bridge’ that is legally part of the upright, and mount the wheel bodywork to it instead of relying on flexible brackets near the suspension arms. That keeps the wheel aero p

- **Driveshaft fairing legality-axis offset to create a near-wheel ‘flow fence’ without changing the driveshaft line** (gpt-5.2, by-component)
  - We legally ‘shift’ the driveshaft fairing’s reference axis so the fairing can sit slightly where we want aerodynamically, without moving the real driveshaft. That lets the rear suspension create a cle

- **Nonlinear compliance-steer package using ‘reasonable compliance’ + monotonic steering constraint (entry stability, apex rotation)** (gpt-5.2, by-component)
  - We tune the suspension’s elastic deflection so toe changes in a helpful way: stable on entry, freer at apex, and planted on exit. It’s not an extra steering trick—just a smarter stiffness and geometry

- **Rear brake pressure architecture as a platform-stability tool (hydraulic hardware for faster, smoother regen blending)** (gpt-5.2, by-component)
  - We redesign the rear brake hydraulics so the powered rear pressure system responds quickly and smoothly. That makes regen and hydraulic braking feel like one consistent system, improving stability and

- **Micro-lattice debris guard as a flow straightener to stabilize scoop massflow and brake cooling in yaw/wet** (gpt-5.2, by-component)
  - Instead of a simple debris screen, we use a fine lattice that also smooths and straightens the air entering the brake scoop. That makes brake cooling more consistent in dirty air and the wet, with les

- **Intentional Lip–Drum non-intersection ‘slot’ to create a controlled wheel-periphery leakage jet for aero consistency** (gpt-5.2, by-component)
  - We purposely leave a small, controlled gap between two wheel bodywork parts instead of merging them into one shape. That gap becomes a predictable airflow path that makes the front wheel aerodynamics 

- **Legality-setup optimization for wheel bodywork orientation + suspension kinematics to reduce on-track yaw sensitivity** (gpt-5.2, by-component)
  - We pick the car’s official ‘measurement setup’ cleverly and design the wheel bodywork and uprights around it, so the parts that matter sit in the best place both in the FIA checks and on track. That m

- **MGU‑K link passive torque limiter tuned as a torsional ‘shock absorber’ for shift and kerb events** (gpt-5.2, by-component)
  - Add a small passive ‘shock absorber’ in the MGU‑K drive that only moves when torque spikes get too high. It smooths the worst driveline jolts from shifts and kerbs, helping traction and reducing drive

- **Dog-ring ‘torque-fill’ shift hardware: preloaded dogs + controlled micro-compliance to enable MGU‑K synchronised engagement** (gpt-5.2, by-component)
  - Change the physical dog-clutch parts so they ‘catch’ more smoothly when the next gear engages. That lets the hybrid system keep torque flowing through the shift instead of dropping and spiking, improv

- **Ultra-low inertia geartrain within minimum gear mass: collar-excluded mass + aggressive allowable chamfers to pull inertia inward** (gpt-5.2, by-component)
  - Make the gears lighter where it matters (far from the centre) while staying within the minimum-mass rule. That cuts rotating inertia and friction losses, helping the car respond faster to throttle and

- **‘Diff-on-demand’ without illegal torque transfer: self-energising LSD that only resists speed difference (never drives faster wheel)** (gpt-5.2, by-component)
  - Use a rear diff that locks more when one wheel starts to spin, but in a way that only resists the speed difference rather than actively driving the faster wheel. That improves traction out of slow cor

- **Steel driveshaft with compliant ‘ends’ inside the 150mm allowance: torsional micro-spring + plunge-friction reduction pack** (gpt-5.2, by-component)
  - Rework the driveshaft ends so the joints slide more smoothly and add a tiny amount of torsional ‘give’ where it helps. That reduces little torque jolts that upset traction over kerbs and on corner exi

- **Offset legality axis driveshaft fairing to ‘straighten’ aero fairing while shaft snakes for CV geometry** (gpt-5.2, by-component)
  - Make the aerodynamic cover around the driveshaft sit where it works best for airflow, even if the metal shaft inside is slightly offset. This cleans up the rear-end packaging and can reduce both drag 

- **Radical rear-end architecture: high-mounted gear cluster + vertically compact diff to free tail/floor volume (minimum 175mm span respected)** (gpt-5.2, by-component)
  - Repackage the whole gearbox and diff higher and tighter so the lower rear end of the car can be slimmer. That frees up valuable space for the floor and rear bodywork to work better, improving rear gri

- **Clutch architecture choice as a drivability tool: longer torsional path PU-mounted clutch shaft vs short gearbox-mounted for aero** (gpt-5.2, by-component)
  - Pick where the clutch sits to either create a longer, smoother torsional path for traction or a shorter rear end for better aero packaging. It’s a big architecture lever that affects both drivability 

- **Launch/restart mechanical ‘anti-backlash’ pre-load in clutch-to-gearbox shaft using permitted control error window** (gpt-5.2, by-component)
  - Add a mechanical pre-load that takes the slack out of the drivetrain before full launch torque hits. Starts and restarts become more consistent because the rear tyres see a smoother first torque hit.

- **Gearbox case as integrated structural and thermal ‘spine’: internal oil galleries as stiffness ribs without extra load paths** (gpt-5.2, by-component)
  - Make the gearbox casing do more jobs: carry loads efficiently and also manage gearbox oil temperature using internal galleries. That improves rear suspension consistency and reduces mechanical losses 

- **Rear wing pylon ‘thick zone’ integrated with tailpipe bracket to improve stiffness/drag without exceeding nominal pylon limits** (gpt-5.2, by-component)
  - Use the rules’ relaxed sizing zone near the exhaust to make the rear wing support stronger where it needs to be, while keeping it slim elsewhere. That stabilises the rear wing under load and can trim 

- **Gearbox X-translation ‘tuning shim’ built into initial design to enable future tail/diffuser spacing adjustments** (gpt-5.2, by-component)
  - Build the gearbox so we can legally move the whole unit slightly forward or backward later without changing the internal gears. That gives us an extra setup/development lever for rear packaging and ba

- **Self-actuating Floor-Winglet flexure for ride-height-adaptive sealing** (o3, general)
  - We design the floor’s little winglet to pivot itself within the rules’ rotation limits: low drag in slow corners, more sealing and downforce at high speed—all passively, with no banned moving parts.

- **Yaw-biased sidepod using 35°-rotated inlet plane on left side only** (o3, general)
  - We tilt the left sidepod opening to make that side’s airflow hit the floor sooner, strengthening the floor vortex where the car most needs it in right-hand bends. The result is steadier grip when the 

- **Immersed-cell ES with two-phase coolant loop condensing in beam-wing** (o3, general)
  - We dunk the battery cells in a special fluid that boils off their heat, then cool the vapour in a slim radiator hidden inside the rear wing. The battery stays cooler, so we can use full electric power

- **Rear-toe micro-actuators driven by axial steering-column translation** (o3, general)
  - By letting the steering wheel slide forward or back a few millimetres (in addition to turning), the driver hydraulically tweaks rear-wheel toe. It gives better traction on corner exits without sacrifi

- **Roof-mount S-duct intercooler cascade** (o3, general)
  - Instead of bulky lateral intercoolers, charge air climbs an internal S-duct to a slim radiator laid across the engine cover. The roof position sees higher-pressure air, cooling better at altitude whil

- **Beam-wing chimney cooling exit** (o3, general)
  - Instead of dumping radiator air out the sides, the car exhales it upward between the beam-wing elements, boosting the diffuser’s pull for free downforce with almost no extra drag.

- **Hot-blow front floor fence for porpoising control** (o3, general)
  - Waste heat from the hybrid system is blown through a tiny slot at the front of the floor tunnels, energising the airflow so the floor is less picky about ride height and porpoising is tamed.

- **Halo-roof high-Cp radiator inlet with gearbox chimney exits** (o3, general)
  - Using the high-pressure air on top of the halo to feed the radiators means smaller intakes and less drag. The warmed air is expelled through slim chimneys near the rear wing, where it actually helps t

- **TiNi shape-memory brake-duct shutters** (o3, general)
  - Brake duct vanes made from memory-metal stay mostly shut on the straights for less drag, then automatically open when the discs get hot under braking. They control disc temps perfectly with no actuato

- **Super-hydrophobic nano-coat on key aero surfaces** (o3, general)
  - A water-repelling nano-coating keeps wings and floor from getting that clingy water film in the rain, so the car hangs on to more downforce and cuts spray drag compared with untreated rivals.

- **Below-125 mm ‘Venturi Undercut’ sidepod throat** (o3, by-component)
  - By carving a hidden air channel underneath the official sidepod boundary, we funnel fast air straight to the floor tunnels. The car keeps slim sidepods for aero while the undercut throat feeds the flo

- **Vertical plenum-adjacent intercooler stack behind fuel cell** (o3, by-component)
  - Standing the intercoolers upright right behind the driver means the turbo doesn’t have to push air through long, winding pipes. The engine answers the throttle quicker and the slimmer sidepods are cle

- **Shape-memory alloy self-opening engine-cover louvers** (o3, by-component)
  - Tiny louvers in the engine cover pop open only when the bodywork gets hot, so the car carries less cooling drag when it doesn’t need it but still keeps the power unit safe in the heat or in traffic.

- **Additively-optimised lattice ribs for ‘shrink-wrap’ engine cover** (o3, by-component)
  - Using printed metal ribs, the engine cover can sit tighter to the hardware and even include a small aero bump at the last legal point, all of which tidies airflow and lowers drag.

- **‘Waterfall’ triple-terrace sidepod shoulder** (o3, by-component)
  - Layered ledges on the sidepod catch and steer tyre wake so that cleaner air reaches the diffuser, giving steadier rear downforce as the race wears on.

- **Ram-assist horizontal intercooler with EC-Rocket chimney pull** (o3, by-component)
  - We mount the intercooler flat and let the car’s own motion push air in and suck it out through a rear chimney. That cools the intake air more while keeping the sidepod opening tiny, so we gain power w

- **Under-floor NACA-fed low-temp radiator splitting the sidepod stack** (o3, by-component)
  - We hide a small ERS radiator under the floor, sucking air in through a legal floor slot and exhausting it out the back of the sidepod. That lets the main radiators sit higher, so the sidepods can be m

- **Coandă engine-cover chimney aligned with active rear-wing modes** (o3, by-component)
  - We turn the engine-cover cooling plume into a jet that hugs the rear wing, cutting drag when the flap is in low-downforce position but still feeding airflow when it swings back for corners. It’s free 

- **Canted ICE with raised turbo for ultra-narrow coke bottle** (o3, by-component)
  - By tilting the engine and hoisting the turbo higher, we clear out the mid-section of the car so the bodywork can taper much tighter. Cleaner flow at the back means more free downforce with only a tiny

- **Phase-change battery cold plate with in-race recharge radiator** (o3, by-component)
  - A wax layer inside the battery plates melts when the pack gets hot, soaking up heat. A small extra radiator up in the airbox cools it again on the straights, so the main sidepod radiators can be small

- **ERS cooler air blown under adjustable floor winglet** (o3, by-component)
  - We vent warm radiator air right under the little legal floor winglet. The jet hugs the floor edge and makes the front tunnels more stable, especially as the car bounces over bumps.

- **Rear brake scoop diffuser-foot blower via hollow wishbone** (o3, by-component)
  - We pipe the hot brake-duct air through the rear suspension arm and blow it at the diffuser’s side foot. That both cools the brakes and gives a little extra rear downforce right when the car decelerate

- **Reversed-flow sidepod using rear beam-wing inlets and Y25 roof exits** (o3, by-component)
  - Instead of front-to-back cooling, we suck air in at the rear, push it forward through the radiators, and let it leave via roof slots ahead of the cockpit. The result is slimmer sidepods and cleaner ai

- **Dual-stator axial-flux MGU-K inside a structural gearbox bell-housing** (o3, by-component)
  - We replace the usual cylindrical K-motor with a pancake-style unit hidden inside the gearbox casing. It’s lighter, lower and cooler, so the car responds faster when the driver hits the throttle and we

- **Phase-change paraffin sleeves around each battery cell string** (o3, by-component)
  - Wax rings melt when the battery is hammered, soaking up heat so the cells stay healthy. They solidify again on the straights when cooling is plentiful, letting us unleash full electric punch out of sl

- **Triple micro-channel battery coolant plates with on-board PWM pumps** (o3, by-component)
  - Three little pumps inside the battery push coolant only where it’s needed, so no cell ever runs hot. That means harder charging, smaller radiators and a tidier sidepod.

- **Battery pack acts as stressed torsion box replacing lower survival-cell panel** (o3, by-component)
  - Instead of just sitting inside the car, the battery becomes part of the car’s structure, saving weight and dropping mass lower for sharper handling.

- **Battery gas-vent duct feeding the floor winglet for passive sealing jet** (o3, by-component)
  - We send any battery vent gases out under the little floor wing on the car’s edge, using the warm flow to stick the under-floor airflow down for a touch more grip—two jobs, one pipe.

- **Dual-throat stepped diffuser via board-waiver spike** (o3, by-component)
  - We use a small, legally sharper step in the plank to create a first, hidden diffuser throat.  This re-energises airflow so the main diffuser can be steeper and make more downforce without extra drag.

- **Graded-stiffness flexible bib** (o3, by-component)
  - We make the outer rim of the front floor softer than the middle so it squashes over kerbs instead of launching the car, letting us run everything lower for more grip.

- **Beam-wing aligned rocket-chimney exit** (o3, by-component)
  - We send the hot air from the radiators up through a big rear-body chimney that blows into the beam wing.  That jet helps the wing pull harder on the diffuser, giving bonus downforce and letting us run

- **TriVane hanger cluster under nose** (o3, by-component)
  - We use the allowed support struts under the wing as mini-aero vanes, steering airflow to help the floor suck the car down harder without adding drag.

- **Camera-LERX nose fence** (o3, by-component)
  - We stretch the under-nose camera shroud into a little fence that guides air smoothly into the wing, giving a modest downforce bump for almost no drag.

- **Safety-light mirror kick-out for cooling plume control** (o3, by-component)
  - By sliding the mandatory side-light volume within the mirror, we open a slim slot that pipes warm brake-duct air over the front-wing tip, helping the wing work better when following another car.

- **Span-swept rotation-axis for natural flap wash-out** (o3, by-component)
  - By skewing the hinge line of the adjustable flap, the wing naturally flattens at the tips when the driver switches to low-drag mode, giving free drag reduction without extra hardware.

- **Mass-damping Ti-laminate slug inside SLM Mid Fairing** (o3, by-component)
  - We fill unused thickness inside the actuator fairing with a titanium block that works as both a vibration damper and a heat sink, keeping the ultra-fast flap motor accurate and reliable.

- **Under-nose energiser duct via Floor-Aux aperture** (o3, by-component)
  - A small nose inlet channels air to the floor’s front edge, giving the ground-effect tunnels a helpful shot of energy that keeps them working when the car bounces or follows another car.

- **Diffuser-shoulder cooling-air boundary-layer ingestion** (o3, by-component)
  - Instead of dumping hot air high up, we bleed it out through slim slots on the diffuser’s shoulders, sucking away slow boundary-layer air so the diffuser works better and the radiators still cool fine.

- **Oil-breather mini blown-tail jet** (o3, by-component)
  - We point the engine’s legal crankcase breather up at the small tail surface, turning unavoidable vapour flow into a gentle jet that trims drag and helps rear stability.

- **PCM-charged secondary oil cooler in gearbox tunnel** (o3, by-component)
  - We hide a ‘heat battery’ full of wax next to the gearbox; it soaks up big heat bursts from the engine oil so the oil stays cooler and the engine can run harder without a bigger radiator.

- **One-piece cylinder-head & exhaust manifold casting** (o3, by-component)
  - By making the exhaust passages part of the cylinder head itself, we shorten the path to the turbo and keep the gases hotter, which spins the turbo faster and saves weight.

- **Strategic tungsten ICE ballast for dynamic rake control** (o3, by-component)
  - The rules let us bolt 2 kg of weight to the engine. Placing it high at the back encourages the car to dip its nose when braking, giving more front grip without hurting aerodynamics elsewhere.

- **Low-pressure radiator exit ducted through hollow pylon foot** (o3, by-component)
  - Instead of dumping hot radiator air out of the sidepod, we pipe it through the rear-wing pylon where the wing’s suction naturally sucks it out. That cuts cooling drag and even helps the diffuser work 

- **Yaw-biased tailpipe support as exhaust vortex sheet generator** (o3, by-component)
  - We twist the small bracket that holds the exhaust so the gas plume bends under the lower rear wing element, creating a helpful vortex that boosts downforce without adding drag.

- **Variable-sweep, stacked chisel pylon creating diffuser core vortex** (o3, by-component)
  - By carving the wing pylon into staggered slices, we make it shed a controlled vortex that boosts the diffuser’s suction and overall rear grip without extra drag.

- **Wide-shoulder gearbox case forming diffuser side-wall** (o3, by-component)
  - We flare the gearbox sideways so its outer skin actually becomes part of the diffuser. This gives free extra tunnel volume for more rear downforce while shaving weight and stiffening the rear end.

- **Additive-manufactured lattice gearbox ears as suspension pick-ups & floor stay anchor** (o3, by-component)
  - We 3-D-print suspension mounts as part of the gearbox itself; they also double as a legal mounting point for a diffuser stay. This trims weight and makes the rear suspension sharper.

- **Hydraulic variable-preload limited-slip differential** (o3, by-component)
  - Instead of a fixed differential preload, we pump up or release the diff plates on the move. That keeps both rear tyres gripping without violating the no-torque-transfer rule.

- **Supplier-change ceramic hybrid bearing upgrade** (o3, by-component)
  - By moving to ceramic-ball bearings from a new supplier, we cut friction and weight inside the gearbox without redesigning the gears themselves.

- **Low-slung ‘skateboard’ Energy Store under gearbox input shaft** (o3, by-component)
  - We flatten the battery pack and tuck it under the back of the engine, lowering weight and slimming the sidepods for better aero and handling.

- **Flexure-cam clutch paddle linkage for progressive bite** (o3, by-component)
  - We add a shaped flexing rocker to the clutch paddle so small finger movements give very fine control at the start, then open quickly once the car is moving—helping launches and shifts.

## Key Findings

1. **Best quality (general):** gpt-5.2 — 91% all-pass rate
2. **Best real innovation coverage:** gpt-5.2 (by-component) — 19/40 real innovations
3. **Component uplift (gemini-3-flash-preview):** +9 real innovations (9 -> 18)
