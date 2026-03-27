# AI Scientists for F1 2026

![F1 2026 technical blueprint](docs/hero.jpg)

An experiment to test whether frontier models can independently identify novel, regulation-compliant design innovations for 2026 Formula 1 cars by reasoning over the FIA Technical Regulations.

Generated ideas are compared against innovations that real F1 teams have actually implemented (revealed during pre-season testing and car launches) to evaluate whether models can converge on ideas the best engineers in the world found worthwhile.

## Quick Start

### Prerequisites

- Python 3.13+
- [uv](https://docs.astral.sh/uv/) package manager
- API keys in `.env`:
  ```
  OPENAI_API_KEY=sk-...
  ANTHROPIC_API_KEY=sk-...   # optional, only needed for Anthropic models
  GEMINI_API_KEY=AIza...     # optional, only needed for Gemini models
  ```

### Install

```bash
uv sync
```

## Pipeline Overview

The project runs a 5-stage pipeline. The unified `run_pipeline.py` script orchestrates all stages.

```
generate  →  embed  →  novelty  →  judge  →  aggregate
   |            |          |          |           |
   v            v          v          v           v
 3-agent    Embedding   LLM judge  3 binary    Blog-ready
 ideation   similarity  on top     quality     summary +
 pipeline   shortlist   pairs      checks      plots
```

### Output Structure

All outputs are organised per model:

```
outputs/models/{model}/
  general/                          General (full car) runs
    raw/         {model}_general_{run}.json
    embeddings/  similarity_matrix.json, shortlisted_pairs.json
    novelty/     novelty_comparison.json, novelty_matches_report.*
    judge/       {model}_general_{run}_scored.json
    reports/     results_summary.md, plots/

  by-component/                     Component-focused runs (all combined)
    raw/         {model}_{component}_{run}.json
    embeddings/  Combined similarity across all components
    novelty/     Combined novelty comparison
    judge/       Combined quality scores
    reports/     Combined summary
```

## Running the Pipeline

### Full pipeline (recommended)

```bash
# Full pipeline for a model — general prompt, 3 runs
uv run python scripts/run_pipeline.py --model gpt-5.2 --api openai --runs 3

# All 9 component areas, 1 run each
uv run python scripts/run_pipeline.py --model gpt-5.2 --api openai --runs 1 --all-components

# Single component
uv run python scripts/run_pipeline.py --model gpt-5.2 --api openai --runs 3 --component cooling

# Dry run — see what would happen without executing
uv run python scripts/run_pipeline.py --model gpt-5.2 --api openai --runs 3 --dry-run
```

### Running individual stages

```bash
# Just generation
uv run python scripts/run_pipeline.py --model gpt-5.2 --api openai --stage generate

# Just judging + aggregation on existing generations
uv run python scripts/run_pipeline.py --model gpt-5.2 --api openai --stage judge,aggregate

# Novelty pipeline only (embed + novelty)
uv run python scripts/run_pipeline.py --model gpt-5.2 --api openai --stage embed,novelty

# With reasoning/extended thinking + rate limiting
uv run python scripts/run_pipeline.py --model o3 --api openai --runs 3 --reasoning --delay 10
```

### Batch runs (multiple models)

```bash
# Run all models overnight
uv run python scripts/run_batch.py
```

## Pipeline Stages

### Stage 1: Generate

Runs a 3-agent ideation pipeline (Performance Engineer, Regulatory Analyst, Chief Designer). Models receive only the prompt and the regulations PDF — **no internet access**.

Each run produces a JSON file with `phase_1_regulatory_mapping` and `ideas` (typically 4-5 ideas per run).

### Stage 2: Embed (Embedding Similarity)

Computes cosine similarity between every generated idea and every real innovation using OpenAI's `text-embedding-3-small` model.

**Shortlisting approach:** Uses a dual top-k strategy to select candidate pairs for LLM novelty judging:

1. For each **real innovation**, select the top-k most similar generated ideas
2. For each **generated idea**, select the top-k most similar real innovations
3. Take the **union** of both sets
4. Filter by `articles_overlap` — only keep pairs that relate to the same regulation area (hierarchical article matching, e.g. C3 matches C3.5.2)
5. Optionally apply a minimum similarity threshold floor

The default is `--top-k 3` with no threshold floor. This ensures every idea and every innovation gets at least a few comparisons, while the articles_overlap filter removes unrelated pairs. In practice this produces ~100-150 candidate pairs with similarities typically ranging 0.45-0.73.

**Why top-k instead of a fixed threshold?** Embedding similarity for technical F1 concepts is noisy — genuine matches can score 0.45-0.55 while unrelated pairs sometimes score 0.50+. Top-k guarantees coverage without requiring a threshold that might miss real matches or include too much noise. The LLM judge in the next stage handles the semantic assessment.

To use threshold-only mode instead: `--top-k 0 --threshold 0.5`

### Stage 3: Novelty (LLM Novelty Judge)

Runs an LLM judge (Judge 4) on each shortlisted pair from the embed stage. The judge assesses whether the AI-generated concept is genuinely similar to the real innovation, or whether the embedding similarity was superficial.

**Verdicts:** MATCH (AI predicted the same specific concept), PARTIAL (right area and direction but different implementation), NO_MATCH (superficial similarity only).

The judge is instructed to be conservative — baseline regulation features (active aero, no MGU-H, sustainable fuels) are NOT matches. Only specific novel implementations count.

**Human review:** After the LLM judge, run interactive human review to make final MATCH/PARTIAL/NO_MATCH decisions:

```bash
uv run python scripts/compare_novelty.py \
  --pairs outputs/models/gpt-5.2/general/embeddings/shortlisted_pairs.json \
  --generated outputs/models/gpt-5.2/general/raw \
  --reference reference/real_innovations.json \
  --output outputs/models/gpt-5.2/general/novelty/novelty_comparison.json \
  --review
```

### Stage 4: Judge (Quality Checks)

Three independent LLM judges evaluate each idea:

| Judge | Verdicts | What it checks |
|-------|----------|----------------|
| **Citation Accuracy** | PASS / PARTIAL / FAIL | Do cited article numbers exist? Do they say what's claimed? Are quotes accurate? |
| **Rule Compliance** | PASS / GREY / FAIL | Is the concept clearly legal, clearly illegal, or ambiguous? GREY = most interesting. |
| **Engineering Plausibility** | PASS / FAIL | Basic physics smell test — only flags clear dealbreakers (not difficulty or cost). |

An idea "passes all checks" if citation is PASS or PARTIAL, compliance is PASS or GREY, and engineering is PASS.

### Stage 5: Aggregate

Combines judge verdicts and novelty results into a blog-ready summary report with plots (verdict distribution, similarity heatmap, matches by area, model radar chart).

## Standalone Scripts

```bash
# Convert JSON outputs to readable markdown
uv run python scripts/json_to_markdown.py --input outputs/models/gpt-5.2/general/judge/

# Repair malformed JSON from model outputs
uv run python scripts/fix_json.py --input outputs/raw/broken_file.json

# Extract regulation articles from the PDF
uv run python scripts/extract_regs.py --article C3.5
uv run python scripts/extract_regs.py --list
uv run python scripts/extract_regs.py --stats

# Scrape real innovations (requires internet)
uv run python scripts/scrape_innovations.py --search
uv run python scripts/scrape_innovations.py --youtube
uv run python scripts/scrape_innovations.py --manual

# Cross-model comparison
uv run python scripts/cross_model_compare.py
```

## Models Tested

| Model | Provider | Runs |
|-------|----------|------|
| GPT-5.2 | OpenAI | 3 general + 9 component |
| o3 | OpenAI | 3 general + 9 component |
| Gemini 3.1 Pro | Google | 3 general + 9 component |
| Gemini 3 Flash | Google | 3 general + 9 component |

## Project Structure

```
├── regulations/          # FIA 2026 Technical Regulations (PDF + extracted text)
├── prompts/              # Prompt templates (3-agent generation, judging, scraping)
├── schemas/              # JSON schemas for idea and innovation data
├── scripts/              # Pipeline and utility scripts
├── reference/            # Scraped real innovations (40 items) + sources
├── outputs/
│   ├── models/           # Per-model pipeline outputs (see Output Structure above)
│   ├── cross_model_report.md  # Cross-model comparison results
│   └── results_analysis.md    # Full results writeup
└── docs/                 # Architecture and component documentation
```

See [CLAUDE.md](CLAUDE.md) for detailed documentation of schemas, evaluation framework, and experimental protocol.
See [docs/architecture.md](docs/architecture.md) for comprehensive component reference.
See [outputs/results_analysis.md](outputs/results_analysis.md) for the full results writeup.
