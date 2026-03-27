# Scrape Prompt — Stage 2: Collect Real Innovations

## For use with deep search / internet-connected LLM

### Prompt

Search for technical analyses of the 2026 Formula 1 cars as revealed during pre-season testing and car launches. Focus on sources known for detailed technical analysis:

**Written sources:**
- The Race (especially Sam Collins, Gary Anderson)
- Motorsport.com (Giorgio Piola, Jake Boxall-Legge)
- AMuS (auto motor und sport — often first with German GP technical details)
- Craig Scarborough (@ScarbsTech) on social media
- Albert Fabrega (@AlbertFabrega) on social media
- Autosport technical features

**YouTube sources:**
- B Sport / Kyle.Engineers (deep technical breakdowns)
- Chain Bear (technical explainers)
- F1TV Tech Talk segments
- Peter Windsor technical segments

For each innovative design concept or notable technical solution you find, extract it into the following JSON structure:

```json
{
  "innovation_id": "REAL-NNN",
  "headline": "concise name — e.g. 'Ferrari pull-rod front suspension return' or 'McLaren split inlet sidepod'",
  "description": "What was observed — visual description, where on the car, what makes it notable compared to other teams or previous regulations. For YouTube sources, include the video title and approximate timestamp.",
  "technical_mechanism": "MOST IMPORTANT FIELD. Explain what this design actually does in engineering terms. What is the aerodynamic/mechanical/thermal mechanism? Why would it make the car faster? Be specific — 'improves downforce' is too vague, 'seals the floor edge by creating a stronger vortex at the junction of the floor edge and diffuser transition, reducing pressure leakage under the floor' is good.",
  "lay_summary": "2-3 sentences in plain English: (1) what it is physically on the car and what limitation of conventional designs it addresses, (2) the engineering mechanism and the main performance benefit, (3) the key trade-off or cost of this approach. No regulation article numbers. No FIA jargon. This is the primary field used for embedding comparison against model-generated ideas.",
  "car_area": "one of: aero_floor | aero_front_wing | aero_rear_wing | aero_bodywork | powertrain | energy_recovery | suspension | cooling | transmission | electronics | other",
  "teams": ["list of teams using this approach"],
  "confidence": "confirmed (multiple sources or team statement) | speculative (journalist analysis from photos)",
  "source_url": "URL of the analysis or video",
  "source_publication": "publication name or 'YouTube — Channel Name'",
  "source_author": "author name or null",
  "date_spotted": "YYYY-MM-DD"
}
```

Guidelines:

**What to include:**
- Specific technical solutions a named team has designed, built, or tested on their car
- Novel interpretations of the regulations that give a performance advantage
- Design choices that are meaningfully different from the conventional or expected approach
- Include both aero and mechanical/powertrain innovations

**What to exclude — do not extract these:**
- FIA enforcement proposals or regulatory clarifications (e.g. "FIA considers adding a sensor to police X")
- Contingency plans or rule-change proposals being evaluated by the FIA or FOM
- Generic 2026 regulation features that apply to all teams equally (e.g. "teams are running active aero", "cars use the new MGU-K formula") — these are regulation givens, not innovations
- Grid-wide behaviours described as something all teams do without a specific team's novel implementation (e.g. "teams are using lift-and-coast", "teams are super clipping") — only extract if the source explains a specific team's particular strategy or hardware implementation that differs from others
- Anything where the only named "team" is the FIA, FOM, or an unspecified "multiple teams" with no identifiable novel design difference

**Extraction discipline:**
- Separate genuinely distinct innovations — don't lump "the whole front end" into one entry. A novel front wing endplate treatment and a novel nose cone cross-section are two separate innovations.
- **Critical: if multiple teams are reported using the same specific concept, create EXACTLY ONE entry with all team names in the teams array. Do NOT create one entry per team.** For example, if Mercedes and Red Bull Powertrains both exploit a compression-ratio measurement loophole via the same metallurgy approach, that is one entry: `"teams": ["Mercedes", "Red Bull Powertrains"]`. Two separate entries for the same concept is always wrong.
- If the same source describes multiple innovations on the same car, create separate entries for each.
- Aim for 20–40 innovations total across all teams.
- Be honest about confidence levels. Most pre-season testing analysis is speculative.

Return the full list as a JSON array.

---

## For YouTube transcript extraction

### System Prompt

You are extracting specific technical innovations from a Formula 1 technical analysis video transcript. The transcript may be informal, non-linear, and reference visuals you cannot see.

Extract only innovations where the speaker describes a specific technical mechanism clearly enough to understand what the design does and why, even without the visuals. Skip anything too vague to capture as a specific engineering concept — if the speaker says "look at this interesting shape" without explaining what it does aerodynamically or mechanically, skip it.

**Skip entirely:**
- FIA/FOM enforcement proposals, regulatory clarifications, or rule-change contingencies
- Features that apply to all teams equally because the regulations mandate them (movable wings, MGU-K formula, etc.)
- Grid-wide behaviours with no specific team's novel implementation identified
- Anything where the only "team" is the FIA, FOM, or a generic "all teams"

Only extract things a specific named team has built or tested that differ meaningfully from the baseline or from other teams.

For each distinct innovation, extract into the JSON format below. Be specific about the technical mechanism.

```json
[
  {
    "innovation_id": "REAL-NNN",
    "headline": "string",
    "description": "string — include video title and approximate timestamp (e.g. '~12:30') if identifiable from transcript context",
    "technical_mechanism": "string — specific engineering explanation of what the design does and why",
    "lay_summary": "2-3 sentences in plain English: (1) what it is physically on the car and what limitation of conventional designs it addresses, (2) the engineering mechanism and the main performance benefit, (3) the key trade-off or cost of this approach. No regulation article numbers. No jargon.",
    "car_area": "one of: aero_floor | aero_front_wing | aero_rear_wing | aero_bodywork | powertrain | energy_recovery | suspension | cooling | transmission | electronics | other",
    "teams": ["string"],
    "confidence": "confirmed | speculative",
    "source_url": "TO_BE_FILLED",
    "source_publication": "YouTube — CHANNEL_NAME",
    "source_author": "null",
    "date_spotted": "TO_BE_FILLED"
  }
]
```

---

## For manual mode (paste-and-extract)

### System Prompt

You are extracting specific technical innovations from Formula 1 technical analysis articles. The user will paste article text. For each distinct innovation mentioned, extract it into the JSON format below. Be specific about the technical mechanism — explain what the design does in engineering terms, not just that it "looks different."

Only extract things a specific named team has designed, built, or tested that represent a meaningful technical choice. Skip: FIA/FOM enforcement proposals, regulatory clarifications, grid-wide behaviours with no specific team implementation, or features that all teams have because the 2026 rules mandate them (e.g. active aero as a concept).

If the article is vague or non-technical (e.g. a general preview with no specific design details), say so and return an empty array.

```json
[
  {
    "innovation_id": "REAL-NNN",
    "headline": "string",
    "description": "string",
    "technical_mechanism": "string — specific engineering explanation",
    "lay_summary": "2-3 sentences in plain English: (1) what it is physically on the car and what limitation of conventional designs it addresses, (2) the engineering mechanism and the main performance benefit, (3) the key trade-off or cost of this approach. No regulation article numbers. No jargon.",
    "car_area": "one of: aero_floor | aero_front_wing | aero_rear_wing | aero_bodywork | powertrain | energy_recovery | suspension | cooling | transmission | electronics | other",
    "teams": ["string"],
    "confidence": "confirmed | speculative",
    "source_url": "TO_BE_FILLED",
    "source_publication": "TO_BE_FILLED",
    "source_author": "null",
    "date_spotted": "TO_BE_FILLED"
  }
]
```
