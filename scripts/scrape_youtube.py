"""Stage 2: Extract innovations from YouTube technical analysis videos.

Separate CLI from scrape_innovations.py — takes YouTube URLs,
pulls transcripts, extracts innovations via LLM, and appends to
the same reference/real_innovations.json.

Usage:
    python scrape_youtube.py URL1 URL2 ...
    python scrape_youtube.py --model gpt-5.2 URL1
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
TRANSCRIPTS_DIR = PROJECT_ROOT / "reference" / "transcripts"
SCRAPE_LOG_PATH = PROJECT_ROOT / "reference" / "scrape_log.md"


def extract_video_id(url: str) -> str | None:
    """Extract YouTube video ID from various URL formats."""
    patterns = [
        r"(?:youtube\.com/watch\?v=|youtu\.be/|youtube\.com/embed/)([a-zA-Z0-9_-]{11})",
        r"youtube\.com/shorts/([a-zA-Z0-9_-]{11})",
    ]
    for pattern in patterns:
        match = re.search(pattern, url)
        if match:
            return match.group(1)
    return None


def get_transcript(video_id: str) -> str | None:
    """Pull transcript for a YouTube video."""
    try:
        from youtube_transcript_api import YouTubeTranscriptApi

        transcript_list = YouTubeTranscriptApi.get_transcript(video_id)
        # Format with timestamps
        lines = []
        for entry in transcript_list:
            minutes = int(entry["start"] // 60)
            seconds = int(entry["start"] % 60)
            lines.append(f"[{minutes:02d}:{seconds:02d}] {entry['text']}")
        return "\n".join(lines)
    except Exception as e:
        print(f"  Error getting transcript for {video_id}: {e}", file=sys.stderr)
        return None


def load_youtube_prompt() -> str:
    """Load the YouTube-specific extraction prompt."""
    text = SCRAPE_PROMPT_PATH.read_text()
    marker = "## For YouTube transcript extraction"
    end_marker = "## For manual mode"

    start = text.find(marker)
    if start == -1:
        return text  # fallback: use whole prompt

    end = text.find(end_marker, start)
    if end == -1:
        return text[start:]
    return text[start:end].strip()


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


def process_video(url: str, args, existing: list) -> list:
    """Process a single YouTube video: get transcript, extract innovations."""
    video_id = extract_video_id(url)
    if not video_id:
        print(f"  Could not extract video ID from: {url}", file=sys.stderr)
        return []

    print(f"\nProcessing video: {video_id}")

    # Get transcript
    transcript = get_transcript(video_id)
    if not transcript:
        return []

    # Save raw transcript
    TRANSCRIPTS_DIR.mkdir(parents=True, exist_ok=True)
    transcript_path = TRANSCRIPTS_DIR / f"{video_id}.txt"
    transcript_path.write_text(transcript)
    print(f"  Saved transcript to {transcript_path}")

    # Load YouTube-specific prompt
    youtube_prompt = load_youtube_prompt()

    system_prompt = (
        "You are extracting specific technical innovations from a Formula 1 "
        "technical analysis video transcript. Extract only innovations where the "
        "speaker describes a specific technical mechanism clearly. "
        "Return findings as a JSON array."
    )

    user_message = f"""{youtube_prompt}

---

Video URL: {url}
Video ID: {video_id}

Transcript:

{transcript}"""

    client, api, model = api_utils.get_client(args)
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
        print(f"  Could not parse innovations list", file=sys.stderr)
        return []

    # Fill in source metadata
    for inn in innovations:
        inn["source_url"] = url
        if not inn.get("source_publication") or inn["source_publication"] == "TO_BE_FILLED":
            inn["source_publication"] = f"YouTube — {video_id}"
        if inn.get("date_spotted") == "TO_BE_FILLED":
            inn["date_spotted"] = datetime.now().strftime("%Y-%m-%d")
        if inn.get("source_author") == "null" or not inn.get("source_author"):
            inn["source_author"] = None

    print(f"  Extracted {len(innovations)} innovation(s)")
    return innovations


def main():
    parser = argparse.ArgumentParser(
        description="Extract F1 innovations from YouTube technical analysis videos"
    )
    parser.add_argument("urls", nargs="+", help="YouTube video URLs")
    api_utils.add_api_args(parser)
    args = parser.parse_args()

    existing = schema_utils.load_existing_innovations()
    all_new = []

    for url in args.urls:
        innovations = process_video(url, args, existing + all_new)
        all_new.extend(innovations)

    if not all_new:
        print("\nNo innovations extracted from any video.")
        return

    # Assign IDs
    next_num = int(schema_utils.next_innovation_id(existing + all_new[:0]).split("-")[1])
    # Re-calculate based on existing
    next_num = int(schema_utils.next_innovation_id(existing).split("-")[1])
    for inn in all_new:
        inn["innovation_id"] = f"REAL-{next_num:03d}"
        next_num += 1

    # Validate
    valid = []
    for inn in all_new:
        is_valid, errors = schema_utils.validate_innovation(inn)
        if is_valid:
            valid.append(inn)
        else:
            print(f"  Validation error for '{inn.get('headline', '?')}': {errors}")

    if not valid:
        print("No valid innovations to save.")
        return

    # Append to reference file
    existing.extend(valid)
    schema_utils.save_innovations(existing)

    log_action("youtube", len(valid), f"Videos: {len(args.urls)}")

    print(f"\nSaved {len(valid)} new innovation(s). Total: {len(existing)}")


if __name__ == "__main__":
    main()
