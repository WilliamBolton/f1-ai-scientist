"""Stage 4b Layer 1: Embedding similarity comparison.

Compares generated ideas against real innovations using embeddings.

Usage:
    python embed_and_compare.py --generated outputs/raw/ --reference reference/real_innovations.json
    python embed_and_compare.py --generated outputs/raw/ --reference reference/real_innovations.json --heatmap
"""

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import api_utils

PROJECT_ROOT = Path(__file__).parent.parent

# Fallback mapping: car_area → regulation article prefixes
# Used for real innovations that don't have explicit relevant_articles
CAR_AREA_TO_ARTICLE_PREFIX = {
    "aero_floor": ["C3"],
    "aero_front_wing": ["C3"],
    "aero_rear_wing": ["C3"],
    "aero_bodywork": ["C3"],
    "powertrain": ["C5"],
    "energy_recovery": ["C5"],
    "suspension": ["C10"],
    "cooling": ["C7"],
    "transmission": ["C9"],
    "electronics": ["C8"],
    "other": [],
}


def file_hash(path: str) -> str:
    """Compute SHA-256 hash of a file (first 12 chars)."""
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()[:12]


def normalize_article(article: str) -> str | None:
    """Extract the article number from a string (e.g. 'C3.5.2' from 'C3.5.2(a)')."""
    match = re.match(r"(C\d+(?:\.\d+)*)", str(article).strip())
    return match.group(1) if match else None


def articles_overlap(idea: dict, real_innovation: dict) -> bool:
    """Check if a generated idea and real innovation relate to the same regulation area.

    Uses hierarchical article matching: 'C3' matches 'C3.5.2' (ancestor contains descendant),
    but 'C3.5' does NOT match 'C3.11.4' (different sub-sections).
    This means coarse real innovation entries (e.g. relevant_articles: ['C3']) still match
    any generated idea citing C3.x, while specific entries (e.g. ['C3.5']) only match
    ideas that cite C3.5.x — filtering out floor ideas from rear wing real innovations.
    """
    # Support both old (nested regulatory_basis) and new (flat enabling_articles) formats
    flat_enabling = idea.get("enabling_articles", [])
    cited = idea.get("regulatory_basis", {})
    nested_enabling = cited.get("enabling_articles", [])
    constraining = cited.get("constraining_articles", [])
    idea_articles = (flat_enabling or nested_enabling) + constraining
    idea_norms = [normalize_article(a) for a in idea_articles]
    idea_norms = [a for a in idea_norms if a]

    real_articles = real_innovation.get("relevant_articles", [])
    if real_articles:
        real_norms = [normalize_article(a) for a in real_articles]
        real_norms = [a for a in real_norms if a]
    else:
        car_area = real_innovation.get("car_area", "other")
        real_norms = list(CAR_AREA_TO_ARTICLE_PREFIX.get(car_area, []))

    # If either side has no articles, allow comparison (permissive fallback)
    if not idea_norms or not real_norms:
        return True

    # Hierarchical containment: one article is an ancestor/descendant of the other
    # C3 matches C3.5.2 (real ancestor covers idea descendant)
    # C3.5 matches C3.5.2 (real is more specific, still covers idea)
    # C3.5 does NOT match C3.11.4 (different branch)
    for idea_art in idea_norms:
        for real_art in real_norms:
            if idea_art.startswith(real_art) or real_art.startswith(idea_art):
                return True

    return False


def get_or_cache_embeddings(
    items: list,
    text_field: str,
    cache_key: str,
    output_dir: Path,
    embedding_model: str,
    fallback_field: str | None = None,
) -> list:
    """Get embeddings, using cache if available.

    text_field: primary field to embed (e.g. 'lay_summary').
    fallback_field: used if text_field is missing or empty on an item (e.g. 'performance_mechanism').
    Cache key includes the text_field name so switching fields invalidates the cache.
    """
    # Include field name in cache path so changing fields doesn't silently reuse stale cache
    cache_path = output_dir / f"{cache_key}_{text_field}_embeddings.json"

    # Check cache
    if cache_path.exists():
        with open(cache_path) as f:
            cached = json.load(f)
        if cached.get("count") == len(items) and cached.get("text_field") == text_field:
            print(f"  Using cached embeddings: {cache_path.name}")
            return cached["embeddings"]

    # Compute embeddings — use fallback field if primary is missing/empty
    def get_text(item):
        t = item.get(text_field, "")
        if not t and fallback_field:
            t = item.get(fallback_field, "")
        return t

    texts = [get_text(item) for item in items]
    if not texts:
        return []

    missing = sum(1 for t in texts if not t)
    if missing:
        print(f"  Warning: {missing}/{len(texts)} items missing '{text_field}'"
              + (f", using '{fallback_field}' fallback" if fallback_field else ""))

    print(f"  Embedding {len(texts)} texts with {embedding_model}...")

    # Batch in groups of 100 (API limit)
    all_embeddings = []
    batch_size = 100
    for i in range(0, len(texts), batch_size):
        batch = texts[i : i + batch_size]
        embeddings = api_utils.get_embeddings(batch, model=embedding_model)
        all_embeddings.extend(embeddings)

    # Cache
    cache_data = {
        "cache_key": cache_key,
        "text_field": text_field,
        "embedding_model": embedding_model,
        "count": len(items),
        "embeddings": all_embeddings,
    }
    with open(cache_path, "w") as f:
        json.dump(cache_data, f)
    print(f"  Cached to {cache_path.name}")

    return all_embeddings


def compute_similarity_matrix(gen_embeddings: list, real_embeddings: list) -> np.ndarray:
    """Compute cosine similarity between all pairs."""
    gen_matrix = np.array(gen_embeddings)
    real_matrix = np.array(real_embeddings)

    # Normalize
    gen_norms = np.linalg.norm(gen_matrix, axis=1, keepdims=True)
    real_norms = np.linalg.norm(real_matrix, axis=1, keepdims=True)

    gen_normed = gen_matrix / np.where(gen_norms > 0, gen_norms, 1)
    real_normed = real_matrix / np.where(real_norms > 0, real_norms, 1)

    return gen_normed @ real_normed.T


def generate_heatmap(
    matrix: np.ndarray,
    gen_labels: list,
    real_labels: list,
    gen_areas: list,
    real_areas: list,
    output_path: str,
):
    """Generate a similarity heatmap as PNG."""
    import matplotlib.pyplot as plt
    import seaborn as sns

    # Sort by car_area for grouping
    gen_order = sorted(range(len(gen_areas)), key=lambda i: gen_areas[i])
    real_order = sorted(range(len(real_areas)), key=lambda i: real_areas[i])

    sorted_matrix = matrix[gen_order][:, real_order]
    sorted_gen_labels = [gen_labels[i] for i in gen_order]
    sorted_real_labels = [real_labels[i] for i in real_order]

    # Truncate labels for readability
    sorted_gen_labels = [l[:50] for l in sorted_gen_labels]
    sorted_real_labels = [l[:50] for l in sorted_real_labels]

    fig_height = max(8, len(sorted_gen_labels) * 0.3)
    fig_width = max(10, len(sorted_real_labels) * 0.5)

    fig, ax = plt.subplots(figsize=(fig_width, fig_height))
    sns.heatmap(
        sorted_matrix,
        xticklabels=sorted_real_labels,
        yticklabels=sorted_gen_labels,
        cmap="YlOrRd",
        vmin=0,
        vmax=1,
        ax=ax,
        linewidths=0.5,
    )
    ax.set_xlabel("Real Innovations")
    ax.set_ylabel("Generated Ideas")
    ax.set_title("Embedding Similarity: Generated Ideas vs Real Innovations")
    plt.xticks(rotation=45, ha="right", fontsize=7)
    plt.yticks(fontsize=7)
    plt.tight_layout()
    plt.savefig(output_path, dpi=150, bbox_inches="tight")
    plt.close()
    print(f"  Heatmap saved to {output_path}")


def main():
    parser = argparse.ArgumentParser(
        description="Embedding similarity comparison (Stage 4b Layer 1)"
    )
    parser.add_argument("--generated", required=True, help="Directory of raw output JSONs")
    parser.add_argument("--reference", required=True, help="Path to real_innovations.json")
    parser.add_argument("--threshold", type=float, default=0.0,
                        help="Minimum cosine similarity floor for shortlisting (default: 0.0 = no floor). "
                             "When --top-k is used, threshold acts as an additional minimum filter. "
                             "Set to e.g. 0.5 to also require a minimum similarity in top-k mode.")
    parser.add_argument("--top-k", type=int, default=3,
                        help="For each real innovation, shortlist the top-k most similar generated ideas, "
                             "and for each generated idea, shortlist the top-k most similar real innovations. "
                             "Union of both sets forms the candidate pairs (then articles_overlap is applied). "
                             "Set to 0 to disable top-k and use --threshold only (legacy mode).")
    parser.add_argument("--embedding-model", default="text-embedding-3-small")
    parser.add_argument("--output", default="outputs/embeddings/", help="Output directory")
    parser.add_argument("--heatmap", action="store_true", help="Generate similarity heatmap")
    parser.add_argument("--api", default="openai", help="Embeddings always use OpenAI")
    args = parser.parse_args()

    output_dir = Path(args.output)
    output_dir.mkdir(parents=True, exist_ok=True)

    # Load real innovations
    print("Loading real innovations...")
    with open(args.reference) as f:
        real_innovations = json.load(f)
    print(f"  {len(real_innovations)} real innovations")

    # Embed real innovations — prefer lay_summary, fall back to technical_mechanism
    real_embeddings = get_or_cache_embeddings(
        real_innovations, "lay_summary", "real_innovations",
        output_dir, args.embedding_model,
        fallback_field="technical_mechanism",
    )

    # Load and embed generated ideas
    gen_dir = Path(args.generated)
    gen_files = sorted(gen_dir.glob("*.json"))
    gen_files = [f for f in gen_files if not f.name.endswith("_meta.json")]

    all_ideas = []
    all_embeddings = []
    all_sources = []

    for gen_file in gen_files:
        with open(gen_file) as f:
            data = json.load(f)

        ideas = data.get("ideas", [])
        if not ideas:
            continue

        cache_key = f"{gen_file.stem}_{file_hash(str(gen_file))}"
        embeddings = get_or_cache_embeddings(
            ideas, "lay_summary", cache_key,
            output_dir, args.embedding_model,
            fallback_field="performance_mechanism",
        )

        for idea, emb in zip(ideas, embeddings):
            all_ideas.append(idea)
            all_embeddings.append(emb)
            all_sources.append(gen_file.stem)

    print(f"\n  Total generated ideas: {len(all_ideas)}")

    if not all_ideas or not real_innovations:
        print("Need both generated ideas and real innovations to compare.")
        sys.exit(1)

    # Compute similarity matrix
    print("\nComputing similarity matrix...")
    matrix = compute_similarity_matrix(all_embeddings, real_embeddings)

    # Save full matrix
    matrix_data = {
        "generated_labels": [f"{s}/{i.get('idea_id', '?')}" for s, i in zip(all_sources, all_ideas)],
        "real_labels": [i.get("innovation_id", "?") for i in real_innovations],
        "matrix": matrix.tolist(),
    }
    matrix_path = output_dir / "similarity_matrix.json"
    bak = api_utils.backup_if_exists(matrix_path)
    if bak:
        print(f"  Backed up old matrix to {bak.name}")
    with open(matrix_path, "w") as f:
        json.dump(matrix_data, f, indent=2)
    print(f"  Saved matrix to {matrix_path.name}")

    # Build candidate pairs via top-k or threshold
    candidate_pairs = set()  # (i, j) index pairs

    if args.top_k > 0:
        print(f"\nShortlisting via top-k={args.top_k} per real innovation and per generated idea...")

        # For each real innovation: top-k generated ideas
        for j in range(len(real_innovations)):
            col = matrix[:, j]
            top_indices = np.argsort(col)[::-1][:args.top_k]
            for i in top_indices:
                if float(matrix[i, j]) >= args.threshold and articles_overlap(all_ideas[i], real_innovations[j]):
                    candidate_pairs.add((i, j))

        # For each generated idea: top-k real innovations
        for i in range(len(all_ideas)):
            row = matrix[i, :]
            top_indices = np.argsort(row)[::-1][:args.top_k]
            for j in top_indices:
                if float(matrix[i, j]) >= args.threshold and articles_overlap(all_ideas[i], real_innovations[j]):
                    candidate_pairs.add((i, j))

        print(f"  Candidate pairs after top-k union + articles_overlap: {len(candidate_pairs)}")
    else:
        # Legacy threshold-only mode
        print(f"\nShortlisting via threshold >= {args.threshold}...")
        for i in range(len(all_ideas)):
            for j in range(len(real_innovations)):
                if float(matrix[i, j]) >= args.threshold and articles_overlap(all_ideas[i], real_innovations[j]):
                    candidate_pairs.add((i, j))

    # Build shortlisted from candidate pairs
    shortlisted = []
    for (i, j) in candidate_pairs:
        sim = float(matrix[i, j])
        idea = all_ideas[i]
        real = real_innovations[j]
        idea_area = idea.get("car_area", "other")
        real_area = real.get("car_area", "other")
        shortlisted.append({
            "generated_idea_id": idea.get("idea_id", f"IDEA-{i}"),
            "generated_headline": idea.get("headline", ""),
            "generated_source": all_sources[i],
            "generated_car_area": idea_area,
            "real_innovation_id": real.get("innovation_id", f"REAL-{j}"),
            "real_headline": real.get("headline", ""),
            "real_car_area": real_area,
            "cosine_similarity": round(sim, 4),
            "area_match": idea_area == real_area,
        })

    # Sort by similarity descending
    shortlisted.sort(key=lambda x: x["cosine_similarity"], reverse=True)

    shortlist_path = output_dir / "shortlisted_pairs.json"
    bak = api_utils.backup_if_exists(shortlist_path)
    if bak:
        print(f"  Backed up old shortlist to {bak.name}")
    with open(shortlist_path, "w") as f:
        json.dump(shortlisted, f, indent=2)

    mode_desc = f"top-k={args.top_k}" if args.top_k > 0 else f"sim >= {args.threshold}"
    print(f"\n  Shortlisted pairs ({mode_desc}): {len(shortlisted)}")
    print(f"  Saved to {shortlist_path.name}")

    # Summary stats
    if matrix.size > 0:
        print(f"\n  Similarity stats:")
        print(f"    Min: {matrix.min():.4f}")
        print(f"    Max: {matrix.max():.4f}")
        print(f"    Mean: {matrix.mean():.4f}")
        print(f"    Median: {np.median(matrix):.4f}")

    # Heatmap
    if args.heatmap:
        print("\nGenerating heatmap...")
        gen_labels = [f"{i.get('idea_id', '?')}: {i.get('headline', '?')}" for i in all_ideas]
        real_labels = [f"{i.get('innovation_id', '?')}: {i.get('headline', '?')}" for i in real_innovations]
        gen_areas = [i.get("car_area", "other") for i in all_ideas]
        real_areas = [i.get("car_area", "other") for i in real_innovations]

        heatmap_path = PROJECT_ROOT / "blog" / "similarity_heatmap.png"
        heatmap_path.parent.mkdir(parents=True, exist_ok=True)
        generate_heatmap(matrix, gen_labels, real_labels, gen_areas, real_areas, str(heatmap_path))

    print("\nDone.")


if __name__ == "__main__":
    main()
