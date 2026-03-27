"""Unified pipeline: generate → embed → novelty → judge → aggregate.

Runs all stages for a given model, storing outputs in outputs/models/{model_name}/.

Stages:
  generate  — 3-agent ideation pipeline (no internet access)
  embed     — Compute embedding similarity between generated ideas and real innovations
  novelty   — LLM judge comparing shortlisted idea/innovation pairs
  judge     — 3 binary quality checks per idea (citation, compliance, engineering)
  aggregate — Combine all scores into a blog-ready summary report

Models have NO internet access during generation — they receive only the prompt
and the regulations PDF via API. Embedding and novelty stages use API calls for
computation but do not give models web access.

Usage:
    # Full pipeline (general prompt)
    uv run python scripts/run_pipeline.py --model gpt-5.2 --api openai --runs 3

    # Single stage
    uv run python scripts/run_pipeline.py --model gpt-5.2 --api openai --stage judge

    # Multiple stages
    uv run python scripts/run_pipeline.py --model gpt-5.2 --api openai --stage embed,novelty

    # All 9 component areas (files go in by-component/)
    uv run python scripts/run_pipeline.py --model gpt-5.2 --api openai --runs 3 --all-components

    # With reasoning mode + rate limiting
    uv run python scripts/run_pipeline.py --model o3 --api openai --runs 3 --reasoning --delay 10
"""

import argparse
import re
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

PROJECT_ROOT = Path(__file__).parent.parent
SCRIPTS_DIR = Path(__file__).parent
DEFAULT_PDF = PROJECT_ROOT / "regulations" / "FIA_2026_F1_Technical_Regs.pdf"
DEFAULT_REFERENCE = PROJECT_ROOT / "reference" / "real_innovations.json"

STAGE_ORDER = ["generate", "embed", "novelty", "judge", "aggregate"]

STAGE_DESCRIPTIONS = {
    "generate":  "3-agent ideation (no internet access)",
    "embed":     "Embedding similarity vs real innovations",
    "novelty":   "LLM novelty matching on shortlisted pairs",
    "judge":     "3 quality checks: citation, compliance, engineering",
    "aggregate": "Combine scores into summary report",
}

COMPONENT_CHOICES = [
    "floor", "front_wing", "rear_wing", "bodywork",
    "powertrain", "energy_recovery", "suspension", "cooling", "transmission",
]


def sanitize_model_name(model: str) -> str:
    return re.sub(r"[/\\:*?\"<>|]", "-", model)


def compute_paths(model: str, mode: str = "general") -> dict:
    """Compute all directory and file paths for a model's pipeline outputs.

    mode: "general" or "by-component"
      - general:      outputs/models/{model}/general/{raw,embeddings,novelty,judge,reports}
      - by-component: outputs/models/{model}/by-component/{raw,embeddings,novelty,judge,reports}
    """
    model_name = sanitize_model_name(model)
    base = PROJECT_ROOT / "outputs" / "models" / model_name / mode
    return {
        "base": base,
        "raw": base / "raw",
        "judge": base / "judge",
        "embeddings": base / "embeddings",
        "novelty": base / "novelty",
        "reports": base / "reports",
        # Derived file paths
        "shortlisted_pairs": base / "embeddings" / "shortlisted_pairs.json",
        "novelty_comparison": base / "novelty" / "novelty_comparison.json",
        "results_summary": base / "reports" / "results_summary.md",
    }


def log(msg: str, level: str = "info"):
    """Print a timestamped log message."""
    ts = datetime.now().strftime("%H:%M:%S")
    prefix = {"info": "  ", "stage": ">>", "error": "!!", "done": "OK"}
    print(f"  [{ts}] {prefix.get(level, '  ')} {msg}")


def run_script(script_name: str, argv: list[str], label: str) -> bool:
    """Run a scripts/*.py with the given argv. Returns True on success."""
    script = SCRIPTS_DIR / script_name
    cmd = [sys.executable, str(script)] + argv
    log(f"{label}: {script_name} {' '.join(argv)}", "stage")
    print()
    result = subprocess.run(cmd, cwd=str(PROJECT_ROOT))
    if result.returncode != 0:
        log(f"{label} FAILED (exit code {result.returncode})", "error")
        return False
    log(f"{label} completed", "done")
    return True


def check_prerequisites(stage: str, paths: dict) -> bool:
    """Check that prerequisite outputs exist for a given stage."""
    checks = {
        "embed": [("raw", "Run --stage generate first")],
        "novelty": [("shortlisted_pairs", "Run --stage embed first")],
        "judge": [("raw", "Run --stage generate first")],
        "aggregate": [
            ("judge", "Run --stage judge first"),
            ("novelty_comparison", "Run --stage novelty first"),
        ],
    }
    for key, msg in checks.get(stage, []):
        path = paths[key]
        if path.is_dir():
            jsons = list(path.glob("*.json"))
            if not jsons:
                log(f"{path} is empty. {msg}", "error")
                return False
        elif path.is_file():
            pass
        else:
            log(f"{path} not found. {msg}", "error")
            return False
    return True


# -- Stage runners --


def stage_generate(args, paths):
    argv = [
        "--multi-agent",
        "--api", args.api,
        "--model", args.model,
        "--runs", str(args.runs),
        "--output", str(paths["raw"]),
        "--pdf", args.pdf,
    ]
    if args.component:
        argv += ["--component", args.component]
    if args.all_components:
        argv += ["--all-components"]
    if args.reasoning:
        argv += ["--reasoning"]
    if args.use_text:
        argv += ["--use-text"]
    if args.max_tokens:
        argv += ["--max-tokens", str(args.max_tokens)]
    if args.delay:
        argv += ["--delay", str(args.delay)]
    return run_script("run_generation.py", argv, "Generation")


def stage_embed(args, paths):
    argv = [
        "--generated", str(paths["raw"]),
        "--reference", str(args.reference),
        "--output", str(paths["embeddings"]),
        "--top-k", str(args.top_k),
        "--api", "openai",  # embeddings always use OpenAI
    ]
    if args.threshold:
        argv += ["--threshold", str(args.threshold)]
    if args.heatmap:
        argv += ["--heatmap"]
    return run_script("embed_and_compare.py", argv, "Embedding")


def stage_novelty(args, paths):
    argv = [
        "--pairs", str(paths["shortlisted_pairs"]),
        "--generated", str(paths["raw"]),
        "--reference", str(args.reference),
        "--output", str(paths["novelty_comparison"]),
        "--api", "openai",
        "--model", "gpt-5.2",
    ]
    return run_script("compare_novelty.py", argv, "Novelty matching")


def stage_judge(args, paths):
    argv = [
        "--input", str(paths["raw"]),
        "--output", str(paths["judge"]),
        "--regs", args.pdf,
        "--api", "openai",
        "--model", "gpt-5.2",
    ]
    if args.reasoning:
        argv += ["--reasoning"]
    else:
        argv += ["--no-reasoning"]
    if args.skip_existing:
        argv += ["--skip-existing"]
    if args.save_logs:
        argv += ["--save-logs"]
    return run_script("run_eval.py", argv, "Quality checks (citation/compliance/engineering)")


def stage_aggregate(args, paths):
    argv = [
        "--evaluated", str(paths["judge"]),
        "--novelty", str(paths["novelty_comparison"]),
        "--output", str(paths["results_summary"]),
    ]
    sim_matrix = paths["embeddings"] / "similarity_matrix.json"
    if sim_matrix.exists():
        argv += ["--similarity-matrix", str(sim_matrix)]
    return run_script("aggregate_scores.py", argv, "Aggregation")


STAGE_FUNCS = {
    "generate": stage_generate,
    "embed": stage_embed,
    "novelty": stage_novelty,
    "judge": stage_judge,
    "aggregate": stage_aggregate,
}


def main():
    parser = argparse.ArgumentParser(
        description="Unified pipeline: generate → embed → novelty → judge → aggregate. "
                    "All outputs saved to outputs/models/{model_name}/.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
stages:
  generate   3-agent ideation pipeline (no internet access)
  embed      Embedding similarity vs real innovations
  novelty    LLM novelty matching on shortlisted pairs
  judge      3 binary quality checks (citation, compliance, engineering)
  aggregate  Combine all scores into summary report

output structure (per model):
  outputs/models/{model}/
    general/                          General (full car) runs
      raw/         {model}_general_{run}.json
      embeddings/  Similarity matrix, shortlisted pairs
      novelty/     Novelty comparison + match reports
      judge/       Ideas with quality scores added
      reports/     Blog-ready summary markdown

    by-component/                     Component-focused runs (all combined)
      raw/         {model}_{component}_{run}.json
      embeddings/  Combined similarity across all components
      novelty/     Combined novelty comparison
      judge/       Combined quality scores
      reports/     Combined summary

examples:
  # Full pipeline for a new model (general prompt)
  %(prog)s --model o3 --api openai --runs 3

  # All 9 component areas
  %(prog)s --model gpt-5.2 --api openai --runs 3 --all-components

  # Just quality checks on existing generations
  %(prog)s --model gpt-5.2 --api openai --stage judge

  # Novelty comparison only
  %(prog)s --model gpt-5.2 --api openai --stage embed,novelty

  # Single component
  %(prog)s --model gpt-5.2 --api openai --runs 3 --component cooling

  # Dry run to see what would happen
  %(prog)s --model gpt-5.2 --api openai --runs 3 --all-components --dry-run
        """,
    )

    # Required
    parser.add_argument("--model", required=True,
                        help="Model identifier (e.g., gpt-5.2, o3, gemini-2.5-pro)")
    parser.add_argument("--api", choices=["openai", "anthropic", "gemini"],
                        default="openai", help="API provider (default: openai)")

    # Stage selection
    parser.add_argument("--stage", default="all",
                        help="Comma-separated stages: generate,embed,novelty,judge,aggregate "
                             "or 'all' (default: all)")

    # Generation options
    parser.add_argument("--runs", type=int, default=3,
                        help="Number of generation runs (default: 3)")
    comp_group = parser.add_mutually_exclusive_group()
    comp_group.add_argument("--component", choices=COMPONENT_CHOICES,
                            help="Single component focus area")
    comp_group.add_argument("--all-components", action="store_true",
                            help="Run all 9 component areas")
    parser.add_argument("--reasoning", action="store_true",
                        help="Enable reasoning/extended thinking")
    parser.add_argument("--use-text", action="store_true",
                        help="Send regulations as inline text instead of PDF")
    parser.add_argument("--max-tokens", type=int, default=None,
                        help="Max output tokens for generation")
    parser.add_argument("--delay", type=int, default=0,
                        help="Seconds between runs (for rate limiting)")
    parser.add_argument("--pdf", default=str(DEFAULT_PDF),
                        help="Path to regulations PDF")

    # Judge options
    parser.add_argument("--skip-existing", action="store_true", default=True,
                        help="Skip already-judged ideas (default: on)")
    parser.add_argument("--no-skip-existing", dest="skip_existing",
                        action="store_false")
    parser.add_argument("--save-logs", action="store_true",
                        help="Save full judge input/output logs")

    # Embed options
    parser.add_argument("--threshold", type=float, default=0.0,
                        help="Minimum cosine similarity threshold")
    parser.add_argument("--top-k", type=int, default=3,
                        help="Top-k shortlisting per idea/innovation")
    parser.add_argument("--heatmap", action="store_true",
                        help="Generate similarity heatmap")

    # Reference data
    parser.add_argument("--reference", default=str(DEFAULT_REFERENCE),
                        help="Path to real_innovations.json")

    # Dry run
    parser.add_argument("--dry-run", action="store_true",
                        help="Print what would be run without executing")

    args = parser.parse_args()

    # Parse stages
    if args.stage == "all":
        stages = STAGE_ORDER
    else:
        stages = [s.strip() for s in args.stage.split(",")]
        for s in stages:
            if s not in STAGE_ORDER:
                parser.error(f"Unknown stage: '{s}'. Choose from: {', '.join(STAGE_ORDER)}")

    # Determine mode: general vs by-component
    is_component = args.component or args.all_components
    mode = "by-component" if is_component else "general"
    paths = compute_paths(args.model, mode)

    # Print plan
    model_name = sanitize_model_name(args.model)
    print(f"\n{'='*60}")
    print(f"  F1 AI Scientist — Pipeline")
    print(f"{'='*60}")
    print(f"  Model:      {args.api}/{args.model}")
    print(f"  Runs:       {args.runs}")
    if args.component:
        print(f"  Component:  {args.component}")
    elif args.all_components:
        print(f"  Components: all 9 areas → by-component/")
    else:
        print(f"  Component:  general (full car)")
    if args.reasoning:
        print(f"  Reasoning:  enabled")
    print(f"  Output:     {paths['base']}")
    print()
    print(f"  Stages:")
    for i, stage in enumerate(stages, 1):
        print(f"    {i}. {stage:<12} {STAGE_DESCRIPTIONS[stage]}")
    print(f"{'='*60}")

    if args.dry_run:
        print(f"\n  DRY RUN — no actions taken.\n")
        print(f"  Output directories:")
        for key in ["raw", "embeddings", "novelty", "judge", "reports"]:
            print(f"    {paths[key]}")
        print()
        print(f"  File naming:")
        if args.all_components:
            print(f"    {model_name}_floor_1.json, {model_name}_cooling_2.json, ...")
            print(f"    All component files combined for embed/novelty/judge stages")
        elif args.component:
            print(f"    {model_name}_{args.component}_1.json, ...")
        else:
            print(f"    {model_name}_general_1.json, {model_name}_general_2.json, ...")
        return

    # Create all directories upfront
    for key in ["raw", "judge", "embeddings", "novelty", "reports"]:
        paths[key].mkdir(parents=True, exist_ok=True)

    # Run stages
    total_start = time.time()
    completed = []

    for i, stage in enumerate(stages):
        print(f"\n{'='*60}")
        print(f"  STAGE {i+1}/{len(stages)}: {stage.upper()}")
        print(f"  {STAGE_DESCRIPTIONS[stage]}")
        print(f"{'='*60}")

        # Check prerequisites
        if stage != "generate" and not check_prerequisites(stage, paths):
            log(f"Stopping — prerequisites not met for '{stage}'", "error")
            if completed:
                print(f"  Completed so far: {', '.join(completed)}")
            sys.exit(1)

        stage_start = time.time()
        success = STAGE_FUNCS[stage](args, paths)
        elapsed = time.time() - stage_start

        if not success:
            log(f"Stage '{stage}' failed after {int(elapsed)}s. Stopping.", "error")
            if completed:
                print(f"  Completed so far: {', '.join(completed)}")
            sys.exit(1)

        elapsed_min = int(elapsed // 60)
        elapsed_sec = int(elapsed % 60)
        log(f"Stage '{stage}' done ({elapsed_min}m {elapsed_sec}s)", "done")
        completed.append(stage)

    total_elapsed = time.time() - total_start
    total_min = int(total_elapsed // 60)
    total_sec = int(total_elapsed % 60)

    print(f"\n{'='*60}")
    print(f"  Pipeline complete ({total_min}m {total_sec}s)")
    print(f"  Stages: {' -> '.join(completed)}")
    print(f"  Output: {paths['base']}")
    print(f"{'='*60}\n")


if __name__ == "__main__":
    main()
