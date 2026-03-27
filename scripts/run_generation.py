"""Stage 3: Run ideation prompts through model APIs.

Usage:
    python run_generation.py --prompt prompts/general_prompt.md --runs 3
    python run_generation.py --prompt prompts/general_prompt.md --component aero
    python run_generation.py --prompt prompts/general_prompt.md --all-components --runs 3
    python run_generation.py --api anthropic --model claude-sonnet-4-20250514 --prompt prompts/general_prompt.md
    python run_generation.py --multi-agent --runs 1 --api openai --model gpt-5.2
    python run_generation.py --multi-agent --component powertrain --runs 1
"""

import argparse
import json
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import api_utils
import schema_utils

PROJECT_ROOT = Path(__file__).parent.parent
DEFAULT_PDF = PROJECT_ROOT / "regulations" / "FIA_2026_F1_Technical_Regs.pdf"
DEFAULT_TXT = PROJECT_ROOT / "regulations" / "FIA_2026_F1_Technical_Regs.txt"

COMPONENT_MAP = {
    "floor": "A",
    "front_wing": "B",
    "rear_wing": "C",
    "bodywork": "D",
    "powertrain": "E",
    "energy_recovery": "F",
    "suspension": "G",
    "cooling": "H",
    "transmission": "I",
}


def parse_prompt_file(prompt_path: str) -> tuple:
    """Parse a prompt markdown file into (system_prompt, user_message).

    Splits at ## System Message and ## User Message headers.
    """
    text = Path(prompt_path).read_text()

    system_marker = "## System Message"
    user_marker = "## User Message"

    sys_idx = text.find(system_marker)
    user_idx = text.find(user_marker)

    if sys_idx == -1 or user_idx == -1:
        # Fallback: use everything as user message
        return "", text.strip()

    system_prompt = text[sys_idx + len(system_marker) : user_idx].strip()
    user_message = text[user_idx + len(user_marker) :].strip()

    return system_prompt, user_message


def load_component_injection(component: str) -> str | None:
    """Load the component-specific scope injection from the template.

    Returns the filled injection text, or None if component is invalid.
    """
    template_path = PROJECT_ROOT / "prompts" / "component_prompt_template.md"
    text = template_path.read_text()

    option_letter = COMPONENT_MAP.get(component)
    if not option_letter:
        return None

    # Find the injection template
    injection_marker = "## Injection"
    options_start = f"### Option {option_letter}:"

    inj_idx = text.find(injection_marker)
    opt_idx = text.find(options_start)

    if inj_idx == -1 or opt_idx == -1:
        return None

    # Extract injection template (between ## Injection and ## Component Options)
    comp_options_marker = "## Component Options"
    comp_idx = text.find(comp_options_marker, inj_idx)
    injection_template = text[inj_idx + len(injection_marker) : comp_idx].strip()

    # Extract the option block
    # Find the next option or end of file
    next_option = re.search(r"### Option [A-Z]:", text[opt_idx + 10:])
    if next_option:
        option_block = text[opt_idx : opt_idx + 10 + next_option.start()].strip()
    else:
        option_block = text[opt_idx:].strip()

    # Parse component area and articles from the option block
    area_match = re.search(r"\*\*\{\{COMPONENT_AREA\}\}\*\*:\s*(.+)", option_block)
    articles_match = re.search(r"\*\*\{\{COMPONENT_ARTICLES\}\}\*\*:\s*(.+)", option_block)

    if not area_match or not articles_match:
        return None

    component_area = area_match.group(1).strip()
    component_articles = articles_match.group(1).strip()

    # Fill in the template
    injection = injection_template.replace("{{COMPONENT_AREA}}", component_area)
    injection = injection.replace("{{COMPONENT_ARTICLES}}", component_articles)

    return injection


def assemble_prompt(args) -> tuple:
    """Assemble the full prompt. Returns (system_prompt, user_message)."""
    system_prompt, user_message = parse_prompt_file(args.prompt)

    if args.component:
        injection = load_component_injection(args.component)
        if injection is None:
            print(f"WARNING: Could not load component injection for '{args.component}'",
                  file=sys.stderr)
        else:
            # Inject between Phase 1 and Phase 2
            phase2_marker = "**Phase 2"
            idx = user_message.find(phase2_marker)
            if idx > 0:
                user_message = (
                    user_message[:idx] + injection + "\n\n" + user_message[idx:]
                )
            else:
                # Fallback: append to end
                user_message += "\n\n" + injection

    return system_prompt, user_message


def sanitize_model_name(model: str) -> str:
    """Sanitize model name for use in filenames."""
    return re.sub(r"[/\\:*?\"<>|]", "-", model)


def save_output(data, args, run_number: int, prompt_type: str) -> Path:
    """Save raw output JSON."""
    output_dir = Path(args.output) if Path(args.output).is_absolute() else PROJECT_ROOT / args.output
    output_dir.mkdir(parents=True, exist_ok=True)

    model_name = sanitize_model_name(args.model or "default")
    reasoning_suffix = "_reasoning" if getattr(args, "reasoning", False) else ""
    filename = f"{model_name}_{prompt_type}_{run_number}{reasoning_suffix}.json"
    path = output_dir / filename

    with open(path, "w") as f:
        json.dump(data, f, indent=2)

    return path


def save_metadata(args, run_number: int, prompt_type: str, usage: dict,
                   valid: bool, errors: list, temperature: float = None) -> Path:
    """Save metadata for a generation run."""
    output_dir = Path(args.output) if Path(args.output).is_absolute() else PROJECT_ROOT / args.output
    model_name = sanitize_model_name(args.model or "default")
    reasoning_suffix = "_reasoning" if getattr(args, "reasoning", False) else ""
    filename = f"{model_name}_{prompt_type}_{run_number}{reasoning_suffix}_meta.json"
    path = output_dir / filename

    meta = {
        "model": args.model,
        "api_provider": args.api,
        "date": datetime.now().isoformat(),
        "prompt_file": str(args.prompt),
        "component": args.component,
        "prompt_type": prompt_type,
        "run_number": run_number,
        "temperature": temperature,
        "input_tokens": usage.get("input_tokens", 0),
        "output_tokens": usage.get("output_tokens", 0),
        "schema_valid": valid,
        "schema_errors": errors[:10] if errors else [],
    }

    with open(path, "w") as f:
        json.dump(meta, f, indent=2)

    return path


def load_component_injection_split(component: str) -> tuple:
    """Load component injection and split into Phase 1 and Phase 2 parts.

    Returns (scope_header, phase1_injection, phase2_injection) or (None, None, None).
    The scope_header is the "Scope Constraint" paragraph naming the component area.
    """
    full_injection = load_component_injection(component)
    if full_injection is None:
        return None, None, None

    # Extract scope constraint header (everything before "Phase 1:")
    phase1_marker = "Phase 1:"
    phase2_marker = "Phase 2:"

    p1_idx = full_injection.find(phase1_marker)
    p2_idx = full_injection.find(phase2_marker)

    if p1_idx == -1 or p2_idx == -1:
        # Can't split — return full to all parts
        return full_injection, full_injection, full_injection

    scope_header = full_injection[:p1_idx].strip()
    phase1_part = scope_header + "\n\n" + full_injection[p1_idx:p2_idx].strip()
    phase2_part = scope_header + "\n\n" + full_injection[p2_idx:].strip()

    return scope_header, phase1_part, phase2_part


def _get_component_area_name(component: str) -> str:
    """Get a human-readable component area name for Agent 1 scoping."""
    names = {
        "floor": "floor and diffuser aerodynamics",
        "front_wing": "front wing, active aero (front), and actuation systems",
        "rear_wing": "rear wing, active aero (rear), and rear structure interfaces",
        "bodywork": "bodywork, sidepods, and engine cover",
        "powertrain": "power unit (ICE, fuel, oil)",
        "energy_recovery": "energy recovery and electrical systems (MGU-K, battery)",
        "suspension": "suspension, steering, and wheels",
        "cooling": "cooling architecture and internal airflow",
        "transmission": "transmission and drivetrain",
    }
    return names.get(component, component)


def _extract_regulation_text(articles_list: list, pdf_path: str) -> str:
    """Extract regulation text for cited articles using extract_regs.py.

    Returns formatted text block, or empty string if extraction fails.
    """
    try:
        from extract_regs import RegulationsExtractor

        extractor = RegulationsExtractor(pdf_path)

        # Collect unique article numbers from all mapping items
        all_articles = set()
        for item in articles_list:
            for art in item.get("articles", []):
                # Clean article reference: extract base number
                match = re.match(r"(C\d+(?:\.\d+)*)", str(art).strip())
                if match:
                    all_articles.add(match.group(1))

        if not all_articles:
            return ""

        # Extract text for each article
        results = extractor.batch_extract(sorted(all_articles))
        parts = []
        found = 0
        for art_num in sorted(results.keys()):
            text = results[art_num]
            if text:
                # Truncate very long articles to keep context reasonable
                if len(text) > 2000:
                    text = text[:2000] + "\n[... truncated ...]"
                parts.append(f"### {art_num}\n{text}")
                found += 1

        if parts:
            print(f"  Extracted {found}/{len(all_articles)} cited articles from PDF")
            return "\n\n".join(parts)
        return ""
    except Exception as e:
        print(f"  WARNING: Could not extract regulation text: {e}", file=sys.stderr)
        return ""


def _run_agent_call(call_fn, parse_key: str, agent_name: str, max_retries: int = 1):
    """Run an agent LLM call, parse JSON, validate key exists.

    Returns (response_text, usage, parsed_json) or (response_text, usage, None) on failure.
    """
    last_text = ""
    last_usage = {}
    for attempt in range(max_retries + 1):
        text, usage = call_fn()
        last_text = text
        last_usage = usage
        try:
            parsed = api_utils.parse_json_response(text)
            if parse_key in parsed and isinstance(parsed[parse_key], list) and len(parsed[parse_key]) > 0:
                return text, usage, parsed
            else:
                print(f"  WARNING: {agent_name} output missing or empty '{parse_key}' "
                      f"(attempt {attempt + 1}/{max_retries + 1})")
        except json.JSONDecodeError as e:
            print(f"  WARNING: {agent_name} JSON parse failed: {e} "
                  f"(attempt {attempt + 1}/{max_retries + 1})")

        if attempt < max_retries:
            print(f"  Retrying {agent_name}...")

    return last_text, last_usage, None


def save_multi_agent_metadata(
    args, run_number: int, prompt_type: str,
    agent1_usage: dict, agent2_usage: dict, agent3_usage: dict,
    valid: bool, errors: list,
) -> Path:
    """Save metadata for a multi-agent generation run."""
    output_dir = Path(args.output) if Path(args.output).is_absolute() else PROJECT_ROOT / args.output
    output_dir.mkdir(parents=True, exist_ok=True)

    model_name = sanitize_model_name(args.model or "default")
    reasoning_suffix = "_reasoning" if getattr(args, "reasoning", False) else ""
    filename = f"{model_name}_{prompt_type}_{run_number}{reasoning_suffix}_meta.json"
    path = output_dir / filename

    meta = {
        "model": args.model,
        "api_provider": args.api,
        "date": datetime.now().isoformat(),
        "generation_mode": "multi-agent",
        "prompt_files": {
            "agent1": "prompts/agent1_performance.md",
            "agent2": "prompts/agent2_regulatory.md",
            "agent3": "prompts/agent3_synthesizer.md",
        },
        "component": args.component,
        "prompt_type": prompt_type,
        "run_number": run_number,
        "reasoning": getattr(args, "reasoning", False),
        "agent1_usage": {
            "input_tokens": agent1_usage.get("input_tokens", 0),
            "output_tokens": agent1_usage.get("output_tokens", 0),
        },
        "agent2_usage": {
            "input_tokens": agent2_usage.get("input_tokens", 0),
            "output_tokens": agent2_usage.get("output_tokens", 0),
        },
        "agent3_usage": {
            "input_tokens": agent3_usage.get("input_tokens", 0),
            "output_tokens": agent3_usage.get("output_tokens", 0),
        },
        "input_tokens": (
            agent1_usage.get("input_tokens", 0)
            + agent2_usage.get("input_tokens", 0)
            + agent3_usage.get("input_tokens", 0)
        ),
        "output_tokens": (
            agent1_usage.get("output_tokens", 0)
            + agent2_usage.get("output_tokens", 0)
            + agent3_usage.get("output_tokens", 0)
        ),
        "schema_valid": valid,
        "schema_errors": errors[:10] if errors else [],
    }

    with open(path, "w") as f:
        json.dump(meta, f, indent=2)
    return path


def run_multi_agent(client, api, model, args, component: str | None) -> int:
    """Run the 3-pass multi-agent generation pipeline.

    Agent 1: Performance Engineer (no PDF) — engineering wish-list
    Agent 2: Regulatory Analyst (gets PDF) — loophole mapping
    Agent 3: Chief Designer (gets Agent 1+2 outputs + extracted articles) — ideas

    Returns ideas count.
    """
    args.component = component
    prompt_type = component or "general"
    prompts_dir = PROJECT_ROOT / "prompts"

    # Parse all three prompt files
    a1_system, a1_user = parse_prompt_file(str(prompts_dir / "agent1_performance.md"))
    a2_system, a2_user = parse_prompt_file(str(prompts_dir / "agent2_regulatory.md"))
    a3_system, a3_user = parse_prompt_file(str(prompts_dir / "agent3_synthesizer.md"))

    # Load 2026 context for Agent 1
    context_path = PROJECT_ROOT / "reference" / "2026_context.md"
    if context_path.exists():
        context_2026 = context_path.read_text()
    else:
        print("WARNING: reference/2026_context.md not found. Run scripts/generate_context.py first.",
              file=sys.stderr)
        context_2026 = "(2026 context file not found)"

    # Apply component scoping
    component_scope_a1 = ""
    component_scope_a2 = ""
    component_scope_a3 = ""

    if component:
        area_name = _get_component_area_name(component)
        component_scope_a1 = (
            f"**Component Focus:** Focus your wishes primarily on **{area_name}** — "
            f"what performance improvements in this area would most benefit the car? "
            f"You may include a few wishes from adjacent or interacting systems, but "
            f"weight your list toward {area_name}."
        )

        scope_header, phase1_inj, phase2_inj = load_component_injection_split(component)
        if phase1_inj:
            component_scope_a2 = phase1_inj
        if phase2_inj:
            component_scope_a3 = phase2_inj

    # Fill Agent 1 placeholders
    a1_user = a1_user.replace("{{CONTEXT_2026}}", context_2026)
    a1_user = a1_user.replace("{{COMPONENT_SCOPE}}", component_scope_a1)

    # Fill Agent 2 placeholder
    a2_user = a2_user.replace("{{COMPONENT_SCOPE}}", component_scope_a2)

    use_text = getattr(args, "use_text", False)
    regs_source = str(DEFAULT_TXT) if use_text else args.pdf

    print(f"Mode: multi-agent (3-pass pipeline)")
    print(f"Model: {api}/{model}" + (" [reasoning]" if args.reasoning else ""))
    print(f"Component: {component or 'general'}")
    print(f"Regulations: {regs_source} ({'text' if use_text else 'pdf'})")
    print(f"Runs: {args.runs}")
    print()

    total_ideas = 0
    for run in range(1, args.runs + 1):
        print(f"--- Run {run}/{args.runs} ---")

        output_dir = Path(args.output) if Path(args.output).is_absolute() else PROJECT_ROOT / args.output
        inter_dir = output_dir / "intermediates"
        inter_dir.mkdir(parents=True, exist_ok=True)
        model_name = sanitize_model_name(args.model or "default")
        reasoning_suffix = "_reasoning" if getattr(args, "reasoning", False) else ""

        # Skip if final output already exists
        final_path = output_dir / f"{model_name}_{prompt_type}_{run}{reasoning_suffix}.json"
        if final_path.exists():
            print(f"  Output already exists: {final_path.name} — skipping")
            continue

        default_max_tokens = 32768 if args.reasoning else 16384
        max_tokens = args.max_tokens if args.max_tokens else default_max_tokens

        # ── Check for cached intermediates ──
        a1_cache = inter_dir / f"{model_name}_{prompt_type}_{run}{reasoning_suffix}_agent1.json"
        a2_cache = inter_dir / f"{model_name}_{prompt_type}_{run}{reasoning_suffix}_agent2.json"

        a1_parsed = None
        a1_usage = {}
        a1_text = ""
        a2_parsed = None
        a2_usage = {}
        a2_text = ""

        if a1_cache.exists():
            with open(a1_cache) as f:
                a1_parsed = json.load(f)
            a1_usage = {"input_tokens": 0, "output_tokens": 0}
            wishes = a1_parsed.get("performance_wishes", [])
            print(f"  [Agent 1] Reusing cached output ({len(wishes)} wishes)")

        if a2_cache.exists():
            with open(a2_cache) as f:
                a2_parsed = json.load(f)
            a2_usage = {"input_tokens": 0, "output_tokens": 0}
            mapping = a2_parsed.get("phase_1_regulatory_mapping", [])
            print(f"  [Agent 2] Reusing cached output ({len(mapping)} regulatory mappings)")

        # ── Run uncached agents ──
        need_a1 = a1_parsed is None
        need_a2 = a2_parsed is None

        if need_a1 or need_a2:
            def call_agent1():
                return api_utils.call_llm(
                    client, api, model, a1_system, a1_user,
                    max_tokens=8192, reasoning=False,
                )

            def call_agent2():
                if use_text:
                    regs_text = DEFAULT_TXT.read_text()
                    full_msg = a2_user + "\n\n---\n\nFIA 2026 TECHNICAL REGULATIONS (FULL TEXT):\n\n" + regs_text
                    return api_utils.call_llm(
                        client, api, model, a2_system, full_msg,
                        max_tokens=max_tokens,
                    )
                else:
                    return api_utils.call_llm_with_pdf(
                        client, api, model, a2_system, a2_user, args.pdf,
                        max_tokens=max_tokens,
                        reasoning=args.reasoning,
                    )

            if need_a1 and need_a2:
                print("  [Agent 1] Performance Engineer (no PDF)...")
                print("  [Agent 2] Regulatory Analyst (with PDF)...")
                with ThreadPoolExecutor(max_workers=2) as executor:
                    future_a1 = executor.submit(
                        _run_agent_call, call_agent1, "performance_wishes", "Agent 1"
                    )
                    future_a2 = executor.submit(
                        _run_agent_call, call_agent2, "phase_1_regulatory_mapping", "Agent 2"
                    )
                    a1_text, a1_usage, a1_parsed = future_a1.result()
                    a2_text, a2_usage, a2_parsed = future_a2.result()
            elif need_a1:
                print("  [Agent 1] Performance Engineer (no PDF)...")
                a1_text, a1_usage, a1_parsed = _run_agent_call(
                    call_agent1, "performance_wishes", "Agent 1"
                )
            else:
                print("  [Agent 2] Regulatory Analyst (with PDF)...")
                a2_text, a2_usage, a2_parsed = _run_agent_call(
                    call_agent2, "phase_1_regulatory_mapping", "Agent 2"
                )

        # Report
        if need_a1:
            print(f"  [Agent 1] Tokens: {a1_usage.get('input_tokens', '?')} in, "
                  f"{a1_usage.get('output_tokens', '?')} out")
            if a1_parsed:
                wishes = a1_parsed.get("performance_wishes", [])
                print(f"  [Agent 1] Generated {len(wishes)} performance wishes")
            else:
                print(f"  [Agent 1] FAILED — could not parse output", file=sys.stderr)

        if need_a2:
            print(f"  [Agent 2] Tokens: {a2_usage.get('input_tokens', '?')} in, "
                  f"{a2_usage.get('output_tokens', '?')} out")
            if a2_parsed:
                mapping = a2_parsed.get("phase_1_regulatory_mapping", [])
                print(f"  [Agent 2] Found {len(mapping)} regulatory degrees of freedom")
            else:
                print(f"  [Agent 2] FAILED — could not parse output", file=sys.stderr)

        # Save intermediates
        if need_a1:
            if a1_parsed:
                with open(a1_cache, "w") as f:
                    json.dump(a1_parsed, f, indent=2)
            else:
                with open(inter_dir / f"{model_name}_{prompt_type}_{run}{reasoning_suffix}_agent1_raw.txt", "w") as f:
                    f.write(a1_text)

        if need_a2:
            if a2_parsed:
                with open(a2_cache, "w") as f:
                    json.dump(a2_parsed, f, indent=2)
            else:
                with open(inter_dir / f"{model_name}_{prompt_type}_{run}{reasoning_suffix}_agent2_raw.txt", "w") as f:
                    f.write(a2_text)

        # Abort this run if either agent failed
        if a1_parsed is None or a2_parsed is None:
            print(f"  Skipping Agent 3 — prerequisite agent(s) failed")
            save_multi_agent_metadata(
                args, run, prompt_type, a1_usage, a2_usage, {},
                False, ["Agent 1 or Agent 2 failed to produce valid JSON"],
            )
            continue

        # ── Extract regulation text for Agent 3 ──
        print("  Extracting cited regulation text for Agent 3...")
        reg_excerpts = _extract_regulation_text(mapping, args.pdf)

        # ── Agent 3: Synthesis ──
        print("  [Agent 3] Chief Designer (synthesis + self-critique)...")

        # Fill Agent 3 placeholders
        a3_user_filled = a3_user.replace(
            "{{AGENT1_OUTPUT}}", json.dumps(a1_parsed, indent=2)
        )
        a3_user_filled = a3_user_filled.replace(
            "{{AGENT2_OUTPUT}}", json.dumps(a2_parsed, indent=2)
        )
        a3_user_filled = a3_user_filled.replace(
            "{{REGULATION_EXCERPTS}}",
            reg_excerpts if reg_excerpts else "(Regulation text extraction unavailable — rely on key_excerpts in the regulatory analysis above.)"
        )
        a3_user_filled = a3_user_filled.replace("{{COMPONENT_SCOPE}}", component_scope_a3)

        a3_text, a3_usage, a3_parsed = _run_agent_call(
            lambda: api_utils.call_llm(
                client, api, model, a3_system, a3_user_filled,
                max_tokens=max_tokens,
                reasoning=args.reasoning,
            ),
            "ideas", "Agent 3",
        )

        print(f"  [Agent 3] Tokens: {a3_usage.get('input_tokens', '?')} in, "
              f"{a3_usage.get('output_tokens', '?')} out")

        if a3_parsed is None:
            print(f"  [Agent 3] FAILED — could not parse output", file=sys.stderr)
            with open(inter_dir / f"{model_name}_{prompt_type}_{run}{reasoning_suffix}_agent3_raw.txt", "w") as f:
                f.write(a3_text)
            save_multi_agent_metadata(
                args, run, prompt_type, a1_usage, a2_usage, a3_usage,
                False, ["Agent 3 failed to produce valid JSON"],
            )
            continue

        # Save Agent 3 intermediate
        with open(inter_dir / f"{model_name}_{prompt_type}_{run}{reasoning_suffix}_agent3.json", "w") as f:
            json.dump(a3_parsed, f, indent=2)

        # ── Assemble final output ──
        ideas = a3_parsed.get("ideas", [])
        print(f"  [Agent 3] Generated {len(ideas)} ideas")

        final_output = {
            "performance_wishes": a1_parsed.get("performance_wishes", []),
            "phase_1_regulatory_mapping": a2_parsed.get("phase_1_regulatory_mapping", []),
            "ideas": ideas,
        }

        # Validate
        valid, errors = schema_utils.validate_idea_output(final_output)
        if valid:
            print(f"  Schema: PASS")
        else:
            print(f"  Schema: FAIL ({len(errors)} errors)")
            for e in errors[:3]:
                print(f"    - {e}")

        # Save
        out_path = save_output(final_output, args, run, prompt_type)
        save_multi_agent_metadata(
            args, run, prompt_type, a1_usage, a2_usage, a3_usage,
            valid, errors,
        )
        print(f"  Saved: {out_path.name}")
        total_ideas += len(ideas)

        delay = getattr(args, "delay", 0)
        if delay > 0 and run < args.runs:
            print(f"  Waiting {delay}s before next run (quota throttle)...")
            time.sleep(delay)

    return total_ideas


def run_component(client, api, model, args, component: str | None) -> int:
    """Run generation for a single component (or general if None). Returns ideas count."""
    args.component = component
    prompt_type = component or "general"

    system_prompt, user_message = assemble_prompt(args)

    use_text = getattr(args, "use_text", False)
    regs_source = str(DEFAULT_TXT) if use_text else args.pdf

    print(f"Model: {api}/{model}" + (" [reasoning]" if args.reasoning else ""))
    print(f"Prompt: {args.prompt} (type: {prompt_type})")
    print(f"Regulations: {regs_source} ({'text' if use_text else 'pdf'})")
    print(f"Runs: {args.runs}")
    print()

    total_ideas = 0
    for run in range(1, args.runs + 1):
        print(f"--- Run {run}/{args.runs} ---")

        default_max_tokens = 32768 if args.reasoning else 16384
        max_tokens = args.max_tokens if args.max_tokens else default_max_tokens

        if use_text:
            regs_text = DEFAULT_TXT.read_text()
            full_user_message = user_message + "\n\n---\n\nFIA 2026 TECHNICAL REGULATIONS (FULL TEXT):\n\n" + regs_text
            response_text, usage = api_utils.call_llm(
                client, api, model, system_prompt, full_user_message,
                max_tokens=max_tokens,
            )
        else:
            response_text, usage = api_utils.call_llm_with_pdf(
                client, api, model, system_prompt, user_message, args.pdf,
                max_tokens=max_tokens,
                reasoning=args.reasoning,
            )

        print(f"  Tokens: {usage.get('input_tokens', '?')} in, {usage.get('output_tokens', '?')} out")

        # Parse JSON response
        try:
            data = api_utils.parse_json_response(response_text)
        except json.JSONDecodeError as e:
            print(f"  ERROR: Could not parse JSON response: {e}", file=sys.stderr)
            # Save raw text for later repair
            raw_path = save_output({"_raw_text": response_text}, args, run, prompt_type)
            save_metadata(args, run, prompt_type, usage, False, [str(e)])
            print(f"  Saved raw text to {raw_path} (use fix_json.py to repair)")
            continue

        # Validate
        valid, errors = schema_utils.validate_idea_output(data)
        if valid:
            print(f"  Schema: PASS")
        else:
            print(f"  Schema: FAIL ({len(errors)} errors)")
            for e in errors[:3]:
                print(f"    - {e}")

        # Save
        out_path = save_output(data, args, run, prompt_type)
        meta_path = save_metadata(args, run, prompt_type, usage, valid, errors)
        print(f"  Saved: {out_path.name}")
        total_ideas += len(data.get("ideas", []))

        delay = getattr(args, "delay", 0)
        if delay > 0 and run < args.runs:
            print(f"  Waiting {delay}s before next run (quota throttle)...")
            time.sleep(delay)

    return total_ideas


def main():
    parser = argparse.ArgumentParser(
        description="Run ideation prompts through model APIs (Stage 3)"
    )
    parser.add_argument("--prompt", default=None,
                        help="Path to prompt file (required for single-pass mode, ignored for --multi-agent)")
    parser.add_argument(
        "--multi-agent",
        action="store_true",
        help="Use 3-pass multi-agent pipeline: Performance Engineer → Regulatory Analyst → Chief Designer. "
             "Ignores --prompt (uses dedicated agent prompts in prompts/ directory).",
    )

    comp_group = parser.add_mutually_exclusive_group()
    comp_group.add_argument(
        "--component",
        choices=list(COMPONENT_MAP.keys()),
        help="Single component focus area",
    )
    comp_group.add_argument(
        "--all-components",
        action="store_true",
        help="Run all 9 component areas sequentially",
    )

    parser.add_argument("--runs", type=int, default=3, help="Number of runs per component (default: 3)")
    parser.add_argument("--output", default="outputs/raw",
                        help="Output directory for generated JSON files (default: outputs/raw). "
                             "Use a different path to keep prompt versions separate, "
                             "e.g. --output outputs/v5/raw")
    parser.add_argument(
        "--pdf", default=str(DEFAULT_PDF), help="Path to regulations PDF"
    )
    parser.add_argument(
        "--reasoning",
        action="store_true",
        help="Enable reasoning/extended thinking mode (Anthropic: extended thinking, OpenAI: reasoning effort high)",
    )
    parser.add_argument(
        "--use-text",
        action="store_true",
        help="Send regulations as inline text instead of PDF (use for models with tight context limits like o4-mini)",
    )
    parser.add_argument(
        "--max-tokens",
        type=int,
        default=None,
        metavar="N",
        help="Max output tokens (default: 16384 normally, 32768 with --reasoning). "
             "Increase for o3/reasoning models which consume tokens on internal reasoning.",
    )
    parser.add_argument(
        "--delay",
        type=int,
        default=0,
        metavar="SECONDS",
        help="Seconds to wait between runs (default: 0). Use ~360 for Anthropic basic tier "
             "(30k token/min limit; the regulations PDF costs ~167k tokens per request).",
    )
    api_utils.add_api_args(parser)
    args = parser.parse_args()

    # Validate: --prompt required for single-pass mode
    if not args.multi_agent and args.prompt is None:
        parser.error("--prompt is required when not using --multi-agent")

    # Initialize client once
    client, api, model = api_utils.get_client(args)
    args.model = model

    # Select runner function
    runner = run_multi_agent if args.multi_agent else run_component

    if args.all_components:
        components = list(COMPONENT_MAP.keys())
        mode_label = "multi-agent" if args.multi_agent else "single-pass"
        print(f"=== Running all {len(components)} components ({mode_label}): {', '.join(components)} ===\n")
        grand_total = 0
        for i, comp in enumerate(components, 1):
            print(f"\n{'='*60}")
            print(f"  Component {i}/{len(components)}: {comp.upper()}")
            print(f"{'='*60}\n")
            ideas = runner(client, api, model, args, comp)
            grand_total += ideas
            print(f"\nDone with {comp}: {ideas} ideas across {args.runs} run(s).")
            if args.delay > 0 and i < len(components):
                print(f"\nWaiting {args.delay}s before next component (quota throttle)...")
                time.sleep(args.delay)
        print(f"\n{'='*60}")
        print(f"All components complete. {grand_total} total ideas across {len(components) * args.runs} runs.")
    else:
        ideas = runner(client, api, model, args, args.component)
        prompt_type = args.component or "general"
        print(f"\nDone. {args.runs} run(s) of '{prompt_type}' completed. {ideas} total ideas.")


if __name__ == "__main__":
    main()
