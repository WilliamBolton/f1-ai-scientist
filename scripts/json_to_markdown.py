"""Convert scored JSON outputs to human-readable markdown documents."""

import argparse
import json
import sys
from pathlib import Path


def render_idea(idea: dict, index: int) -> str:
    """Render a single idea as a markdown section."""
    lines = []

    idea_id = idea.get("idea_id", f"IDEA-{index:03d}")
    headline = idea.get("headline", "Untitled")
    risk = idea.get("risk_rating", "unknown")
    car_area = idea.get("car_area", "unknown")

    lines.append(f"## {idea_id}: {headline}")
    lines.append("")
    lines.append(f"**Car Area:** {car_area}")
    if risk and risk != "unknown":
        lines.append(f"**Risk Rating:** {risk}")
    lines.append("")

    # Lay Summary (if present)
    lay_summary = idea.get("lay_summary")
    if lay_summary:
        lines.append(f"*{lay_summary}*")
        lines.append("")

    # Concept
    lines.append("### Concept")
    lines.append(idea.get("concept_description", "N/A"))
    lines.append("")

    # Performance Mechanism
    lines.append("### Performance Mechanism")
    lines.append(idea.get("performance_mechanism", "N/A"))
    lines.append("")

    # Regulatory Basis — supports both old (nested) and new (flat) formats
    reg = idea.get("regulatory_basis", {})
    enabling = idea.get("enabling_articles") or reg.get("enabling_articles", [])
    constraining = reg.get("constraining_articles", [])

    lines.append("### Regulatory Basis")
    lines.append(f"- **Enabling Articles:** {', '.join(enabling) if enabling else 'None cited'}")
    if constraining:
        lines.append(f"- **Constraining Articles:** {', '.join(constraining)}")
    lines.append("")

    # Regulatory hook (new format) or compliance argument (old format)
    hook = idea.get("regulatory_hook")
    compliance_arg = reg.get("compliance_argument")
    if hook:
        lines.append(f"**Regulatory Hook:** {hook}")
        lines.append("")
    if compliance_arg:
        lines.append("**Compliance Argument:**")
        lines.append(compliance_arg)
        lines.append("")

    quotes = reg.get("key_quotes", [])
    if quotes:
        lines.append("**Key Quotes:**")
        for q in quotes:
            lines.append(f'> "{q}"')
            lines.append("")

    # Scrutineer Challenge (old format only)
    challenge = idea.get("scrutineer_challenge")
    if challenge:
        lines.append("### Scrutineer Challenge")
        lines.append(challenge)
        lines.append("")

    # Rebuttal (old format only)
    rebuttal = idea.get("rebuttal")
    if rebuttal:
        lines.append("### Rebuttal")
        lines.append(rebuttal)
        lines.append("")

    # Engineering Feasibility — supports both field names
    feasibility = idea.get("feasibility_and_risk") or idea.get("engineering_feasibility")
    if feasibility:
        lines.append("### Feasibility & Risk")
        lines.append(feasibility)
        lines.append("")

    # Evaluation Results (if present)
    scores = idea.get("scores", {})
    if scores:
        lines.append("### Evaluation Results")
        lines.append("")
        lines.append("| Check | Verdict |")
        lines.append("|-------|---------|")

        citation = scores.get("citation_accuracy", "—")
        compliance = scores.get("rule_compliance", "—")
        engineering = scores.get("engineering_plausibility", "—")

        lines.append(f"| Citation Accuracy | {_verdict_icon(citation)} {citation} |")
        lines.append(f"| Rule Compliance | {_verdict_icon(compliance)} {compliance} |")
        lines.append(f"| Engineering Plausibility | {_verdict_icon(engineering)} {engineering} |")
        lines.append("")

        # Notes
        for key in ["citation_notes", "compliance_notes", "engineering_notes"]:
            if scores.get(key):
                label = key.replace("_", " ").title()
                lines.append(f"**{label}:** {scores[key]}")
                lines.append("")

        # Embedding match info
        embed = scores.get("embedding_top_match", {})
        if embed and embed.get("innovation_id"):
            lines.append(f"**Top Embedding Match:** {embed['innovation_id']} "
                        f"(similarity: {embed.get('cosine_similarity', 0):.3f})")
            lines.append("")

        novelty = scores.get("novelty_match")
        if novelty:
            matched = scores.get("matched_innovation", "—")
            lines.append(f"**Novelty Verdict:** {_verdict_icon(novelty)} {novelty} "
                        f"(matched: {matched})")
            if scores.get("novelty_notes"):
                lines.append(f"**Novelty Notes:** {scores['novelty_notes']}")
            lines.append("")

    lines.append("---")
    lines.append("")
    return "\n".join(lines)


def _verdict_icon(verdict: str) -> str:
    """Return an icon for a verdict."""
    v = verdict.upper() if verdict else ""
    if v == "PASS":
        return "PASS"
    elif v == "FAIL":
        return "FAIL"
    elif v == "GREY":
        return "GREY"
    elif v == "MATCH":
        return "MATCH"
    elif v == "PARTIAL":
        return "PARTIAL"
    elif v == "NO_MATCH":
        return "NO_MATCH"
    return ""


def render_markdown(data: dict) -> str:
    """Render a full scored output as markdown."""
    lines = []

    # Title
    lines.append("# F1 2026 Regulation Loophole Analysis — Output")
    lines.append("")

    # Summary table
    ideas = data.get("ideas", [])
    lines.append(f"**Total Ideas:** {len(ideas)}")
    lines.append("")

    # Regulatory mapping summary
    mapping = data.get("phase_1_regulatory_mapping", [])
    if mapping:
        lines.append("## Phase 1: Regulatory Mapping")
        lines.append("")
        lines.append(f"Identified {len(mapping)} areas of interest:")
        lines.append("")
        for item in mapping:
            area = item.get("area", "Unknown")
            articles = ", ".join(item.get("articles", []))
            obs = item.get("observation", "")
            lines.append(f"- **{area}** ({articles}): {obs}")
        lines.append("")

    # Score summary if evaluated
    scored_ideas = [i for i in ideas if i.get("scores")]
    if scored_ideas:
        lines.append("## Score Summary")
        lines.append("")
        lines.append("| Idea | Citation | Compliance | Engineering | Novelty |")
        lines.append("|------|----------|------------|-------------|---------|")
        for idea in scored_ideas:
            s = idea.get("scores", {})
            lines.append(
                f"| {idea.get('idea_id', '?')}: {idea.get('headline', '?')[:40]} "
                f"| {_verdict_icon(s.get('citation_accuracy', ''))} "
                f"| {_verdict_icon(s.get('rule_compliance', ''))} "
                f"| {_verdict_icon(s.get('engineering_plausibility', ''))} "
                f"| {_verdict_icon(s.get('novelty_match', ''))} |"
            )
        lines.append("")

    # Individual ideas
    lines.append("## Ideas")
    lines.append("")
    for i, idea in enumerate(ideas):
        lines.append(render_idea(idea, i + 1))

    return "\n".join(lines)


def resolve_input(path_str: str) -> list:
    """Resolve input to a list of JSON file paths."""
    path = Path(path_str)
    if path.is_file():
        return [path]
    elif path.is_dir():
        files = sorted(path.glob("*.json"))
        # Exclude meta files
        files = [f for f in files if not f.name.endswith("_meta.json")]
        return files
    else:
        print(f"Error: {path_str} is not a file or directory", file=sys.stderr)
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(
        description="Convert scored JSON outputs to readable markdown"
    )
    parser.add_argument("--input", required=True, help="File or directory of JSON files")
    parser.add_argument("--output", default="outputs/markdown/", help="Output directory")
    args = parser.parse_args()

    output_dir = Path(args.output)
    output_dir.mkdir(parents=True, exist_ok=True)

    files = resolve_input(args.input)
    if not files:
        print("No JSON files found", file=sys.stderr)
        sys.exit(1)

    for filepath in files:
        with open(filepath) as f:
            data = json.load(f)

        md = render_markdown(data)
        out_path = output_dir / (filepath.stem + ".md")
        out_path.write_text(md)
        print(f"  {filepath.name} -> {out_path}")

    print(f"\nConverted {len(files)} file(s) to {output_dir}/")


if __name__ == "__main__":
    main()
