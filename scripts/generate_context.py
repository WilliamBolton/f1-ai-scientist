"""Generate a static 2026 context summary for the multi-agent pipeline.

Extracts key information from the regulations PDF and combines it with
a curated overview of 2026 rule changes. The output file is checked into
the repo and read by Agent 1 (Performance Engineer) at runtime.

Usage:
    python generate_context.py
    python generate_context.py --pdf regulations/FIA_2026_F1_Technical_Regs.pdf
"""

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from extract_regs import RegulationsExtractor

PROJECT_ROOT = Path(__file__).parent.parent
DEFAULT_OUTPUT = PROJECT_ROOT / "reference" / "2026_context.md"


def extract_key_articles(extractor: RegulationsExtractor) -> dict:
    """Extract key regulation sections that describe 2026 car characteristics."""
    key_articles = {
        "C1.6": "New systems or technologies",
        "C2.2": "Fundamental dimensions (car size/weight)",
        "C4.1": "Minimum mass",
        "C5.1": "Power unit general",
        "C5.2": "Energy and power limits",
        "C5.3": "Engine (ICE) constraints",
        "C5.18": "Energy recovery (MGU-K)",
        "C5.19": "Energy store (battery)",
        "C3.10.10": "Front wing active element",
        "C3.11.6": "Rear wing active element",
    }
    extracted = {}
    for article_num, description in key_articles.items():
        text = extractor.get_article(article_num)
        if text:
            # Take first 500 chars to keep it concise
            snippet = text[:500].strip()
            if len(text) > 500:
                snippet += "..."
            extracted[f"{article_num} ({description})"] = snippet
    return extracted


def generate_context(extractor: RegulationsExtractor) -> str:
    """Generate the full context markdown."""
    # Extract snippets from the regulations
    snippets = extract_key_articles(extractor)

    context = """# 2026 FIA Formula 1 Technical Regulations — Context Summary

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

"""

    # Add extracted regulation snippets
    if snippets:
        context += "## Key Regulation Excerpts\n\n"
        context += "Selected excerpts from the regulations for reference:\n\n"
        for heading, snippet in snippets.items():
            context += f"### {heading}\n```\n{snippet}\n```\n\n"

    return context


def main():
    parser = argparse.ArgumentParser(
        description="Generate 2026 context summary for Agent 1"
    )
    parser.add_argument(
        "--pdf",
        default=str(PROJECT_ROOT / "regulations" / "FIA_2026_F1_Technical_Regs.pdf"),
        help="Path to regulations PDF",
    )
    parser.add_argument(
        "--output",
        default=str(DEFAULT_OUTPUT),
        help="Output path for context file",
    )
    args = parser.parse_args()

    print("Extracting key articles from regulations PDF...")
    extractor = RegulationsExtractor(args.pdf)

    print("Generating context summary...")
    context = generate_context(extractor)

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(context)

    print(f"Context summary written to {output_path}")
    print(f"  Length: {len(context)} characters, {len(context.splitlines())} lines")


if __name__ == "__main__":
    main()
