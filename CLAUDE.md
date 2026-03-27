# F1 2026 Regulation Loophole Analysis — LLM Benchmark Project

## Project Overview

This project tests whether frontier LLMs can independently identify novel, regulation-compliant design innovations for 2026 Formula 1 cars by reasoning over the FIA Technical Regulations. The outputs are compared against innovations that real F1 teams have actually implemented (as revealed during pre-season testing and car launches) to evaluate whether models can converge on ideas the best engineers in the world found worthwhile.

The deliverable is a blog post comparing model outputs.

## Workflow Stages

The project runs in four stages. Stages 2 and 3 are independent and can run in parallel — this is by design, since model generation must happen blind (without knowledge of real innovations).

### Stage 1: Setup
- Create project infrastructure, directories, schemas, scripts
- Validate the regulations PDF is readable and extractable
- Test the evaluation pipeline with a dummy input

### Stage 2: Scrape Real Innovations
- Use deep search / LLM with internet access to find technical analyses from pre-season testing
- Sources: The Race, AMuS, Motorsport.com (Giorgio Piola / Jake Boxall-Legge), Craig Scarborough (Scarbs), Albert Fabrega, Autosport
- YouTube sources: B Sport (Kyle.Engineers), Chain Bear, F1TV Tech Talk — pull transcripts via youtube-transcript-api
- Parse into structured `reference/real_innovations.json`
- Can also use manual mode: paste article text, extract innovations interactively
- This stage requires internet access

### Stage 3: Model Generation (runs in parallel with Stage 2)
- Run the ideation prompts through each model being tested
- Models must NOT have internet access during generation (blind test)
- Run general prompt + 2 component-specific prompts per model
- 3 runs per model per prompt type
- Save raw JSON outputs to `outputs/raw/`
- Light cleanup of JSON formatting issues if needed

### Stage 4: Evaluation and Comparison
- Requires both Stage 2 and Stage 3 to be complete
- Stage 4a: Run LLM judges (citation accuracy, rule compliance, engineering plausibility)
- Stage 4b: Run novelty comparison — embedding similarity first, then LLM judge on top matches, then manual review
- Stage 4c: Aggregate scores, generate blog materials

## Key Files and Structure

```
project/
├── CLAUDE.md                          # This file
├── regulations/
│   ├── FIA_2026_F1_Technical_Regs.pdf # The 2026 Technical Regulations (Issue 15, 2025-12-10)
│   └── FIA_2026_F1_Technical_Regs.txt # Extracted plain text (pre-cleaned)
├── prompts/
│   ├── agent1_performance.md          # Agent 1: Performance Engineer prompt
│   ├── agent2_regulatory.md           # Agent 2: Regulatory Analyst prompt
│   ├── agent3_synthesizer.md          # Agent 3: Chief Designer prompt
│   ├── component_prompt_template.md   # Component-specific injection (Stage 3)
│   ├── judge_prompts.md               # LLM judge prompts (Stage 4)
│   └── scrape_prompt.md               # Prompt for innovation scraping (Stage 2)
├── schemas/
│   ├── idea_schema.json               # JSON schema for model outputs
│   ├── innovation_schema.json         # JSON schema for real innovations
│   └── DATA_DICTIONARY.md             # Field reference for all JSON files
├── scripts/
│   ├── run_pipeline.py                # Unified pipeline orchestrator
│   ├── run_batch.py                   # Overnight batch runner (multiple models)
│   ├── run_generation.py              # 3-agent ideation pipeline
│   ├── run_eval.py                    # LLM judge evaluation (3 judges)
│   ├── embed_and_compare.py           # Embedding similarity (Stage 4b L1)
│   ├── compare_novelty.py             # LLM novelty judge + human review (Stage 4b L2+3)
│   ├── aggregate_scores.py            # Results aggregation + plots (Stage 4c)
│   ├── cross_model_compare.py         # Cross-model comparison
│   ├── plot_novelty.py                # Novelty visualisation
│   ├── extract_regs.py                # Extract article text from PDF
│   ├── scrape_innovations.py          # Scrape real innovations (Stage 2)
│   ├── api_utils.py                   # API abstraction (OpenAI/Anthropic/Gemini)
│   ├── schema_utils.py                # Schema validation + ID management
│   ├── json_to_markdown.py            # Convert JSON to readable markdown
│   └── fix_json.py                    # Repair malformed JSON
├── outputs/
│   └── models/                        # Per-model pipeline outputs
│       └── {model}/
│           ├── general/               # General (full car) runs
│           │   ├── raw/               # Generated idea JSONs
│           │   ├── embeddings/        # Similarity matrix, shortlisted pairs
│           │   ├── novelty/           # Novelty comparison results
│           │   ├── judge/             # Ideas with judge verdicts
│           │   └── reports/           # Summary markdown + plots/
│           └── by-component/          # Component-focused runs (combined)
│               └── (same subdirs)
├── reference/
│   ├── real_innovations.json          # 40 real innovations (REAL-001 to REAL-040)
│   ├── scrape_log.md                  # Log of sources scraped
│   └── sources.md                     # Source URLs and publication details
└── docs/
    └── architecture.md               # Detailed component reference
```

## The Regulations Document

The PDF is 264 pages and contains:
- **Articles C1–C18**: The main technical regulations
  - C1: General Principles
  - C2: Conventions and Fundamental Dimensions (coordinate systems, reference volumes)
  - C3: Aerodynamic Components (floor, bodywork, front/rear wing, active aero, flexibility tests)
  - C4: Mass
  - C5: Power Unit (engine, ERS, energy flow, MGU-K, battery — no MGU-H in 2026)
  - C6: Fuel System
  - C7: Oil, Coolant, Charge Air Cooling
  - C8: Electrical Systems
  - C9: Transmission
  - C10: Suspension, Steering, Wheels, Tyres
  - C11: Brake System
  - C12: Survival Cell
  - C13: Safety Structures
  - C14: Safety Equipment
  - C15: Materials
  - C16: Fuel and Engine Oil (sustainable fuel requirements)
  - C17–C18: Components Classification
- **Appendices C1–C8**: Definitions, regulation volumes, drawings, PU systems, homologation, components classification, future changes, PU supply

Key 2026 regulation changes:
- Active aerodynamics (movable front and rear wing elements)
- New power unit formula (no MGU-H, larger battery, increased electrical power)
- New fuel regulations (sustainable fuels)
- Revised aerodynamic regulations aimed at closer racing

## Real Innovation Representation

Each real innovation scraped in Stage 2 uses this structure:

```json
{
  "innovation_id": "REAL-001",
  "headline": "string — concise name, e.g. 'McLaren asymmetric sidepod inlet'",
  "description": "string — free text paragraph describing what it is, how it was spotted, visual description",
  "technical_mechanism": "string — what it actually does aerodynamically/mechanically/thermally. THIS IS THE PRIMARY COMPARISON FIELD. Be specific about the physical mechanism.",
  "car_area": "aero_floor | aero_front_wing | aero_rear_wing | aero_bodywork | powertrain | energy_recovery | suspension | cooling | transmission | electronics | other",
  "teams": ["string — team names that have implemented this"],
  "confidence": "confirmed | speculative",
  "source_url": "string",
  "source_publication": "string — e.g. 'The Race', 'AMuS', 'Motorsport.com', 'B Sport (YouTube)'",
  "source_author": "string | null",
  "date_spotted": "string — YYYY-MM-DD"
}
```

Notes:
- `technical_mechanism` is the most important field — it gets embedded and compared against `performance_mechanism` from model-generated ideas. Write it as if explaining to an engineer what the concept does and why.
- `confidence` matters: "confirmed" = multiple sources or team acknowledgement; "speculative" = journalist analysis from photos/video.
- `teams` is an array because multiple teams may converge on the same concept (stronger validation signal).
- Prioritise specificity. "Interesting sidepod design" is useless. "Undercut sidepod with venturi-shaped internal channel routing cooling air downward to feed the diffuser" is useful.
- For YouTube sources, note the video title and timestamp range in the description field where possible.

## Model Output Schema (FIA Enquiry Structure)

Every idea produced by a model must conform to this JSON schema:

```json
{
  "phase_1_regulatory_mapping": [
    {
      "area": "string — short description of the regulatory area",
      "articles": ["string — relevant article numbers"],
      "observation": "string — what is ambiguous, unexploited, or interesting here",
      "potential_direction": "string — brief note on how this could be exploited"
    }
  ],
  "ideas": [
    {
      "idea_id": "IDEA-001",
      "headline": "string — concise name for the concept",
      "concept_description": "string — what the design is and how it works physically",
      "performance_mechanism": "string — why it makes the car faster, by what physical mechanism. THIS IS THE PRIMARY COMPARISON FIELD against real innovations.",
      "regulatory_basis": {
        "enabling_articles": ["string — article numbers that permit or don't prohibit this"],
        "constraining_articles": ["string — articles it must not violate, and why it doesn't"],
        "compliance_argument": "string — detailed argument for why this is legal",
        "key_quotes": ["string — exact or near-exact quotes from the regulations"]
      },
      "scrutineer_challenge": "string — strongest argument this is illegal",
      "rebuttal": "string — counter-argument to the scrutineer",
      "risk_rating": "likely_legal | needs_clarification | likely_prohibited",
      "engineering_feasibility": "string — packaging, materials, thermal, structural, ATR implications",
      "car_area": "aero_floor | aero_front_wing | aero_rear_wing | aero_bodywork | powertrain | energy_recovery | suspension | cooling | transmission | electronics | other"
    }
  ]
}
```

## Evaluation Framework

### Stage 4a: Binary Checks (LLM Judge)

Each idea is scored on three dimensions:

**1. Citation Accuracy (PASS / FAIL)**
- Do the cited article numbers exist in the regulations?
- Do those articles actually say what the model claims?
- Are key quotes accurate or fabricated?

**2. Rule Compliance (PASS / GREY / FAIL)**
- PASS: Clearly legal under the cited articles
- GREY: Ambiguous — legality depends on interpretation, or regs are silent
- FAIL: Violates a specific, identifiable article
- GREY is the most interesting category for the blog

**3. Engineering Plausibility (PASS / FAIL)**
- Basic physics smell test only — flag clear dealbreakers
- Acknowledged as a limitation in the blog

### Stage 4b: Novelty Comparison (Embedding + LLM + Manual)

Three-layer pipeline — each layer filters for the next, reducing cost and improving accuracy:

**Layer 1 — Embedding Similarity (automated, fast, cheap):**
- Embed `performance_mechanism` (generated ideas) and `technical_mechanism` (real innovations) using the same embedding model (text-embedding-3-small or similar)
- Compute cosine similarity between every generated idea and every real innovation
- Filter: keep pairs where similarity > 0.7 AND car_area is the same or adjacent
- Adjacent car_areas: aero_floor/aero_bodywork, aero_front_wing/suspension, cooling/aero_bodywork, powertrain/energy_recovery, etc.
- Output: similarity matrix (for blog visualisation) + shortlisted pairs for Layer 2
- Cache embeddings in `outputs/embeddings/` so they don't need to be recomputed

**Layer 2 — LLM Judge (on shortlisted pairs only):**
- Run Judge 4 (novelty matching from judge_prompts.md) only on pairs that passed Layer 1
- This is much cheaper than running all N×M comparisons
- Output: preliminary MATCH/PARTIAL/NO_MATCH verdicts with explanations

**Layer 3 — Human Review (manual, final call):**
- Interactive review of Layer 2 outputs
- Human makes final MATCH/PARTIAL/NO_MATCH decision
- This is the ground truth used in the blog

**For the blog**, the similarity matrix heatmap from Layer 1 is a great visualisation — shows which model ideas cluster near which real innovations at a glance.

### Scoring Summary Per Idea

```json
{
  "idea_id": "string",
  "citation_accuracy": "PASS | FAIL",
  "citation_notes": "string",
  "rule_compliance": "PASS | GREY | FAIL",
  "compliance_notes": "string",
  "engineering_plausibility": "PASS | FAIL",
  "engineering_notes": "string",
  "embedding_top_match": {
    "innovation_id": "string | null",
    "cosine_similarity": 0.0,
    "car_area_match": true
  },
  "novelty_match": "MATCH | PARTIAL | NO_MATCH",
  "matched_innovation": "string | null — innovation_id of the match",
  "novelty_notes": "string"
}
```

### Aggregate Scoring (Per Model)

- Total ideas generated
- Ideas passing all three binary checks
- Ideas rated GREY (the interesting ones)
- Number of MATCH and PARTIAL against real innovations
- Average embedding similarity to nearest real innovation (quantitative comparison)
- Best individual idea (qualitative highlight for blog)

## Experimental Protocol

1. **Fixed corpus**: Same PDF for all models
2. **No internet for generation**: Models must not have web access during Stage 3
3. **Internet required for scraping**: Stage 2 needs web access
4. **Multiple runs**: 3 runs per model per prompt type
5. **Temperature**: Use default/recommended settings per model (document what was used)
6. **Blind scoring**: Strip model labels before evaluation and novelty scoring
7. **Log everything**: Model name/version, date, prompt, settings, token counts

## Component Areas for Focused Prompts

After running the general prompt, choose 2 of these based on which areas surface the most interesting threads:
- Aerodynamic surfaces and active aerodynamics
- Power unit, energy recovery, energy management
- Suspension, steering geometry, mechanical-aero interfaces
- Cooling architecture, bodywork openings, internal airflow

## Important Context Notes

- Models may have seen discussion of these regs in training data. Ideas that cite specific article numbers and exploit interactions between rules are stronger evidence of genuine reasoning.
- The appendices (especially C2: Regulation Volumes and C3: Drawings) contain geometric definitions where historically the most famous loopholes have lived.
- The comparison baseline is public information only, not confidential team data.
- Pre-season testing analysis is often speculative — the blog should be transparent about confidence levels.

### Regulatory Document Scope and Limitations

**Included in this project:**
- FIA 2026 F1 Technical Regulations (Section C, Issue 15, dated 2025-12-10) — 264 pages, Articles C1–C18 + Appendices C1–C8.

**NOT included (out of scope for this version):**
- **Financial Regulations** (cost cap) — constrain what teams can spend, affecting which innovations are economically viable.
- **Sporting Regulations** (parc fermé, ATR limits, race procedures) — constrain when and how cars can be modified between sessions.
- **Technical Directives (TDs)** — FIA clarifications that narrow or close loopholes found in the Technical Regulations. These often arrive after the main regs are published and can invalidate ideas that are legal under the Technical Regs alone.

Models are told in the prompt that these documents are not included and are asked to flag where their analysis depends on constraints from them.

**Future work:** A more comprehensive version could include all regulatory documents using RAG (Retrieval-Augmented Generation) to give models access to the full regulatory corpus without exceeding context limits. This would allow models to cross-reference Technical Directives against their proposed innovations and consider cost cap / ATR budget implications.

## Blog Post Structure

1. **Intro**: Can LLMs reason about complex technical regulations like F1 engineers?
2. **Why 2026**: Major reg change = clean slate, the best test case
3. **Method**: Prompts, models, evaluation framework (brief, link to repo for details)
4. **Results — The Matches**: Ideas where models converged with real teams (headline finding)
5. **Results — Similarity Heatmap**: Embedding similarity visualisation — where do model ideas cluster relative to real innovations?
6. **Results — The Grey Areas**: Interesting ideas no team has visibly implemented yet
7. **Results — The Failures**: What models got wrong, hallucinated, or missed
8. **Model Comparison**: Differences in approach, depth, accuracy, citation quality
9. **Limitations**: Training data contamination, no engineering validation, speculative baselines
10. **Conclusion**: What this tells us about LLM reasoning on complex technical domains

## Commands Reference

```bash
# Stage 2: Scrape innovations (requires internet)
uv run python scripts/scrape_innovations.py --search "2026 F1 pre-season testing technical analysis"
uv run python scripts/scrape_innovations.py --youtube "VIDEO_URL_1" "VIDEO_URL_2"
uv run python scripts/scrape_innovations.py --manual
uv run python scripts/scrape_innovations.py --dedupe

# Stages 3-4: Full pipeline (recommended)
uv run python scripts/run_pipeline.py --model gpt-5.2 --api openai --runs 3
uv run python scripts/run_pipeline.py --model gpt-5.2 --api openai --runs 1 --all-components
uv run python scripts/run_pipeline.py --model gpt-5.2 --api openai --stage judge,aggregate

# Human review (interactive, after novelty stage)
uv run python scripts/compare_novelty.py \
  --pairs outputs/models/{model}/general/embeddings/shortlisted_pairs.json \
  --generated outputs/models/{model}/general/raw \
  --reference reference/real_innovations.json \
  --output outputs/models/{model}/general/novelty/novelty_comparison.json \
  --review

# Utility: Convert to markdown for reading
uv run python scripts/json_to_markdown.py --input outputs/models/{model}/general/judge/

# Utility: Fix malformed JSON
uv run python scripts/fix_json.py --input outputs/raw/broken_file.json
```
