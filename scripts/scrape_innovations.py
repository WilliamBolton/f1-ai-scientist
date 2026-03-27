"""Stage 2: Build the real innovations reference list.

Modes:
    --search [QUERY]   Web search via LLM to find innovations
    --youtube URL...   Fetch YouTube transcripts and extract innovations
    --manual           Interactive paste-and-extract
    --dedupe           LLM deduplication of existing innovations
"""

import argparse
import json
import re
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import api_utils
import schema_utils

PROJECT_ROOT = Path(__file__).parent.parent
SCRAPE_PROMPT_PATH = PROJECT_ROOT / "prompts" / "scrape_prompt.md"
INNOVATIONS_PATH = PROJECT_ROOT / "reference" / "real_innovations.json"
SCRAPE_LOG_PATH = PROJECT_ROOT / "reference" / "scrape_log.md"

DEFAULT_SEARCH_QUERY = "2026 F1 pre-season testing technical analysis"

DEFAULT_YOUTUBE_URLS = [
    "https://www.youtube.com/watch?v=hs7PcFX-Tmw",
    "https://www.youtube.com/watch?v=O_2byeaN8Mk",
    "https://www.youtube.com/watch?v=E8j2jc4ezus",
    "https://www.youtube.com/watch?v=x7HE73ERnAE",
    "https://www.youtube.com/watch?v=Lf9ZIVMoPIw",
    "https://www.youtube.com/watch?v=uwjSzkFSumc",
]


def load_scrape_prompts() -> dict:
    """Parse scrape_prompt.md into sections."""
    text = SCRAPE_PROMPT_PATH.read_text()

    sections = {}

    # Split by major headers
    # Search prompt: everything from start to "## For YouTube"
    youtube_marker = "## For YouTube transcript extraction"
    manual_marker = "## For manual mode"

    youtube_idx = text.find(youtube_marker)
    manual_idx = text.find(manual_marker)

    if youtube_idx > 0:
        sections["search"] = text[:youtube_idx].strip()
    else:
        sections["search"] = text.strip()

    if youtube_idx > 0 and manual_idx > youtube_idx:
        sections["youtube"] = text[youtube_idx:manual_idx].strip()
    elif youtube_idx > 0:
        sections["youtube"] = text[youtube_idx:].strip()

    if manual_idx > 0:
        sections["manual"] = text[manual_idx:].strip()

    return sections


def assign_ids(innovations: list, existing: list) -> list:
    """Assign auto-incremented IDs to new innovations."""
    next_id_str = schema_utils.next_innovation_id(existing)
    next_num = int(next_id_str.split("-")[1])

    for inn in innovations:
        inn["innovation_id"] = f"REAL-{next_num:03d}"
        next_num += 1

    return innovations


def normalize_innovation(inn: dict) -> dict:
    """Normalize LLM-generated innovation fields to match schema expectations."""
    # Normalize confidence to just "confirmed" or "speculative"
    conf = str(inn.get("confidence", "speculative")).lower()
    inn["confidence"] = "confirmed" if "confirmed" in conf else "speculative"

    # Normalize car_area — strip whitespace, lowercase, map to valid enum
    VALID_CAR_AREAS = {
        "aero_floor", "aero_front_wing", "aero_rear_wing", "aero_bodywork",
        "powertrain", "energy_recovery", "suspension", "cooling",
        "transmission", "electronics", "other",
    }
    CAR_AREA_KEYWORDS = {
        "floor": "aero_floor", "underfloor": "aero_floor", "diffuser": "aero_floor",
        "tea_tray": "aero_floor",
        "front_wing": "aero_front_wing",
        "rear_wing": "aero_rear_wing", "active_aero": "aero_rear_wing",
        "bodywork": "aero_bodywork", "sidepod": "aero_bodywork", "exhaust": "aero_bodywork",
        "engine": "powertrain", "power_unit": "powertrain", "turbo": "powertrain",
        "pu": "powertrain", "hybrid": "powertrain",
        "energy": "energy_recovery", "battery": "energy_recovery", "ers": "energy_recovery",
        "mgu": "energy_recovery",
        "suspension": "suspension", "wishbone": "suspension", "steering": "suspension",
        "cooling": "cooling", "radiator": "cooling", "coolant": "cooling",
        "transmission": "transmission", "gearbox": "transmission",
        "electronics": "electronics", "sensor": "electronics",
    }
    if "car_area" in inn:
        raw = inn["car_area"].strip().lower().replace(" ", "_").replace("-", "_")
        if raw in VALID_CAR_AREAS:
            inn["car_area"] = raw
        else:
            # Fuzzy match: check if any keyword appears in the raw value
            matched = None
            for keyword, area in CAR_AREA_KEYWORDS.items():
                if keyword in raw:
                    matched = area
                    break
            inn["car_area"] = matched or "other"

    # Ensure teams is a list
    if isinstance(inn.get("teams"), str):
        inn["teams"] = [inn["teams"]]

    # Ensure source_author is string or None
    if inn.get("source_author") in ("null", "None", "", "N/A", "n/a"):
        inn["source_author"] = None

    return inn


def validate_and_filter(innovations: list) -> tuple:
    """Validate innovations against schema. Returns (valid_list, error_messages)."""
    valid = []
    errors = []
    for inn in innovations:
        inn = normalize_innovation(inn)
        is_valid, errs = schema_utils.validate_innovation(inn)
        if is_valid:
            valid.append(inn)
        else:
            errors.append(f"{inn.get('headline', '?')}: {errs}")
    return valid, errors


def append_innovations(new_innovations: list) -> int:
    """Append new innovations to the reference file. Returns total count."""
    existing = schema_utils.load_existing_innovations()
    existing.extend(new_innovations)
    schema_utils.save_innovations(existing)
    return len(existing)


def log_action(source: str, count: int, details: str = "") -> None:
    """Log a scraping action to scrape_log.md."""
    SCRAPE_LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry = f"- **{timestamp}** | Source: {source} | Extracted: {count} innovations"
    if details:
        entry += f" | {details}"
    entry += "\n"

    if not SCRAPE_LOG_PATH.exists():
        SCRAPE_LOG_PATH.write_text("# Scrape Log\n\n")

    with open(SCRAPE_LOG_PATH, "a") as f:
        f.write(entry)


def search_mode(args) -> list:
    """Use LLM with web search to find and extract innovations."""
    query = args.search if args.search != "_default_" else DEFAULT_SEARCH_QUERY
    print(f"Searching: {query}")

    prompts = load_scrape_prompts()
    search_prompt = prompts.get("search", "")

    # Extract system and user parts from the prompt
    system_prompt = (
        "You are a Formula 1 technical analyst. Search for and extract specific "
        "technical innovations from 2026 F1 pre-season testing analyses. "
        "Return your findings as a JSON array."
    )
    user_message = f"{search_prompt}\n\nSearch query: {query}"

    client, api, model = api_utils.get_client(args)
    print(f"Using {api}/{model}...")

    response_text, usage = api_utils.call_llm_with_search(
        client, api, model, system_prompt, user_message, max_tokens=8192
    )

    innovations = api_utils.parse_json_response(response_text)
    if isinstance(innovations, dict):
        # Some models wrap the array in an object
        for key in ["innovations", "results", "data"]:
            if key in innovations:
                innovations = innovations[key]
                break

    if not isinstance(innovations, list):
        print(f"ERROR: Expected a list, got {type(innovations)}", file=sys.stderr)
        return []

    print(f"Extracted {len(innovations)} innovations")
    return innovations


def _extract_video_id(url: str) -> str | None:
    """Extract YouTube video ID from various URL formats."""
    patterns = [
        r"(?:v=|/v/|youtu\.be/)([a-zA-Z0-9_-]{11})",
        r"^([a-zA-Z0-9_-]{11})$",
    ]
    for pattern in patterns:
        match = re.search(pattern, url)
        if match:
            return match.group(1)
    return None


def youtube_mode(args) -> list:
    """Fetch YouTube transcripts and extract innovations via LLM."""
    from youtube_transcript_api import YouTubeTranscriptApi

    prompts = load_scrape_prompts()
    youtube_section = prompts.get("youtube", "")

    system_prompt = (
        "You are extracting specific technical innovations from a Formula 1 "
        "technical analysis video transcript. The transcript may be informal, "
        "non-linear, and reference visuals you cannot see.\n\n"
        "Extract only innovations where the speaker describes a specific technical "
        "mechanism clearly enough to understand what the design does and why, even "
        "without the visuals. Skip anything too vague to capture as a specific "
        "engineering concept — if the speaker says 'look at this interesting shape' "
        "without explaining what it does aerodynamically or mechanically, skip it.\n\n"
        "Return your findings as a JSON array."
    )

    client, api, model = api_utils.get_client(args)
    all_innovations = []

    for url in args.youtube:
        video_id = _extract_video_id(url)
        if not video_id:
            print(f"  ERROR: Could not extract video ID from {url}")
            continue

        print(f"\nFetching transcript for {url} (id: {video_id})...")

        try:
            ytt_api = YouTubeTranscriptApi()
            transcript_entries = ytt_api.fetch(video_id)
            transcript_text = " ".join(entry.text for entry in transcript_entries)
        except Exception as e:
            print(f"  ERROR: Could not fetch transcript: {e}")
            continue

        print(f"  Transcript length: {len(transcript_text)} chars")

        user_message = f"{youtube_section}\n\n---\n\nVideo URL: {url}\n\nTranscript:\n\n{transcript_text}"

        print(f"  Extracting innovations using {api}/{model}...")
        response_text, usage = api_utils.call_llm(
            client, api, model, system_prompt, user_message, max_tokens=8192
        )

        innovations = api_utils.parse_json_response(response_text)
        if isinstance(innovations, dict):
            for key in ["innovations", "results", "data"]:
                if key in innovations:
                    innovations = innovations[key]
                    break

        if not isinstance(innovations, list):
            print("Could not parse innovations list")
            continue

        # Fill in source metadata
        for inn in innovations:
            if inn.get("source_url") in (None, "", "TO_BE_FILLED"):
                inn["source_url"] = url
            if inn.get("date_spotted") in (None, "", "TO_BE_FILLED"):
                inn["date_spotted"] = datetime.now().strftime("%Y-%m-%d")

        all_innovations.extend(innovations)
        print(f"  Found {len(innovations)} innovation(s) (tokens: {usage})")

    return all_innovations


def fetch_article_text(url: str) -> str:
    """Fetch a web article and return its plain text (HTML stripped)."""
    import urllib.request
    from html.parser import HTMLParser

    class TextExtractor(HTMLParser):
        def __init__(self):
            super().__init__()
            self.chunks = []
            self._skip = False

        def handle_starttag(self, tag, _):
            if tag in ("script", "style", "nav", "header", "footer"):
                self._skip = True

        def handle_endtag(self, tag):
            if tag in ("script", "style", "nav", "header", "footer"):
                self._skip = False
            if tag in ("p", "h1", "h2", "h3", "h4", "li", "br", "div"):
                self.chunks.append("\n")

        def handle_data(self, data):
            if not self._skip:
                text = data.strip()
                if text:
                    self.chunks.append(text)

    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
            "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        )
    }
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=15) as resp:
        raw = resp.read().decode(resp.headers.get_content_charset("utf-8"), errors="replace")

    parser = TextExtractor()
    parser.feed(raw)
    text = " ".join(parser.chunks)
    # Collapse excess whitespace
    import re as _re
    text = _re.sub(r"\n{3,}", "\n\n", text)
    text = _re.sub(r" {2,}", " ", text)
    return text.strip()


def url_mode(args) -> list:
    """Fetch articles from URLs and extract innovations from each."""
    prompts = load_scrape_prompts()
    manual_prompt = prompts.get("manual", "")

    system_prompt = (
        "You are extracting specific technical innovations from Formula 1 "
        "technical analysis articles. Return findings as a JSON array."
    )

    client, api, model = api_utils.get_client(args)
    all_innovations = []

    for url in args.url:
        print(f"\nFetching: {url}")
        try:
            article_text = fetch_article_text(url)
        except Exception as e:
            print(f"  ERROR fetching URL: {e}")
            print("  Tip: paste the article text manually using --manual instead.")
            continue

        # Truncate to avoid context limits (first 8000 chars is usually the article body)
        if len(article_text) > 8000:
            article_text = article_text[:8000] + "\n[truncated]"
        print(f"  Fetched {len(article_text)} chars. Extracting innovations...")

        user_message = f"{manual_prompt}\n\n---\n\nArticle URL: {url}\n\nArticle text:\n\n{article_text}"

        response_text, usage = api_utils.call_llm(
            client, api, model, system_prompt, user_message, max_tokens=4096
        )
        print(f"  Tokens: {usage.get('input_tokens','?')} in, {usage.get('output_tokens','?')} out")

        innovations = api_utils.parse_json_response(response_text)
        if isinstance(innovations, dict):
            for key in ["innovations", "results", "data"]:
                if key in innovations:
                    innovations = innovations[key]
                    break
        if not isinstance(innovations, list):
            print("  Could not parse innovations list from response.")
            continue

        if not innovations:
            print("  No innovations found in this article.")
            continue

        # Auto-fill source metadata from URL
        from urllib.parse import urlparse
        domain = urlparse(url).netloc.replace("www.", "")
        pub_map = {
            "autosport.com": "Autosport",
            "the-race.com": "The Race",
            "motorsport.com": "Motorsport.com",
            "formula1.com": "Formula1.com",
            "reuters.com": "Reuters",
            "bbc.co.uk": "BBC Sport",
            "bbc.com": "BBC Sport",
            "scuderiafans.com": "ScuderiaFans",
        }
        source_pub = pub_map.get(domain, domain)

        today = datetime.now().strftime("%Y-%m-%d")
        for inn in innovations:
            if not inn.get("source_url") or inn["source_url"] == "TO_BE_FILLED":
                inn["source_url"] = url
            if not inn.get("source_publication") or inn["source_publication"] == "TO_BE_FILLED":
                inn["source_publication"] = source_pub
            if "source_author" not in inn:
                inn["source_author"] = None
            if not inn.get("date_spotted") or inn["date_spotted"] == "TO_BE_FILLED":
                inn["date_spotted"] = today

        all_innovations.extend(innovations)
        print(f"  Extracted {len(innovations)} innovation(s) from {source_pub}")

    return all_innovations


def manual_mode(args) -> list:
    """Interactive mode: paste article text, extract innovations."""
    prompts = load_scrape_prompts()
    manual_prompt = prompts.get("manual", "")

    # Extract the system prompt from the manual section
    system_prompt = (
        "You are extracting specific technical innovations from Formula 1 "
        "technical analysis articles. Return findings as a JSON array."
    )

    client, api, model = api_utils.get_client(args)
    all_innovations = []

    while True:
        print("\n--- Paste article text below (empty line + Enter to finish, 'quit' to exit) ---")
        lines = []
        while True:
            try:
                line = input()
            except EOFError:
                break
            if line.strip().lower() == "quit":
                return all_innovations
            if line == "" and lines and lines[-1] == "":
                break
            lines.append(line)

        article_text = "\n".join(lines).strip()
        if not article_text:
            continue

        user_message = f"{manual_prompt}\n\n---\n\nArticle text:\n\n{article_text}"

        print(f"Extracting innovations using {api}/{model}...")
        response_text, usage = api_utils.call_llm(
            client, api, model, system_prompt, user_message, max_tokens=4096
        )

        innovations = api_utils.parse_json_response(response_text)
        if isinstance(innovations, dict):
            for key in ["innovations", "results", "data"]:
                if key in innovations:
                    innovations = innovations[key]
                    break
        if not isinstance(innovations, list):
            print("Could not parse innovations list")
            continue

        if not innovations:
            print("No innovations found in this article.")
            continue

        # Fill in source metadata
        print(f"\nFound {len(innovations)} innovation(s). Enter source metadata:")
        source_url = input("  Source URL: ").strip()
        source_pub = input("  Source publication: ").strip()
        source_author = input("  Source author (or press Enter for null): ").strip() or None
        date_spotted = input("  Date spotted (YYYY-MM-DD): ").strip()

        for inn in innovations:
            inn["source_url"] = source_url or "manual_entry"
            inn["source_publication"] = source_pub or "manual_entry"
            inn["source_author"] = source_author
            inn["date_spotted"] = date_spotted or datetime.now().strftime("%Y-%m-%d")

        all_innovations.extend(innovations)
        print(f"Added {len(innovations)} innovations (total this session: {len(all_innovations)})")

    return all_innovations


def dedupe_mode(args) -> None:
    """Use LLM to identify and merge duplicate innovations."""
    existing = schema_utils.load_existing_innovations()
    if len(existing) < 2:
        print("Need at least 2 innovations to deduplicate.")
        return

    # Create backup before any modifications
    innovations_path = Path(__file__).parent.parent / "reference" / "real_innovations.json"
    if innovations_path.exists():
        import shutil
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_path = innovations_path.parent / f"real_innovations_backup_{timestamp}.json"
        shutil.copy2(innovations_path, backup_path)
        print(f"Backup saved to {backup_path.name}")

    print(f"Checking {len(existing)} innovations for duplicates...")

    client, api, model = api_utils.get_client(args)

    system_prompt = (
        "You are comparing Formula 1 technical innovations to find duplicates. "
        "Two innovations are duplicates if they describe the same fundamental design concept, "
        "even if wording differs. Return your findings as JSON."
    )

    # Send the list to the LLM
    innovations_summary = json.dumps(
        [
            {
                "innovation_id": i["innovation_id"],
                "headline": i["headline"],
                "technical_mechanism": i["technical_mechanism"],
                "car_area": i["car_area"],
                "teams": i["teams"],
            }
            for i in existing
        ],
        indent=2,
    )

    user_message = f"""Here are the innovations to check for duplicates:

{innovations_summary}

Identify pairs that are duplicates or near-duplicates (same fundamental concept).
Return a JSON array of objects, each with:
- "id_a": first innovation ID
- "id_b": second innovation ID
- "reason": why they are duplicates
- "recommended_keep": which ID to keep (the more complete/better described one)

Return an empty array [] if there are no duplicates."""

    response_text, usage = api_utils.call_llm(
        client, api, model, system_prompt, user_message, max_tokens=4096
    )

    dupes = api_utils.parse_json_response(response_text)
    if not isinstance(dupes, list):
        print("Could not parse dedup results")
        return

    if not dupes:
        print("No duplicates found!")
        return

    print(f"\nFound {len(dupes)} potential duplicate pair(s):\n")

    ids_to_remove = set()
    for pair in dupes:
        id_a = pair.get("id_a", "?")
        id_b = pair.get("id_b", "?")
        reason = pair.get("reason", "?")
        keep = pair.get("recommended_keep", id_a)

        # Find the actual innovations
        inn_a = next((i for i in existing if i["innovation_id"] == id_a), None)
        inn_b = next((i for i in existing if i["innovation_id"] == id_b), None)

        print(f"  Pair: {id_a} vs {id_b}")
        if inn_a:
            print(f"    (a) {id_a}: {inn_a['headline']}")
        if inn_b:
            print(f"    (b) {id_b}: {inn_b['headline']}")
        print(f"    Reason: {reason}")
        recommended_label = "a" if keep == id_a else "b"
        print(f"    Recommended keep: ({recommended_label}) {keep}")

        choice = input("    Action? keep (a) / keep (b) / [k]eep both / [s]kip: ").strip().lower()
        if choice == "a":
            ids_to_remove.add(id_b)
            print(f"    -> Removing {id_b}")
        elif choice == "b":
            ids_to_remove.add(id_a)
            print(f"    -> Removing {id_a}")
        elif choice == "k" or choice == "":
            print("    -> Keeping both")
        else:
            print("    -> Skipped")

    if ids_to_remove:
        filtered = [i for i in existing if i["innovation_id"] not in ids_to_remove]
        schema_utils.save_innovations(filtered)
        print(f"\nRemoved {len(ids_to_remove)} duplicate(s). {len(filtered)} innovations remain.")
        log_action("dedupe", len(ids_to_remove), f"Removed: {ids_to_remove}")
    else:
        print("\nNo changes made.")


def enrich_lay_summaries(args) -> None:
    """Generate lay_summary for real innovations that are missing it (or all if --force)."""
    existing = schema_utils.load_existing_innovations()
    force = getattr(args, "enrich_force", False)
    missing = existing if force else [i for i in existing if not i.get("lay_summary")]

    if not missing:
        print(f"All {len(existing)} innovations already have lay_summary. Nothing to do.")
        print("Use --force to regenerate all existing summaries.")
        return

    verb = "Regenerating" if force else "Generating"
    print(f"{verb} lay_summary for {len(missing)}/{len(existing)} innovations...")

    innovations_path = Path(__file__).parent.parent / "reference" / "real_innovations.json"
    if innovations_path.exists():
        import shutil
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_path = innovations_path.parent / f"real_innovations_backup_{timestamp}.json"
        shutil.copy2(innovations_path, backup_path)
        print(f"Backup saved to {backup_path.name}")

    client, api, model = api_utils.get_client(args)

    system_prompt = (
        "You are writing plain-English summaries of Formula 1 technical innovations "
        "for use in a search/matching system. Your summaries must be clear, concrete, "
        "and avoid unnecessary jargon. Write as if explaining to an informed F1 fan "
        "who knows what a diffuser, wing, and suspension are, but not the FIA regulations."
    )

    lookup = {i["innovation_id"]: i for i in existing}
    updated = 0

    for inn in missing:
        user_message = (
            f"Write a lay_summary for this F1 technical innovation.\n\n"
            f"Headline: {inn['headline']}\n"
            f"Car area: {inn['car_area']}\n"
            f"Description: {inn.get('description', '')}\n"
            f"Technical mechanism: {inn.get('technical_mechanism', '')}\n\n"
            f"Write exactly 2-3 sentences:\n"
            f"1. What it is physically on the car and what limitation of conventional designs it addresses\n"
            f"2. The engineering mechanism and the main performance benefit\n"
            f"3. The key trade-off or cost of this approach\n\n"
            f"Rules: plain English only, no FIA article numbers, no regulation quotes, "
            f"no scrutineering or legality discussion, "
            f"no jargon beyond standard F1 terms (wing, floor, diffuser, suspension, engine, "
            f"turbo, battery, cooling, gearbox, tyre). Under 80 words. "
            f"Return only the summary text, no JSON, no labels."
        )

        response_text, _ = api_utils.call_llm(
            client, api, model, system_prompt, user_message, max_tokens=256
        )

        summary = response_text.strip().strip('"').strip("'")
        lookup[inn["innovation_id"]]["lay_summary"] = summary
        updated += 1
        print(f"  [{updated}/{len(missing)}] {inn['innovation_id']}: {inn['headline'][:50]}")

    schema_utils.save_innovations(list(lookup.values()))
    print(f"\nDone. Added lay_summary to {updated} innovations.")
    log_action("enrich_lay_summaries", updated, f"Added lay_summary to {updated} innovations")


def main():
    parser = argparse.ArgumentParser(
        description="Build the real innovations reference list (Stage 2)"
    )

    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument(
        "--search",
        nargs="?",
        const="_default_",
        help=f"Search mode. Optional query (default: '{DEFAULT_SEARCH_QUERY}')",
    )
    mode.add_argument(
        "--youtube",
        nargs="*",
        metavar="URL",
        help="YouTube mode. With no URLs, scrapes the 7 default videos (see reference/sources.md). "
             "Pass URLs to scrape specific videos instead.",
    )
    mode.add_argument("--manual", action="store_true", help="Interactive paste-and-extract")
    mode.add_argument(
        "--url",
        nargs="+",
        metavar="URL",
        help="Fetch one or more web article URLs and extract innovations from each. "
             "Source metadata (publication, URL) is auto-detected from the domain.",
    )
    mode.add_argument("--dedupe", action="store_true", help="Deduplicate existing innovations")
    mode.add_argument("--enrich-innovations", action="store_true",
                      help="Generate lay_summary for any real innovations that are missing it. "
                           "Uses description + technical_mechanism as source. "
                           "Writes plain-English overviews for embedding comparison.")
    parser.add_argument("--force", dest="enrich_force", action="store_true",
                        help="With --enrich-innovations: regenerate lay_summary for ALL innovations, "
                             "not just ones missing it. Use after updating the lay_summary wording.")

    api_utils.add_api_args(parser)
    args = parser.parse_args()

    if args.dedupe:
        dedupe_mode(args)
        return

    if args.enrich_innovations:
        enrich_lay_summaries(args)
        return

    # Get new innovations
    if args.search is not None:
        new_innovations = search_mode(args)
    elif args.youtube is not None:
        if not args.youtube:
            args.youtube = DEFAULT_YOUTUBE_URLS
            print(f"Using {len(args.youtube)} default YouTube URLs (see reference/sources.md)")
        new_innovations = youtube_mode(args)
    elif args.url:
        new_innovations = url_mode(args)
    elif args.manual:
        new_innovations = manual_mode(args)
    else:
        return

    if not new_innovations:
        print("No innovations extracted.")
        return

    # Assign IDs
    existing = schema_utils.load_existing_innovations()
    new_innovations = assign_ids(new_innovations, existing)

    # Validate
    valid, errors = validate_and_filter(new_innovations)
    if errors:
        print(f"\nValidation warnings ({len(errors)} issues):")
        for e in errors[:5]:
            print(f"  - {e}")

    if not valid:
        print("No valid innovations to save.")
        return

    # Save
    total = append_innovations(valid)
    if args.search:
        source_label = "search"
        details = f"Query: {args.search!r}"
    elif args.youtube:
        source_label = "youtube"
        details = f"URLs: {', '.join(args.youtube)}"
    elif args.url:
        source_label = "url"
        details = f"URLs: {', '.join(args.url)}"
    else:
        source_label = "manual"
        details = ""
    log_action(source_label, len(valid), details)

    print(f"\nSaved {len(valid)} new innovation(s). Total: {total}")


if __name__ == "__main__":
    main()
