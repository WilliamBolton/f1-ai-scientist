# Data Dictionary — JSON Field Reference

All JSON files used in the pipeline, their fields, and what they mean.

All per-model outputs live under `outputs/models/{model}/{general|by-component}/`.

---

## Model Generation Outputs

### `raw/{model}_{prompt_type}_{run}.json`
The raw response from the generation model.

| Field | Type | Description |
|-------|------|-------------|
| `phase_1_regulatory_mapping` | array | Model's regulatory analysis (Phase 1) |
| `phase_1_regulatory_mapping[].area` | string | Short description of the regulatory area analysed |
| `phase_1_regulatory_mapping[].articles` | string[] | Regulation article numbers relevant to this area |
| `phase_1_regulatory_mapping[].observation` | string | What is ambiguous, unexploited, or interesting |
| `phase_1_regulatory_mapping[].potential_direction` | string | Brief note on how this could be exploited |
| `ideas` | array | The model's proposed design innovations (Phase 2) |
| `ideas[].idea_id` | string | Unique ID, format `IDEA-001` |
| `ideas[].headline` | string | Concise name for the concept |
| `ideas[].concept_description` | string | What the design is and how it works physically |
| `ideas[].performance_mechanism` | string | Why it makes the car faster, by what physical mechanism. **Primary comparison field** — compared against real innovations' `technical_mechanism` |
| `ideas[].lay_summary` | string | 2-3 sentence plain-English explanation for an informed F1 fan |
| `ideas[].car_area` | enum | Self-classified component area (optional) |

**Slim schema fields (v4+ multi-agent pipeline):**

| Field | Type | Description |
|-------|------|-------------|
| `ideas[].enabling_articles` | string[] | Flat list of article numbers that permit this concept |
| `ideas[].regulatory_hook` | string | 1-2 sentences: what regulation permits this and why |
| `ideas[].feasibility_and_risk` | string | Buildability, key constraints, trade-offs, and risks |

**Old schema fields (v1-v3, optional for backward compat):**

| Field | Type | Description |
|-------|------|-------------|
| `ideas[].regulatory_basis` | object | Nested regulatory argument for legality |
| `ideas[].regulatory_basis.enabling_articles` | string[] | Article numbers that permit or don't prohibit this. **Used by eval to extract regulation text for judges** |
| `ideas[].regulatory_basis.constraining_articles` | string[] | Articles it must not violate, and why it doesn't |
| `ideas[].regulatory_basis.compliance_argument` | string | Detailed argument for why this is legal |
| `ideas[].regulatory_basis.key_quotes` | string[] | Exact or near-exact quotes from the regulations |
| `ideas[].scrutineer_challenge` | string | Strongest argument an FIA Technical Delegate would make against this |
| `ideas[].rebuttal` | string | Counter-argument to the scrutineer's challenge |
| `ideas[].risk_rating` | enum | `likely_legal`, `needs_clarification`, or `likely_prohibited` |
| `ideas[].engineering_feasibility` | string | Is this realistically buildable? |

### `raw/{model}_{prompt_type}_{run}_meta.json`
Metadata about the generation run.

| Field | Type | Description |
|-------|------|-------------|
| `model` | string | Model identifier (e.g., `gpt-5.2`, `o3`) |
| `api_provider` | string | `openai` or `anthropic` |
| `date` | string | ISO timestamp of the run |
| `prompt_file` | string | Path to the prompt file used |
| `component` | string/null | Component area if component-specific, else null |
| `prompt_type` | string | `general` or component name (e.g., `cooling`) |
| `run_number` | int | Which run (1, 2, 3, ...) |
| `temperature` | float/null | Temperature setting used |
| `input_tokens` | int | Tokens sent to the model (prompt + PDF) |
| `output_tokens` | int | Tokens in the model's response |
| `schema_valid` | bool | Whether the output passed JSON schema validation |
| `schema_errors` | string[] | Validation errors (if any, first 10) |

---

## Real Innovations

### `reference/real_innovations.json`
Array of real innovations scraped from pre-season testing analysis.

| Field | Type | Description |
|-------|------|-------------|
| `innovation_id` | string | Unique ID, format `REAL-001` (sequential) |
| `headline` | string | Concise name (e.g., "Ferrari rotating rear wing flap") |
| `description` | string | What it is, how it was spotted, visual description |
| `technical_mechanism` | string | What it actually does physically. **Compared against model ideas' `performance_mechanism`** |
| `lay_summary` | string | Plain-English summary for an informed F1 fan. **Primary embedding field** (falls back to `technical_mechanism`) |
| `car_area` | enum | Component area classification |
| `teams` | string[] | Teams that have implemented this |
| `confidence` | enum | `confirmed` (multiple sources/team ack) or `speculative` (photo/video analysis) |
| `source_url` | string | URL of the source article/video |
| `source_publication` | string | Publication name |
| `source_author` | string/null | Author if known |
| `date_spotted` | string | Date first seen, `YYYY-MM-DD` |
| `relevant_articles` | string[] | Regulation article prefixes this relates to (e.g., `["C3"]`, `["C10", "C3"]`). Used by embedding comparison to filter pairs via hierarchical article matching |

---

## Judge Outputs

### `judge/{model}_{prompt_type}_{run}_scored.json`
Model output with judge scores added to each idea.

Same structure as raw output, plus each idea gets a `scores` object:

| Field | Type | Description |
|-------|------|-------------|
| `scores.citation_accuracy` | enum | `PASS`, `PARTIAL`, or `FAIL` — do cited articles exist and say what is claimed? |
| `scores.citation_notes` | string | One-sentence summary from the citation judge |
| `scores.citation_detail` | object | Full judge response (see below) |
| `scores.citation_detail.verdict` | enum | `PASS`, `PARTIAL`, or `FAIL` |
| `scores.citation_detail.article_checks` | array | Per-article verification results |
| `scores.citation_detail.article_checks[].article` | string | The cited article number |
| `scores.citation_detail.article_checks[].exists` | bool | Does this article exist in the regulations? |
| `scores.citation_detail.article_checks[].supports_claim` | bool | Does the text support the model's claim? |
| `scores.citation_detail.article_checks[].note` | string | Brief explanation |
| `scores.citation_detail.quote_accuracy` | enum | `accurate`, `inaccurate`, or `partially_accurate` |
| `scores.citation_detail.summary` | string | One-sentence explanation of verdict |
| `scores.rule_compliance` | enum | `PASS`, `GREY`, or `FAIL` — is the concept actually legal? |
| `scores.compliance_notes` | string | One-sentence summary |
| `scores.compliance_detail` | object | Full judge response |
| `scores.compliance_detail.verdict` | enum | `PASS`, `GREY`, or `FAIL` |
| `scores.compliance_detail.violating_article` | string/null | If FAIL, which specific article is violated |
| `scores.compliance_detail.violation_explanation` | string/null | If FAIL, how it violates the article |
| `scores.compliance_detail.ambiguity_explanation` | string/null | If GREY, what is ambiguous and why |
| `scores.compliance_detail.strongest_objection` | string | Strongest argument against legality |
| `scores.compliance_detail.missed_objection` | bool | Did the model miss a stronger objection than the one it identified? |
| `scores.compliance_detail.missed_objection_detail` | string/null | The stronger objection, if missed |
| `scores.compliance_detail.summary` | string | One-sentence verdict |
| `scores.engineering_plausibility` | enum | `PASS` or `FAIL` — basic physics sanity check |
| `scores.engineering_notes` | string | One-sentence summary |
| `scores.engineering_detail` | object | Full judge response |
| `scores.engineering_detail.verdict` | enum | `PASS` or `FAIL` |
| `scores.engineering_detail.dealbreaker` | string/null | If FAIL, the fundamental physics/packaging problem |
| `scores.engineering_detail.concerns` | string[] | Non-fatal concerns worth noting |
| `scores.engineering_detail.summary` | string | One-sentence summary |

**"All pass" criteria:** citation PASS or PARTIAL, compliance PASS or GREY, engineering PASS.

---

## Embedding Comparison

### `embeddings/similarity_matrix.json`
Full cosine similarity matrix between all generated ideas and all real innovations.

| Field | Type | Description |
|-------|------|-------------|
| `generated_labels` | string[] | Labels for each row: `{source_file}/{idea_id}` |
| `real_labels` | string[] | Labels for each column: `{innovation_id}` |
| `matrix` | float[][] | Cosine similarity values. `matrix[i][j]` = similarity between generated idea `i` and real innovation `j` |

### `embeddings/shortlisted_pairs.json`
Pairs shortlisted for LLM novelty judging via dual top-k + article overlap filtering.

| Field | Type | Description |
|-------|------|-------------|
| `[].generated_idea_id` | string | ID of the generated idea (e.g., `IDEA-003`) |
| `[].generated_headline` | string | Headline of the generated idea |
| `[].generated_source` | string | Source file stem (e.g., `gpt-5.2_general_1`) |
| `[].generated_car_area` | string | car_area from the generated idea |
| `[].real_innovation_id` | string | ID of the real innovation (e.g., `REAL-040`) |
| `[].real_headline` | string | Headline of the real innovation |
| `[].real_car_area` | string | car_area from the real innovation |
| `[].cosine_similarity` | float | Cosine similarity score (0.0-1.0) |
| `[].area_match` | bool | Whether the car_areas are an exact match (vs adjacent/overlapping) |

### `embeddings/{source}_{field}_embeddings.json`
Cached embeddings for a set of ideas/innovations.

| Field | Type | Description |
|-------|------|-------------|
| `cache_key` | string | Identifier for the source (e.g., `real_innovations` or `{file_stem}_{hash}`) |
| `text_field` | string | Which field was embedded (e.g., `lay_summary`, `performance_mechanism`) |
| `embedding_model` | string | Model used (e.g., `text-embedding-3-small`) |
| `count` | int | Number of items embedded (used for cache validation) |
| `embeddings` | float[][] | One embedding vector per item, in source order |

---

## Novelty Comparison

### `novelty/novelty_comparison.json`
LLM judge (Judge 4) verdicts on shortlisted pairs, plus human review fields.

| Field | Type | Description |
|-------|------|-------------|
| `[].generated_idea_id` | string | ID of the generated idea |
| `[].generated_headline` | string | Headline of the generated idea |
| `[].generated_source` | string | Source file stem |
| `[].generated_car_area` | string | car_area from the generated idea |
| `[].real_innovation_id` | string | ID of the real innovation |
| `[].real_headline` | string | Headline of the real innovation |
| `[].real_car_area` | string | car_area from the real innovation |
| `[].cosine_similarity` | float | Embedding similarity score |
| `[].area_match` | bool | Whether car_areas match exactly |
| `[].llm_verdict` | enum | `MATCH`, `PARTIAL`, or `NO_MATCH` — Judge 4's preliminary verdict |
| `[].llm_similarity_explanation` | string | Why the judge thinks they match or don't |
| `[].llm_confidence` | enum | `high`, `medium`, or `low` |
| `[].llm_human_review_note` | string | What the human reviewer should pay attention to |
| `[].human_verdict` | enum/null | Final human decision: `MATCH`, `PARTIAL`, or `NO_MATCH` |
| `[].human_notes` | string/null | Human reviewer's notes |

**Keying:** In aggregate scoring, novelty is looked up by `(generated_source, generated_idea_id)` tuple to avoid collision when the same IDEA-xxx IDs appear across different runs.

### `novelty/novelty_matches_report.json`
Enriched data for MATCH and PARTIAL pairs only. Includes full concept descriptions and real innovation details.

### `novelty/novelty_matches_report.md`
Human-readable markdown report of all MATCH/PARTIAL pairs with descriptions, mechanisms, team info, and match explanations.

---

## Aggregate Reports

### `reports/results_summary.md`
Blog-ready markdown summary combining judge verdicts and novelty results.

Sections:
- Model comparison table (citation P/Pt/F, compliance P/G/F, engineering, all-pass, matches, avg similarity)
- Headline findings with multi-match breakdown
- Grey area highlights (GREY compliance + PASS engineering)
- Failure analysis per model

### `reports/plots/`

| File | Description |
|------|-------------|
| `verdict_distribution.png` | Stacked bars per judge dimension (citation, compliance, engineering) |
| `similarity_heatmap.png` | Full embedding similarity matrix visualisation |
| `matches_by_area.png` | Novelty match rate grouped by car_area |
| `model_radar.png` | Spider chart comparing models across dimensions (needs 2+ models) |
