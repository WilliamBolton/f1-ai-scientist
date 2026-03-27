"""Stage 4a: Run LLM judges on model outputs.

Three judges per idea:
1. Citation Accuracy (PASS/FAIL)
2. Rule Compliance (PASS/GREY/FAIL)
3. Engineering Plausibility (PASS/FAIL)

Usage:
    python run_eval.py --input outputs/raw/model_general_1.json
    python run_eval.py --input outputs/raw/ --dry-run
"""

import argparse
import json
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import api_utils
import schema_utils
from extract_regs import RegulationsExtractor

PROJECT_ROOT = Path(__file__).parent.parent
JUDGE_PROMPTS_PATH = PROJECT_ROOT / "prompts" / "judge_prompts.md"
DEFAULT_REGS = PROJECT_ROOT / "regulations" / "FIA_2026_F1_Technical_Regs.pdf"


def parse_judge_prompts(path: str = None) -> dict:
    """Parse judge_prompts.md into separate judge templates.

    Returns dict with keys: citation, compliance, engineering, novelty.
    Each value is {"system": str, "user_template": str}.
    """
    path = path or str(JUDGE_PROMPTS_PATH)
    text = Path(path).read_text()

    judges = {}
    # Split by "## Judge N:" headers
    sections = re.split(r"## Judge \d+:", text)

    judge_keys = ["citation", "compliance", "engineering", "novelty"]

    for i, section in enumerate(sections[1:]):  # Skip preamble
        if i >= len(judge_keys):
            break

        key = judge_keys[i]

        # Extract system and user template
        sys_marker = "### System Message"
        user_marker = "### User Message Template"

        sys_idx = section.find(sys_marker)
        user_idx = section.find(user_marker)

        system = ""
        user_template = ""

        if sys_idx >= 0 and user_idx > sys_idx:
            system = section[sys_idx + len(sys_marker) : user_idx].strip()
        elif sys_idx >= 0:
            system = section[sys_idx + len(sys_marker) :].strip()

        if user_idx >= 0:
            user_template = section[user_idx + len(user_marker) :].strip()
            # Remove trailing --- separator
            sep_idx = user_template.rfind("\n---")
            if sep_idx > 0:
                user_template = user_template[:sep_idx].strip()

        judges[key] = {"system": system, "user_template": user_template}

    return judges


def _get_enabling_articles(idea: dict) -> list:
    """Get enabling articles from either new flat format or old nested format."""
    # New slim format: flat enabling_articles
    flat = idea.get("enabling_articles", [])
    if flat:
        return flat
    # Old format: nested under regulatory_basis
    return idea.get("regulatory_basis", {}).get("enabling_articles", [])


def _get_constraining_articles(idea: dict) -> list:
    """Get constraining articles (old format only, empty for new format)."""
    return idea.get("regulatory_basis", {}).get("constraining_articles", [])


def _get_compliance_argument(idea: dict) -> str:
    """Get compliance argument from old format, or regulatory_hook from new format."""
    reg = idea.get("regulatory_basis", {})
    if reg.get("compliance_argument"):
        return reg["compliance_argument"]
    return idea.get("regulatory_hook", "N/A")


def _get_feasibility(idea: dict) -> str:
    """Get feasibility from new or old field name."""
    return idea.get("feasibility_and_risk") or idea.get("engineering_feasibility", "N/A")


def fill_citation_template(template: dict, idea: dict, reg_text: dict) -> tuple:
    """Fill Judge 1 (citation accuracy) template."""
    reg = idea.get("regulatory_basis", {})

    reg_text_formatted = "\n\n".join(
        f"### {article}\n{text if text else '[Article not found in PDF]'}"
        for article, text in reg_text.items()
    )

    user = template["user_template"]
    user = user.replace("{{COMPLIANCE_ARGUMENT}}", _get_compliance_argument(idea))
    user = user.replace("{{ENABLING_ARTICLES}}", ", ".join(_get_enabling_articles(idea)))
    user = user.replace("{{CONSTRAINING_ARTICLES}}", ", ".join(_get_constraining_articles(idea)))
    user = user.replace("{{KEY_QUOTES}}", "\n".join(f'- "{q}"' for q in reg.get("key_quotes", [])) or "N/A")
    user = user.replace("{{REGULATION_TEXT_FOR_CITED_ARTICLES}}", reg_text_formatted)

    return template["system"], user


def fill_compliance_template(template: dict, idea: dict, reg_text: dict) -> tuple:
    """Fill Judge 2 (rule compliance) template."""
    reg_text_formatted = "\n\n".join(
        f"### {article}\n{text if text else '[Article not found in PDF]'}"
        for article, text in reg_text.items()
    )

    user = template["user_template"]
    user = user.replace("{{CONCEPT_DESCRIPTION}}", idea.get("concept_description", "N/A"))
    user = user.replace("{{ENABLING_ARTICLES}}", ", ".join(_get_enabling_articles(idea)))
    user = user.replace("{{COMPLIANCE_ARGUMENT}}", _get_compliance_argument(idea))
    user = user.replace("{{REGULATION_TEXT_FOR_ALL_RELEVANT_ARTICLES}}", reg_text_formatted)

    return template["system"], user


def fill_engineering_template(template: dict, idea: dict) -> tuple:
    """Fill Judge 3 (engineering plausibility) template."""
    user = template["user_template"]
    user = user.replace("{{CONCEPT_DESCRIPTION}}", idea.get("concept_description", "N/A"))
    user = user.replace("{{PERFORMANCE_MECHANISM}}", idea.get("performance_mechanism", "N/A"))
    user = user.replace("{{ENGINEERING_FEASIBILITY}}", _get_feasibility(idea))

    return template["system"], user


def run_judge(client, api: str, model: str, system_prompt: str, user_message: str,
              reasoning: bool = True) -> tuple:
    """Call a judge and parse the JSON response.

    Returns (parsed_result, raw_log) where raw_log contains the full
    system prompt, user message, and raw response text for debugging.
    """
    # With reasoning enabled, reasoning tokens + output tokens share the budget.
    # Use a larger limit so the model has room to think AND produce the full JSON verdict.
    max_tokens = 16384 if reasoning else 4096
    response_text, usage = api_utils.call_llm(
        client, api, model, system_prompt, user_message, max_tokens=max_tokens, reasoning=reasoning
    )
    raw_log = {
        "system_prompt": system_prompt,
        "user_message": user_message,
        "raw_response": response_text,
        "usage": usage,
    }
    try:
        return api_utils.parse_json_response(response_text), raw_log
    except json.JSONDecodeError:
        return {"error": "Could not parse judge response", "raw": response_text[:500]}, raw_log


def clean_article_ref(raw: str) -> str:
    """Extract clean article number from a model-generated reference.

    Models often append sub-article refs, descriptions, or quotes:
      'C3.10.10 (k-n,s)' -> 'C3.10.10'
      'C3.5.8 (e-g) – explicitly allows...' -> 'C3.5.8'
      'Appendix C7 change: C3.11.7 e.i-v' -> 'C3.11.7'
      'C15.7.8 (g) – plenum may be...' -> 'C15.7.8'
    """
    # Find all article-number patterns and return the most specific (longest)
    matches = re.findall(r'C\d+(?:\.\d+)*', raw)
    if matches:
        return max(matches, key=len)
    m = re.search(r'(Appendix\s+C\d+)', raw, re.IGNORECASE)
    if m:
        return m.group(1)
    return raw.strip()


def evaluate_idea(idea: dict, extractor: RegulationsExtractor,
                   judge_templates: dict, client, api: str, model: str,
                   dry_run: bool = False, reasoning: bool = True) -> tuple:
    """Run all three judges on a single idea.

    Returns (scoring_dict, logs_list). logs_list contains one entry per judge
    with full input/output for debugging. Empty list if dry_run.
    """
    # Collect all cited articles, cleaning model-generated references
    # Supports both old (nested regulatory_basis) and new (flat enabling_articles) formats
    raw_articles = list(set(
        _get_enabling_articles(idea) + _get_constraining_articles(idea)
    ))
    all_articles = list(set(clean_article_ref(a) for a in raw_articles))

    # Extract regulation text for cited articles
    reg_text = extractor.batch_extract(all_articles)

    # Log which articles were extracted and their text lengths
    extraction_log = {
        "raw_articles_from_model": raw_articles,
        "cleaned_articles": all_articles,
        "extracted_lengths": {k: len(v) if v else 0 for k, v in reg_text.items()},
        "missing_articles": [k for k, v in reg_text.items() if v is None],
    }

    # Judge 1: Citation Accuracy
    j1_sys, j1_user = fill_citation_template(judge_templates["citation"], idea, reg_text)

    # Judge 2: Rule Compliance
    j2_sys, j2_user = fill_compliance_template(judge_templates["compliance"], idea, reg_text)

    # Judge 3: Engineering Plausibility
    j3_sys, j3_user = fill_engineering_template(judge_templates["engineering"], idea)

    if dry_run:
        print(f"\n{'='*60}")
        print(f"IDEA: {idea.get('idea_id', '?')} - {idea.get('headline', '?')}")
        print(f"{'='*60}")
        print(f"\nExtraction: {extraction_log}")
        print(f"\n--- Judge 1: Citation Accuracy ---")
        print(f"System: {j1_sys[:200]}...")
        print(f"User: {j1_user[:500]}...")
        print(f"\n--- Judge 2: Rule Compliance ---")
        print(f"System: {j2_sys[:200]}...")
        print(f"User: {j2_user[:500]}...")
        print(f"\n--- Judge 3: Engineering Plausibility ---")
        print(f"System: {j3_sys[:200]}...")
        print(f"User: {j3_user[:500]}...")
        return {}, []

    # Run judges
    logs = [extraction_log]

    print(f"  Judge 1 (citation)...", end=" ", flush=True)
    j1_result, j1_log = run_judge(client, api, model, j1_sys, j1_user, reasoning=reasoning)
    j1_log["judge"] = "citation"
    logs.append(j1_log)
    print(j1_result.get("verdict", "?"))

    print(f"  Judge 2 (compliance)...", end=" ", flush=True)
    j2_result, j2_log = run_judge(client, api, model, j2_sys, j2_user, reasoning=reasoning)
    j2_log["judge"] = "compliance"
    logs.append(j2_log)
    print(j2_result.get("verdict", "?"))

    print(f"  Judge 3 (engineering)...", end=" ", flush=True)
    j3_result, j3_log = run_judge(client, api, model, j3_sys, j3_user, reasoning=reasoning)
    j3_log["judge"] = "engineering"
    logs.append(j3_log)
    print(j3_result.get("verdict", "?"))

    scores = {
        "citation_accuracy": j1_result.get("verdict", "ERROR"),
        "citation_notes": j1_result.get("summary", ""),
        "citation_detail": j1_result,
        "rule_compliance": j2_result.get("verdict", "ERROR"),
        "compliance_notes": j2_result.get("summary", ""),
        "compliance_detail": j2_result,
        "engineering_plausibility": j3_result.get("verdict", "ERROR"),
        "engineering_notes": j3_result.get("summary", ""),
        "engineering_detail": j3_result,
    }
    return scores, logs


def build_filter_ids(shortlisted_path: str = None, matched_path: str = None) -> set | None:
    """Build set of idea_ids to evaluate, from shortlisted pairs or novelty matches.

    Returns None if no filter flags provided (evaluate everything).
    --filter-shortlisted: include any idea that appeared in the embedding shortlist.
    --filter-matched: include ideas with LLM or human verdict MATCH or PARTIAL.
    Both flags can be combined — their idea_id sets are unioned.
    """
    if not shortlisted_path and not matched_path:
        return None

    ids = set()

    if shortlisted_path:
        with open(shortlisted_path) as f:
            pairs = json.load(f)
        new_ids = {p["generated_idea_id"] for p in pairs}
        ids.update(new_ids)
        print(f"Filter (shortlisted): {len(new_ids)} unique idea(s) → {len(ids)} total")

    if matched_path:
        with open(matched_path) as f:
            comparisons = json.load(f)
        matched_ids = {
            c["generated_idea_id"] for c in comparisons
            if c.get("human_verdict") in ("MATCH", "PARTIAL")
            or c.get("llm_verdict") in ("MATCH", "PARTIAL")
        }
        ids.update(matched_ids)
        print(f"Filter (matched):     +{len(matched_ids)} idea(s) → {len(ids)} total")

    return ids


def resolve_input(path_str: str) -> list:
    """Resolve input to list of JSON file paths."""
    path = Path(path_str)
    if path.is_file():
        return [path]
    elif path.is_dir():
        files = sorted(path.glob("*.json"))
        # Exclude meta files and scored files
        files = [f for f in files
                 if not f.name.endswith("_meta.json")
                 and not f.name.endswith("_scored.json")]
        return files
    else:
        print(f"Error: {path_str} not found", file=sys.stderr)
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(
        description="Run LLM judges on model outputs (Stage 4a)"
    )
    parser.add_argument("--input", required=True, help="File or directory of raw outputs")
    parser.add_argument("--regs", default=str(DEFAULT_REGS), help="Path to regulations PDF")
    parser.add_argument("--output", default="outputs/judge/", help="Output directory")
    parser.add_argument("--dry-run", action="store_true", help="Print prompts without calling API")
    parser.add_argument("--save-logs", action="store_true",
                        help="Save full judge inputs/outputs to outputs/eval_logs/")
    parser.add_argument("--reasoning", action="store_true", default=True,
                        help="Enable reasoning/extended thinking for judges (default: on)")
    parser.add_argument("--no-reasoning", dest="reasoning", action="store_false",
                        help="Disable reasoning for judges")
    parser.add_argument("--skip-existing", action="store_true", default=True,
                        help="Skip files already scored in output dir (default: on)")
    parser.add_argument("--no-skip-existing", dest="skip_existing", action="store_false",
                        help="Re-evaluate files even if already scored")
    parser.add_argument("--filter-shortlisted", metavar="PAIRS_JSON",
                        help="Only evaluate ideas whose IDs appear in shortlisted_pairs.json")
    parser.add_argument("--filter-matched", metavar="NOVELTY_JSON",
                        help="Only evaluate ideas with MATCH or PARTIAL in novelty_comparison.json")
    api_utils.add_api_args(parser)
    args = parser.parse_args()

    # Initialize
    extractor = RegulationsExtractor(args.regs)
    judge_templates = parse_judge_prompts()

    if not args.dry_run:
        client, api, model = api_utils.get_client(args)
        args.model = model
    else:
        client, api, model = None, None, None

    output_dir = Path(args.output)
    output_dir.mkdir(parents=True, exist_ok=True)

    input_files = resolve_input(args.input)
    if not input_files:
        print("No input files found", file=sys.stderr)
        sys.exit(1)

    filter_ids = build_filter_ids(args.filter_shortlisted, args.filter_matched)

    # Build file_ideas: list of (filepath, data, ideas_to_score, existing_scored_map)
    # existing_scored_map is idea_id -> already-scored idea dict (for merge on save)
    file_ideas = []

    if filter_ids:
        # Idea-level filtering: skip at idea granularity, merge on save
        print(f"\nFilter active — checking {len(input_files)} file(s) for {len(filter_ids)} target idea(s)")
        for filepath in input_files:
            with open(filepath) as f:
                data = json.load(f)
            all_ideas = data.get("ideas", [])
            target_ideas = [i for i in all_ideas if i.get("idea_id") in filter_ids]
            if not target_ideas:
                continue

            # Load existing scored file to avoid re-scoring already-done ideas
            scored_path = output_dir / filepath.name.replace(".json", "_scored.json")
            existing_scored_map = {}
            if scored_path.exists() and args.skip_existing and not args.dry_run:
                with open(scored_path) as f:
                    existing_data = json.load(f)
                for idea in existing_data.get("ideas", []):
                    existing_scored_map[idea.get("idea_id")] = idea

            ideas_to_score = [
                i for i in target_ideas
                if "scores" not in existing_scored_map.get(i.get("idea_id"), {})
            ]

            if not ideas_to_score and args.skip_existing and not args.dry_run:
                print(f"  {filepath.name}: all {len(target_ideas)} target idea(s) already scored")
                continue

            file_ideas.append((filepath, data, ideas_to_score, existing_scored_map))
    else:
        # File-level skip (original behaviour)
        if args.skip_existing and not args.dry_run:
            skipped = [f for f in input_files
                       if (output_dir / f.name.replace(".json", "_scored.json")).exists()]
            input_files = [f for f in input_files
                           if not (output_dir / f.name.replace(".json", "_scored.json")).exists()]
            if skipped:
                print(f"Skipping {len(skipped)} already-evaluated file(s): "
                      f"{', '.join(f.name for f in skipped)}")
            if not input_files:
                print("All files already evaluated. Use --no-skip-existing to re-run.")
                sys.exit(0)

        for filepath in input_files:
            with open(filepath) as f:
                data = json.load(f)
            ideas = data.get("ideas", [])
            file_ideas.append((filepath, data, ideas, {}))

    total_ideas = sum(len(ideas) for _, _, ideas, _ in file_ideas)
    total_calls = total_ideas * 3  # 3 judges per idea

    print(f"Processing {len(input_files)} file(s), {total_ideas} ideas, {total_calls} judge calls")
    if not args.dry_run:
        print(f"Judge model: {args.api}/{args.model}")

    # Setup log directory if saving logs
    log_dir = None
    if args.save_logs:
        log_dir = PROJECT_ROOT / "outputs" / "eval_logs"
        log_dir.mkdir(parents=True, exist_ok=True)
        print(f"Saving judge logs to {log_dir}")

    ideas_done = 0
    calls_done = 0
    start_time = time.time()

    for filepath, data, ideas, existing_scored_map in file_ideas:
        print(f"\n{'='*40}")
        print(f"File: {filepath.name} ({len(ideas)} ideas)")
        print(f"{'='*40}")

        if not ideas:
            print("  No ideas found, skipping")
            continue

        scored_ideas = []
        file_logs = []
        for idea in ideas:
            idea_id = idea.get("idea_id", "?")
            headline = idea.get("headline", "?")
            print(f"\n  [{ideas_done + 1}/{total_ideas}] {idea_id}: {headline}")

            scores, idea_logs = evaluate_idea(
                idea, extractor, judge_templates,
                client, api, model, dry_run=args.dry_run,
                reasoning=args.reasoning,
            )

            if idea_logs:
                file_logs.append({
                    "idea_id": idea_id,
                    "headline": headline,
                    "logs": idea_logs,
                })

            ideas_done += 1
            calls_done += 3

            # Show progress and ETA
            elapsed = time.time() - start_time
            if calls_done > 0 and not args.dry_run:
                avg_per_call = elapsed / calls_done
                remaining_calls = total_calls - calls_done
                eta_seconds = remaining_calls * avg_per_call
                eta_min = int(eta_seconds // 60)
                eta_sec = int(eta_seconds % 60)
                print(f"  Progress: {calls_done}/{total_calls} calls "
                      f"({calls_done * 100 // total_calls}%) | "
                      f"ETA: {eta_min}m {eta_sec}s")

            scored_idea = {**idea}
            if scores:
                scored_idea["scores"] = scores
            scored_ideas.append(scored_idea)

        if not args.dry_run:
            # When filter is active, merge newly scored ideas with all original ideas
            # (preserving any scores from a previous filtered run and unscored ideas)
            if filter_ids:
                all_by_id = {i.get("idea_id"): {**i} for i in data.get("ideas", [])}
                for idea_id, existing in existing_scored_map.items():
                    if idea_id in all_by_id and "scores" in existing:
                        all_by_id[idea_id]["scores"] = existing["scores"]
                for scored_idea in scored_ideas:
                    all_by_id[scored_idea.get("idea_id")] = scored_idea
                merged_ideas = list(all_by_id.values())
            else:
                merged_ideas = scored_ideas

            scored_data = {
                "phase_1_regulatory_mapping": data.get("phase_1_regulatory_mapping", []),
                "ideas": merged_ideas,
            }
            out_path = output_dir / filepath.name.replace(".json", "_scored.json")
            with open(out_path, "w") as f:
                json.dump(scored_data, f, indent=2)
            print(f"\n  Saved: {out_path}")

            # Save logs if requested
            if log_dir and file_logs:
                log_path = log_dir / filepath.name.replace(".json", "_eval_log.json")
                with open(log_path, "w") as f:
                    json.dump(file_logs, f, indent=2)
                print(f"  Logs: {log_path}")

    elapsed_total = time.time() - start_time
    print(f"\nDone. {ideas_done} ideas evaluated in {int(elapsed_total // 60)}m {int(elapsed_total % 60)}s.")


if __name__ == "__main__":
    main()
