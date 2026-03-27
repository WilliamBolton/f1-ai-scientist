"""Generate publication-quality novelty visualizations.

Usage:
    uv run python scripts/plot_novelty.py
    uv run python scripts/plot_novelty.py --output blog/plots/
"""

import argparse
import json
from collections import defaultdict
from pathlib import Path

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import matplotlib.colors as mcolors
import matplotlib.gridspec as gridspec
import numpy as np
import seaborn as sns

PROJECT_ROOT = Path(__file__).parent.parent
MODELS_DIR = PROJECT_ROOT / "outputs" / "models"
REFERENCE_PATH = PROJECT_ROOT / "reference" / "real_innovations.json"
SHORT_LABELS_PATH = PROJECT_ROOT / "reference" / "short_labels.json"

# Consistent model ordering and display names
MODEL_ORDER = ["o3", "gpt-5.2", "gemini-3-flash-preview", "gemini-3.1-pro-preview"]
MODEL_LABELS = {
    "o3": "o3",
    "gpt-5.2": "GPT-5.2",
    "gemini-3.1-pro-preview": "Gemini 3.1 Pro",
    "gemini-3-flash-preview": "Gemini 3 Flash",
}

# Car area display names and ordering (front-to-back of the car)
AREA_ORDER = [
    "aero_front_wing",
    "aero_bodywork",
    "cooling",
    "aero_floor",
    "aero_rear_wing",
    "suspension",
    "powertrain",
    "electronics",
]
AREA_LABELS = {
    "aero_front_wing": "Front Wing",
    "aero_bodywork": "Bodywork",
    "cooling": "Cooling",
    "aero_floor": "Floor &\nDiffuser",
    "aero_rear_wing": "Rear Wing",
    "suspension": "Suspension",
    "powertrain": "Powertrain",
    "electronics": "Electronics",
}
# Single-line versions for contexts that need them
AREA_LABELS_ONELINE = {k: v.replace("\n", " ") for k, v in AREA_LABELS.items()}

# Area background colors (subtle, for grouping)
AREA_COLORS = {
    "aero_front_wing": "#e8f4fd",
    "aero_bodywork": "#e8d5f5",   # light purple (distinct from gold partial)
    "cooling": "#dce8f5",          # steel blue (matches embedding plot)
    "aero_floor": "#fde9e0",
    "aero_rear_wing": "#f4ecf7",
    "suspension": "#f5edd6",        # light warm tan
    "powertrain": "#fce4e4",      # light pink/rose (distinct from bodywork & partial)
    "electronics": "#f2f3f4",
}

MODEL_COLORS = {
    "o3": "#e74c3c",
    "gpt-5.2": "#2980b9",
    "gemini-3.1-pro-preview": "#8e44ad",
    "gemini-3-flash-preview": "#16a085",
}


def load_all_novelty() -> dict:
    """Load novelty data for all models and modes.

    Returns {(model, mode): [comparison_dicts]}.
    """
    data = {}
    for model in MODEL_ORDER:
        for mode in ["general", "by-component"]:
            path = MODELS_DIR / model / mode / "novelty" / "novelty_comparison.json"
            if path.is_file():
                comparisons = json.loads(path.read_text())
                data[(model, mode)] = comparisons
    return data


def load_real_innovations() -> list[dict]:
    return json.loads(REFERENCE_PATH.read_text())


def _get_verdict(comparison: dict) -> str:
    """Get the best available verdict: human_verdict if present, else llm_verdict."""
    hv = comparison.get("human_verdict")
    if hv and hv != "null":
        return hv
    return comparison.get("llm_verdict", "NO_MATCH")


def best_verdict_per_model_innovation(novelty_data: dict) -> dict:
    """For each (model, real_innovation_id), find the best verdict across all modes.

    Uses human_verdict where available (all LLM-flagged pairs have been human-reviewed),
    falls back to llm_verdict otherwise.

    Returns {(model, real_id): "MATCH" | "PARTIAL" | None}.
    """
    verdict_rank = {"MATCH": 3, "PARTIAL": 2, "NO_MATCH": 1}
    best = {}

    for (model, mode), comparisons in novelty_data.items():
        for c in comparisons:
            verdict = _get_verdict(c)
            if verdict == "NO_MATCH":
                continue
            key = (model, c["real_innovation_id"])
            current = best.get(key)
            if current is None or verdict_rank.get(verdict, 0) > verdict_rank.get(current, 0):
                best[key] = verdict

    return best


def _apply_style():
    """Apply a clean, modern plot style."""
    plt.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["Helvetica Neue", "Helvetica", "Arial", "DejaVu Sans"],
        "axes.facecolor": "white",
        "figure.facecolor": "white",
        "savefig.facecolor": "white",
        "axes.grid": False,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.linewidth": 0.8,
        "axes.edgecolor": "#cccccc",
        "xtick.color": "#333333",
        "ytick.color": "#333333",
        "text.color": "#222222",
    })



def plot_coverage_heatmap(novelty_data: dict, real_innovations: list, output_dir: Path):
    """Heatmap: rows = real innovations (grouped by car_area), cols = models."""
    best = best_verdict_per_model_innovation(novelty_data)

    area_groups = defaultdict(list)
    for r in real_innovations:
        area_groups[r["car_area"]].append(r)

    ordered_innovations = []
    area_boundaries = []
    idx = 0
    for area in AREA_ORDER:
        if area not in area_groups:
            continue
        area_boundaries.append((idx, area))
        for r in sorted(area_groups[area], key=lambda x: x["innovation_id"]):
            ordered_innovations.append(r)
            idx += 1

    n_innovations = len(ordered_innovations)
    n_models = len(MODEL_ORDER)

    matrix = np.zeros((n_innovations, n_models))
    for i, r in enumerate(ordered_innovations):
        for j, model in enumerate(MODEL_ORDER):
            v = best.get((model, r["innovation_id"]))
            if v == "MATCH":
                matrix[i, j] = 2
            elif v == "PARTIAL":
                matrix[i, j] = 1

    consensus = np.sum(matrix > 0, axis=1)

    fig = plt.figure(figsize=(14, 16))
    gs = gridspec.GridSpec(1, 3, figure=fig, width_ratios=[1.5, 5, 1.2], wspace=0.02)
    ax_area = fig.add_subplot(gs[0])
    ax_main = fig.add_subplot(gs[1])
    ax_cons = fig.add_subplot(gs[2])

    cmap = mcolors.ListedColormap(["#f0f0f0", "#f39c12", "#27ae60"])
    bounds = [-0.5, 0.5, 1.5, 2.5]
    norm = mcolors.BoundaryNorm(bounds, cmap.N)

    ax_main.imshow(matrix, aspect="auto", cmap=cmap, norm=norm, interpolation="nearest")

    for i in range(n_innovations + 1):
        ax_main.axhline(i - 0.5, color="white", linewidth=0.8)
    for j in range(n_models + 1):
        ax_main.axvline(j - 0.5, color="white", linewidth=0.8)

    ax_main.set_xticks(range(n_models))
    ax_main.set_xticklabels([MODEL_LABELS[m] for m in MODEL_ORDER],
                             fontsize=11, fontweight="bold", rotation=0, ha="center")
    ax_main.xaxis.set_ticks_position("top")
    ax_main.xaxis.set_label_position("top")
    ax_main.set_yticks([])

    ax_area.set_xlim(0, 1)
    ax_area.set_ylim(n_innovations - 0.5, -0.5)
    ax_area.set_xticks([])
    ax_area.set_yticks([])
    for spine in ax_area.spines.values():
        spine.set_visible(False)

    for k, (start, area) in enumerate(area_boundaries):
        end = area_boundaries[k + 1][0] if k + 1 < len(area_boundaries) else n_innovations
        ax_area.axhspan(start - 0.5, end - 0.5, color=AREA_COLORS.get(area, "#f5f5f5"), alpha=0.6)
        ax_main.axhspan(start - 0.5, end - 0.5, color=AREA_COLORS.get(area, "#f5f5f5"), alpha=0.15, zorder=0)
        mid = (start + end - 1) / 2
        ax_area.text(0.5, mid, AREA_LABELS.get(area, area),
                     va="center", ha="center", fontsize=9, fontweight="bold", color="#444444")
        if k > 0:
            ax_main.axhline(start - 0.5, color="#999999", linewidth=1.2)
            ax_cons.axhline(start - 0.5, color="#999999", linewidth=1.2)
            ax_area.axhline(start - 0.5, color="#999999", linewidth=1.2)

    for i, r in enumerate(ordered_innovations):
        rid_short = r["innovation_id"].replace("REAL-0", "R").replace("REAL-", "R")
        ax_main.text(-0.15, i, rid_short, va="center", ha="right", fontsize=6.5, color="#888888",
                     transform=ax_main.get_yaxis_transform(), clip_on=False)

    bar_colors = []
    for c in consensus:
        if c == 0: bar_colors.append("#d5d8dc")
        elif c == 1: bar_colors.append("#85c1e9")
        elif c == 2: bar_colors.append("#5dade2")
        elif c == 3: bar_colors.append("#2e86c1")
        else: bar_colors.append("#1a5276")

    ax_cons.barh(range(n_innovations), consensus, color=bar_colors, height=0.75, edgecolor="white", linewidth=0.3)
    ax_cons.set_xlim(0, n_models + 0.8)
    ax_cons.set_yticks([])
    ax_cons.set_xticks(range(n_models + 1))
    ax_cons.xaxis.set_ticks_position("top")
    ax_cons.xaxis.set_label_position("top")
    ax_cons.set_xlabel("Models", fontsize=9, fontweight="bold")
    ax_cons.set_ylim(n_innovations - 0.5, -0.5)
    for spine in ["right", "bottom", "left"]:
        ax_cons.spines[spine].set_visible(False)

    for i, c in enumerate(consensus):
        if c > 0:
            ax_cons.text(c + 0.12, i, str(int(c)), va="center", fontsize=7, fontweight="bold", color="#555555")

    legend_elements = [
        mpatches.Patch(facecolor="#27ae60", label="MATCH", edgecolor="white"),
        mpatches.Patch(facecolor="#f39c12", label="PARTIAL", edgecolor="white"),
        mpatches.Patch(facecolor="#f0f0f0", edgecolor="#cccccc", label="No hit"),
    ]
    ax_main.legend(handles=legend_elements, loc="lower center", fontsize=9,
                   framealpha=0.95, edgecolor="#cccccc", ncol=3, bbox_to_anchor=(0.5, -0.03))

    fig.suptitle("Which Real F1 Innovations Did Each Model Find?", fontsize=16, fontweight="bold", y=0.975)
    fig.text(0.5, 0.955, "Best verdict across all runs (general + by-component)",
             ha="center", fontsize=11, color="#666666")

    out = output_dir / "coverage_heatmap.png"
    fig.savefig(out, dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(f"Saved: {out}")


def plot_radar_by_area(novelty_data: dict, real_innovations: list, output_dir: Path):
    """Radar chart: each model's hit count per car_area."""
    best = best_verdict_per_model_innovation(novelty_data)

    area_counts = defaultdict(int)
    real_area = {}
    for r in real_innovations:
        area_counts[r["car_area"]] += 1
        real_area[r["innovation_id"]] = r["car_area"]

    model_area_hits = {m: defaultdict(int) for m in MODEL_ORDER}
    for (model, rid), verdict in best.items():
        if verdict in ("MATCH", "PARTIAL"):
            area = real_area.get(rid, "other")
            model_area_hits[model][area] += 1

    areas = [a for a in AREA_ORDER if a in area_counts]
    n_areas = len(areas)
    angles = np.linspace(0, 2 * np.pi, n_areas, endpoint=False).tolist()
    angles += angles[:1]

    fig, ax = plt.subplots(figsize=(10, 10), subplot_kw=dict(polar=True))

    for model in MODEL_ORDER:
        values = [model_area_hits[model].get(a, 0) for a in areas]
        values += values[:1]
        ax.plot(angles, values, "o-", linewidth=2.5, label=MODEL_LABELS[model],
                color=MODEL_COLORS[model], markersize=7, zorder=3)
        ax.fill(angles, values, alpha=0.12, color=MODEL_COLORS[model])

    total_values = [area_counts[a] for a in areas] + [area_counts[areas[0]]]
    ax.plot(angles, total_values, "--", linewidth=1, color="#cccccc", label="Total available", zorder=1)

    ax.set_xticks(angles[:-1])
    area_labels_with_count = [f"{AREA_LABELS_ONELINE.get(a, a)}\n({area_counts[a]})" for a in areas]
    ax.set_xticklabels(area_labels_with_count, fontsize=10, fontweight="bold")

    max_val = max(area_counts[a] for a in areas)
    ax.set_ylim(0, max_val + 1)
    ticks = list(range(0, int(max_val) + 2, 2))
    ax.set_yticks(ticks)
    ax.set_yticklabels([str(t) for t in ticks], fontsize=8, color="#aaaaaa")
    ax.set_rlabel_position(30)
    ax.grid(color="#e0e0e0", linewidth=0.5)
    ax.spines["polar"].set_color("#e0e0e0")

    ax.legend(loc="upper right", bbox_to_anchor=(1.35, 1.08), fontsize=11,
              framealpha=0.95, edgecolor="#dddddd")
    ax.set_title("Innovation Coverage by Car Area", fontsize=15, fontweight="bold", pad=35)

    out = output_dir / "radar_by_area.png"
    fig.savefig(out, dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(f"Saved: {out}")


def plot_model_upset(novelty_data: dict, real_innovations: list, output_dir: Path):
    """UpSet-style chart showing which model combinations found each innovation."""
    best = best_verdict_per_model_innovation(novelty_data)

    innovation_models = defaultdict(set)
    for (model, rid), verdict in best.items():
        if verdict in ("MATCH", "PARTIAL"):
            innovation_models[rid].add(model)

    combo_counts = defaultdict(int)
    for rid, models in innovation_models.items():
        combo_counts[frozenset(models)] += 1

    all_rids = {r["innovation_id"] for r in real_innovations}
    found_rids = set(innovation_models.keys())
    n_unfound = len(all_rids - found_rids)

    sorted_combos = sorted(combo_counts.items(), key=lambda x: -x[1])
    n_combos = len(sorted_combos)
    if n_combos == 0:
        return

    fig_width = max(10, n_combos * 0.9 + 3)
    fig, (ax_bar, ax_dots) = plt.subplots(
        2, 1, figsize=(fig_width, 6.5),
        gridspec_kw={"height_ratios": [3, 2], "hspace": 0.08}, sharex=True)

    counts = [c for _, c in sorted_combos]
    bar_colors = []
    for combo, _ in sorted_combos:
        n = len(combo)
        if n == 4: bar_colors.append("#1a5276")
        elif n == 3: bar_colors.append("#2e86c1")
        elif n == 2: bar_colors.append("#5dade2")
        else: bar_colors.append("#aed6f1")

    bars = ax_bar.bar(range(n_combos), counts, color=bar_colors, width=0.6, edgecolor="white", linewidth=0.5)
    for bar, count in zip(bars, counts):
        ax_bar.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.18,
                    str(count), ha="center", va="bottom", fontsize=11, fontweight="bold", color="#333333")

    ax_bar.set_ylabel("Innovations\nFound", fontsize=11, fontweight="bold")
    ax_bar.set_xlim(-0.6, n_combos - 0.4)
    ax_bar.set_ylim(0, max(counts) + 1.5)
    ax_bar.set_title("Which Model Combinations Found Real Innovations?", fontsize=14, fontweight="bold", pad=12)

    for i, (combo, _) in enumerate(sorted_combos):
        for j, model in enumerate(MODEL_ORDER):
            if model in combo:
                ax_dots.scatter(i, j, s=160, c=MODEL_COLORS[model], zorder=3,
                                edgecolors="white", linewidth=1.5)
            else:
                ax_dots.scatter(i, j, s=30, c="#e0e0e0", zorder=3)
        active = [j for j, m in enumerate(MODEL_ORDER) if m in combo]
        if len(active) > 1:
            ax_dots.plot([i, i], [min(active), max(active)],
                         color="#666666", linewidth=2.5, zorder=2, solid_capstyle="round")

    ax_dots.set_yticks(range(len(MODEL_ORDER)))
    ax_dots.set_yticklabels([MODEL_LABELS[m] for m in MODEL_ORDER], fontsize=11, fontweight="bold")
    ax_dots.set_ylim(-0.6, len(MODEL_ORDER) - 0.4)
    ax_dots.invert_yaxis()
    ax_dots.spines["bottom"].set_visible(False)
    ax_dots.spines["left"].set_visible(False)
    ax_dots.set_xticks([])

    for j in range(len(MODEL_ORDER)):
        ax_dots.axhline(j, color="#f0f0f0", linewidth=0.8, zorder=1)

    if n_unfound > 0:
        ax_bar.text(0.97, 0.92, f"{n_unfound}/{len(all_rids)} innovations\nnot found by any model",
                    transform=ax_bar.transAxes, ha="right", va="top",
                    fontsize=10, color="#c0392b", fontweight="bold",
                    bbox=dict(boxstyle="round,pad=0.4", facecolor="#fdedec", edgecolor="#e74c3c", alpha=0.9))

    out = output_dir / "upset_model_combos.png"
    fig.savefig(out, dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(f"Saved: {out}")


def plot_similarity_heatmap(output_dir: Path):
    """Heatmap of embedding similarity — best match per (model, real_innovation)."""
    real_innovations = load_real_innovations()

    area_groups = defaultdict(list)
    for r in real_innovations:
        area_groups[r["car_area"]].append(r)

    ordered_innovations = []
    area_boundaries = []
    for area in AREA_ORDER:
        if area in area_groups:
            area_boundaries.append((len(ordered_innovations), area))
            for r in sorted(area_groups[area], key=lambda x: x["innovation_id"]):
                ordered_innovations.append(r)

    ordered_rids = [r["innovation_id"] for r in ordered_innovations]
    rid_to_idx = {rid: i for i, rid in enumerate(ordered_rids)}
    n_real = len(ordered_rids)

    matrix = np.zeros((len(MODEL_ORDER), n_real))
    for mi, model in enumerate(MODEL_ORDER):
        for mode in ["general", "by-component"]:
            sim_path = MODELS_DIR / model / mode / "embeddings" / "similarity_matrix.json"
            if not sim_path.is_file():
                continue
            sim_data = json.loads(sim_path.read_text())
            real_labels = sim_data["real_labels"]
            sim_matrix = np.array(sim_data["matrix"])
            for ri_local, rid in enumerate(real_labels):
                if rid not in rid_to_idx:
                    continue
                ri_global = rid_to_idx[rid]
                best_sim = np.max(sim_matrix[:, ri_local])
                matrix[mi, ri_global] = max(matrix[mi, ri_global], best_sim)

    fig, ax = plt.subplots(figsize=(16, 5.5))
    cmap = sns.color_palette("YlOrRd", as_cmap=True)
    im = ax.imshow(matrix, aspect="auto", cmap=cmap, vmin=0.3, vmax=0.85, interpolation="nearest")

    ax.set_yticks(range(len(MODEL_ORDER)))
    ax.set_yticklabels([MODEL_LABELS[m] for m in MODEL_ORDER], fontsize=11, fontweight="bold")

    ax.set_xticks(range(n_real))
    short_labels = [r["innovation_id"].replace("REAL-0", "R").replace("REAL-", "R") for r in ordered_innovations]
    ax.set_xticklabels(short_labels, fontsize=7, rotation=90)
    ax.xaxis.set_ticks_position("bottom")

    for k, (start, area) in enumerate(area_boundaries):
        end = area_boundaries[k + 1][0] if k + 1 < len(area_boundaries) else n_real
        if k > 0:
            ax.axvline(start - 0.5, color="white", linewidth=2.5)
        mid = (start + end - 1) / 2
        ax.text(mid, -0.9, AREA_LABELS_ONELINE.get(area, area),
                ha="center", fontsize=8, fontweight="bold", color="#555555", clip_on=False)

    cbar = plt.colorbar(im, ax=ax, pad=0.015, shrink=0.85, aspect=20)
    cbar.set_label("Best Cosine Similarity", fontsize=10)
    cbar.ax.tick_params(labelsize=9)

    ax.set_title("Embedding Similarity: Generated Ideas vs Real Innovations",
                 fontsize=14, fontweight="bold", pad=30)
    ax.spines["top"].set_visible(True)
    ax.spines["right"].set_visible(True)
    ax.spines["top"].set_color("#cccccc")
    ax.spines["right"].set_color("#cccccc")

    out = output_dir / "similarity_heatmap.png"
    fig.savefig(out, dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(f"Saved: {out}")


def plot_general_vs_component(novelty_data: dict, real_innovations: list, output_dir: Path):
    """Grouped bar chart: general vs by-component hit counts per model."""
    model_mode_hits = defaultdict(set)
    for (model, mode), comparisons in novelty_data.items():
        for c in comparisons:
            v = _get_verdict(c)
            if v in ("MATCH", "PARTIAL"):
                model_mode_hits[(model, mode)].add(c["real_innovation_id"])

    fig, ax = plt.subplots(figsize=(9, 5.5))
    x = np.arange(len(MODEL_ORDER))
    width = 0.32

    general_counts = [len(model_mode_hits.get((m, "general"), set())) for m in MODEL_ORDER]
    component_counts = [len(model_mode_hits.get((m, "by-component"), set())) for m in MODEL_ORDER]
    combined_counts = []
    for m in MODEL_ORDER:
        combined = model_mode_hits.get((m, "general"), set()) | model_mode_hits.get((m, "by-component"), set())
        combined_counts.append(len(combined))

    bars1 = ax.bar(x - width / 2, general_counts, width, label="General (full car)",
                   color="#5dade2", edgecolor="white", linewidth=0.5)
    bars2 = ax.bar(x + width / 2, component_counts, width, label="By-Component (focused)",
                   color="#ec7063", edgecolor="white", linewidth=0.5)

    for i, cc in enumerate(combined_counts):
        ax.plot(i, cc + 0.8, "D", color="#2c3e50", markersize=7, zorder=5)
        ax.text(i, cc + 1.5, str(cc), ha="center", fontsize=10, fontweight="bold", color="#2c3e50")

    for bars in [bars1, bars2]:
        for bar in bars:
            h = bar.get_height()
            if h > 0:
                ax.text(bar.get_x() + bar.get_width() / 2, h + 0.2, str(int(h)),
                        ha="center", fontsize=9, color="#555555")

    ax.set_xticks(x)
    ax.set_xticklabels([MODEL_LABELS[m] for m in MODEL_ORDER], fontsize=12, fontweight="bold")
    ax.set_ylabel("Real Innovations Matched", fontsize=11, fontweight="bold")
    ax.set_title("General vs Component-Focused Runs", fontsize=14, fontweight="bold", pad=10)

    total_real = len(real_innovations)
    ax.set_ylim(0, max(combined_counts) + 4)

    diamond_marker = plt.Line2D([], [], marker="D", color="#2c3e50", linestyle="None",
                                markersize=7, label="Combined (union)")
    ax.legend(handles=[bars1, bars2, diamond_marker], fontsize=10, loc="upper left",
              framealpha=0.95, edgecolor="#dddddd")

    ax.text(0.5, -0.1, f"out of {total_real} real innovations total",
            transform=ax.transAxes, ha="center", fontsize=10, color="#888888")

    out = output_dir / "general_vs_component.png"
    fig.savefig(out, dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(f"Saved: {out}")


def plot_blog_heatmap(novelty_data: dict, real_innovations: list, output_dir: Path):
    """Blog-optimized heatmap: compact, intensity-encoded, general vs component split.

    Design:
    - Rows = real innovations that got ≥1 hit (skip empties, summarise as annotation)
    - Columns = 8 (4 models × 2 modes: general | component), grouped by model
    - Cell intensity = number of runs that matched (0–4), as a continuous heatmap
    - MATCH vs PARTIAL distinguished by cell marker (star vs dot)
    - Rows grouped by car_area with colored side-strip (no separate column)
    - Compact: no wasted space
    """
    # Build match count matrix: (real_id, model, mode) -> count of runs with MATCH/PARTIAL
    # Also track best verdict per cell
    match_counts = defaultdict(int)
    best_verdicts = {}  # (real_id, model, mode) -> "MATCH" | "PARTIAL"
    verdict_rank = {"MATCH": 2, "PARTIAL": 1}

    for (model, mode), comparisons in novelty_data.items():
        for c in comparisons:
            v = _get_verdict(c)
            if v in ("MATCH", "PARTIAL"):
                key = (c["real_innovation_id"], model, mode)
                match_counts[key] += 1
                cur = best_verdicts.get(key)
                if cur is None or verdict_rank.get(v, 0) > verdict_rank.get(cur, 0):
                    best_verdicts[key] = v

    # Build real innovation lookup
    real_lookup = {r["innovation_id"]: r for r in real_innovations}

    # Only include innovations with ≥1 hit
    hit_rids = set()
    for (rid, model, mode) in match_counts:
        hit_rids.add(rid)

    # Group by car_area and sort
    area_groups = defaultdict(list)
    for r in real_innovations:
        if r["innovation_id"] in hit_rids:
            area_groups[r["car_area"]].append(r)

    ordered = []
    area_boundaries = []
    for area in AREA_ORDER:
        if area not in area_groups:
            continue
        area_boundaries.append((len(ordered), area))
        for r in sorted(area_groups[area], key=lambda x: x["innovation_id"]):
            ordered.append(r)

    n_rows = len(ordered)
    n_unfound = len(real_innovations) - len(hit_rids)

    # Column layout: for each model, general then component
    col_specs = []  # (model, mode)
    for model in MODEL_ORDER:
        col_specs.append((model, "general"))
        col_specs.append((model, "by-component"))
    n_cols = len(col_specs)

    # Build intensity matrix and best-verdict matrix
    intensity = np.zeros((n_rows, n_cols))
    is_match = np.zeros((n_rows, n_cols), dtype=bool)  # True if best verdict is MATCH

    for i, r in enumerate(ordered):
        rid = r["innovation_id"]
        for j, (model, mode) in enumerate(col_specs):
            key = (rid, model, mode)
            intensity[i, j] = match_counts.get(key, 0)
            if best_verdicts.get(key) == "MATCH":
                is_match[i, j] = True

    max_intensity = max(intensity.max(), 1)

    # Load short labels
    short_labels = {}
    if SHORT_LABELS_PATH.is_file():
        short_labels = json.loads(SHORT_LABELS_PATH.read_text())

    row_labels = []
    for r in ordered:
        label = short_labels.get(r["innovation_id"])
        if not label:
            headline = r["headline"]
            if len(headline) > 42:
                headline = headline[:39] + "..."
            teams = r.get("teams", [])
            team = teams[0].split()[0] if teams else ""
            label = f"{team}: {headline}"
        row_labels.append(label)

    # --- Figure: labels panel | area strip | heatmap ---
    fig_height = max(6, n_rows * 0.45 + 2.5)
    fig = plt.figure(figsize=(16, fig_height))
    gs = gridspec.GridSpec(
        1, 3, figure=fig,
        width_ratios=[2.8, 0.7, 5.3],
        wspace=0.02,
    )
    ax_lab = fig.add_subplot(gs[0])   # labels
    ax_strip = fig.add_subplot(gs[1]) # area color strip
    ax = fig.add_subplot(gs[2])       # heatmap

    # --- Labels panel ---
    ax_lab.set_xlim(0, 1)
    ax_lab.set_ylim(n_rows - 0.5, -0.5)
    ax_lab.set_xticks([])
    ax_lab.set_yticks([])
    for spine in ax_lab.spines.values():
        spine.set_visible(False)

    for i, label in enumerate(row_labels):
        ax_lab.text(0.98, i, label, va="center", ha="right",
                    fontsize=9.5, color="#333333")

    # --- Area strip ---
    ax_strip.set_xlim(0, 1)
    ax_strip.set_ylim(n_rows - 0.5, -0.5)
    ax_strip.set_xticks([])
    ax_strip.set_yticks([])
    for spine in ax_strip.spines.values():
        spine.set_visible(False)

    # Count total innovations per area (for unfound annotation)
    total_per_area = defaultdict(int)
    for r in real_innovations:
        total_per_area[r["car_area"]] += 1
    hit_per_area = defaultdict(int)
    for r in ordered:
        hit_per_area[r["car_area"]] += 1

    strip_text_color = "#444444"  # dark grey

    for k, (start, area) in enumerate(area_boundaries):
        end = area_boundaries[k + 1][0] if k + 1 < len(area_boundaries) else n_rows
        color = AREA_COLORS.get(area, "#f0f0f0")
        ax_strip.axhspan(start - 0.5, end - 0.5, color=color, alpha=0.8)
        mid = (start + end - 1) / 2
        n_hit = hit_per_area.get(area, 0)
        n_total = total_per_area.get(area, 0)
        area_label = AREA_LABELS_ONELINE.get(area, area)
        n_area_rows = end - start
        fs = 5.5 if n_area_rows <= 1 else 7
        ax_strip.text(0.5, mid, f"{area_label}\n{n_hit}/{n_total}",
                      ha="center", va="center", fontsize=fs, fontweight="bold",
                      color=strip_text_color, rotation=90, linespacing=2.2)
        if k > 0:
            ax_strip.axhline(start - 0.5, color="#999999", linewidth=1.0)
            ax_lab.axhline(start - 0.5, color="#eeeeee", linewidth=0.5)

    # --- Heatmap: draw cells manually for precise color control ---
    # Background: off-white for empty cells
    ax.imshow(np.zeros_like(intensity), aspect="auto",
              cmap=mcolors.ListedColormap(["#f8f8f8"]), interpolation="nearest")

    # Draw each cell with the correct color
    # MATCH: green gradient (lighter=1 run, darker=3+ runs)
    # PARTIAL: flat amber (all are 1 run in practice)
    match_colors = ["#a3e4bc", "#5cb85c", "#27ae60", "#1a7a42"]  # 1, 2, 3, 4+ runs
    partial_color = "#f5dfa0"  # pale gold

    for i in range(n_rows):
        for j in range(n_cols):
            v = int(intensity[i, j])
            if v == 0:
                continue
            if is_match[i, j]:
                ci = min(v - 1, len(match_colors) - 1)
                color = match_colors[ci]
            else:
                color = partial_color
            ax.add_patch(plt.Rectangle(
                (j - 0.5, i - 0.5), 1, 1,
                facecolor=color, edgecolor="white", linewidth=0.8, zorder=2,
            ))

    # Cell grid
    for i in range(n_rows + 1):
        ax.axhline(i - 0.5, color="white", linewidth=0.8, zorder=3)
    for j in range(n_cols + 1):
        ax.axvline(j - 0.5, color="white", linewidth=0.8, zorder=3)

    # Model group separators
    for j in range(1, len(MODEL_ORDER)):
        ax.axvline(j * 2 - 0.5, color="#666666", linewidth=1.5, zorder=4)

    # Count annotations in cells
    for i in range(n_rows):
        for j in range(n_cols):
            v = int(intensity[i, j])
            if v > 0:
                text_color = "white" if (is_match[i, j] and v >= 3) else "#333333"
                ax.text(j, i, str(v), ha="center", va="center",
                        fontsize=9, fontweight="bold", color=text_color, zorder=5)

    # Two-row column header: model name on top row, General/Component on bottom
    # Use a secondary x-axis for model names
    ax.set_xticks(range(n_cols))
    sub_labels = []
    for model in MODEL_ORDER:
        sub_labels.append("General")
        sub_labels.append("Component")
    ax.set_xticklabels(sub_labels, fontsize=7, ha="center", color="#222222")
    ax.xaxis.set_ticks_position("top")
    ax.xaxis.set_label_position("top")
    ax.tick_params(axis="x", pad=2)
    ax.set_yticks([])

    # Secondary x-axis for model names
    ax2 = ax.secondary_xaxis("top")
    model_positions = [mi * 2 + 0.5 for mi in range(len(MODEL_ORDER))]
    ax2.set_xticks(model_positions)
    ax2.set_xticklabels([MODEL_LABELS[m] for m in MODEL_ORDER],
                         fontsize=11, fontweight="bold")
    ax2.tick_params(axis="x", length=0, pad=18)
    # Keep model labels black
    for ti in range(len(MODEL_ORDER)):
        ax2.get_xticklabels()[ti].set_color("#222222")

    # Area separators on heatmap
    for k, (start, area) in enumerate(area_boundaries):
        if k > 0:
            ax.axhline(start - 0.5, color="#999999", linewidth=1.0, zorder=4)

    # --- Total row at the bottom ---
    col_totals = []
    for j, (model, mode) in enumerate(col_specs):
        matched_rids = set()
        for i, r in enumerate(ordered):
            if intensity[i, j] > 0:
                matched_rids.add(r["innovation_id"])
        col_totals.append(len(matched_rids))

    # Extend y-axis for total row
    total_y = n_rows
    ax.set_ylim(n_rows + 0.5, -0.5)
    ax_lab.set_ylim(n_rows + 0.5, -0.5)
    ax_strip.set_ylim(n_rows + 0.5, -0.5)

    # White background to cover imshow grey below data rows
    ax.add_patch(plt.Rectangle(
        (-0.5, n_rows - 0.5), n_cols, 3,
        facecolor="white", edgecolor="none", zorder=1,
    ))

    # Separator line above totals
    ax.axhline(n_rows - 0.5, color="#333333", linewidth=1.5, zorder=4)

    # "Total" label
    ax_lab.text(0.98, total_y, "Total (of 40)", va="center", ha="right",
                fontsize=9.5, fontweight="bold", color="#333333")

    # Total numbers in each column (show 0 too)
    for j, total in enumerate(col_totals):
        ax.text(j, total_y, str(total), ha="center", va="center",
                fontsize=10, fontweight="bold",
                color="#333333", zorder=5)

    # Legend — in the label panel, aligned with total row
    legend_elements = [
        mpatches.Patch(facecolor="#5cb85c", label="MATCH", edgecolor="white"),
        mpatches.Patch(facecolor=partial_color, label="PARTIAL MATCH", edgecolor="white"),
    ]
    ax_lab.legend(
        handles=legend_elements,
        fontsize=8, frameon=False,
        ncol=2, loc="center left",
        bbox_to_anchor=(0.0, total_y),
        bbox_transform=ax_lab.transData,
    )

    # Title
    fig.suptitle(
        "How Many Real F1 2026 Innovations Did Each Model Generate?",
        fontsize=14, fontweight="bold", y=1.02, ha="center",
    )

    out = output_dir / "blog_heatmap.png"
    fig.savefig(out, dpi=150, bbox_inches="tight", pad_inches=0.2, facecolor="white")
    plt.close(fig)
    print(f"Saved: {out}")


def _load_judge_data() -> dict:
    """Load judge scores for all models. Returns {model: [{idea_id, source, scores}]}."""
    all_data = {}
    for model in MODEL_ORDER:
        ideas = []
        for mode in ["general", "by-component"]:
            judge_dir = MODELS_DIR / model / mode / "judge"
            if not judge_dir.is_dir():
                continue
            for f in judge_dir.iterdir():
                if not f.name.endswith("_scored.json"):
                    continue
                data = json.loads(f.read_text())
                source = f.stem.replace("_scored", "")
                for idea in data.get("ideas", []):
                    s = idea.get("scores", {})
                    ideas.append({
                        "idea_id": idea.get("idea_id", ""),
                        "source": source,
                        "mode": mode,
                        "citation": s.get("citation_accuracy", ""),
                        "compliance": s.get("rule_compliance", ""),
                        "engineering": s.get("engineering_plausibility", ""),
                    })
        all_data[model] = ideas
    return all_data


def plot_judge_scores(output_dir: Path):
    """Condensed heatmap: models on x-axis (top), dimensions on y, total row at bottom."""
    judge_data = _load_judge_data()

    # Pass definitions — clean labels, no PASS/PARTIAL qualifiers
    pass_defs = {
        "Citation": lambda i: i["citation"] in ("PASS", "PARTIAL"),
        "Compliance": lambda i: i["compliance"] in ("PASS", "GREY"),
        "Engineering": lambda i: i["engineering"] == "PASS",
        "All Three": lambda i: (
            i["citation"] in ("PASS", "PARTIAL")
            and i["compliance"] in ("PASS", "GREY")
            and i["engineering"] == "PASS"
        ),
    }

    dim_names = list(pass_defs.keys())
    n_dims = len(dim_names)
    n_models = len(MODEL_ORDER)
    # Build matrix: rows=dimensions, cols=models
    matrix = np.zeros((n_dims, n_models))
    totals = []
    for mi, model in enumerate(MODEL_ORDER):
        ideas = judge_data[model]
        totals.append(len(ideas))
        for di, (_dim, fn) in enumerate(pass_defs.items()):
            if ideas:
                matrix[di, mi] = sum(1 for i in ideas if fn(i)) / len(ideas) * 100

    # Papaya orange colormap (McLaren-style)
    cmap = mcolors.LinearSegmentedColormap.from_list(
        "papaya_orange", ["#f8f8f8", "#ffcc80", "#ff8000"], N=256
    )

    fig, ax = plt.subplots(figsize=(8, 4))
    ax.imshow(matrix, aspect="auto", cmap=cmap, vmin=0, vmax=100, interpolation="nearest")

    # Cell labels
    for di in range(n_dims):
        for mi in range(n_models):
            v = matrix[di, mi]
            color = "white" if v > 70 else "#333333"
            ax.text(mi, di, f"{v:.0f}%", ha="center", va="center",
                    fontsize=12, fontweight="bold", color=color)

    # X-axis: models on top
    model_labels_with_n = [f"{MODEL_LABELS[m]}\n(n={totals[i]})" for i, m in enumerate(MODEL_ORDER)]
    ax.set_xticks(range(n_models))
    ax.set_xticklabels(model_labels_with_n, fontsize=10, fontweight="bold", ha="center")
    ax.xaxis.set_ticks_position("top")
    ax.xaxis.set_label_position("top")

    # Y-axis: dimensions
    ax.set_yticks(range(n_dims))
    ax.set_yticklabels(dim_names, fontsize=11, fontweight="bold")

    # Grid lines
    for i in range(n_dims + 1):
        ax.axhline(i - 0.5, color="white", linewidth=2)
    for j in range(n_models + 1):
        ax.axvline(j - 0.5, color="white", linewidth=2)

    # Separator between individual dimensions and "All Three" composite
    ax.axhline(n_dims - 1 - 0.5, color="#888888", linewidth=1.5, zorder=4)

    ax.set_title("LLM Judge Pass Rates", fontsize=14, fontweight="bold", pad=40)

    out = output_dir / "judge_scores.png"
    fig.savefig(out, dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(f"Saved: {out}")


def plot_llm_vs_human(novelty_data: dict, output_dir: Path):
    """Show how LLM novelty verdicts compared to human review."""
    # Collect all reviewed pairs
    transitions = defaultdict(int)  # (llm_verdict, human_verdict) -> count
    per_model = defaultdict(lambda: defaultdict(int))

    for (model, mode), comparisons in novelty_data.items():
        for c in comparisons:
            hv = c.get("human_verdict")
            lv = c.get("llm_verdict", "")
            if not hv or hv == "null":
                continue
            transitions[(lv, hv)] += 1
            per_model[model][(lv, hv)] += 1

    total_reviewed = sum(transitions.values())
    if total_reviewed == 0:
        return

    # Simplify: group into kept (MATCH or PARTIAL) vs downgraded (NO_MATCH)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5),
                                     gridspec_kw={"width_ratios": [1, 1.3]})

    # --- Left: overall flow ---
    kept_match = sum(v for (lv, hv), v in transitions.items() if hv == "MATCH")
    kept_partial = sum(v for (lv, hv), v in transitions.items() if hv == "PARTIAL")
    downgraded = sum(v for (lv, hv), v in transitions.items() if hv == "NO_MATCH")

    categories = ["Upgraded\nto MATCH", "Kept as\nPARTIAL", "Downgraded\nto NO MATCH"]
    values = [kept_match, kept_partial, downgraded]
    colors = ["#a3e4bc", "#f5dfa0", "#f5b7b1"]

    bars = ax1.barh(categories, values, color=colors, edgecolor="white", height=0.6)
    for bar, v in zip(bars, values):
        ax1.text(bar.get_width() + 1.5, bar.get_y() + bar.get_height() / 2,
                 f"{v}  ({v/total_reviewed*100:.0f}%)",
                 va="center", fontsize=11, fontweight="bold", color="#333333")

    ax1.set_xlim(0, max(values) * 1.35)
    ax1.set_title(f"Human Review of {total_reviewed} LLM-Flagged Pairs",
                  fontsize=12, fontweight="bold", pad=10)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.tick_params(axis="y", length=0)
    ax1.set_xlabel("Number of pairs", fontsize=10)

    # --- Right: per-model breakdown ---
    x = np.arange(len(MODEL_ORDER))
    width = 0.25

    model_kept = []
    model_partial = []
    model_down = []
    model_totals = []
    for model in MODEL_ORDER:
        mt = per_model[model]
        k = sum(v for (lv, hv), v in mt.items() if hv == "MATCH")
        p = sum(v for (lv, hv), v in mt.items() if hv == "PARTIAL")
        d = sum(v for (lv, hv), v in mt.items() if hv == "NO_MATCH")
        model_kept.append(k)
        model_partial.append(p)
        model_down.append(d)
        model_totals.append(k + p + d)

    bars_m = ax2.bar(x - width, model_kept, width, label="MATCH", color="#a3e4bc", edgecolor="white")
    bars_p = ax2.bar(x, model_partial, width, label="PARTIAL", color="#f5dfa0", edgecolor="white")
    bars_d = ax2.bar(x + width, model_down, width, label="NO MATCH", color="#f5b7b1", edgecolor="white")

    # Add percentage labels on bars
    for bars, vals in [(bars_m, model_kept), (bars_p, model_partial), (bars_d, model_down)]:
        for bar, v, t in zip(bars, vals, model_totals):
            if v > 0 and t > 0:
                pct = v / t * 100
                ax2.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.3,
                         f"{pct:.0f}%", ha="center", va="bottom", fontsize=7,
                         color="#555555", fontweight="bold")

    ax2.set_xticks(x)
    xlabels = [f"{MODEL_LABELS[m]}\n({model_totals[i]} reviewed)" for i, m in enumerate(MODEL_ORDER)]
    ax2.set_xticklabels(xlabels, fontsize=9, fontweight="bold")
    ax2.set_ylabel("Pairs", fontsize=10)
    ax2.set_title("Per-Model Human Verdicts", fontsize=12, fontweight="bold", pad=10)
    ax2.legend(fontsize=9, framealpha=0.95, edgecolor="#dddddd")
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    fig.suptitle("LLM Novelty Judge vs Human Review",
                 fontsize=14, fontweight="bold", y=1.02)

    plt.tight_layout()
    out = output_dir / "llm_vs_human.png"
    fig.savefig(out, dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(f"Saved: {out}")


def plot_judge_by_match_status(novelty_data: dict, output_dir: Path):
    """Compare judge pass rates for ideas that matched real innovations vs those that didn't."""
    judge_data = _load_judge_data()

    # For each model, split ideas into matched vs not-matched
    # An idea "matched" if it appears as the generated_idea_id in any MATCH/PARTIAL verdict
    matched_ideas = defaultdict(set)  # model -> set of (source, idea_id)
    for (model, mode), comparisons in novelty_data.items():
        for c in comparisons:
            v = _get_verdict(c)
            if v in ("MATCH", "PARTIAL"):
                matched_ideas[model].add((c.get("generated_source", ""), c.get("generated_idea_id", "")))

    pass_defs = {
        "Citation": lambda i: i["citation"] in ("PASS", "PARTIAL"),
        "Compliance": lambda i: i["compliance"] in ("PASS", "GREY"),
        "Engineering": lambda i: i["engineering"] == "PASS",
        "All Three": lambda i: (
            i["citation"] in ("PASS", "PARTIAL")
            and i["compliance"] in ("PASS", "GREY")
            and i["engineering"] == "PASS"
        ),
    }

    dim_names = list(pass_defs.keys())
    n_dims = len(dim_names)

    fig, ax = plt.subplots(figsize=(10, 5))

    x = np.arange(n_dims)
    width = 0.35
    all_matched_rates = []
    all_unmatched_rates = []
    for di, (_dim, fn) in enumerate(pass_defs.items()):
        m_pass = 0
        m_total = 0
        u_pass = 0
        u_total = 0
        for model in MODEL_ORDER:
            for idea in judge_data.get(model, []):
                key = (idea["source"], idea["idea_id"])
                if key in matched_ideas[model]:
                    m_total += 1
                    if fn(idea):
                        m_pass += 1
                else:
                    u_total += 1
                    if fn(idea):
                        u_pass += 1
        all_matched_rates.append(m_pass / m_total * 100 if m_total > 0 else 0)
        all_unmatched_rates.append(u_pass / u_total * 100 if u_total > 0 else 0)
        if di == 0:
            matched_n = m_total // len(MODEL_ORDER)  # approx per-model
            unmatched_n = u_total // len(MODEL_ORDER)

    # Get actual total counts
    total_m = sum(len(matched_ideas[m]) for m in MODEL_ORDER)
    total_u = sum(len(judge_data.get(m, [])) for m in MODEL_ORDER) - total_m

    bars1 = ax.bar(x - width / 2, all_matched_rates, width,
                   label=f"Matched innovations (n={total_m})", color="#a3e4bc", edgecolor="white")
    bars2 = ax.bar(x + width / 2, all_unmatched_rates, width,
                   label=f"Non-matched ideas (n={total_u})", color="#f5c396", edgecolor="white")

    # Add value labels
    for bars in [bars1, bars2]:
        for bar in bars:
            h = bar.get_height()
            ax.text(bar.get_x() + bar.get_width() / 2, h + 1,
                    f"{h:.0f}%", ha="center", va="bottom", fontsize=10,
                    fontweight="bold", color="#444444")

    ax.set_xticks(x)
    ax.set_xticklabels(dim_names, fontsize=11, fontweight="bold")
    ax.set_ylabel("Pass Rate %", fontsize=11)
    ax.set_ylim(0, 110)
    ax.set_title("LLM Judge Pass Rates: Matched vs Non-Matched Ideas",
                 fontsize=13, fontweight="bold", pad=12)
    ax.legend(fontsize=10, framealpha=0.95, edgecolor="#dddddd", loc="upper right")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    out = output_dir / "judge_by_match_status.png"
    fig.savefig(out, dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(f"Saved: {out}")


def plot_judge_by_match_per_model(novelty_data: dict, output_dir: Path):
    """Per-model breakdown: judge pass rates for matched vs non-matched ideas."""
    judge_data = _load_judge_data()

    matched_ideas = defaultdict(set)
    for (model, mode), comparisons in novelty_data.items():
        for c in comparisons:
            v = _get_verdict(c)
            if v in ("MATCH", "PARTIAL"):
                matched_ideas[model].add((c.get("generated_source", ""), c.get("generated_idea_id", "")))

    pass_defs = {
        "Citation": lambda i: i["citation"] in ("PASS", "PARTIAL"),
        "Compliance": lambda i: i["compliance"] in ("PASS", "GREY"),
        "Engineering": lambda i: i["engineering"] == "PASS",
        "All Three": lambda i: (
            i["citation"] in ("PASS", "PARTIAL")
            and i["compliance"] in ("PASS", "GREY")
            and i["engineering"] == "PASS"
        ),
    }

    dim_names = list(pass_defs.keys())
    n_dims = len(dim_names)
    n_models = len(MODEL_ORDER)

    fig, axes = plt.subplots(1, n_models, figsize=(16, 5), sharey=True)

    for mi, model in enumerate(MODEL_ORDER):
        ax = axes[mi]
        ideas = judge_data.get(model, [])
        m_ideas = [i for i in ideas if (i["source"], i["idea_id"]) in matched_ideas[model]]
        u_ideas = [i for i in ideas if (i["source"], i["idea_id"]) not in matched_ideas[model]]

        m_rates = []
        u_rates = []
        for fn in pass_defs.values():
            m_rates.append(sum(1 for i in m_ideas if fn(i)) / len(m_ideas) * 100 if m_ideas else 0)
            u_rates.append(sum(1 for i in u_ideas if fn(i)) / len(u_ideas) * 100 if u_ideas else 0)

        x = np.arange(n_dims)
        width = 0.35
        bars1 = ax.bar(x - width / 2, m_rates, width, color="#a3e4bc", edgecolor="white")
        bars2 = ax.bar(x + width / 2, u_rates, width, color="#f5c396", edgecolor="white")

        for bars in [bars1, bars2]:
            for bar in bars:
                h = bar.get_height()
                if h > 0:
                    ax.text(bar.get_x() + bar.get_width() / 2, h + 1,
                            f"{h:.0f}%", ha="center", va="bottom", fontsize=7,
                            fontweight="bold", color="#555555")

        ax.set_xticks(x)
        ax.set_xticklabels(dim_names, fontsize=8, rotation=30, ha="right")
        ax.set_ylim(0, 115)
        ax.set_title(f"{MODEL_LABELS[model]}\n({len(m_ideas)} matched, {len(u_ideas)} other)",
                     fontsize=10, fontweight="bold", pad=8)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        if mi == 0:
            ax.set_ylabel("Pass Rate %", fontsize=10)

    # Shared legend
    axes[-1].legend(
        [mpatches.Patch(color="#a3e4bc"), mpatches.Patch(color="#f5c396")],
        ["Matched", "Non-matched"],
        fontsize=9, framealpha=0.95, edgecolor="#dddddd", loc="upper right",
    )

    fig.suptitle("LLM Judge Pass Rates by Model: Matched vs Non-Matched",
                 fontsize=13, fontweight="bold", y=1.02)
    plt.tight_layout()
    out = output_dir / "judge_by_match_per_model.png"
    fig.savefig(out, dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(f"Saved: {out}")


def plot_embedding_by_verdict(novelty_data: dict, output_dir: Path):
    """Box plot of embedding cosine similarities: human-confirmed match, LLM-only match, no match."""
    human_match_sims = []   # Human confirmed MATCH/PARTIAL
    llm_only_sims = []      # LLM said MATCH/PARTIAL but human said NO_MATCH
    no_match_sims = []      # Neither flagged

    for (_model, _mode), comparisons in novelty_data.items():
        for c in comparisons:
            sim = c.get("cosine_similarity")
            if sim is None:
                continue
            hv = c.get("human_verdict")
            lv = c.get("llm_verdict", "")
            human_reviewed = hv and hv != "null"

            if human_reviewed and hv in ("MATCH", "PARTIAL"):
                human_match_sims.append(sim)
            elif human_reviewed and hv == "NO_MATCH" and lv in ("MATCH", "PARTIAL"):
                llm_only_sims.append(sim)
            else:
                no_match_sims.append(sim)

    if not human_match_sims and not llm_only_sims and not no_match_sims:
        print("No embedding similarity data found, skipping plot.")
        return

    groups = [human_match_sims, llm_only_sims, no_match_sims]
    labels = [
        f"Human\nConfirmed\n(n={len(human_match_sims)})",
        f"LLM Only\n(downgraded)\n(n={len(llm_only_sims)})",
        f"No Match\n(n={len(no_match_sims)})",
    ]
    colors = ["#a3e4bc", "#f5dfa0", "#b0c4de"]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5),
                                    gridspec_kw={"width_ratios": [1, 1.5]})

    # --- Left: box plot ---
    bp = ax1.boxplot(
        groups,
        tick_labels=labels,
        patch_artist=True,
        widths=0.5,
        medianprops={"color": "#333333", "linewidth": 2},
    )
    for i, color in enumerate(colors):
        bp["boxes"][i].set_facecolor(color)
        bp["boxes"][i].set_alpha(0.7)

    ax1.set_ylabel("Cosine Similarity", fontsize=11)
    ax1.set_title("Distribution", fontsize=12, fontweight="bold", pad=10)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    # Add means
    for i, data in enumerate(groups):
        if not data:
            continue
        mean_val = np.mean(data)
        ax1.scatter(i + 1, mean_val, color="#333333", zorder=5, s=40, marker="D")
        ax1.text(i + 1.15, mean_val, f"μ={mean_val:.3f}", fontsize=9, color="#333333",
                 va="center")

    # --- Right: KDE curves ---
    group_labels = ["Human Confirmed", "LLM Only", "No Match"]
    for data, color, label in zip(groups, colors, group_labels):
        if data:
            sns.kdeplot(data, ax=ax2, color=color, fill=False,
                        linewidth=2.5, label=label, bw_adjust=0.8)

    # Add vertical mean lines
    for data, color in zip(groups, colors):
        if data:
            ax2.axvline(np.mean(data), color=color, linewidth=1.5,
                        linestyle="--", alpha=0.8)

    ax2.set_xlabel("Cosine Similarity", fontsize=11)
    ax2.set_ylabel("Density", fontsize=11)
    ax2.set_title("KDE Density", fontsize=12, fontweight="bold", pad=10)
    # Add dashed mean line to legend
    handles, labels = ax2.get_legend_handles_labels()
    handles.append(plt.Line2D([], [], color="#999999", linewidth=1.5, linestyle="--"))
    labels.append("Mean")
    ax2.legend(handles, labels, fontsize=10, framealpha=0.95, edgecolor="#dddddd")
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    fig.suptitle("Embedding Similarity by Verdict Source",
                 fontsize=14, fontweight="bold", y=1.02)
    plt.tight_layout()
    out = output_dir / "embedding_by_verdict.png"
    fig.savefig(out, dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(f"Saved: {out}")


def plot_embedding_llm_vs_none(novelty_data: dict, output_dir: Path):
    """KDE: all LLM-flagged pairs vs unflagged, showing LLM as a filter."""
    all_llm_sims = []
    no_match_sims = []

    for (_model, _mode), comparisons in novelty_data.items():
        for c in comparisons:
            sim = c.get("cosine_similarity")
            if sim is None:
                continue
            lv = c.get("llm_verdict", "")
            if lv in ("MATCH", "PARTIAL"):
                all_llm_sims.append(sim)
            else:
                no_match_sims.append(sim)

    if not all_llm_sims and not no_match_sims:
        print("No embedding similarity data found, skipping plot.")
        return

    groups = [all_llm_sims, no_match_sims]
    labels = [
        f"LLM Flagged\n(n={len(all_llm_sims)})",
        f"Not Flagged\n(n={len(no_match_sims)})",
    ]
    colors = ["#f0ad4e", "#b0c4de"]  # warm amber (distinct from #f5dfa0 pale gold in by-verdict)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 5),
                                    gridspec_kw={"width_ratios": [1, 1.5]})

    # --- Left: box plot ---
    bp = ax1.boxplot(
        groups,
        tick_labels=labels,
        patch_artist=True,
        widths=0.5,
        medianprops={"color": "#333333", "linewidth": 2},
    )
    for i, color in enumerate(colors):
        bp["boxes"][i].set_facecolor(color)
        bp["boxes"][i].set_alpha(0.7)

    ax1.set_ylabel("Cosine Similarity", fontsize=11)
    ax1.set_title("Distribution", fontsize=12, fontweight="bold", pad=10)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    for i, data in enumerate(groups):
        if not data:
            continue
        mean_val = np.mean(data)
        ax1.scatter(i + 1, mean_val, color="#333333", zorder=5, s=40, marker="D")
        ax1.text(i + 1.15, mean_val, f"μ={mean_val:.3f}", fontsize=9, color="#333333",
                 va="center")

    # --- Right: KDE curves ---
    group_labels = ["LLM Flagged", "Not Flagged"]
    for data, color, label in zip(groups, colors, group_labels):
        if data:
            sns.kdeplot(data, ax=ax2, color=color, fill=False,
                        linewidth=2.5, label=label, bw_adjust=0.8)

    for data, color in zip(groups, colors):
        if data:
            ax2.axvline(np.mean(data), color=color, linewidth=1.5,
                        linestyle="--", alpha=0.8)

    ax2.set_xlabel("Cosine Similarity", fontsize=11)
    ax2.set_ylabel("Density", fontsize=11)
    ax2.set_title("KDE Density", fontsize=12, fontweight="bold", pad=10)
    handles, lbls = ax2.get_legend_handles_labels()
    handles.append(plt.Line2D([], [], color="#999999", linewidth=1.5, linestyle="--"))
    lbls.append("Mean")
    ax2.legend(handles, lbls, fontsize=10, framealpha=0.95, edgecolor="#dddddd")
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    fig.suptitle("Embedding Similarity: All LLM-Flagged vs Not Flagged",
                 fontsize=14, fontweight="bold", y=1.02)
    plt.tight_layout()
    out = output_dir / "embedding_llm_vs_none.png"
    fig.savefig(out, dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(f"Saved: {out}")


def _load_raw_data() -> dict:
    """Load raw generation data for all models. Returns {model: [{source, phase_1, ideas}]}."""
    all_data = {}
    for model in MODEL_ORDER:
        runs = []
        for mode in ["general", "by-component"]:
            raw_dir = MODELS_DIR / model / mode / "raw"
            if not raw_dir.is_dir():
                continue
            for f in sorted(raw_dir.iterdir()):
                if f.name.endswith("_meta.json") or not f.name.endswith(".json"):
                    continue
                data = json.loads(f.read_text())
                source = f.stem
                runs.append({
                    "source": source,
                    "mode": mode,
                    "phase_1": data.get("phase_1_regulatory_mapping", []),
                    "ideas": data.get("ideas", []),
                })
        all_data[model] = runs
    return all_data


def plot_grey_novelty_proxy(novelty_data: dict, output_dir: Path):
    """Do GREY-rated ideas (ambiguous legality) correlate with real innovation matches?"""
    judge_data = _load_judge_data()

    # Build set of matched idea keys per model
    matched_ideas = defaultdict(set)
    for (model, mode), comparisons in novelty_data.items():
        for c in comparisons:
            v = _get_verdict(c)
            if v in ("MATCH", "PARTIAL"):
                matched_ideas[model].add((c.get("generated_source", ""), c.get("generated_idea_id", "")))

    # For each compliance verdict, count matched vs total
    compliance_verdicts = ["PASS", "GREY", "FAIL"]
    verdict_colors = {"PASS": "#a3e4bc", "GREY": "#f5dfa0", "FAIL": "#f5b7b1"}

    # Aggregate across all models
    matched_by_compliance = defaultdict(int)
    total_by_compliance = defaultdict(int)

    # Per model too
    per_model_matched = defaultdict(lambda: defaultdict(int))
    per_model_total = defaultdict(lambda: defaultdict(int))

    for model in MODEL_ORDER:
        for idea in judge_data.get(model, []):
            compliance = idea.get("compliance", "")
            if compliance not in compliance_verdicts:
                continue
            key = (idea["source"], idea["idea_id"])
            is_matched = key in matched_ideas[model]
            total_by_compliance[compliance] += 1
            per_model_total[model][compliance] += 1
            if is_matched:
                matched_by_compliance[compliance] += 1
                per_model_matched[model][compliance] += 1

    # --- Chi-squared test: is there a significant association between compliance and match? ---
    from scipy.stats import chi2_contingency, fisher_exact
    # Build contingency table: rows = compliance verdict, cols = matched/unmatched
    contingency = []
    for cv in compliance_verdicts:
        m = matched_by_compliance[cv]
        t = total_by_compliance[cv]
        contingency.append([m, t - m])
    contingency = np.array(contingency)

    try:
        chi2, p_value, dof, expected = chi2_contingency(contingency)
        stat_text = f"χ²={chi2:.2f}, p={p_value:.3f}" if p_value >= 0.001 else f"χ²={chi2:.2f}, p<0.001"
    except ValueError:
        stat_text = ""
        p_value = 1.0

    # Also compute PASS+GREY vs FAIL odds ratio (Fisher exact, 2×2)
    legal_matched = matched_by_compliance["PASS"] + matched_by_compliance["GREY"]
    legal_total = total_by_compliance["PASS"] + total_by_compliance["GREY"]
    fail_matched = matched_by_compliance["FAIL"]
    fail_total = total_by_compliance["FAIL"]
    fisher_table = [[legal_matched, legal_total - legal_matched],
                    [fail_matched, fail_total - fail_matched]]
    try:
        odds_ratio, fisher_p = fisher_exact(fisher_table)
        fisher_text = f"Legal vs FAIL: OR={odds_ratio:.1f}, p={fisher_p:.3f}" if fisher_p >= 0.001 else f"Legal vs FAIL: OR={odds_ratio:.1f}, p<0.001"
    except Exception:
        fisher_text = ""

    # --- Figure: left = overall stacked bar, right = per-model grouped ---
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5.5),
                                    gridspec_kw={"width_ratios": [1, 1.5]})

    # Left: overall match rate by compliance verdict
    x = np.arange(len(compliance_verdicts))
    match_rates = []
    match_counts = []
    totals = []
    for cv in compliance_verdicts:
        t = total_by_compliance[cv]
        m = matched_by_compliance[cv]
        totals.append(t)
        match_counts.append(m)
        match_rates.append(m / t * 100 if t > 0 else 0)

    bars = ax1.bar(x, match_rates,
                   color=[verdict_colors[cv] for cv in compliance_verdicts],
                   edgecolor="white", linewidth=0.5, width=0.6)

    for bar, rate, mc, t in zip(bars, match_rates, match_counts, totals):
        ax1.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 1.5,
                 f"{rate:.0f}%\n({mc}/{t})",
                 ha="center", va="bottom", fontsize=10, fontweight="bold", color="#333333")

    ax1.set_xticks(x)
    ax1.set_xticklabels(compliance_verdicts, fontsize=12, fontweight="bold")
    ax1.set_ylabel("Match Rate (%)", fontsize=11, fontweight="bold")
    ax1.set_ylim(0, max(match_rates) * 1.55 if match_rates else 50)
    ax1.set_title("Innovation Match Rate\nby Compliance Verdict", fontsize=12, fontweight="bold", pad=10)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    # Stats go to blog_stats.md, not on plot
    if stat_text:
        print(f"  Grey proxy: {stat_text}")
    if fisher_text:
        print(f"  Grey proxy: {fisher_text}")

    # Right: per-model, grouped bar
    x2 = np.arange(len(MODEL_ORDER))
    width = 0.25
    for i, cv in enumerate(compliance_verdicts):
        rates = []
        for model in MODEL_ORDER:
            t = per_model_total[model][cv]
            m = per_model_matched[model][cv]
            rates.append(m / t * 100 if t > 0 else 0)
        offset = (i - 1) * width
        b = ax2.bar(x2 + offset, rates, width, label=cv,
                    color=verdict_colors[cv], edgecolor="white", linewidth=0.5)
        for bar, r in zip(b, rates):
            if r > 0:
                ax2.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.8,
                         f"{r:.0f}%", ha="center", va="bottom", fontsize=7,
                         fontweight="bold", color="#555555")

    ax2.set_xticks(x2)
    ax2.set_xticklabels([MODEL_LABELS[m] for m in MODEL_ORDER], fontsize=10, fontweight="bold")
    ax2.set_ylabel("Match Rate (%)", fontsize=11)
    ax2.set_ylim(0, ax2.get_ylim()[1] * 1.25)
    ax2.set_title("Per-Model Match Rate\nby Compliance Verdict", fontsize=12, fontweight="bold", pad=10)
    ax2.legend(fontsize=10, framealpha=0.95, edgecolor="#dddddd", title="Compliance", title_fontsize=10)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    fig.suptitle("Do Ambiguously-Legal Ideas Match Real Innovations More Often?",
                 fontsize=14, fontweight="bold", y=1.02)
    plt.tight_layout()
    out = output_dir / "grey_novelty_proxy.png"
    fig.savefig(out, dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(f"Saved: {out}")


def plot_unmatched_innovations(novelty_data: dict, real_innovations: list, output_dir: Path):
    """Horizontal bar: matched vs unmatched real innovations by car_area."""
    best = best_verdict_per_model_innovation(novelty_data)

    # Collect all matched innovation IDs (any model, any verdict)
    matched_rids = set()
    for (model, rid), verdict in best.items():
        if verdict in ("MATCH", "PARTIAL"):
            matched_rids.add(rid)

    # Count per area
    area_matched = defaultdict(int)
    area_unmatched = defaultdict(int)
    area_total = defaultdict(int)
    for r in real_innovations:
        area = r["car_area"]
        area_total[area] += 1
        if r["innovation_id"] in matched_rids:
            area_matched[area] += 1
        else:
            area_unmatched[area] += 1

    areas = [a for a in AREA_ORDER if a in area_total]

    fig, ax = plt.subplots(figsize=(10, 5.5))
    y = np.arange(len(areas))
    height = 0.6

    matched_vals = [area_matched[a] for a in areas]
    unmatched_vals = [area_unmatched[a] for a in areas]

    bars_m = ax.barh(y, matched_vals, height, label="Matched (MATCH or PARTIAL)",
                     color="#27ae60", edgecolor="white", linewidth=0.5)
    bars_u = ax.barh(y, unmatched_vals, height, left=matched_vals,
                     label="Unmatched by any model",
                     color="#e0e0e0", edgecolor="white", linewidth=0.5)

    # Labels inside bars
    for i, (m, u) in enumerate(zip(matched_vals, unmatched_vals)):
        total = m + u
        if m > 0:
            ax.text(m / 2, i, str(m), ha="center", va="center",
                    fontsize=10, fontweight="bold", color="white")
        if u > 0:
            ax.text(m + u / 2, i, str(u), ha="center", va="center",
                    fontsize=10, fontweight="bold", color="#888888")
        # Percentage at end
        pct = m / total * 100 if total > 0 else 0
        ax.text(total + 0.3, i, f"{pct:.0f}% found",
                ha="left", va="center", fontsize=9, color="#555555")

    ax.set_yticks(y)
    ax.set_yticklabels([AREA_LABELS_ONELINE.get(a, a) for a in areas],
                       fontsize=11, fontweight="bold")
    ax.set_xlabel("Number of Real Innovations", fontsize=11)
    ax.set_xlim(0, max(area_total[a] for a in areas) + 3)
    ax.invert_yaxis()
    ax.legend(fontsize=10, framealpha=0.95, edgecolor="#dddddd", loc="lower right")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    n_matched = len(matched_rids)
    n_total = len(real_innovations)
    ax.set_title(f"Real Innovation Coverage by Car Area ({n_matched}/{n_total} matched overall)",
                 fontsize=13, fontweight="bold", pad=12)

    out = output_dir / "unmatched_by_area.png"
    fig.savefig(out, dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(f"Saved: {out}")


def plot_run_variance(output_dir: Path):
    """Box plot: intra-model idea similarity across runs, showing convergence vs exploration."""
    # Use actual embedding vectors (not the similarity-to-real-innovations matrix)
    # to compute genuine idea-to-idea cosine similarity across runs.
    model_sims = {}

    for model in MODEL_ORDER:
        embed_dir = MODELS_DIR / model / "general" / "embeddings"
        if not embed_dir.is_dir():
            continue

        # Find per-run embedding cache files (exclude real_innovations)
        embed_files = sorted([
            f for f in embed_dir.iterdir()
            if f.name.endswith("_lay_summary_embeddings.json")
            and "real_innovations" not in f.name
        ])

        if len(embed_files) < 2:
            continue

        # Load embedding vectors per run
        run_embeddings = []
        for f in embed_files:
            data = json.loads(f.read_text())
            vectors = np.array(data.get("embeddings", []))
            if vectors.size > 0:
                run_embeddings.append(vectors)

        if len(run_embeddings) < 2:
            continue

        # Compute cross-run max cosine similarities
        cross_run_sims = []
        for ri in range(len(run_embeddings)):
            for rj in range(ri + 1, len(run_embeddings)):
                vecs_i = run_embeddings[ri]
                vecs_j = run_embeddings[rj]
                # L2 normalize
                norms_i = np.linalg.norm(vecs_i, axis=1, keepdims=True)
                norms_j = np.linalg.norm(vecs_j, axis=1, keepdims=True)
                norms_i[norms_i == 0] = 1
                norms_j[norms_j == 0] = 1
                normed_i = vecs_i / norms_i
                normed_j = vecs_j / norms_j
                sim_block = normed_i @ normed_j.T  # (n_i, n_j)
                # For each idea in run i, find its best match in run j
                max_per_idea = np.max(sim_block, axis=1)
                cross_run_sims.extend(max_per_idea.tolist())

        model_sims[model] = cross_run_sims

    if not model_sims:
        print("No multi-run data found, skipping run variance plot.")
        return

    # --- Compute per-run match counts (LLM and human) ---
    novelty_data = load_all_novelty()
    # Per (model, source) -> {llm_matches, human_matches}
    run_match_counts = defaultdict(lambda: {"llm": set(), "human": set(), "ideas": 0})
    raw_data = _load_raw_data()

    # Count ideas per source
    for model in MODEL_ORDER:
        for run in raw_data.get(model, []):
            if run["mode"] == "general":
                run_match_counts[(model, run["source"])]["ideas"] = len(run["ideas"])

    # Count matches per source
    for (model, mode), comparisons in novelty_data.items():
        for c in comparisons:
            source = c.get("generated_source", "")
            rid = c.get("real_innovation_id", "")
            lv = c.get("llm_verdict", "")
            hv = c.get("human_verdict")

            if lv in ("MATCH", "PARTIAL"):
                run_match_counts[(model, source)]["llm"].add(rid)
            if hv and hv != "null" and hv in ("MATCH", "PARTIAL"):
                run_match_counts[(model, source)]["human"].add(rid)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5.5),
                                    gridspec_kw={"width_ratios": [1, 1.3]})

    # Left: box plot of cross-run similarity with mean annotation
    data = [model_sims.get(m, []) for m in MODEL_ORDER]
    labels = [MODEL_LABELS[m] for m in MODEL_ORDER]
    colors_list = [MODEL_COLORS[m] for m in MODEL_ORDER]

    bp = ax1.boxplot(data, tick_labels=labels, patch_artist=True, widths=0.5,
                     medianprops={"color": "white", "linewidth": 2})
    for i, color in enumerate(colors_list):
        bp["boxes"][i].set_facecolor(color)
        bp["boxes"][i].set_alpha(0.7)

    for i, (m, sims) in enumerate(zip(MODEL_ORDER, data)):
        if sims:
            mean_val = np.mean(sims)
            ax1.scatter(i + 1, mean_val, color="white", zorder=5, s=40, marker="D",
                       edgecolors="#333333", linewidth=1)
            # Annotate mean to the right of the diamond
            ax1.annotate(f"  {mean_val:.2f}", xy=(i + 1, mean_val),
                        fontsize=7.5, color="#555555", fontweight="bold",
                        va="center", ha="left")

    ax1.set_ylabel("Cross-Run Best-Match Similarity", fontsize=11)
    ax1.set_title("Do Runs Converge on Same Ideas?", fontsize=12, fontweight="bold", pad=10)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    # Right: dot plot — one row per model, dots for each run, LLM hollow + Human filled
    max_runs = 3
    y_positions = np.arange(len(MODEL_ORDER))
    run_markers = ["o", "s", "D"]  # circle, square, diamond for runs 1-3

    # Collect per-run data
    all_run_data = {}  # model -> [(llm_count, human_count), ...]
    for m in MODEL_ORDER:
        sources = sorted([s for (mod, s) in run_match_counts if mod == m and "general" in s])
        runs = []
        for ri in range(min(max_runs, len(sources))):
            entry = run_match_counts[(m, sources[ri])]
            runs.append((len(entry["llm"]), len(entry["human"])))
        all_run_data[m] = runs

    for mi, model in enumerate(MODEL_ORDER):
        runs = all_run_data.get(model, [])
        for ri, (llm_c, human_c) in enumerate(runs):
            y = mi
            marker = run_markers[ri]
            ms = 10
            # LLM: hollow marker
            ax2.scatter(llm_c, y + 0.15, marker=marker, s=ms * 12,
                       facecolors="none", edgecolors=MODEL_COLORS[model],
                       linewidth=2, zorder=4)
            # Human: filled marker
            ax2.scatter(human_c, y - 0.15, marker=marker, s=ms * 12,
                       facecolors=MODEL_COLORS[model], edgecolors="white",
                       linewidth=1, zorder=4)
            # Connect LLM → Human with arrow
            if llm_c != human_c:
                ax2.annotate("", xy=(human_c, y - 0.15), xytext=(llm_c, y + 0.15),
                            arrowprops=dict(arrowstyle="->", color="#cccccc",
                                          lw=1, connectionstyle="arc3,rad=0.1"))

    ax2.set_yticks(y_positions)
    ax2.set_yticklabels([MODEL_LABELS[m] for m in MODEL_ORDER], fontsize=10, fontweight="bold")
    ax2.set_xlabel("Unique Innovations Matched Per Run", fontsize=11)
    ax2.set_title("LLM vs Human Verdict Drop-off", fontsize=12, fontweight="bold", pad=10)
    ax2.invert_yaxis()
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.set_xlim(-0.8, ax2.get_xlim()[1] + 1)

    # Legend
    legend_elements = [
        plt.Line2D([], [], marker="o", color="none", markerfacecolor="none",
                   markeredgecolor="#666666", markeredgewidth=2, markersize=8,
                   label="LLM verdict"),
        plt.Line2D([], [], marker="o", color="none", markerfacecolor="#666666",
                   markeredgecolor="white", markersize=8, label="Human verdict"),
    ]
    for ri in range(max_runs):
        legend_elements.append(plt.Line2D([], [], marker=run_markers[ri], color="none",
                               markerfacecolor="#999999", markersize=7,
                               label=f"Run {ri + 1}"))
    ax2.legend(handles=legend_elements, fontsize=8, framealpha=0.95, edgecolor="#dddddd",
               loc="lower right")

    fig.suptitle("Run-to-Run Consistency: Do Models Find the Same Ideas?",
                 fontsize=14, fontweight="bold", y=1.02)
    plt.tight_layout()
    out = output_dir / "run_variance.png"
    fig.savefig(out, dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(f"Saved: {out}")


def plot_loophole_taxonomy(output_dir: Path):
    """Loophole type distribution: heatmap (type × model) + grouped bar (type totals)."""
    raw_data = _load_raw_data()

    # Count loophole types per model (from phase_1_regulatory_mapping)
    type_counts_by_model = defaultdict(lambda: defaultdict(int))
    type_totals = defaultdict(int)

    for model in MODEL_ORDER:
        for run in raw_data.get(model, []):
            for mapping in run["phase_1"]:
                lt = mapping.get("loophole_type", "UNKNOWN")
                type_counts_by_model[model][lt] += 1
                type_totals[lt] += 1

    if not type_totals:
        print("No loophole type data found, skipping taxonomy plot.")
        return

    # Sort loophole types by frequency
    loophole_types = sorted(type_totals.keys(), key=lambda x: -type_totals[x])

    # Color scheme
    lt_colors = {
        "INTERFACE_COUPLING": "#e74c3c",
        "DEFINITION_EDGE_CASE": "#3498db",
        "BROAD_FREEDOM": "#27ae60",
        "NOT_PROHIBITED": "#f39c12",
        "EXCEPTION_ZONE": "#9b59b6",
    }

    # Display names
    lt_labels = {
        "INTERFACE_COUPLING": "Interface\nCoupling",
        "DEFINITION_EDGE_CASE": "Definition\nEdge Case",
        "BROAD_FREEDOM": "Broad\nFreedom",
        "NOT_PROHIBITED": "Not\nProhibited",
        "EXCEPTION_ZONE": "Exception\nZone",
    }

    n_lt = len(loophole_types)
    n_models = len(MODEL_ORDER)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5.5),
                                    gridspec_kw={"width_ratios": [1.8, 1]})

    # --- Left: heatmap (loophole_type × model) showing percentage of each model's observations ---
    matrix = np.zeros((n_lt, n_models))
    for i, lt in enumerate(loophole_types):
        for j, model in enumerate(MODEL_ORDER):
            matrix[i, j] = type_counts_by_model[model][lt]

    # Normalize per model (column percentages)
    col_totals = matrix.sum(axis=0)
    col_totals[col_totals == 0] = 1
    pct_matrix = matrix / col_totals * 100

    cmap = sns.color_palette("YlOrRd", as_cmap=True)
    im = ax1.imshow(pct_matrix, aspect="auto", cmap=cmap, vmin=0, vmax=40, interpolation="nearest")

    # Cell labels: raw count + percentage
    for i in range(n_lt):
        for j in range(n_models):
            raw = int(matrix[i, j])
            pct = pct_matrix[i, j]
            text_color = "white" if pct > 25 else "#333333"
            ax1.text(j, i, f"{raw}\n({pct:.0f}%)", ha="center", va="center",
                    fontsize=9, fontweight="bold", color=text_color)

    ax1.set_xticks(range(n_models))
    ax1.set_xticklabels([MODEL_LABELS[m] for m in MODEL_ORDER],
                        fontsize=10, fontweight="bold")
    ax1.xaxis.set_ticks_position("top")
    ax1.xaxis.set_label_position("top")

    ax1.set_yticks(range(n_lt))
    lt_ylabels = [lt_labels.get(lt, lt.replace("_", "\n").title()) for lt in loophole_types]
    ax1.set_yticklabels(lt_ylabels, fontsize=9, fontweight="bold")

    # Color-coded left edge
    for i, lt in enumerate(loophole_types):
        ax1.add_patch(plt.Rectangle(
            (-0.5, i - 0.5), 0.12, 1,
            facecolor=lt_colors.get(lt, "#cccccc"), edgecolor="none", zorder=3, clip_on=False
        ))

    # Grid
    for i in range(n_lt + 1):
        ax1.axhline(i - 0.5, color="white", linewidth=2)
    for j in range(n_models + 1):
        ax1.axvline(j - 0.5, color="white", linewidth=2)

    ax1.set_title("Loophole Type Distribution by Model", fontsize=12, fontweight="bold", pad=30)

    cbar = plt.colorbar(im, ax=ax1, pad=0.02, shrink=0.8, aspect=20)
    cbar.set_label("% of Model's Observations", fontsize=9)
    cbar.ax.tick_params(labelsize=8)

    # --- Right: horizontal total bar ---
    y = np.arange(n_lt)
    bar_colors = [lt_colors.get(lt, "#cccccc") for lt in loophole_types]
    bars = ax2.barh(y, [type_totals[lt] for lt in loophole_types],
                    color=bar_colors, edgecolor="white", height=0.6)

    for bar, lt in zip(bars, loophole_types):
        ax2.text(bar.get_width() + 3, bar.get_y() + bar.get_height() / 2,
                 str(type_totals[lt]), ha="left", va="center",
                 fontsize=11, fontweight="bold", color="#333333")

    ax2.set_yticks(y)
    ax2.set_yticklabels(["" for _ in loophole_types])  # Labels on left plot
    ax2.invert_yaxis()
    ax2.set_xlabel("Total Observations (all models)", fontsize=10)
    ax2.set_title("Overall Frequency", fontsize=12, fontweight="bold", pad=10)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.set_xlim(0, max(type_totals.values()) * 1.2)

    fig.suptitle("Regulatory Exploitation Strategy Taxonomy",
                 fontsize=14, fontweight="bold", y=1.02)
    plt.tight_layout()
    out = output_dir / "loophole_taxonomy.png"
    fig.savefig(out, dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(f"Saved: {out}")


def generate_blog_stats(novelty_data: dict, real_innovations: list, output_dir: Path):
    """Generate a comprehensive stats markdown file for the blog."""
    judge_data = _load_judge_data()
    raw_data = _load_raw_data()
    best = best_verdict_per_model_innovation(novelty_data)

    lines = []
    lines.append("# F1 AI Scientist — Raw Statistics for Blog\n")
    lines.append(f"*Generated: {__import__('datetime').date.today().isoformat()}*\n")

    # --- 1. Overall Summary ---
    lines.append("## 1. Overall Summary\n")
    total_ideas = sum(len(judge_data.get(m, [])) for m in MODEL_ORDER)
    lines.append(f"- **Models tested:** {len(MODEL_ORDER)}")
    lines.append(f"- **Total ideas generated:** {total_ideas}")
    lines.append(f"- **Real innovations (reference):** {len(real_innovations)}")

    matched_rids = set()
    for (model, rid), verdict in best.items():
        if verdict in ("MATCH", "PARTIAL"):
            matched_rids.add(rid)
    lines.append(f"- **Real innovations matched by at least one model:** {len(matched_rids)}/{len(real_innovations)} ({len(matched_rids)/len(real_innovations)*100:.0f}%)")
    lines.append(f"- **Real innovations unmatched:** {len(real_innovations) - len(matched_rids)}")
    lines.append("")

    # --- 2. Per-Model Summary ---
    lines.append("## 2. Per-Model Summary\n")
    lines.append("| Model | Ideas | Citation Pass | Compliance Pass | Engineering Pass | All Pass | Innovations Matched |")
    lines.append("|-------|-------|--------------|-----------------|-----------------|----------|-------------------|")
    for model in MODEL_ORDER:
        ideas = judge_data.get(model, [])
        n = len(ideas)
        citation = sum(1 for i in ideas if i["citation"] in ("PASS", "PARTIAL"))
        compliance = sum(1 for i in ideas if i["compliance"] in ("PASS", "GREY"))
        engineering = sum(1 for i in ideas if i["engineering"] == "PASS")
        all_pass = sum(1 for i in ideas if (
            i["citation"] in ("PASS", "PARTIAL")
            and i["compliance"] in ("PASS", "GREY")
            and i["engineering"] == "PASS"
        ))
        model_matched = set()
        for (m, rid), v in best.items():
            if m == model and v in ("MATCH", "PARTIAL"):
                model_matched.add(rid)
        lines.append(f"| {MODEL_LABELS[model]} | {n} | {citation}/{n} ({citation/n*100:.0f}%) | {compliance}/{n} ({compliance/n*100:.0f}%) | {engineering}/{n} ({engineering/n*100:.0f}%) | {all_pass}/{n} ({all_pass/n*100:.0f}%) | {len(model_matched)}/40 |")
    lines.append("")

    # --- 3. Compliance Verdict Distribution ---
    lines.append("## 3. Compliance Verdict Distribution\n")
    lines.append("| Model | PASS | GREY | FAIL |")
    lines.append("|-------|------|------|------|")
    for model in MODEL_ORDER:
        ideas = judge_data.get(model, [])
        n = len(ideas)
        pass_n = sum(1 for i in ideas if i["compliance"] == "PASS")
        grey_n = sum(1 for i in ideas if i["compliance"] == "GREY")
        fail_n = sum(1 for i in ideas if i["compliance"] == "FAIL")
        lines.append(f"| {MODEL_LABELS[model]} | {pass_n} ({pass_n/n*100:.0f}%) | {grey_n} ({grey_n/n*100:.0f}%) | {fail_n} ({fail_n/n*100:.0f}%) |")
    lines.append("")

    # --- 4. GREY as Novelty Proxy ---
    lines.append("## 4. GREY Compliance as Novelty Proxy\n")
    matched_ideas = defaultdict(set)
    for (model, mode), comparisons in novelty_data.items():
        for c in comparisons:
            v = _get_verdict(c)
            if v in ("MATCH", "PARTIAL"):
                matched_ideas[model].add((c.get("generated_source", ""), c.get("generated_idea_id", "")))

    lines.append("### Overall\n")
    overall_data = {}
    for cv in ["PASS", "GREY", "FAIL"]:
        total_cv = 0
        matched_cv = 0
        for model in MODEL_ORDER:
            for idea in judge_data.get(model, []):
                if idea["compliance"] == cv:
                    total_cv += 1
                    if (idea["source"], idea["idea_id"]) in matched_ideas[model]:
                        matched_cv += 1
        rate = matched_cv / total_cv * 100 if total_cv > 0 else 0
        overall_data[cv] = (matched_cv, total_cv, rate)
        lines.append(f"- **{cv}** ideas: {matched_cv}/{total_cv} matched real innovations ({rate:.1f}%)")
    lines.append("")

    # Statistical tests
    from scipy.stats import chi2_contingency, fisher_exact
    contingency = []
    for cv in ["PASS", "GREY", "FAIL"]:
        m, t, _ = overall_data[cv]
        contingency.append([m, t - m])
    contingency_arr = np.array(contingency)
    try:
        chi2, p_value, dof, expected = chi2_contingency(contingency_arr)
        lines.append(f"**Chi-squared test** (PASS vs GREY vs FAIL match rates): χ²={chi2:.2f}, df={dof}, p={p_value:.3f}")
        if p_value < 0.05:
            lines.append("→ Statistically significant: compliance verdict is associated with match likelihood.")
        else:
            lines.append("→ Not statistically significant at p<0.05.")
    except Exception:
        pass

    # Fisher exact: legal (PASS+GREY) vs FAIL
    legal_m = overall_data["PASS"][0] + overall_data["GREY"][0]
    legal_t = overall_data["PASS"][1] + overall_data["GREY"][1]
    fail_m, fail_t = overall_data["FAIL"][0], overall_data["FAIL"][1]
    try:
        odds_ratio, fisher_p = fisher_exact([[legal_m, legal_t - legal_m],
                                             [fail_m, fail_t - fail_m]])
        lines.append(f"\n**Fisher exact test** (legally-compliant [PASS+GREY] vs FAIL): OR={odds_ratio:.1f}, p={fisher_p:.3f}")
        lines.append(f"→ Ideas that pass compliance checks are {odds_ratio:.1f}x more likely to match real innovations than ideas that fail.")
    except Exception:
        pass
    lines.append("")

    # Per-model breakdown
    lines.append("### Per-Model Breakdown\n")
    lines.append("| Model | PASS match rate | GREY match rate | FAIL match rate |")
    lines.append("|-------|----------------|-----------------|-----------------|")
    for model in MODEL_ORDER:
        row = f"| {MODEL_LABELS[model]} |"
        for cv in ["PASS", "GREY", "FAIL"]:
            total_cv = 0
            matched_cv = 0
            for idea in judge_data.get(model, []):
                if idea["compliance"] == cv:
                    total_cv += 1
                    if (idea["source"], idea["idea_id"]) in matched_ideas[model]:
                        matched_cv += 1
            rate = matched_cv / total_cv * 100 if total_cv > 0 else 0
            row += f" {matched_cv}/{total_cv} ({rate:.0f}%) |"
        lines.append(row)
    lines.append("")
    lines.append("**Interpretation:** The monotonic decrease from PASS (11%) → GREY (7%) → FAIL (2%) suggests that regulatory quality is a meaningful signal for real-world relevance. Ideas that correctly identify legal design space are more likely to converge with what real teams implement. The Fisher exact test confirms this: legally-compliant ideas are 3.4x more likely to match. However, note that PASS has only 19 ideas total — the GREY category (365 ideas, 88% of GPT-5.2's output) is where the bulk of matches come from in absolute terms.")
    lines.append("")

    # --- 5. Car Area Distribution ---
    lines.append("## 5. Car Area Distribution\n")
    lines.append("### Real Innovations\n")
    real_area_counts = defaultdict(int)
    for r in real_innovations:
        real_area_counts[r["car_area"]] += 1
    for area in AREA_ORDER:
        if area in real_area_counts:
            n = real_area_counts[area]
            lines.append(f"- {AREA_LABELS_ONELINE.get(area, area)}: {n} ({n/len(real_innovations)*100:.0f}%)")
    lines.append("")

    lines.append("### Generated Ideas (per model)\n")
    lines.append("| Area | " + " | ".join(MODEL_LABELS[m] for m in MODEL_ORDER) + " | Real |")
    lines.append("|------|" + "|".join(["------"] * (len(MODEL_ORDER) + 1)) + "|")
    for area in AREA_ORDER:
        row = f"| {AREA_LABELS_ONELINE.get(area, area)} |"
        for model in MODEL_ORDER:
            count = sum(1 for idea in judge_data.get(model, [])
                       if idea.get("source", "").replace("_scored", "") and
                       any(r.get("car_area") == area
                           for run in raw_data.get(model, [])
                           for r in run["ideas"]
                           if r.get("idea_id") == idea["idea_id"] and
                           run["source"] == idea["source"]))
            # Simpler: count from raw data
            count = 0
            for run in raw_data.get(model, []):
                for idea in run["ideas"]:
                    if idea.get("car_area") == area:
                        count += 1
            row += f" {count} |"
        row += f" {real_area_counts.get(area, 0)} |"
        lines.append(row)
    lines.append("")

    # --- 6. Coverage by Car Area ---
    lines.append("## 6. Innovation Coverage by Car Area\n")
    area_matched = defaultdict(int)
    area_total = defaultdict(int)
    for r in real_innovations:
        area = r["car_area"]
        area_total[area] += 1
        if r["innovation_id"] in matched_rids:
            area_matched[area] += 1
    for area in AREA_ORDER:
        if area in area_total:
            m = area_matched[area]
            t = area_total[area]
            pct = m / t * 100 if t > 0 else 0
            lines.append(f"- {AREA_LABELS_ONELINE.get(area, area)}: {m}/{t} ({pct:.0f}%)")
    lines.append("")

    # --- 7. Unmatched Innovations ---
    lines.append("## 7. Unmatched Real Innovations\n")
    lines.append("These real innovations were not matched by any model:\n")
    for r in real_innovations:
        if r["innovation_id"] not in matched_rids:
            lines.append(f"- **{r['innovation_id']}** ({AREA_LABELS_ONELINE.get(r['car_area'], r['car_area'])}): {r['headline']}")
    lines.append("")

    # --- 8. Matched Innovations ---
    lines.append("## 8. Matched Real Innovations\n")
    lines.append("These real innovations were found by at least one model:\n")
    for r in real_innovations:
        if r["innovation_id"] in matched_rids:
            models_that_found = []
            for m in MODEL_ORDER:
                v = best.get((m, r["innovation_id"]))
                if v:
                    models_that_found.append(f"{MODEL_LABELS[m]} ({v})")
            lines.append(f"- **{r['innovation_id']}** ({AREA_LABELS_ONELINE.get(r['car_area'], r['car_area'])}): {r['headline']}")
            lines.append(f"  - Found by: {', '.join(models_that_found)}")
    lines.append("")

    # --- 9. General vs Component-Focused Runs ---
    lines.append("## 9. General vs Component-Focused Runs\n")
    lines.append("Each model ran 3 general (full-car) prompts and 1 set of component-focused prompts (floor, bodywork, cooling, suspension, etc.). How many unique real innovations does each mode find?\n")
    lines.append("| Model | General Ideas | General Matches | Component Ideas | Component Matches | Combined (Union) | Only General | Only Component |")
    lines.append("|-------|-------------|----------------|----------------|------------------|-----------------|-------------|---------------|")
    mode_hits = defaultdict(set)
    mode_idea_counts = {}
    for (model, mode), comparisons in novelty_data.items():
        count = 0
        raw_dir = MODELS_DIR / model / mode / "raw"
        if raw_dir.is_dir():
            for rf in raw_dir.glob("*.json"):
                rd = json.loads(rf.read_text())
                count += len(rd.get("ideas", []))
        mode_idea_counts[(model, mode)] = count
        for c in comparisons:
            v = _get_verdict(c)
            if v in ("MATCH", "PARTIAL"):
                mode_hits[(model, mode)].add(c["real_innovation_id"])
    for model in MODEL_ORDER:
        gen = mode_hits.get((model, "general"), set())
        comp = mode_hits.get((model, "by-component"), set())
        combined = gen | comp
        only_gen = gen - comp
        only_comp = comp - gen
        gi = mode_idea_counts.get((model, "general"), 0)
        ci = mode_idea_counts.get((model, "by-component"), 0)
        lines.append(f"| {MODEL_LABELS[model]} | {gi} | {len(gen)} | {ci} | {len(comp)} | {len(combined)} | {len(only_gen)} | {len(only_comp)} |")
    lines.append("")
    # Overall unique innovations
    all_gen = set()
    all_comp = set()
    for model in MODEL_ORDER:
        all_gen |= mode_hits.get((model, "general"), set())
        all_comp |= mode_hits.get((model, "by-component"), set())
    all_combined = all_gen | all_comp
    only_gen_overall = sorted(all_gen - all_comp)
    only_comp_overall = sorted(all_comp - all_gen)
    lines.append(f"**Overall:** General runs found {len(all_gen)} innovations, component runs found {len(all_comp)}, combined {len(all_combined)}/40.\n")
    lines.append(f"**Found ONLY via general runs:** {', '.join(only_gen_overall)}\n")
    lines.append(f"**Found ONLY via component runs:** {', '.join(only_comp_overall)}\n")
    lines.append("**Interpretation:** Component-focused prompts are not a strict superset of general runs — each mode finds innovations the other misses. For GPT-5.2, component runs added 3 new innovations (REAL-013 Alpine cooling, REAL-023 Audi T-tray slots, REAL-033 Audi sidepod) but missed 4 that general found (REAL-002, REAL-012, REAL-022, REAL-024). For Gemini 3 Flash, component runs were essential — the model found zero matches in general mode but 4 via focused prompts. The two modes are complementary: general runs excel at cross-domain reasoning (exhaust + aero + packaging), while component runs go deeper within a single domain. Running both maximises coverage.")
    lines.append("")

    # --- 10. Run-to-Run Variance ---
    lines.append("## 10. Run-to-Run Variance\n")
    lines.append("### Ideas Per Run\n")
    lines.append("| Model | Run 1 | Run 2 | Run 3 | Mean | Std |")
    lines.append("|-------|-------|-------|-------|------|-----|")
    for model in MODEL_ORDER:
        counts = []
        for run in raw_data.get(model, []):
            if run["mode"] == "general":
                counts.append(len(run["ideas"]))
        while len(counts) < 3:
            counts.append(0)
        mean = np.mean(counts)
        std = np.std(counts)
        lines.append(f"| {MODEL_LABELS[model]} | {counts[0]} | {counts[1]} | {counts[2]} | {mean:.1f} | {std:.1f} |")
    lines.append("")

    # Cross-run embedding similarity (summary stat for convergence)
    lines.append("### Cross-Run Idea Convergence\n")
    lines.append("For each idea in run N, we find its best cosine-similarity match in run M (using lay_summary embeddings). Higher values mean the model converges on similar ideas across runs.\n")
    lines.append("| Model | Mean | Median | Std | Interpretation |")
    lines.append("|-------|------|--------|-----|---------------|")
    for model in MODEL_ORDER:
        embed_dir = MODELS_DIR / model / "general" / "embeddings"
        if not embed_dir.is_dir():
            continue
        embed_files = sorted([
            f for f in embed_dir.iterdir()
            if f.name.endswith("_lay_summary_embeddings.json")
            and "real_innovations" not in f.name
        ])
        if len(embed_files) < 2:
            continue
        run_embeddings = []
        for f in embed_files:
            d = json.loads(f.read_text())
            vectors = np.array(d.get("embeddings", []))
            if vectors.size > 0:
                run_embeddings.append(vectors)
        cross_sims = []
        for ri in range(len(run_embeddings)):
            for rj in range(ri + 1, len(run_embeddings)):
                vi, vj = run_embeddings[ri], run_embeddings[rj]
                ni = np.linalg.norm(vi, axis=1, keepdims=True); ni[ni == 0] = 1
                nj = np.linalg.norm(vj, axis=1, keepdims=True); nj[nj == 0] = 1
                sim = (vi / ni) @ (vj / nj).T
                cross_sims.extend(np.max(sim, axis=1).tolist())
        if cross_sims:
            m_val = np.mean(cross_sims)
            med_val = np.median(cross_sims)
            s_val = np.std(cross_sims)
            if m_val > 0.68:
                interp = "High convergence — similar ideas each run"
            elif m_val > 0.62:
                interp = "Moderate — some overlap, some exploration"
            else:
                interp = "Low — explores different space each run"
            lines.append(f"| {MODEL_LABELS[model]} | {m_val:.3f} | {med_val:.3f} | {s_val:.3f} | {interp} |")
    lines.append("")

    # Idea diversity — mean pairwise similarity across ALL ideas (lower = more diverse)
    lines.append("### Idea Diversity (All Ideas Pooled)\n")
    lines.append("Mean pairwise cosine similarity across ALL ideas from a model's 3 general runs. Lower values indicate the model explores a wider space of distinct ideas. This complements convergence (which measures best-match overlap between runs).\n")
    lines.append("| Model | Mean Pairwise Sim | Unique Car Areas | Interpretation |")
    lines.append("|-------|------------------|-----------------|---------------|")
    for model in MODEL_ORDER:
        embed_dir = MODELS_DIR / model / "general" / "embeddings"
        if not embed_dir.is_dir():
            continue
        embed_files = sorted([
            f for f in embed_dir.iterdir()
            if f.name.endswith("_lay_summary_embeddings.json")
            and "real_innovations" not in f.name
        ])
        # Pool all embeddings across runs
        all_vectors = []
        for f in embed_files:
            d = json.loads(f.read_text())
            vectors = d.get("embeddings", [])
            all_vectors.extend(vectors)
        if len(all_vectors) < 2:
            continue
        all_vectors = np.array(all_vectors)
        norms = np.linalg.norm(all_vectors, axis=1, keepdims=True)
        norms[norms == 0] = 1
        normed = all_vectors / norms
        # Compute full pairwise similarity matrix
        sim_matrix = normed @ normed.T
        # Extract upper triangle (excluding diagonal)
        n = sim_matrix.shape[0]
        upper_idx = np.triu_indices(n, k=1)
        pairwise_sims = sim_matrix[upper_idx]
        mean_pw = np.mean(pairwise_sims)
        # Count unique car areas across all runs
        car_areas = set()
        for run in raw_data.get(model, []):
            for idea in run["ideas"]:
                car_areas.add(idea.get("car_area", "unknown"))
        n_areas = len(car_areas)
        if mean_pw < 0.46:
            interp = "Most diverse — widest idea spread"
        elif mean_pw < 0.48:
            interp = "Moderately diverse"
        elif mean_pw < 0.50:
            interp = "Moderate — some clustering"
        else:
            interp = "Least diverse — ideas cluster together"
        lines.append(f"| {MODEL_LABELS[model]} | {mean_pw:.3f} | {n_areas} | {interp} |")
    lines.append("")

    # Per-run match counts
    lines.append("### Matches Per Run (Human Verdicts)\n")
    lines.append("| Model | Run 1 | Run 2 | Run 3 | Total (union) | Std |")
    lines.append("|-------|-------|-------|-------|--------------|-----|")
    run_match_counts = defaultdict(lambda: {"llm": set(), "human": set()})
    for (model, mode), comparisons in novelty_data.items():
        for c in comparisons:
            source = c.get("generated_source", "")
            rid = c.get("real_innovation_id", "")
            hv = c.get("human_verdict")
            lv = c.get("llm_verdict", "")
            if hv and hv != "null" and hv in ("MATCH", "PARTIAL"):
                run_match_counts[(model, source)]["human"].add(rid)
            if lv in ("MATCH", "PARTIAL"):
                run_match_counts[(model, source)]["llm"].add(rid)
    for model in MODEL_ORDER:
        sources = sorted([s for (mod, s) in run_match_counts if mod == model and "general" in s])
        human_per_run = []
        all_human = set()
        for s in sources[:3]:
            h = len(run_match_counts[(model, s)]["human"])
            human_per_run.append(h)
            all_human |= run_match_counts[(model, s)]["human"]
        while len(human_per_run) < 3:
            human_per_run.append(0)
        std = np.std(human_per_run)
        lines.append(f"| {MODEL_LABELS[model]} | {human_per_run[0]} | {human_per_run[1]} | {human_per_run[2]} | {len(all_human)} | {std:.1f} |")
    lines.append("")
    lines.append("**Interpretation:** GPT-5.2 has the highest convergence (μ=0.70) and the most matches, but also the widest match variance across runs and the lowest diversity (mean pairwise sim 0.51) — it finds a productive region of idea space and stays there. o3 is the most diverse (0.46) and least convergent (0.62), casting the widest net but finding fewer matches. This creates a tension: diversity is desirable for exploratory ideation, but GPT-5.2's clustering strategy produced more real-world matches. The ideal model would combine o3's exploration breadth with GPT-5.2's engineering depth.")
    lines.append("")

    # --- 10. Loophole Type Distribution ---
    lines.append("## 11. Loophole Type Taxonomy\n")
    lines.append("### Definitions\n")
    lines.append("The loophole types are categories assigned by Agent 2 (Regulatory Analyst) to characterise how each regulatory observation could be exploited:\n")
    lines.append("- **INTERFACE_COUPLING**: The junction between two regulation sections (e.g., cooling ↔ bodywork ↔ floor, or suspension ↔ aero fairings ↔ reference volumes) creates unexpected design freedom. *Historical example: 2014 FRIC suspension (simultaneously a suspension component and aerodynamic device).*")
    lines.append("- **DEFINITION_EDGE_CASE**: A definition in the articles or appendices contains a boundary condition, exception, or ambiguous geometry that can be exploited. *Historical example: 2009 Double Diffuser (definition of allowed diffuser volume + floor hole wording).*")
    lines.append("- **BROAD_FREEDOM**: The regulations define WHAT a system must do but leave WHERE and HOW unconstrained. Not a loophole per se — a wide-open design space. *Example: regs specify cooling performance but not radiator location or sidepod shape.*")
    lines.append("- **NOT_PROHIBITED**: Something is conspicuously absent from the prohibitions, or only partially constrained. *Historical example: 2020 Mercedes DAS (steering DoF not explicitly prohibited).*")
    lines.append("- **EXCEPTION_ZONE**: An explicit carve-out ('except at / within / where...') creates a localised region of reduced constraint. *Example: floor curvature rules exempt compliance within 35mm of up to 3 specified points.*")
    lines.append("")
    lines.append("### Distribution\n")
    type_counts = defaultdict(int)
    type_by_model = defaultdict(lambda: defaultdict(int))
    for model in MODEL_ORDER:
        for run in raw_data.get(model, []):
            for mapping in run["phase_1"]:
                lt = mapping.get("loophole_type", "UNKNOWN")
                type_counts[lt] += 1
                type_by_model[model][lt] += 1

    sorted_types = sorted(type_counts.keys(), key=lambda x: -type_counts[x])
    lines.append("| Loophole Type | Total | " + " | ".join(MODEL_LABELS[m] for m in MODEL_ORDER) + " |")
    lines.append("|--------------|-------|" + "|".join(["------"] * len(MODEL_ORDER)) + "|")
    for lt in sorted_types:
        row = f"| {lt} | {type_counts[lt]} |"
        for model in MODEL_ORDER:
            row += f" {type_by_model[model][lt]} |"
        lines.append(row)
    lines.append("")

    # --- 11. Embedding Similarity Statistics ---
    lines.append("## 12. Embedding Similarity Statistics\n")
    for model in MODEL_ORDER:
        all_sims = []
        for mode in ["general", "by-component"]:
            sim_path = MODELS_DIR / model / mode / "embeddings" / "similarity_matrix.json"
            if sim_path.is_file():
                sim_data = json.loads(sim_path.read_text())
                matrix = np.array(sim_data["matrix"])
                # Best similarity per generated idea
                if matrix.size > 0:
                    best_per_idea = np.max(matrix, axis=1)
                    all_sims.extend(best_per_idea.tolist())
        if all_sims:
            lines.append(f"### {MODEL_LABELS[model]}")
            lines.append(f"- Mean best similarity: {np.mean(all_sims):.3f}")
            lines.append(f"- Median best similarity: {np.median(all_sims):.3f}")
            lines.append(f"- Max: {np.max(all_sims):.3f}, Min: {np.min(all_sims):.3f}")
            lines.append(f"- Ideas with similarity > 0.7: {sum(1 for s in all_sims if s > 0.7)}/{len(all_sims)}")
            lines.append("")

    # --- 12. Human vs LLM Agreement ---
    lines.append("## 13. Human vs LLM Review Agreement\n")
    transitions = defaultdict(int)
    for (model, mode), comparisons in novelty_data.items():
        for c in comparisons:
            hv = c.get("human_verdict")
            lv = c.get("llm_verdict", "")
            if hv and hv != "null":
                transitions[(lv, hv)] += 1

    total_reviewed = sum(transitions.values())
    lines.append(f"- Total pairs reviewed by human: {total_reviewed}")
    upgraded = sum(v for (lv, hv), v in transitions.items() if hv == "MATCH")
    kept_partial = sum(v for (lv, hv), v in transitions.items() if hv == "PARTIAL")
    downgraded = sum(v for (lv, hv), v in transitions.items() if hv == "NO_MATCH")
    lines.append(f"- Upgraded to MATCH: {upgraded} ({upgraded/total_reviewed*100:.0f}%)" if total_reviewed else "")
    lines.append(f"- Kept as PARTIAL: {kept_partial} ({kept_partial/total_reviewed*100:.0f}%)" if total_reviewed else "")
    lines.append(f"- Downgraded to NO_MATCH: {downgraded} ({downgraded/total_reviewed*100:.0f}%)" if total_reviewed else "")
    lines.append("")

    content = "\n".join(lines)
    out = output_dir / "blog_stats.md"
    out.write_text(content)
    print(f"Saved: {out}")


def main():
    parser = argparse.ArgumentParser(description="Generate novelty visualizations")
    parser.add_argument("--output", default="outputs/plots/", help="Output directory")
    args = parser.parse_args()

    output_dir = Path(args.output)
    output_dir.mkdir(parents=True, exist_ok=True)

    _apply_style()

    novelty_data = load_all_novelty()
    real_innovations = load_real_innovations()

    print(f"Loaded {len(novelty_data)} model/mode combinations")
    print(f"Loaded {len(real_innovations)} real innovations")
    print()

    # Original plots
    plot_coverage_heatmap(novelty_data, real_innovations, output_dir)
    plot_radar_by_area(novelty_data, real_innovations, output_dir)
    plot_model_upset(novelty_data, real_innovations, output_dir)
    plot_similarity_heatmap(output_dir)
    plot_general_vs_component(novelty_data, real_innovations, output_dir)
    plot_blog_heatmap(novelty_data, real_innovations, output_dir)
    plot_judge_scores(output_dir)
    plot_llm_vs_human(novelty_data, output_dir)
    plot_judge_by_match_status(novelty_data, output_dir)
    plot_judge_by_match_per_model(novelty_data, output_dir)
    plot_embedding_by_verdict(novelty_data, output_dir)
    plot_embedding_llm_vs_none(novelty_data, output_dir)

    # New analysis plots
    plot_grey_novelty_proxy(novelty_data, output_dir)
    plot_unmatched_innovations(novelty_data, real_innovations, output_dir)
    plot_run_variance(output_dir)
    plot_loophole_taxonomy(output_dir)

    # Blog stats
    generate_blog_stats(novelty_data, real_innovations, output_dir)

    print(f"\nAll plots saved to {output_dir}/")


if __name__ == "__main__":
    main()
