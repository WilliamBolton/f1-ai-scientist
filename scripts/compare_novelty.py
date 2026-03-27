"""Stage 4b Layers 2+3: LLM novelty matching + interactive human review.

Layer 2: Run Judge 4 (novelty matching) on shortlisted pairs from embed_and_compare.py.
Layer 3: Interactive human review of LLM-judged pairs.

Usage:
    python compare_novelty.py --pairs outputs/embeddings/shortlisted_pairs.json --reference reference/real_innovations.json
    python compare_novelty.py --review --output outputs/novelty_comparison.json
"""

import argparse
import json
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import api_utils

PROJECT_ROOT = Path(__file__).parent.parent
JUDGE_PROMPTS_PATH = PROJECT_ROOT / "prompts" / "judge_prompts.md"


def load_novelty_judge_template() -> dict:
    """Load Judge 4 (novelty matching) template from judge_prompts.md."""
    text = JUDGE_PROMPTS_PATH.read_text()

    # Find Judge 4 section
    marker = "## Judge 4:"
    idx = text.find(marker)
    if idx == -1:
        raise ValueError("Could not find Judge 4 section in judge_prompts.md")

    section = text[idx:]

    sys_marker = "### System Message"
    user_marker = "### User Message Template"

    sys_idx = section.find(sys_marker)
    user_idx = section.find(user_marker)

    system = ""
    user_template = ""

    if sys_idx >= 0 and user_idx > sys_idx:
        system = section[sys_idx + len(sys_marker) : user_idx].strip()

    if user_idx >= 0:
        user_template = section[user_idx + len(user_marker) :].strip()

    return {"system": system, "user_template": user_template}


def load_idea_from_outputs(idea_id: str, source_file: str, generated_dir: Path | None = None) -> dict | None:
    """Load a specific idea from an output file.

    Args:
        idea_id: The idea ID to find (e.g., "IDEA-011")
        source_file: The source file stem (e.g., "gpt-5.2_general_1")
        generated_dir: Directory containing the generated output files.
                       If None, falls back to outputs/raw/.
    """
    raw_dir = generated_dir if generated_dir else PROJECT_ROOT / "outputs" / "raw"

    # Try the source file
    candidates = [
        raw_dir / f"{source_file}.json",
        raw_dir.parent / "judge" / f"{source_file}_scored.json",
    ]

    for path in candidates:
        if path.exists():
            with open(path) as f:
                data = json.load(f)
            for idea in data.get("ideas", []):
                if idea.get("idea_id") == idea_id:
                    return idea

    # Fallback: search all JSON files in the raw dir
    for path in raw_dir.glob("*.json"):
        if path.name.endswith("_meta.json"):
            continue
        with open(path) as f:
            data = json.load(f)
        for idea in data.get("ideas", []):
            if idea.get("idea_id") == idea_id:
                return idea

    return None


def generate_report(results: list, real_lookup: dict, output_dir: Path, generated_dir: Path | None = None):
    """Generate enriched JSON + markdown report for MATCH and PARTIAL pairs."""
    interesting = [r for r in results if r.get("llm_verdict") in ("MATCH", "PARTIAL")]

    if not interesting:
        print("\nNo MATCH or PARTIAL verdicts to report.")
        return

    # Sort: MATCHes first, then PARTIALs, then by similarity
    interesting.sort(key=lambda x: (x["llm_verdict"] != "MATCH", -x["cosine_similarity"]))

    # Enrich with full data from both sides
    enriched = []
    for r in interesting:
        idea = load_idea_from_outputs(r["generated_idea_id"], r.get("generated_source", ""), generated_dir=generated_dir)
        real = real_lookup.get(r["real_innovation_id"], {})

        entry = {
            "verdict": r["llm_verdict"],
            "confidence": r["llm_confidence"],
            "cosine_similarity": r["cosine_similarity"],
            "explanation": r["llm_similarity_explanation"],
            "human_review_note": r.get("llm_human_review_note", ""),
            "generated_idea": {
                "idea_id": r["generated_idea_id"],
                "source_file": r.get("generated_source", ""),
                "headline": r.get("generated_headline", ""),
                "lay_summary": idea.get("lay_summary", "") if idea else "",
                "concept_description": idea.get("concept_description", "") if idea else "",
                "performance_mechanism": idea.get("performance_mechanism", "") if idea else "",
                "car_area": r.get("generated_car_area", ""),
                "risk_rating": idea.get("risk_rating", "") if idea else "",
                "engineering_feasibility": idea.get("engineering_feasibility", "") if idea else "",
            },
            "real_innovation": {
                "innovation_id": r["real_innovation_id"],
                "headline": r.get("real_headline", ""),
                "description": real.get("description", ""),
                "technical_mechanism": real.get("technical_mechanism", ""),
                "car_area": r.get("real_car_area", ""),
                "teams": real.get("teams", []),
                "source_publication": real.get("source_publication", ""),
                "source_url": real.get("source_url", ""),
                "confidence": real.get("confidence", ""),
            },
        }
        enriched.append(entry)

    # Save enriched JSON
    json_path = output_dir / "novelty_matches_report.json"
    bak = api_utils.backup_if_exists(json_path)
    if bak:
        print(f"  Backed up old report JSON to {bak.name}")
    with open(json_path, "w") as f:
        json.dump(enriched, f, indent=2)
    print(f"  Report JSON: {json_path}")

    # Generate markdown
    md_lines = [
        "# Novelty Matching Report",
        "",
        f"**Total pairs evaluated:** {len(results)}  ",
        f"**Matches:** {sum(1 for r in interesting if r['llm_verdict'] == 'MATCH')}  ",
        f"**Partial matches:** {sum(1 for r in interesting if r['llm_verdict'] == 'PARTIAL')}  ",
        f"**No match:** {sum(1 for r in results if r.get('llm_verdict') == 'NO_MATCH')}",
        "",
        "---",
        "",
    ]

    for i, entry in enumerate(enriched, 1):
        verdict_badge = "MATCH" if entry["verdict"] == "MATCH" else "PARTIAL"
        gen = entry["generated_idea"]
        real = entry["real_innovation"]

        md_lines.extend([
            f"## {i}. [{verdict_badge}] {gen['headline']}",
            "",
            f"**Cosine similarity:** {entry['cosine_similarity']:.4f} | "
            f"**Confidence:** {entry['confidence']}",
            "",
            "### AI-Generated Idea",
            "",
            f"- **ID:** {gen['idea_id']} (from `{gen['source_file']}`)",
            f"- **Car area:** {gen['car_area']}",
            f"- **Risk rating:** {gen['risk_rating']}",
            "",
            f"**In plain English:** {gen['lay_summary']}" if gen.get('lay_summary') else "",
            "",
            f"**Concept:** {gen['concept_description']}",
            "",
            f"**Performance mechanism:** {gen['performance_mechanism']}",
            "",
            f"**Engineering feasibility:** {gen['engineering_feasibility']}",
            "",
            "### Real Innovation",
            "",
            f"- **ID:** {real['innovation_id']}",
            f"- **Teams:** {', '.join(real['teams']) if real['teams'] else 'Unknown'}",
            f"- **Car area:** {real['car_area']}",
            f"- **Source:** [{real['source_publication']}]({real['source_url']}) ({real['confidence']})" if real.get('source_url') else f"- **Source:** {real['source_publication']} ({real['confidence']})",
            "",
            f"**Description:** {real['description']}",
            "",
            f"**Technical mechanism:** {real['technical_mechanism']}",
            "",
            "### Why they match",
            "",
            f"{entry['explanation']}",
            "",
        ])

        if entry.get("human_review_note"):
            md_lines.extend([
                f"> **Review note:** {entry['human_review_note']}",
                "",
            ])

        md_lines.extend(["---", ""])

    md_path = output_dir / "novelty_matches_report.md"
    bak = api_utils.backup_if_exists(md_path)
    if bak:
        print(f"  Backed up old report markdown to {bak.name}")
    with open(md_path, "w") as f:
        f.write("\n".join(md_lines))
    print(f"  Report markdown: {md_path}")


def run_llm_judge(args):
    """Run Judge 4 on all shortlisted pairs."""
    gen_dir = Path(args.generated) if hasattr(args, 'generated') and args.generated else None

    with open(args.pairs) as f:
        pairs = json.load(f)

    with open(args.reference) as f:
        real_innovations = json.load(f)

    # Build lookup
    real_lookup = {i["innovation_id"]: i for i in real_innovations}

    template = load_novelty_judge_template()
    client, api, model = api_utils.get_client(args)
    args.model = model

    # Load existing results so we can skip already-judged pairs
    # Key includes headline so stale results from a previous generation
    # (where IDEA-008 was a different concept) don't carry over.
    output_path = Path(args.output)
    existing_results = []
    already_judged = set()
    if output_path.exists():
        with open(output_path) as f:
            existing_results = json.load(f)
        already_judged = {
            (r["generated_idea_id"], r["real_innovation_id"], r.get("generated_headline", ""))
            for r in existing_results
            if r.get("llm_verdict") and r["llm_verdict"] != "ERROR"
        }
        if already_judged:
            print(f"Loaded {len(existing_results)} existing results "
                  f"({len(already_judged)} already judged — will skip)")

    new_pairs = [p for p in pairs
                 if (p["generated_idea_id"], p["real_innovation_id"], p.get("generated_headline", "")) not in already_judged]
    skipped = len(pairs) - len(new_pairs)
    if skipped:
        print(f"Skipping {skipped} already-judged pair(s)")

    print(f"Running novelty judge on {len(new_pairs)} new pair(s) "
          f"(of {len(pairs)} total shortlisted)")
    print(f"Judge model: {api}/{model}")

    results = []
    start_time = time.time()

    for i, pair in enumerate(new_pairs):
        idea_id = pair["generated_idea_id"]
        real_id = pair["real_innovation_id"]
        sim = pair["cosine_similarity"]

        print(f"\n  [{i+1}/{len(new_pairs)}] {idea_id} vs {real_id} (sim: {sim:.4f})")

        # Load full idea
        idea = load_idea_from_outputs(idea_id, pair.get("generated_source", ""), generated_dir=gen_dir)
        real = real_lookup.get(real_id)

        if not idea:
            print(f"    WARNING: Could not find idea {idea_id}")
            continue
        if not real:
            print(f"    WARNING: Could not find innovation {real_id}")
            continue

        # Build real innovations list for the prompt (just the matched one + context)
        real_list = json.dumps([{
            "innovation_id": real["innovation_id"],
            "headline": real["headline"],
            "description": real["description"],
            "technical_mechanism": real["technical_mechanism"],
            "car_area": real["car_area"],
            "teams": real["teams"],
        }], indent=2)

        # Fill template
        user = template["user_template"]
        user = user.replace("{{HEADLINE}}", idea.get("headline", "N/A"))
        user = user.replace("{{CONCEPT_DESCRIPTION}}", idea.get("concept_description", "N/A"))
        user = user.replace("{{PERFORMANCE_MECHANISM}}", idea.get("performance_mechanism", "N/A"))
        user = user.replace("{{CAR_AREA}}", idea.get("car_area", "N/A"))
        user = user.replace("{{REAL_INNOVATIONS_LIST}}", real_list)

        response_text, usage = api_utils.call_llm(
            client, api, model, template["system"], user, max_tokens=2048
        )

        try:
            verdict = api_utils.parse_json_response(response_text)
        except json.JSONDecodeError:
            verdict = {"error": "parse_failed", "raw": response_text[:500]}

        result = {
            **pair,
            "llm_verdict": verdict.get("preliminary_verdict", "ERROR"),
            "llm_similarity_explanation": verdict.get("similarity_explanation", ""),
            "llm_confidence": verdict.get("confidence", "low"),
            "llm_human_review_note": verdict.get("human_review_note", ""),
            "human_verdict": None,
            "human_notes": None,
        }

        print(f"    LLM verdict: {result['llm_verdict']} ({result['llm_confidence']})")
        results.append(result)

        elapsed = time.time() - start_time
        done = i + 1
        remaining = len(new_pairs) - done
        avg = elapsed / done
        eta_sec = int(remaining * avg)
        print(f"    Progress: {done}/{len(new_pairs)} ({done * 100 // len(new_pairs)}%) | "
              f"ETA: {eta_sec // 60}m {eta_sec % 60}s")

    # Merge new results with existing and save
    output_path.parent.mkdir(parents=True, exist_ok=True)
    all_results = existing_results + results
    bak = api_utils.backup_if_exists(output_path)
    if bak:
        print(f"\nBacked up old novelty_comparison.json to {bak.name}")
    with open(output_path, "w") as f:
        json.dump(all_results, f, indent=2)
    print(f"\nSaved {len(all_results)} results to {output_path} "
          f"({len(results)} new, {len(existing_results)} carried over)")

    # Generate enriched report for matches/partials (across all results, not just new)
    generate_report(all_results, real_lookup, output_path.parent, generated_dir=gen_dir)


def interactive_review(output_path: str, review_all: bool = False,
                       generated_dir: Path | None = None, reference_path: str | None = None):
    """Interactive human review of LLM-judged pairs."""
    path = Path(output_path)
    if not path.exists():
        print(f"File not found: {output_path}")
        sys.exit(1)

    with open(path) as f:
        results = json.load(f)

    # Load real innovations for lay_summary lookup
    real_lookup = {}
    if reference_path:
        ref = Path(reference_path)
        if ref.exists():
            with open(ref) as f:
                real_lookup = {i["innovation_id"]: i for i in json.load(f)}

    # Filter to unreviewed — by default only show MATCH/PARTIAL (use --review-all for everything)
    unreviewed = [r for r in results if r.get("human_verdict") is None]
    if not review_all:
        unreviewed = [r for r in unreviewed
                      if r.get("llm_verdict") in ("MATCH", "PARTIAL")]
        print(f"Total pairs: {len(results)}, Unreviewed MATCH/PARTIAL: {len(unreviewed)}")
        print(f"  (use --review-all to include NO_MATCH pairs)")
    else:
        print(f"Total pairs: {len(results)}, Unreviewed: {len(unreviewed)}")

    if not unreviewed:
        print("All pairs have been reviewed!")
        return

    for i, result in enumerate(unreviewed):
        print(f"\n{'='*60}")
        print(f"  [{i+1}/{len(unreviewed)}]")
        print(f"  Generated: {result['generated_idea_id']} — {result.get('generated_headline', '?')}")
        print(f"  Real:      {result['real_innovation_id']} — {result.get('real_headline', '?')}")
        print(f"  Embedding similarity: {result['cosine_similarity']:.4f}")
        print(f"  Car areas: {result.get('generated_car_area', '?')} vs {result.get('real_car_area', '?')}")

        # Show lay summaries
        idea = load_idea_from_outputs(
            result["generated_idea_id"],
            result.get("generated_source", ""),
            generated_dir=generated_dir,
        )
        gen_summary = (idea.get("lay_summary") or idea.get("performance_mechanism", "")) if idea else ""
        real = real_lookup.get(result["real_innovation_id"], {})
        real_summary = real.get("lay_summary") or real.get("technical_mechanism", "")

        if gen_summary:
            print(f"\n  AI concept:  {gen_summary}")
        if real_summary:
            print(f"  Real innov:  {real_summary}")

        print(f"\n  LLM Verdict: {result.get('llm_verdict', '?')} (confidence: {result.get('llm_confidence', '?')})")
        print(f"  LLM Explanation: {result.get('llm_similarity_explanation', 'N/A')}")
        if result.get("llm_human_review_note"):
            print(f"  LLM Note for reviewer: {result['llm_human_review_note']}")

        while True:
            choice = input("\n  Your verdict? [m]atch / [p]artial / [n]o match / [s]kip: ").strip().lower()
            if choice in ("m", "match"):
                result["human_verdict"] = "MATCH"
                break
            elif choice in ("p", "partial"):
                result["human_verdict"] = "PARTIAL"
                break
            elif choice in ("n", "no", "no match"):
                result["human_verdict"] = "NO_MATCH"
                break
            elif choice in ("s", "skip"):
                break
            else:
                print("  Invalid choice. Use m/p/n/s.")

        if result.get("human_verdict"):
            notes = input("  Notes (or Enter to skip): ").strip()
            if notes:
                result["human_notes"] = notes

    # Save
    with open(path, "w") as f:
        json.dump(results, f, indent=2)

    reviewed = len([r for r in results if r.get("human_verdict")])
    print(f"\nSaved. {reviewed}/{len(results)} pairs reviewed.")


def main():
    parser = argparse.ArgumentParser(
        description="LLM novelty matching + human review (Stage 4b Layers 2+3)"
    )
    parser.add_argument("--pairs", help="Path to shortlisted_pairs.json")
    parser.add_argument("--generated", help="Directory containing generated output JSON files (default: outputs/raw/)")
    parser.add_argument("--reference", default="reference/real_innovations.json")
    parser.add_argument("--review", action="store_true", help="Interactive review mode (MATCH/PARTIAL only)")
    parser.add_argument("--review-all", action="store_true", help="Interactive review of ALL pairs including NO_MATCH")
    parser.add_argument("--regenerate-report", action="store_true",
                        help="Regenerate report files from existing novelty_comparison.json (no LLM calls)")
    parser.add_argument("--output", default="outputs/novelty_comparison.json")
    api_utils.add_api_args(parser)
    args = parser.parse_args()

    if args.review or args.review_all:
        gen_dir = Path(args.generated) if args.generated else None
        interactive_review(args.output, review_all=args.review_all,
                           generated_dir=gen_dir, reference_path=args.reference)
    elif args.regenerate_report:
        output_path = Path(args.output)
        if not output_path.exists():
            parser.error(f"No existing results at {args.output} — run LLM judge first")
        with open(output_path) as f:
            results = json.load(f)
        with open(args.reference) as f:
            real_innovations = json.load(f)
        real_lookup = {i["innovation_id"]: i for i in real_innovations}
        print(f"Loaded {len(results)} existing results from {output_path}")
        gen_dir = Path(args.generated) if args.generated else None
        generate_report(results, real_lookup, output_path.parent, generated_dir=gen_dir)
    elif args.pairs:
        run_llm_judge(args)
    else:
        parser.error("Must specify --pairs, --review, or --regenerate-report")


if __name__ == "__main__":
    main()
