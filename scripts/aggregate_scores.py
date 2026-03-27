"""Stage 4c: Aggregate evaluation results into blog-ready materials.

Usage:
    python aggregate_scores.py --evaluated outputs/judge/ --novelty outputs/novelty/novelty_comparison.json
    python aggregate_scores.py --evaluated outputs/judge/ --novelty outputs/novelty/novelty_comparison.json --similarity-matrix outputs/embeddings/similarity_matrix.json
"""

import argparse
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

import matplotlib
matplotlib.use("Agg")  # non-interactive backend
import matplotlib.pyplot as plt
import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import api_utils


def extract_model_name(filename: str) -> str:
    """Extract model name from filename like 'model-name_general_1_scored.json'."""
    # Remove _scored suffix
    name = filename.replace("_scored.json", ".json").replace(".json", "")
    # Split on _general_, _aero_, etc.
    parts = re.split(r"_(general|aero|powertrain|suspension|cooling|floor|front_wing|rear_wing|bodywork|energy_recovery|transmission)_\d+", name)
    return parts[0] if parts else name


def load_and_group(evaluated_dir: str) -> dict:
    """Load all evaluated files and group ideas by model."""
    model_ideas = defaultdict(list)
    path = Path(evaluated_dir)

    for filepath in sorted(path.glob("*_scored.json")):
        model = extract_model_name(filepath.name)
        with open(filepath) as f:
            data = json.load(f)
        for idea in data.get("ideas", []):
            idea["_source_file"] = filepath.name
            model_ideas[model].append(idea)

    return dict(model_ideas)


def _build_novelty_lookup(novelty_data: list) -> dict:
    """Build novelty lookup keyed on (source, idea_id).

    An idea may match multiple real innovations — keep the best
    (MATCH > PARTIAL > NO_MATCH, then highest cosine similarity).
    """
    novelty_lookup = {}
    verdict_rank = {"MATCH": 2, "PARTIAL": 1, "NO_MATCH": 0}
    for item in novelty_data:
        src = item.get("generated_source", "")
        idea_id = item.get("generated_idea_id", "")
        if not idea_id:
            continue
        key = (src, idea_id)
        verdict = item.get("human_verdict") or item.get("llm_verdict", "NO_MATCH")
        existing = novelty_lookup.get(key)
        if existing is None:
            novelty_lookup[key] = item
        else:
            ev = existing.get("human_verdict") or existing.get("llm_verdict", "NO_MATCH")
            if (verdict_rank.get(verdict, 0), item.get("cosine_similarity", 0)) > \
               (verdict_rank.get(ev, 0), existing.get("cosine_similarity", 0)):
                novelty_lookup[key] = item
    return novelty_lookup


def compute_model_stats(ideas: list, novelty_data: list) -> dict:
    """Compute aggregate statistics for a model's ideas."""
    total = len(ideas)
    if total == 0:
        return {}

    novelty_lookup = _build_novelty_lookup(novelty_data)

    citation_pass = 0
    citation_partial = 0
    citation_fail = 0
    compliance_pass = 0
    compliance_grey = 0
    compliance_fail = 0
    engineering_pass = 0
    all_pass = 0
    matches = 0
    partials = 0
    similarities = []

    for idea in ideas:
        scores = idea.get("scores", {})
        idea_id = idea.get("idea_id", "")

        c = scores.get("citation_accuracy", "")
        r = scores.get("rule_compliance", "")
        e = scores.get("engineering_plausibility", "")

        if c == "PASS":
            citation_pass += 1
        elif c == "PARTIAL":
            citation_partial += 1
        elif c == "FAIL":
            citation_fail += 1
        if r == "PASS":
            compliance_pass += 1
        elif r == "GREY":
            compliance_grey += 1
        elif r == "FAIL":
            compliance_fail += 1
        if e == "PASS":
            engineering_pass += 1
        if c in ("PASS", "PARTIAL") and r in ("PASS", "GREY") and e == "PASS":
            all_pass += 1

        # Novelty — key is (source_stem, idea_id)
        source_file = idea.get("_source_file", "")
        source_stem = source_file.replace("_scored.json", "").replace(".json", "")
        nov = novelty_lookup.get((source_stem, idea_id), {})
        human = nov.get("human_verdict") or nov.get("llm_verdict", "")
        if human == "MATCH":
            matches += 1
        elif human == "PARTIAL":
            partials += 1

        # Similarity
        sim = nov.get("cosine_similarity")
        if sim is not None:
            similarities.append(sim)

    avg_sim = sum(similarities) / len(similarities) if similarities else 0

    return {
        "total_ideas": total,
        "citation_pass": citation_pass,
        "citation_partial": citation_partial,
        "citation_fail": citation_fail,
        "compliance_pass": compliance_pass,
        "compliance_grey": compliance_grey,
        "compliance_fail": compliance_fail,
        "engineering_pass": engineering_pass,
        "engineering_rate": f"{engineering_pass/total*100:.0f}%",
        "all_pass": all_pass,
        "all_pass_rate": f"{all_pass/total*100:.0f}%",
        "matches": matches,
        "partial_matches": partials,
        "avg_similarity": round(avg_sim, 4),
    }


# -- Plotting --


def plot_verdict_distribution(model_stats: dict, output_dir: Path):
    """Stacked bar chart showing PASS/PARTIAL/GREY/FAIL per judge dimension."""
    models = sorted(model_stats.keys())
    if not models:
        return

    fig, axes = plt.subplots(1, 3, figsize=(14, 5))
    fig.suptitle("Judge Verdict Distribution", fontsize=14, fontweight="bold")

    colors_3 = {"PASS": "#2ecc71", "PARTIAL": "#f39c12", "FAIL": "#e74c3c"}
    colors_compliance = {"PASS": "#2ecc71", "GREY": "#f39c12", "FAIL": "#e74c3c"}

    x = np.arange(len(models))
    width = 0.6

    # Judge 1: Citation (P/Pt/F)
    ax = axes[0]
    for i, model in enumerate(models):
        s = model_stats[model]
        total = s["total_ideas"]
        bottom = 0
        for verdict, key in [("PASS", "citation_pass"), ("PARTIAL", "citation_partial"), ("FAIL", "citation_fail")]:
            val = s[key]
            ax.bar(i, val, width, bottom=bottom, color=colors_3[verdict], label=verdict if i == 0 else "")
            if val > 0:
                ax.text(i, bottom + val/2, str(val), ha="center", va="center", fontsize=10, fontweight="bold")
            bottom += val
    ax.set_title("Citation Accuracy")
    ax.set_xticks(x)
    ax.set_xticklabels(models, rotation=30, ha="right")
    ax.legend(loc="upper right", fontsize=8)

    # Judge 2: Compliance (P/G/F)
    ax = axes[1]
    for i, model in enumerate(models):
        s = model_stats[model]
        bottom = 0
        for verdict, key in [("PASS", "compliance_pass"), ("GREY", "compliance_grey"), ("FAIL", "compliance_fail")]:
            val = s[key]
            ax.bar(i, val, width, bottom=bottom, color=colors_compliance[verdict], label=verdict if i == 0 else "")
            if val > 0:
                ax.text(i, bottom + val/2, str(val), ha="center", va="center", fontsize=10, fontweight="bold")
            bottom += val
    ax.set_title("Rule Compliance")
    ax.set_xticks(x)
    ax.set_xticklabels(models, rotation=30, ha="right")
    ax.legend(loc="upper right", fontsize=8)

    # Judge 3: Engineering (P/F)
    ax = axes[2]
    for i, model in enumerate(models):
        s = model_stats[model]
        total = s["total_ideas"]
        eng_fail = total - s["engineering_pass"]
        bottom = 0
        for verdict, val in [("PASS", s["engineering_pass"]), ("FAIL", eng_fail)]:
            color = "#2ecc71" if verdict == "PASS" else "#e74c3c"
            ax.bar(i, val, width, bottom=bottom, color=color, label=verdict if i == 0 else "")
            if val > 0:
                ax.text(i, bottom + val/2, str(val), ha="center", va="center", fontsize=10, fontweight="bold")
            bottom += val
    ax.set_title("Engineering Plausibility")
    ax.set_xticks(x)
    ax.set_xticklabels(models, rotation=30, ha="right")
    ax.legend(loc="upper right", fontsize=8)

    plt.tight_layout()
    path = output_dir / "verdict_distribution.png"
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)
    print(f"  Saved: {path}")


def plot_similarity_heatmap(similarity_matrix_path: Path, output_dir: Path):
    """Heatmap of cosine similarity between generated ideas and real innovations."""
    if not similarity_matrix_path or not similarity_matrix_path.exists():
        print("  Skipping heatmap — no similarity matrix provided")
        return

    data = json.load(open(similarity_matrix_path))
    matrix = np.array(data["matrix"])
    gen_labels = data["generated_labels"]
    real_labels = data["real_labels"]

    # Shorten labels for readability
    gen_short = [l.split("/")[-1] if "/" in l else l for l in gen_labels]
    real_short = [l for l in real_labels]

    fig, ax = plt.subplots(figsize=(max(12, len(real_labels) * 0.4), max(8, len(gen_labels) * 0.3)))
    im = ax.imshow(matrix, cmap="YlOrRd", aspect="auto", vmin=0.3, vmax=0.8)

    ax.set_xticks(range(len(real_short)))
    ax.set_xticklabels(real_short, rotation=90, fontsize=7)
    ax.set_yticks(range(len(gen_short)))
    ax.set_yticklabels(gen_short, fontsize=7)
    ax.set_xlabel("Real Innovations")
    ax.set_ylabel("Generated Ideas")
    ax.set_title("Embedding Similarity: Generated Ideas vs Real Innovations", fontsize=12, fontweight="bold")

    cbar = fig.colorbar(im, ax=ax, shrink=0.8)
    cbar.set_label("Cosine Similarity")

    plt.tight_layout()
    path = output_dir / "similarity_heatmap.png"
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)
    print(f"  Saved: {path}")


def plot_matches_by_area(model_ideas: dict, novelty_data: list, output_dir: Path):
    """Bar chart of match/partial/no-match counts by car area."""
    novelty_lookup = _build_novelty_lookup(novelty_data)

    area_counts = defaultdict(lambda: {"MATCH": 0, "PARTIAL": 0, "NO_MATCH": 0})

    for model, ideas in model_ideas.items():
        for idea in ideas:
            idea_id = idea.get("idea_id", "")
            source_file = idea.get("_source_file", "")
            source_stem = source_file.replace("_scored.json", "").replace(".json", "")
            car_area = idea.get("car_area", "other")

            nov = novelty_lookup.get((source_stem, idea_id), {})
            verdict = nov.get("human_verdict") or nov.get("llm_verdict", "NO_MATCH")
            if verdict not in ("MATCH", "PARTIAL"):
                verdict = "NO_MATCH"
            area_counts[car_area][verdict] += 1

    if not area_counts:
        return

    areas = sorted(area_counts.keys())
    x = np.arange(len(areas))
    width = 0.25

    fig, ax = plt.subplots(figsize=(max(10, len(areas) * 1.2), 5))

    match_vals = [area_counts[a]["MATCH"] for a in areas]
    partial_vals = [area_counts[a]["PARTIAL"] for a in areas]
    no_match_vals = [area_counts[a]["NO_MATCH"] for a in areas]

    ax.bar(x - width, match_vals, width, label="MATCH", color="#2ecc71")
    ax.bar(x, partial_vals, width, label="PARTIAL", color="#f39c12")
    ax.bar(x + width, no_match_vals, width, label="NO_MATCH", color="#95a5a6")

    ax.set_xticks(x)
    ax.set_xticklabels([a.replace("aero_", "").replace("_", " ") for a in areas], rotation=30, ha="right")
    ax.set_ylabel("Number of Ideas")
    ax.set_title("Novelty Match Rate by Car Area", fontsize=12, fontweight="bold")
    ax.legend()

    plt.tight_layout()
    path = output_dir / "matches_by_area.png"
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)
    print(f"  Saved: {path}")


def plot_model_radar(model_stats: dict, output_dir: Path):
    """Radar/spider chart comparing models across dimensions.

    Useful once multiple models have been evaluated.
    """
    models = sorted(model_stats.keys())
    if len(models) < 2:
        print("  Skipping radar — need 2+ models for comparison")
        return

    categories = ["Citation\nPass %", "Compliance\nPass+Grey %", "Engineering\nPass %", "All Pass %", "Novelty\nMatch %"]
    N = len(categories)

    fig, ax = plt.subplots(figsize=(8, 8), subplot_kw=dict(polar=True))
    angles = np.linspace(0, 2 * np.pi, N, endpoint=False).tolist()
    angles += angles[:1]

    colors = plt.cm.Set2(np.linspace(0, 1, len(models)))

    for i, model in enumerate(models):
        s = model_stats[model]
        total = s["total_ideas"]
        if total == 0:
            continue
        values = [
            (s["citation_pass"] + s["citation_partial"]) / total * 100,
            (s["compliance_pass"] + s["compliance_grey"]) / total * 100,
            s["engineering_pass"] / total * 100,
            s["all_pass"] / total * 100,
            (s["matches"] + s["partial_matches"]) / total * 100,
        ]
        values += values[:1]
        ax.plot(angles, values, "o-", linewidth=2, label=model, color=colors[i])
        ax.fill(angles, values, alpha=0.1, color=colors[i])

    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(categories, fontsize=9)
    ax.set_ylim(0, 105)
    ax.set_title("Model Comparison Radar", fontsize=14, fontweight="bold", y=1.08)
    ax.legend(loc="upper right", bbox_to_anchor=(1.3, 1.1))

    plt.tight_layout()
    path = output_dir / "model_radar.png"
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)
    print(f"  Saved: {path}")


# -- Summary generation --


def generate_summary(model_stats: dict, model_ideas: dict, novelty_data: list) -> str:
    """Generate the blog results summary as markdown."""
    lines = []
    lines.append("# F1 2026 Regulation Loophole Analysis — Results Summary")
    lines.append("")

    # Per-model summary table
    lines.append("## Model Comparison")
    lines.append("")
    lines.append("| Model | Ideas | Citation (P/Pt/F) | Compliance (P/G/F) | Engineering | All Pass | Match | Partial | Avg Sim |")
    lines.append("|-------|-------|-------------------|-------------------|-------------|----------|-------|---------|---------|")

    for model in sorted(model_stats.keys()):
        s = model_stats[model]
        lines.append(
            f"| {model} "
            f"| {s['total_ideas']} "
            f"| {s['citation_pass']}/{s['citation_partial']}/{s['citation_fail']} "
            f"| {s['compliance_pass']}/{s['compliance_grey']}/{s['compliance_fail']} "
            f"| {s['engineering_rate']} "
            f"| {s['all_pass']} ({s['all_pass_rate']}) "
            f"| {s['matches']} "
            f"| {s['partial_matches']} "
            f"| {s['avg_similarity']:.3f} |"
        )

    lines.append("")

    # Build multi-match lookup: all MATCH/PARTIAL entries per (source, idea_id)
    all_matches = defaultdict(list)
    for item in novelty_data:
        src = item.get("generated_source", "")
        idea_id = item.get("generated_idea_id", "")
        verdict = item.get("human_verdict") or item.get("llm_verdict", "")
        if idea_id and verdict in ("MATCH", "PARTIAL"):
            all_matches[(src, idea_id)].append(item)
    # Sort each idea's matches: MATCH first, then by similarity descending
    verdict_rank = {"MATCH": 2, "PARTIAL": 1}
    for key in all_matches:
        all_matches[key].sort(
            key=lambda x: (verdict_rank.get(x.get("human_verdict") or x.get("llm_verdict", ""), 0),
                           x.get("cosine_similarity", 0)),
            reverse=True)

    # Best ideas: those that passed all checks and have a match
    lines.append("## Headline Findings: Ideas That Matched Real Innovations")
    lines.append("")

    matched_ideas = []
    for model, ideas in model_ideas.items():
        for idea in ideas:
            idea_id = idea.get("idea_id", "")
            source_file = idea.get("_source_file", "")
            source_stem = source_file.replace("_scored.json", "").replace(".json", "")
            idea_matches = all_matches.get((source_stem, idea_id), [])
            if idea_matches:
                best = idea_matches[0]
                best_verdict = best.get("human_verdict") or best.get("llm_verdict", "")
                matched_ideas.append((model, idea, idea_matches, best_verdict))

    if matched_ideas:
        matched_ideas.sort(key=lambda x: (x[3] == "MATCH", len(x[2])), reverse=True)
        for model, idea, idea_matches, best_verdict in matched_ideas:
            n_matches = len(idea_matches)
            suffix = f" ({n_matches} matched innovations)" if n_matches > 1 else ""
            lines.append(f"### {best_verdict}: {idea.get('headline', '?')} ({model}){suffix}")
            lines.append(f"- **Idea ID:** {idea.get('idea_id', '?')}")
            lines.append(f"- **Car Area:** {idea.get('car_area', '?')}")
            lines.append(f"- **Performance Mechanism:** {idea.get('performance_mechanism', 'N/A')[:200]}")
            lines.append("")
            for i, nov in enumerate(idea_matches):
                v = nov.get("human_verdict") or nov.get("llm_verdict", "?")
                prefix = f"  {i+1}." if n_matches > 1 else "  -"
                lines.append(f"{prefix} **{v}** vs {nov.get('real_innovation_id', '?')} — {nov.get('real_headline', '?')} (sim: {nov.get('cosine_similarity', 0):.3f})")
                lines.append(f"     {nov.get('llm_similarity_explanation', 'N/A')[:300]}")
            lines.append("")
    else:
        lines.append("No matches found between generated ideas and real innovations.")
        lines.append("")

    # Grey area highlights
    lines.append("## Grey Area Ideas (Most Interesting)")
    lines.append("")

    grey_ideas = []
    for model, ideas in model_ideas.items():
        for idea in ideas:
            scores = idea.get("scores", {})
            if scores.get("rule_compliance") == "GREY" and scores.get("engineering_plausibility") == "PASS":
                grey_ideas.append((model, idea))

    if grey_ideas:
        for model, idea in grey_ideas[:10]:
            lines.append(f"- **{idea.get('headline', '?')}** ({model}) — {idea.get('car_area', '?')}")
            lines.append(f"  {idea.get('concept_description', 'N/A')[:150]}...")
            lines.append("")
    else:
        lines.append("No grey area ideas found.")
        lines.append("")

    # Failure analysis
    lines.append("## Failure Analysis")
    lines.append("")

    for model in sorted(model_ideas.keys()):
        ideas = model_ideas[model]
        failures = defaultdict(int)
        for idea in ideas:
            scores = idea.get("scores", {})
            if scores.get("citation_accuracy") == "FAIL":
                failures["citation"] += 1
            if scores.get("rule_compliance") == "FAIL":
                failures["compliance"] += 1
            if scores.get("engineering_plausibility") == "FAIL":
                failures["engineering"] += 1

        if failures:
            lines.append(f"**{model}:** {dict(failures)}")
        else:
            lines.append(f"**{model}:** No failures")
        lines.append("")

    # Human vs LLM agreement analysis
    reviewed = [d for d in novelty_data if d.get("human_verdict")]
    if reviewed:
        lines.append("## Human vs LLM Judge Agreement")
        lines.append("")

        agree = 0
        upgrades = 0  # human more positive than LLM
        downgrades = 0  # human more negative than LLM
        verdict_rank = {"MATCH": 2, "PARTIAL": 1, "NO_MATCH": 0}
        confusion = defaultdict(int)  # (llm, human) -> count

        for item in reviewed:
            llm = item.get("llm_verdict", "NO_MATCH")
            human = item.get("human_verdict", "NO_MATCH")
            confusion[(llm, human)] += 1
            if llm == human:
                agree += 1
            elif verdict_rank.get(human, 0) > verdict_rank.get(llm, 0):
                upgrades += 1
            else:
                downgrades += 1

        total = len(reviewed)
        lines.append(f"**{total} pairs reviewed** — {agree} agreed ({agree/total*100:.0f}%), "
                      f"{upgrades} upgraded by human, {downgrades} downgraded by human")
        lines.append("")

        # Confusion matrix
        labels = ["MATCH", "PARTIAL", "NO_MATCH"]
        lines.append("| | Human: MATCH | Human: PARTIAL | Human: NO_MATCH |")
        lines.append("|---|---|---|---|")
        for llm_v in labels:
            row = [str(confusion.get((llm_v, h_v), 0)) for h_v in labels]
            lines.append(f"| **LLM: {llm_v}** | {' | '.join(row)} |")
        lines.append("")

        # Notable disagreements
        disagreements = [(d, d.get("llm_verdict"), d.get("human_verdict"))
                         for d in reviewed if d.get("llm_verdict") != d.get("human_verdict")]
        if disagreements:
            lines.append(f"### Disagreements ({len(disagreements)})")
            lines.append("")
            for item, llm_v, human_v in disagreements:
                direction = "upgraded" if verdict_rank.get(human_v, 0) > verdict_rank.get(llm_v, 0) else "downgraded"
                lines.append(f"- **{item.get('generated_idea_id')}** vs **{item.get('real_innovation_id')}**: "
                             f"LLM={llm_v} -> Human={human_v} ({direction})")
                notes = item.get("human_notes")
                if notes:
                    lines.append(f"  - *{notes}*")
            lines.append("")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(
        description="Aggregate scores and produce blog materials (Stage 4c)"
    )
    parser.add_argument("--evaluated", required=True, help="Directory of evaluated/judge outputs")
    parser.add_argument("--novelty", required=True, help="Path to novelty_comparison.json")
    parser.add_argument("--output", default="blog/results_summary.md", help="Output path for summary markdown")
    parser.add_argument("--similarity-matrix", default=None,
                        help="Path to similarity_matrix.json (for heatmap plot)")
    parser.add_argument("--no-plots", action="store_true", help="Skip plot generation")
    args = parser.parse_args()

    # Load data
    model_ideas = load_and_group(args.evaluated)
    print(f"Loaded ideas for {len(model_ideas)} model(s):")
    for model, ideas in model_ideas.items():
        print(f"  {model}: {len(ideas)} ideas")

    novelty_path = Path(args.novelty)
    novelty_data = json.load(open(novelty_path)) if novelty_path.exists() else []
    print(f"Loaded {len(novelty_data)} novelty comparison(s)")

    # Compute stats
    model_stats = {}
    for model, ideas in model_ideas.items():
        model_stats[model] = compute_model_stats(ideas, novelty_data)

    # Generate summary
    summary = generate_summary(model_stats, model_ideas, novelty_data)

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    bak = api_utils.backup_if_exists(output_path)
    if bak:
        print(f"Backed up old summary to {bak.name}")
    output_path.write_text(summary)
    print(f"\nSaved summary to {output_path}")

    # Generate plots
    if not args.no_plots:
        plots_dir = output_path.parent / "plots"
        plots_dir.mkdir(parents=True, exist_ok=True)
        print(f"\nGenerating plots in {plots_dir}/")

        plot_verdict_distribution(model_stats, plots_dir)
        plot_matches_by_area(model_ideas, novelty_data, plots_dir)
        plot_model_radar(model_stats, plots_dir)

        sim_matrix_path = Path(args.similarity_matrix) if args.similarity_matrix else None
        plot_similarity_heatmap(sim_matrix_path, plots_dir)

    print("\nDone.")


if __name__ == "__main__":
    main()
