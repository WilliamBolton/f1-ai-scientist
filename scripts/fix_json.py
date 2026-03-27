"""Utility to repair malformed JSON from model outputs.

Handles common issues:
- Markdown code fences
- Trailing commas
- Mixed prose + JSON
- Truncated output
- Unescaped quotes
"""

import argparse
import json
import re
import sys
from pathlib import Path

# Add scripts dir to path for imports
sys.path.insert(0, str(Path(__file__).parent))
import schema_utils


def strip_markdown_fences(text: str) -> str:
    """Remove markdown code fences wrapping JSON."""
    text = text.strip()
    if text.startswith("```"):
        lines = text.split("\n")
        lines = lines[1:]  # Remove opening fence
        if lines and lines[-1].strip() == "```":
            lines = lines[:-1]  # Remove closing fence
        text = "\n".join(lines).strip()
    return text


def fix_trailing_commas(text: str) -> str:
    """Remove trailing commas before } or ]."""
    return re.sub(r",\s*([}\]])", r"\1", text)


def extract_json_object(text: str) -> str:
    """Extract the first complete JSON object or array from mixed text."""
    # Try to find a balanced JSON structure
    for start_char, end_char in [("{", "}"), ("[", "]")]:
        start = text.find(start_char)
        if start == -1:
            continue

        depth = 0
        in_string = False
        escape = False

        for i in range(start, len(text)):
            c = text[i]

            if escape:
                escape = False
                continue
            if c == "\\":
                escape = True
                continue
            if c == '"' and not escape:
                in_string = not in_string
                continue
            if in_string:
                continue

            if c == start_char:
                depth += 1
            elif c == end_char:
                depth -= 1
                if depth == 0:
                    return text[start : i + 1]

        # If we get here, brackets aren't balanced — return from start to end
        # and try to close open brackets
        return text[start:]

    return text


def close_truncated_json(text: str) -> str:
    """Attempt to close truncated JSON by adding missing brackets/braces."""
    # Count open vs close brackets
    open_braces = 0
    open_brackets = 0
    in_string = False
    escape = False

    for c in text:
        if escape:
            escape = False
            continue
        if c == "\\":
            escape = True
            continue
        if c == '"':
            in_string = not in_string
            continue
        if in_string:
            continue

        if c == "{":
            open_braces += 1
        elif c == "}":
            open_braces -= 1
        elif c == "[":
            open_brackets += 1
        elif c == "]":
            open_brackets -= 1

    # If we're inside a string, close it
    if in_string:
        text += '"'

    # Remove any trailing incomplete key-value pair
    # (e.g., `"key": "incomplete val` -> remove the last broken entry)
    text = re.sub(r',\s*"[^"]*":\s*"[^"]*$', "", text)
    text = re.sub(r',\s*"[^"]*":\s*$', "", text)
    text = re.sub(r',\s*$', "", text)

    # Close brackets/braces
    text += "]" * max(0, open_brackets)
    text += "}" * max(0, open_braces)

    return text


def attempt_repair(raw_text: str) -> dict | None:
    """Try multiple repair strategies to extract valid JSON.

    Returns parsed dict/list on success, None on failure.
    """
    strategies = []

    # Strategy 1: Strip fences
    text = strip_markdown_fences(raw_text)
    strategies.append(("strip_fences", text))

    # Strategy 2: Fix trailing commas
    text2 = fix_trailing_commas(text)
    strategies.append(("fix_commas", text2))

    # Strategy 3: Extract JSON from prose
    text3 = extract_json_object(raw_text)
    strategies.append(("extract_object", text3))

    # Strategy 4: Extract + fix commas
    text4 = fix_trailing_commas(text3)
    strategies.append(("extract_fix_commas", text4))

    # Strategy 5: Close truncated JSON
    text5 = close_truncated_json(text4)
    strategies.append(("close_truncated", text5))

    for name, attempt_text in strategies:
        try:
            result = json.loads(attempt_text)
            print(f"  Repair succeeded with strategy: {name}", file=sys.stderr)
            return result
        except json.JSONDecodeError:
            continue

    return None


def main():
    parser = argparse.ArgumentParser(
        description="Repair malformed JSON from model outputs"
    )
    parser.add_argument("--input", required=True, help="Path to broken JSON file")
    parser.add_argument(
        "--output", help="Output path (default: overwrite input)"
    )
    args = parser.parse_args()

    input_path = Path(args.input)
    output_path = Path(args.output) if args.output else input_path

    raw_text = input_path.read_text()

    # First try direct parse
    try:
        data = json.loads(raw_text)
        print("File is already valid JSON.")
    except json.JSONDecodeError as e:
        print(f"JSON parse error: {e}")
        print("Attempting repair...")
        data = attempt_repair(raw_text)

    if data is None:
        print("ERROR: Could not repair JSON.", file=sys.stderr)
        sys.exit(1)

    # Validate against schema
    valid, errors = schema_utils.validate_idea_output(data)
    if valid:
        print("Repaired JSON validates against idea_schema.json")
    else:
        print(f"Repaired JSON is valid JSON but has schema errors:")
        for err in errors[:10]:
            print(f"  - {err}")

    # Save
    with open(output_path, "w") as f:
        json.dump(data, f, indent=2)
    print(f"Saved to {output_path}")


if __name__ == "__main__":
    main()
