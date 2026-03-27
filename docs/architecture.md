# Architecture & Component Reference

Detailed documentation of every component in the F1 2026 Regulation Loophole Analysis pipeline.

---

## Table of Contents

- [Pipeline Overview](#pipeline-overview)
- [Scripts](#scripts)
  - [run_pipeline.py — Unified Pipeline Orchestrator](#run_pipelinepy--unified-pipeline-orchestrator)
  - [api_utils.py — API Abstraction](#api_utilspy--api-abstraction)
  - [schema_utils.py — Schema Validation](#schema_utilspy--schema-validation)
  - [extract_regs.py — Regulation Text Extraction](#extract_regspy--regulation-text-extraction)
  - [run_generation.py — Model Idea Generation](#run_generationpy--model-idea-generation)
  - [scrape_innovations.py — Real Innovation Scraping](#scrape_innovationspy--real-innovation-scraping)
  - [scrape_youtube.py — YouTube Transcript Helper](#scrape_youtubepy--youtube-transcript-helper)
  - [run_eval.py — LLM Judge Evaluation](#run_evalpy--llm-judge-evaluation)
  - [embed_and_compare.py — Embedding Similarity](#embed_and_comparepy--embedding-similarity)
  - [compare_novelty.py — Novelty Matching](#compare_noveltypy--novelty-matching)
  - [aggregate_scores.py — Results Aggregation](#aggregate_scorespy--results-aggregation)
  - [json_to_markdown.py — Markdown Converter](#json_to_markdownpy--markdown-converter)
  - [fix_json.py — JSON Repair Utility](#fix_jsonpy--json-repair-utility)
- [Prompts](#prompts)
  - [Multi-Agent Pipeline (3 Agents)](#multi-agent-pipeline-3-agents)
  - [component_prompt_template.md — Component-Specific Injection](#component_prompt_templatemd--component-specific-injection)
  - [judge_prompts.md — LLM Judge Prompts](#judge_promptsmd--llm-judge-prompts)
  - [scrape_prompt.md — Innovation Scraping Prompt](#scrape_promptmd--innovation-scraping-prompt)
- [Schemas](#schemas)
  - [idea_schema.json — Model Output Schema](#idea_schemajson--model-output-schema)
  - [innovation_schema.json — Real Innovation Schema](#innovation_schemajson--real-innovation-schema)
- [Data Flow](#data-flow)
- [Configuration](#configuration)

---

## Pipeline Overview

The pipeline has 5 stages, orchestrated by `run_pipeline.py`:

```
generate  →  embed  →  novelty  →  judge  →  aggregate
```

All outputs are stored per model under `outputs/models/{model}/{general|by-component}/`.

```
outputs/models/{model}/
  general/                        General (full car) runs
    raw/                          Generated idea JSONs
    embeddings/                   Similarity matrix, shortlisted pairs
    novelty/                      Novelty comparison results
    judge/                        Ideas with judge verdicts added
    reports/                      Blog-ready summary + plots/
  by-component/                   Component-focused runs (all combined)
    raw/, embeddings/, novelty/, judge/, reports/
```

---

## Scripts

### run_pipeline.py — Unified Pipeline Orchestrator

**Purpose:** Runs all 5 stages (or a subset) for a given model, managing paths and prerequisites automatically.

**Key features:**
- Computes all output paths from `--model` and mode (general vs by-component)
- Checks prerequisites before each stage (e.g., embed needs raw outputs to exist)
- Supports `--stage generate,embed,novelty,judge,aggregate` to run specific stages
- `--dry-run` shows what would happen without executing
- Times each stage and reports total elapsed

**Usage:**
```bash
# Full pipeline
uv run python scripts/run_pipeline.py --model gpt-5.2 --api openai --runs 3

# Specific stages
uv run python scripts/run_pipeline.py --model gpt-5.2 --api openai --stage judge,aggregate

# All 9 components
uv run python scripts/run_pipeline.py --model gpt-5.2 --api openai --runs 1 --all-components
```

---

### api_utils.py — API Abstraction

**Purpose:** Centralised API client for all LLM and embedding calls across the project. Every other script imports this rather than calling APIs directly.

**Key functions:**

| Function | Description |
|----------|-------------|
| `add_api_args(parser)` | Adds `--api` and `--model` flags to any argparse parser. Default: OpenAI / gpt-5.2 |
| `get_client(args)` | Returns `(client, api_name, model_name)` tuple based on parsed args |
| `call_llm(...)` | Text-only LLM call. Returns `(response_text, usage_dict)` |
| `call_llm_with_pdf(...)` | LLM call with PDF attachment (base64). Supports `reasoning=True` for extended thinking (Anthropic) or reasoning effort (OpenAI) |
| `call_llm_with_search(...)` | LLM call with web search tool enabled. Uses OpenAI Responses API or Anthropic web_search tool |
| `get_embeddings(texts)` | Batch embedding via OpenAI's `text-embedding-3-small`. Always uses OpenAI regardless of `--api` flag |
| `parse_json_response(text)` | Extracts JSON from LLM responses, stripping markdown fences and surrounding prose |
| `backup_if_exists(path)` | Creates a timestamped backup of a file before overwriting |
| `_retry(fn)` | Exponential backoff retry wrapper for rate limit errors (3 retries, 5s base delay) |

**Supported providers:** OpenAI (`--api openai`), Anthropic (`--api anthropic`), Gemini (`--api gemini`).

**Environment variables:** `OPENAI_API_KEY`, `ANTHROPIC_API_KEY`, `GEMINI_API_KEY` (loaded from `.env` via python-dotenv).

---

### schema_utils.py — Schema Validation

**Purpose:** JSON Schema validation and ID management for both model outputs and real innovations.

**Key functions:**

| Function | Description |
|----------|-------------|
| `validate_idea_output(data)` | Validates against `idea_schema.json`. Returns `(is_valid, errors)` |
| `validate_innovation(data)` | Validates a single innovation against `innovation_schema.json` |
| `validate_innovations_list(data)` | Validates an array of innovations |
| `next_innovation_id(existing)` | Returns next `REAL-NNN` ID |
| `next_idea_id(existing)` | Returns next `IDEA-NNN` ID |
| `load_existing_innovations()` | Loads `reference/real_innovations.json` |
| `save_innovations(list)` | Saves to `reference/real_innovations.json` |

Uses `jsonschema` (Draft 7) for validation. Schemas are cached after first load.

---

### extract_regs.py — Regulation Text Extraction

**Purpose:** Parses the FIA 2026 Technical Regulations into an article-number-to-text mapping. Used by `run_eval.py` to provide regulation context to the citation and compliance judges.

**How it works:**

1. **Text source:** Prefers `regulations/FIA_2026_F1_Technical_Regs.txt` (pre-cleaned, page headers/footers stripped) over raw PDF extraction. The `.txt` file is 610K chars, 10K lines.

2. **Article detection:** Regex `^(C\d+(?:\.\d+)*(?:\.[a-z])?)\s` finds article headers. Three filtering layers remove false positives:
   - **Page markers:** Skips matches followed by `\d*\n©` (page header remnants)
   - **Cross-references:** Skips matches followed by common lowercase words (`to`, `and`, `or`, etc.) or parentheses — these are inline references, not article headings
   - **Two-pass extraction:** Collects all text segments per article number, keeps the longest — this naturally picks real content over Table of Contents entries

3. **Appendix detection:** Separate regex for `APPENDIX C\d+` sections.

**Usage as library:**
```python
from extract_regs import RegulationsExtractor
ext = RegulationsExtractor()
text = ext.get_article("C3.5")       # Returns C3.5 + all sub-articles
articles = ext.list_articles()        # 713 articles found
```

**Usage as CLI:**
```bash
python extract_regs.py --article C3.5
python extract_regs.py --list
python extract_regs.py --stats
python extract_regs.py --batch '["C3.5", "C5.1"]'
```

---

### run_generation.py — Model Idea Generation

**Purpose:** Runs the multi-agent ideation pipeline through model APIs with the regulations PDF attached. This is the core "blind test" — models must reason over the regulations without internet access.

**Multi-agent pipeline (default with `--multi-agent`):**

Three agents run in sequence, each building on the previous agent's output:

1. **Agent 1 — Performance Engineer** (`prompts/agent1_performance.md`): Identifies regulatory opportunities from an engineering perspective
2. **Agent 2 — Regulatory Analyst** (`prompts/agent2_regulatory.md`): Maps regulations to each opportunity, identifies loophole types
3. **Agent 3 — Chief Designer** (`prompts/agent3_synthesizer.md`): Synthesises final ideas with engineering-first focus

Each agent receives the regulations PDF + the previous agent's output as context.

**Component areas (9 total):**

| Key | Focus |
|-----|-------|
| `floor` | Floor and diffuser |
| `front_wing` | Front wing assembly |
| `rear_wing` | Rear wing and DRS |
| `bodywork` | Bodywork and sidepods |
| `powertrain` | Engine and PU |
| `energy_recovery` | ERS, MGU-K, battery |
| `suspension` | Suspension and steering |
| `cooling` | Cooling architecture |
| `transmission` | Gearbox and drivetrain |

**Output naming:** `{model}_{type}_{run}.json` — e.g., `gpt-5.2_general_1.json`, `gpt-5.2_cooling_2.json`

---

### scrape_innovations.py — Real Innovation Scraping

**Purpose:** Builds the reference list of real innovations from F1 technical journalism. Four modes:

**`--search` mode:** Uses LLM with web search to find innovations from articles. The LLM searches for technical analyses and returns structured innovations.

**`--youtube` mode:** Fetches YouTube transcripts via `youtube-transcript-api`, sends them to an LLM with the scrape prompt, and extracts structured innovations. Has a default list of technical analysis videos (Kyle.Engineers, etc.).

**`--manual` mode:** Interactive — paste article text, LLM extracts innovations, you review and approve.

**`--dedupe` mode:** LLM-assisted deduplication. For each pair of potentially duplicate innovations, the LLM recommends which to keep. Interactive UI: `keep (a) / keep (b) / [k]eep both / [s]kip`. Creates a timestamped backup before modifying.

**Car area normalisation:** The script includes a keyword-based fuzzy matcher (`CAR_AREA_KEYWORDS`) that maps freeform LLM-generated car areas to valid enum values.

**Logging:** All scrape operations are logged to `reference/scrape_log.md` with timestamp, source type, and innovation count.

---

### scrape_youtube.py — YouTube Transcript Helper

**Purpose:** Standalone YouTube transcript fetcher. Uses `youtube-transcript-api` to download transcripts and save them as text files.

```bash
python scrape_youtube.py --url "https://youtube.com/watch?v=..." --output transcripts/
```

Note: `scrape_innovations.py --youtube` handles transcript fetching internally, so this script is mainly for manual inspection of transcripts.

---

### run_eval.py — LLM Judge Evaluation

**Purpose:** Runs three LLM judges on each generated idea:

| Judge | Verdict | What it checks |
|-------|---------|---------------|
| **Judge 1: Citation Accuracy** | PASS / PARTIAL / FAIL | Do cited articles exist? Do they support the claims? Are quotes accurate? Focuses on enabling articles as the core — minor issues with constraining articles yield PARTIAL not FAIL |
| **Judge 2: Rule Compliance** | PASS / GREY / FAIL | Does the concept comply with regulations? GREY = genuine ambiguity. FAIL = specific article violated |
| **Judge 3: Engineering Plausibility** | PASS / FAIL | Basic physics smell test. Only flags clear dealbreakers (violations of physics, impossible packaging, etc.) |

**How it works:**

1. Loads judge prompt templates from `prompts/judge_prompts.md`
2. For each idea in the input file:
   - **Judge 1:** Extracts the actual regulation text for all cited articles using `RegulationsExtractor`, fills the template, sends to LLM
   - **Judge 2:** Provides regulation text for all relevant articles + the concept's compliance argument (or `regulatory_hook` for slim schema ideas)
   - **Judge 3:** Sends concept description and performance mechanism
3. Adds `scores` dict to each idea and saves as `_scored.json`

**Article extraction:** Supports both old (nested `regulatory_basis.enabling_articles`) and new (flat `enabling_articles`) schema formats.

**`--skip-existing`:** (default: on) Skips ideas that already have scores, allowing incremental evaluation.

**`--save-logs`:** Saves detailed judge reasoning (raw LLM responses) to eval log files.

**`--dry-run`:** Assembles all prompts but doesn't call the LLM. Useful for checking that article extraction works.

---

### embed_and_compare.py — Embedding Similarity

**Purpose:** Fast, cheap first-pass matching between generated ideas and real innovations using embedding cosine similarity.

**How it works:**

1. Embeds `lay_summary` (from generated ideas, falling back to `performance_mechanism`) and `lay_summary` (from real innovations, falling back to `technical_mechanism`) using OpenAI's `text-embedding-3-small`
2. Computes full cosine similarity matrix (all ideas x all innovations)
3. Saves the full matrix to `similarity_matrix.json`
4. Shortlists candidate pairs for the LLM novelty judge
5. Outputs `shortlisted_pairs.json`

**Shortlisting strategy (dual top-k):**

The default shortlisting uses `--top-k 3`:

1. For each **real innovation**, select the top-k most similar generated ideas
2. For each **generated idea**, select the top-k most similar real innovations
3. Take the **union** of both sets
4. Filter by `articles_overlap` — only keep pairs relating to the same regulation area
5. Optionally apply a minimum similarity threshold floor (`--threshold`)

This ensures every idea and every innovation gets at least a few comparisons. In practice, this produces ~100-150 candidate pairs with similarities typically 0.45-0.73.

**Why top-k over a fixed threshold?** Embedding similarity for technical F1 concepts is noisy — genuine matches can score 0.45-0.55 while unrelated pairs sometimes score 0.50+. Top-k guarantees coverage without requiring a threshold that might miss real matches or include too much noise. The LLM judge in the next stage handles semantic assessment.

To use threshold-only mode: `--top-k 0 --threshold 0.5`

**Article overlap check:** Hierarchical containment matching — `C3` matches `C3.5.2` (ancestor covers descendant), but `C3.5` does NOT match `C3.11.4` (different branch). Falls back to `car_area → article prefix` mapping for innovations without explicit `relevant_articles`.

**Embedding cache:** Embeddings are cached in the output directory keyed by file content hash + text field name. Re-running with different parameters skips recomputation. Changing the embed field (e.g., `lay_summary` vs `performance_mechanism`) invalidates the cache.

**Heatmap:** `--heatmap` generates a similarity heatmap PNG sorted by car area for visual grouping.

---

### compare_novelty.py — Novelty Matching

**Purpose:** Two-phase novelty comparison on shortlisted pairs from the embedding step.

**Layer 2 — LLM Judge (`--pairs`):**
- Runs Judge 4 (novelty matching prompt) on each shortlisted pair
- Verdicts: **MATCH** (AI predicted the same specific concept), **PARTIAL** (right area/direction, different implementation), **NO_MATCH**
- Each verdict has confidence (`high`/`medium`/`low`) and explanation
- The judge is instructed to ignore baseline 2026 regulation features (active aero, no MGU-H, sustainable fuel) — only specific implementation novelty counts
- Skips pairs already judged (appends new results to existing file)
- Generates enriched report files:
  - `novelty_matches_report.json` — full data for MATCH/PARTIAL pairs
  - `novelty_matches_report.md` — readable markdown with concept descriptions, mechanisms, team info, and match explanations

**Layer 3 — Human Review (`--review` / `--review-all`):**
- Interactive terminal session reviewing LLM-judged pairs
- `--review` (default): Only shows MATCH/PARTIAL pairs for efficiency
- `--review-all`: Shows all pairs including NO_MATCH
- Shows both sides + LLM verdict/explanation
- You choose: `[m]atch / [p]artial / [n]o match / [s]kip`
- Human verdicts saved back to `novelty_comparison.json` as ground truth

---

### aggregate_scores.py — Results Aggregation

**Purpose:** Combines all evaluation results into a blog-ready markdown summary with plots.

**What it produces:**

1. **Model comparison table** — ideas per model, citation (P/Pt/F), compliance (P/G/F), engineering pass rate, all-pass count, match/partial counts, average embedding similarity
2. **Headline findings** — ideas that matched real innovations, with multi-match breakdown (shows all real innovations each idea matched against, not just the best)
3. **Grey area highlights** — ideas with GREY compliance + PASS engineering (the most interesting category)
4. **Failure analysis** — breakdown of what went wrong per model

**Plots** (saved to `{output_dir}/plots/`):
- `verdict_distribution.png` — stacked bars per judge dimension
- `similarity_heatmap.png` — from similarity_matrix.json (requires `--similarity-matrix`)
- `matches_by_area.png` — grouped bars by car_area
- `model_radar.png` — spider chart comparing models (needs 2+ models)

**Scoring logic:**
- "All pass" = citation PASS or PARTIAL + compliance PASS or GREY + engineering PASS
- Novelty lookup keyed on `(source_file, idea_id)` to avoid collision across runs
- Best-match selection: MATCH > PARTIAL > NO_MATCH, then highest cosine similarity
- Uses human verdict if available, falls back to LLM verdict

---

### json_to_markdown.py — Markdown Converter

**Purpose:** Converts raw or scored JSON output files to human-readable markdown for easy review.

Renders each idea with all fields present: concept, mechanism, regulatory basis, feasibility, and evaluation scores if available. Gracefully skips missing fields (works with both old and slim schema outputs).

```bash
python json_to_markdown.py --input outputs/models/gpt-5.2/general/judge/
```

---

### fix_json.py — JSON Repair Utility

**Purpose:** Repairs malformed JSON from model outputs. Models sometimes produce broken JSON (unclosed brackets, trailing commas, markdown fences, prose mixed with JSON).

**Repair strategies (tried in order):**
1. Strip markdown code fences
2. Fix trailing commas
3. Extract JSON object from surrounding prose
4. Extract + fix commas
5. Close truncated JSON (add missing brackets/braces)

After repair, validates against `idea_schema.json` and reports any schema errors.

---

## Prompts

### Multi-Agent Pipeline (3 Agents)

The generation stage uses a 3-agent pipeline. Each agent has a dedicated prompt file:

| Agent | File | Role |
|-------|------|------|
| Agent 1 | `prompts/agent1_performance.md` | **Performance Engineer** — identifies regulatory opportunities from an engineering perspective |
| Agent 2 | `prompts/agent2_regulatory.md` | **Regulatory Analyst** — maps regulations to each opportunity, classifies loophole types |
| Agent 3 | `prompts/agent3_synthesizer.md` | **Chief Designer** — synthesises final ideas with engineering-first output schema |

Production prompts (v8) are in the `prompts/` directory.

**Key prompt design decisions:**
- Agent 3 uses a slim 8-field output schema (dropped legal scaffolding: `scrutineer_challenge`, `rebuttal`, `compliance_argument`, `key_quotes`, `constraining_articles`) to avoid biasing toward legally-argumentative ideas
- Negative examples prevent test-gaming, measurement-gaming, software-only, and compliance-metric-gaming ideas
- v8 prompts (BROAD_FREEDOM loophole type + packaging Example 5 + hard quotas) give the best match rates

### component_prompt_template.md — Component-Specific Injection

Defines 9 component focus areas. When `--component` is used, the corresponding scope injection is inserted into Agent 1's prompt, narrowing the model's focus to a specific car area and its relevant regulation articles.

### judge_prompts.md — LLM Judge Prompts

Contains all four judge prompts with system messages and user message templates:

- **Judge 1 (Citation):** Verifies article numbers exist and support claims. Focuses on enabling articles; minor constraining article issues yield PARTIAL not FAIL.
- **Judge 2 (Compliance):** FIA Technical Delegate perspective. PASS/GREY/FAIL. Works with both full `compliance_argument` and slim `regulatory_hook`.
- **Judge 3 (Engineering):** Senior F1 engineer smell test. Only flags clear physics violations and dealbreakers.
- **Judge 4 (Novelty):** Compares AI ideas against real innovations. Explicitly ignores baseline 2026 regulation features (active aero, new PU formula) — only counts specific implementation matches.

### scrape_prompt.md — Innovation Scraping Prompt

Prompt template used by `scrape_innovations.py` for all three input modes (search, YouTube transcript, manual paste). Instructs the LLM to extract structured innovations with the correct schema fields and valid `car_area` enum values.

---

## Schemas

### idea_schema.json — Model Output Schema

Supports both the original full schema and the slim schema (v4+). Old legal scaffolding fields are optional for backward compatibility.

**Required fields (slim schema):**
```
ideas[].idea_id, headline, concept_description, performance_mechanism,
       lay_summary, feasibility_and_risk, enabling_articles, regulatory_hook, car_area
```

**Optional fields (old schema, kept for backward compat):**
```
ideas[].regulatory_basis (nested), scrutineer_challenge, rebuttal,
       risk_rating, engineering_feasibility, visible_manifestation
```

Key design decisions:
- `lay_summary` provides human-readable interpretation without regulation jargon — also used as primary embedding field
- `performance_mechanism` is the comparison field against real innovations' `technical_mechanism`
- `car_area` uses a consistent enum across both schemas
- `additionalProperties: false` prevents models from adding extra fields

### innovation_schema.json — Real Innovation Schema

```
{
  innovation_id,          // REAL-NNN
  headline,
  description,
  technical_mechanism,    // PRIMARY COMPARISON FIELD
  lay_summary,            // Human-readable summary (used for embeddings)
  car_area,               // enum
  relevant_articles,      // regulation articles this relates to
  teams,                  // array of team names
  confidence,             // confirmed | speculative
  source_url,
  source_publication,
  source_author,
  date_spotted
}
```

Key design decisions:
- `technical_mechanism` is compared against `performance_mechanism` from generated ideas
- `lay_summary` is the primary embedding field (falls back to `technical_mechanism`)
- `relevant_articles` enables hierarchical article matching instead of relying solely on `car_area`
- `teams` is an array because multiple teams may converge on the same concept

---

## Data Flow

```
                    +---------------------+
                    |  FIA Technical Regs  |
                    |  (PDF, 264 pages)    |
                    +----------+----------+
                               |
                +--------------+--------------+
                |                             |
                v                             v
    +-----------------+            +------------------+
    | Scrape Real     |            | Generate Ideas   |
    | Innovations     |            | (3-agent, no     |
    |                 |            |  internet)        |
    | search/youtube/ |            |                  |
    | manual + dedupe |            | Agent 1 -> 2 -> 3|
    +--------+--------+            +--------+---------+
             |                              |
             v                              v
    real_innovations.json          models/{model}/general/raw/
             |                              |
             |                     +--------+---------+
             |                     | Judge (3 checks) |
             |                     | Citation/Comply/ |
             |                     | Engineering      |
             |                     +--------+---------+
             |                              |
             |                              v
             |                     models/{model}/general/judge/
             |                              |
             +----------+------------------+
                        |
                        v
    +------------------------------------------+
    | Embed: lay_summary similarity            |
    | Shortlist via dual top-k=3 + overlap     |
    | -> similarity_matrix.json                |
    | -> shortlisted_pairs.json                |
    +-------------------+----------------------+
                        |
                        v
    +------------------------------------------+
    | Novelty: LLM Judge 4 on shortlist        |
    | -> novelty_comparison.json               |
    | -> novelty_matches_report.json/.md       |
    +-------------------+----------------------+
                        |
                        v
    +------------------------------------------+
    | Human Review (interactive)               |
    | -> human_verdict in novelty_comparison   |
    +-------------------+----------------------+
                        |
                        v
    +------------------------------------------+
    | Aggregate: summary + plots               |
    | -> reports/results_summary.md            |
    | -> reports/plots/*.png                   |
    +------------------------------------------+
```

---

## Configuration

### Environment Variables

| Variable | Required | Used by |
|----------|----------|---------|
| `OPENAI_API_KEY` | Yes | All scripts (generation, evaluation, embeddings) |
| `ANTHROPIC_API_KEY` | Only if `--api anthropic` | Generation and evaluation with Anthropic models |
| `GEMINI_API_KEY` | Only if `--api gemini` | Generation and evaluation with Gemini models |

### Global Defaults

Configured in `api_utils.py`:
- **Default API:** OpenAI
- **Default model:** gpt-5.2
- **Embedding model:** text-embedding-3-small (always OpenAI)

### Dependencies

Managed via `pyproject.toml` with `uv`:

| Package | Purpose |
|---------|---------|
| `openai` | OpenAI API client |
| `anthropic` | Anthropic API client |
| `pdfplumber` | PDF text extraction (fallback if .txt not available) |
| `youtube-transcript-api` | YouTube transcript fetching |
| `numpy` | Similarity matrix computation |
| `matplotlib` + `seaborn` | Heatmap and plot visualisation |
| `jsonschema` | Schema validation |
| `python-dotenv` | .env file loading |
