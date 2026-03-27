"""Run the pipeline sequentially for multiple models.

Designed for overnight/unattended runs. Each model runs to completion
before the next starts, avoiding rate limit collisions.

Usage:
    # Default: o3, gemini-3.1-pro-preview, gemini-2.5-flash
    # 3 general runs + 1 all-components run per model (+ gpt-5.2 components only)
    uv run python scripts/run_batch.py

    # Custom models, general only
    uv run python scripts/run_batch.py --models o3:openai --general-only

    # Components only
    uv run python scripts/run_batch.py --components-only

    # Specific stages only
    uv run python scripts/run_batch.py --stage generate

    # Dry run
    uv run python scripts/run_batch.py --dry-run
"""

import argparse
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

SCRIPTS_DIR = Path(__file__).parent

DEFAULT_MODELS = [
    ("o3", "openai"),
    ("gemini-3.1-pro-preview", "gemini"),
    ("gemini-3-flash-preview", "gemini"),
]

# Models that only need component runs (general already done)
# Ordered first so we can evaluate component value before running Gemini components
COMPONENTS_ONLY_MODELS = [
    ("gpt-5.2", "openai"),
]


def parse_model_spec(spec: str) -> tuple[str, str]:
    """Parse 'model:api' spec. Default api is openai."""
    if ":" in spec:
        model, api = spec.rsplit(":", 1)
        return model, api
    return spec, "openai"


def log(msg: str):
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{ts}] {msg}")


def run_pipeline(model: str, api: str, runs: int, stage: str,
                 all_components: bool = False, reasoning: bool = False,
                 use_text: bool = False, max_tokens: int | None = None,
                 delay: int = 0, dry_run: bool = False) -> str:
    """Run a single pipeline invocation. Returns status string."""
    cmd = [
        sys.executable, str(SCRIPTS_DIR / "run_pipeline.py"),
        "--model", model,
        "--api", api,
        "--runs", str(runs),
        "--stage", stage,
    ]
    if all_components:
        cmd.append("--all-components")
    if reasoning:
        cmd.append("--reasoning")
    if use_text:
        cmd.append("--use-text")
    if max_tokens:
        cmd += ["--max-tokens", str(max_tokens)]
    if delay:
        cmd += ["--delay", str(delay)]

    if dry_run:
        print(f"  {' '.join(cmd)}\n")
        return "DRY_RUN"

    start = time.time()
    result = subprocess.run(cmd, cwd=str(SCRIPTS_DIR.parent))
    elapsed = time.time() - start
    elapsed_min = int(elapsed // 60)
    elapsed_sec = int(elapsed % 60)

    if result.returncode == 0:
        log(f"  Completed ({elapsed_min}m {elapsed_sec}s)")
        return "OK"
    else:
        log(f"  FAILED (exit {result.returncode}, {elapsed_min}m {elapsed_sec}s)")
        return f"FAILED (exit {result.returncode})"


def main():
    parser = argparse.ArgumentParser(
        description="Run the pipeline sequentially for multiple models (overnight batch).",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
examples:
  # Default batch
  %(prog)s

  # Custom models
  %(prog)s --models o3:openai gemini-3.1-pro-preview:gemini

  # General runs only (skip components)
  %(prog)s --general-only

  # Component runs only (skip general)
  %(prog)s --components-only

  # Just generation stage
  %(prog)s --stage generate
        """,
    )
    parser.add_argument("--models", nargs="+", default=None,
                        help="Models as 'model:api' (overrides defaults, runs both general + components)")
    parser.add_argument("--general-runs", type=int, default=3, help="General runs per model (default: 3)")
    parser.add_argument("--component-runs", type=int, default=1, help="Component runs per model (default: 1)")
    parser.add_argument("--stage", default="all", help="Stages to run (default: all)")
    parser.add_argument("--general-only", action="store_true", help="Skip component runs")
    parser.add_argument("--components-only", action="store_true", help="Skip general runs")
    parser.add_argument("--reasoning", action="store_true", help="Enable reasoning mode")
    parser.add_argument("--delay", type=int, default=5, help="Seconds between jobs (default: 5)")
    parser.add_argument("--run-delay", type=int, default=0, help="Seconds between runs within a job (passed to run_pipeline)")
    parser.add_argument("--use-text", action="store_true", help="Send regs as text instead of PDF")
    parser.add_argument("--max-tokens", type=int, default=None, help="Max output tokens")
    parser.add_argument("--dry-run", action="store_true", help="Print commands without executing")
    args = parser.parse_args()

    # Build job list: (model, api, mode_label, runs, all_components)
    jobs = []

    if args.models:
        models = [parse_model_spec(m) for m in args.models]
        for model, api in models:
            if not args.components_only:
                jobs.append((model, api, "general", args.general_runs, False))
            if not args.general_only:
                jobs.append((model, api, "all-components", args.component_runs, True))
    else:
        # Default order: components-only models first (evaluate component value early),
        # then general runs for full models, then their component runs last.
        for model, api in COMPONENTS_ONLY_MODELS:
            if not args.general_only:
                jobs.append((model, api, "all-components", args.component_runs, True))
        for model, api in DEFAULT_MODELS:
            if not args.components_only:
                jobs.append((model, api, "general", args.general_runs, False))
        for model, api in DEFAULT_MODELS:
            if not args.general_only:
                jobs.append((model, api, "all-components", args.component_runs, True))

    print(f"\n{'='*60}")
    print(f"  F1 AI Scientist — Batch Run")
    print(f"{'='*60}")
    print(f"  Jobs: {len(jobs)}")
    for model, api, mode, runs, _ in jobs:
        print(f"    - {api}/{model} [{mode}, {runs} run{'s' if runs > 1 else ''}]")
    print(f"  Stages: {args.stage}")
    print(f"{'='*60}\n")

    if args.dry_run:
        print("DRY RUN — commands that would be executed:\n")

    results = []
    total_start = time.time()

    for i, (model, api, mode, runs, all_comp) in enumerate(jobs):
        label = f"{api}/{model} ({mode})"
        log(f"[{i+1}/{len(jobs)}] Starting {label}")

        status = run_pipeline(
            model=model, api=api, runs=runs, stage=args.stage,
            all_components=all_comp, reasoning=args.reasoning,
            use_text=args.use_text, max_tokens=args.max_tokens,
            delay=args.run_delay, dry_run=args.dry_run,
        )
        results.append((label, status))

        # Delay between jobs
        if i < len(jobs) - 1 and args.delay > 0 and not args.dry_run:
            log(f"Waiting {args.delay}s before next job...")
            time.sleep(args.delay)

    total_elapsed = time.time() - total_start
    total_min = int(total_elapsed // 60)
    total_sec = int(total_elapsed % 60)

    print(f"\n{'='*60}")
    print(f"  Batch complete ({total_min}m {total_sec}s)")
    print(f"{'='*60}")
    for label, status in results:
        marker = "OK" if status in ("OK", "DRY_RUN") else "!!"
        print(f"  {marker}  {label}: {status}")
    print(f"{'='*60}\n")

    if any(s not in ("OK", "DRY_RUN") for _, s in results):
        sys.exit(1)


if __name__ == "__main__":
    main()
