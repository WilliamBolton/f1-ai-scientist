"""Cross-model comparison report.

Aggregates results across all models and modes (general / by-component)
into a single markdown report with tables and key findings.

Usage:
    uv run python scripts/cross_model_compare.py
    uv run python scripts/cross_model_compare.py --output blog/cross_model_report.md
"""

import argparse
import json
import os
from pathlib import Path

PROJECT_ROOT = Path(__file__).parent.parent
MODELS_DIR = PROJECT_ROOT / "outputs" / "models"
REFERENCE_PATH = PROJECT_ROOT / "reference" / "real_innovations.json"


def load_model_stats(model: str, mode: str) -> dict | None:
    """Load stats for a model/mode combination."""
    base = MODELS_DIR / model / mode
    raw_dir = base / "raw"
    judge_dir = base / "judge"
    nov_path = base / "novelty" / "novelty_comparison.json"

    if not raw_dir.is_dir():
        return None

    # Count ideas from raw
    total_ideas = 0
    raw_files = 0
    for f in sorted(raw_dir.iterdir()):
        if f.suffix == ".json" and not f.name.endswith("_meta.json"):
            raw_files += 1
            data = json.loads(f.read_text())
            total_ideas += len(data.get("ideas", []))

    if total_ideas == 0:
        return None

    # Judge verdicts
    citation = {"PASS": 0, "PARTIAL": 0, "FAIL": 0}
    compliance = {"PASS": 0, "GREY": 0, "FAIL": 0}
    engineering = {"PASS": 0, "FAIL": 0}
    all_pass = 0
    grey_eng_pass = 0

    if judge_dir.is_dir():
        for f in judge_dir.iterdir():
            if f.name.endswith("_scored.json"):
                data = json.loads(f.read_text())
                for idea in data.get("ideas", []):
                    s = idea.get("scores", {})
                    c = s.get("citation_accuracy", "")
                    citation[c] = citation.get(c, 0) + 1
                    r = s.get("rule_compliance", "")
                    compliance[r] = compliance.get(r, 0) + 1
                    e = s.get("engineering_plausibility", "")
                    engineering[e] = engineering.get(e, 0) + 1
                    if c in ("PASS", "PARTIAL") and r in ("PASS", "GREY") and e == "PASS":
                        all_pass += 1
                    if r == "GREY" and e == "PASS":
                        grey_eng_pass += 1

    # Novelty
    matches = partials = 0
    unique_ideas = unique_reals = 0
    avg_sim = 0.0
    if nov_path.is_file():
        nov = json.loads(nov_path.read_text())
        m = [d for d in nov if d.get("llm_verdict") == "MATCH"]
        p = [d for d in nov if d.get("llm_verdict") == "PARTIAL"]
        matches = len(m)
        partials = len(p)
        unique_ideas = len(set(
            (d["generated_source"], d["generated_idea_id"]) for d in m + p
        ))
        unique_reals = len(set(d["real_innovation_id"] for d in m + p))
        sims = [d.get("cosine_similarity", 0) for d in nov if d.get("llm_verdict") in ("MATCH", "PARTIAL")]
        avg_sim = sum(sims) / len(sims) if sims else 0.0

    # Human review stats
    human_reviewed = 0
    human_match = human_partial = human_no = 0
    if nov_path.is_file():
        nov = json.loads(nov_path.read_text())
        for d in nov:
            hv = d.get("human_verdict")
            if hv:
                human_reviewed += 1
                if hv == "MATCH":
                    human_match += 1
                elif hv == "PARTIAL":
                    human_partial += 1
                else:
                    human_no += 1

    return {
        "model": model,
        "mode": mode,
        "raw_files": raw_files,
        "total_ideas": total_ideas,
        "citation": citation,
        "compliance": compliance,
        "engineering": engineering,
        "all_pass": all_pass,
        "all_pass_pct": all_pass / total_ideas * 100 if total_ideas else 0,
        "grey_eng_pass": grey_eng_pass,
        "matches": matches,
        "partials": partials,
        "unique_ideas": unique_ideas,
        "unique_reals": unique_reals,
        "avg_sim": avg_sim,
        "human_reviewed": human_reviewed,
        "human_match": human_match,
        "human_partial": human_partial,
        "human_no": human_no,
    }


def real_innovation_coverage(all_stats: list[dict]) -> dict:
    """Which real innovations were hit by any model, and by how many."""
    coverage = {}  # real_id -> set of (model, mode)
    for s in all_stats:
        base = MODELS_DIR / s["model"] / s["mode"]
        nov_path = base / "novelty" / "novelty_comparison.json"
        if not nov_path.is_file():
            continue
        nov = json.loads(nov_path.read_text())
        for d in nov:
            if d.get("llm_verdict") in ("MATCH", "PARTIAL"):
                rid = d["real_innovation_id"]
                if rid not in coverage:
                    coverage[rid] = set()
                coverage[rid].add((s["model"], s["mode"]))
    return coverage


def generate_report(all_stats: list[dict], total_real: int) -> str:
    lines = []
    lines.append("# Cross-Model Comparison Report")
    lines.append("")
    lines.append(f"**Real innovations in reference set:** {total_real}")
    lines.append("")

    # --- Main comparison table ---
    lines.append("## Model Comparison — General Runs")
    lines.append("")
    general = [s for s in all_stats if s["mode"] == "general"]
    lines.append("| Model | Ideas | All Pass | Citation P/Pt/F | Compliance P/G/F | Eng P/F | MATCH | PARTIAL | Real Hits |")
    lines.append("|-------|-------|----------|-----------------|------------------|---------|-------|---------|-----------|")
    for s in general:
        c = s["citation"]
        co = s["compliance"]
        e = s["engineering"]
        lines.append(
            f"| {s['model']} | {s['total_ideas']} | {s['all_pass']}/{s['total_ideas']} ({s['all_pass_pct']:.0f}%) "
            f"| {c['PASS']}/{c['PARTIAL']}/{c['FAIL']} "
            f"| {co['PASS']}/{co['GREY']}/{co['FAIL']} "
            f"| {e['PASS']}/{e['FAIL']} "
            f"| {s['matches']} | {s['partials']} | {s['unique_reals']}/{total_real} |"
        )
    lines.append("")

    # --- By-component table ---
    lines.append("## Model Comparison — By-Component Runs")
    lines.append("")
    comp = [s for s in all_stats if s["mode"] == "by-component"]
    lines.append("| Model | Ideas | All Pass | Citation P/Pt/F | Compliance P/G/F | Eng P/F | MATCH | PARTIAL | Real Hits |")
    lines.append("|-------|-------|----------|-----------------|------------------|---------|-------|---------|-----------|")
    for s in comp:
        c = s["citation"]
        co = s["compliance"]
        e = s["engineering"]
        lines.append(
            f"| {s['model']} | {s['total_ideas']} | {s['all_pass']}/{s['total_ideas']} ({s['all_pass_pct']:.0f}%) "
            f"| {c['PASS']}/{c['PARTIAL']}/{c['FAIL']} "
            f"| {co['PASS']}/{co['GREY']}/{co['FAIL']} "
            f"| {e['PASS']}/{e['FAIL']} "
            f"| {s['matches']} | {s['partials']} | {s['unique_reals']}/{total_real} |"
        )
    lines.append("")

    # --- Combined (general + component) per model ---
    lines.append("## Combined Coverage (General + By-Component)")
    lines.append("")
    model_names = sorted(set(s["model"] for s in all_stats))
    lines.append("| Model | Total Ideas | All Pass Rate | Unique Real Innovations Hit | Coverage |")
    lines.append("|-------|-------------|---------------|---------------------------|----------|")
    for model in model_names:
        model_stats = [s for s in all_stats if s["model"] == model]
        total = sum(s["total_ideas"] for s in model_stats)
        ap = sum(s["all_pass"] for s in model_stats)
        # Combined unique reals
        combined_reals = set()
        for s in model_stats:
            base = MODELS_DIR / s["model"] / s["mode"]
            nov_path = base / "novelty" / "novelty_comparison.json"
            if nov_path.is_file():
                nov = json.loads(nov_path.read_text())
                for d in nov:
                    if d.get("llm_verdict") in ("MATCH", "PARTIAL"):
                        combined_reals.add(d["real_innovation_id"])
        pct = ap / total * 100 if total else 0
        cov = len(combined_reals) / total_real * 100 if total_real else 0
        lines.append(
            f"| {model} | {total} | {ap}/{total} ({pct:.0f}%) "
            f"| {len(combined_reals)} | {cov:.0f}% |"
        )
    lines.append("")

    # --- Real innovation coverage heatmap ---
    coverage = real_innovation_coverage(all_stats)
    real_innovations = json.loads(REFERENCE_PATH.read_text())
    real_lookup = {r["innovation_id"]: r for r in real_innovations}

    lines.append("## Real Innovation Coverage")
    lines.append("")
    lines.append(f"**{len(coverage)}/{total_real}** real innovations matched by at least one model (MATCH or PARTIAL).")
    lines.append("")
    lines.append("| Innovation | Headline | Area | Models |")
    lines.append("|-----------|----------|------|--------|")
    for rid in sorted(coverage.keys()):
        r = real_lookup.get(rid, {})
        model_list = ", ".join(f"{m}({mo[0]})" for m, mo in sorted(coverage[rid]))
        lines.append(f"| {rid} | {r.get('headline', '?')} | {r.get('car_area', '?')} | {model_list} |")

    # Uncovered
    uncovered = [r for r in real_innovations if r["innovation_id"] not in coverage]
    if uncovered:
        lines.append("")
        lines.append(f"### Uncovered ({len(uncovered)} innovations no model matched)")
        lines.append("")
        lines.append("| Innovation | Headline | Area |")
        lines.append("|-----------|----------|------|")
        for r in uncovered:
            lines.append(f"| {r['innovation_id']} | {r['headline']} | {r['car_area']} |")
    lines.append("")

    # --- Grey area highlights ---
    lines.append("## Grey Area Highlights")
    lines.append("")
    lines.append("Ideas rated GREY compliance + PASS engineering — the most interesting concepts.")
    lines.append("")
    for s in all_stats:
        if s["grey_eng_pass"] == 0:
            continue
        base = MODELS_DIR / s["model"] / s["mode"]
        judge_dir = base / "judge"
        if not judge_dir.is_dir():
            continue
        for f in sorted(judge_dir.iterdir()):
            if not f.name.endswith("_scored.json"):
                continue
            data = json.loads(f.read_text())
            for idea in data.get("ideas", []):
                sc = idea.get("scores", {})
                if sc.get("rule_compliance") == "GREY" and sc.get("engineering_plausibility") == "PASS":
                    lines.append(f"- **{idea.get('headline', '?')}** ({s['model']}, {s['mode']})")
                    lines.append(f"  - {idea.get('lay_summary', idea.get('concept_description', ''))[:200]}")
                    lines.append("")

    # --- Key findings ---
    lines.append("## Key Findings")
    lines.append("")

    # Best model by pass rate
    best_general = max((s for s in all_stats if s["mode"] == "general"), key=lambda s: s["all_pass_pct"], default=None)
    if best_general:
        lines.append(f"1. **Best quality (general):** {best_general['model']} — {best_general['all_pass_pct']:.0f}% all-pass rate")

    # Best coverage
    best_cov = max(all_stats, key=lambda s: s["unique_reals"], default=None)
    if best_cov:
        lines.append(f"2. **Best real innovation coverage:** {best_cov['model']} ({best_cov['mode']}) — {best_cov['unique_reals']}/{total_real} real innovations")

    # Component uplift
    for model in model_names:
        gen = next((s for s in all_stats if s["model"] == model and s["mode"] == "general"), None)
        comp_s = next((s for s in all_stats if s["model"] == model and s["mode"] == "by-component"), None)
        if gen and comp_s:
            uplift = comp_s["unique_reals"] - gen["unique_reals"]
            if uplift > 0:
                lines.append(f"3. **Component uplift ({model}):** +{uplift} real innovations ({gen['unique_reals']} -> {comp_s['unique_reals']})")
                break

    # Human review pending
    pending = sum(s["partials"] + s["matches"] for s in all_stats) - sum(s["human_reviewed"] for s in all_stats)
    if pending > 0:
        lines.append(f"4. **Human review pending:** ~{pending} MATCH/PARTIAL pairs across all models")

    lines.append("")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Cross-model comparison report")
    parser.add_argument("--output", default="outputs/cross_model_report.md",
                        help="Output path (default: outputs/cross_model_report.md)")
    args = parser.parse_args()

    # Discover models
    all_stats = []
    if MODELS_DIR.is_dir():
        for model_dir in sorted(MODELS_DIR.iterdir()):
            if not model_dir.is_dir():
                continue
            model = model_dir.name
            for mode in ["general", "by-component"]:
                stats = load_model_stats(model, mode)
                if stats:
                    all_stats.append(stats)

    if not all_stats:
        print("No model outputs found.")
        return

    # Load real innovation count
    total_real = 0
    if REFERENCE_PATH.is_file():
        total_real = len(json.loads(REFERENCE_PATH.read_text()))

    report = generate_report(all_stats, total_real)

    out_path = Path(args.output)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(report)
    print(f"Report saved to {out_path}")

    # Also print summary to terminal
    print(f"\n{'='*60}")
    print("  SUMMARY")
    print(f"{'='*60}")
    for s in all_stats:
        print(f"  {s['model']:30s} {s['mode']:15s} | {s['all_pass']:3d}/{s['total_ideas']:<3d} pass ({s['all_pass_pct']:4.0f}%) | {s['unique_reals']:2d}/{total_real} real hits")
    print(f"{'='*60}")


if __name__ == "__main__":
    main()
