"""Shared JSON schema validation utilities."""

import json
from pathlib import Path

import jsonschema

PROJECT_ROOT = Path(__file__).parent.parent
SCHEMAS_DIR = PROJECT_ROOT / "schemas"

_schema_cache: dict = {}


def load_schema(schema_name: str) -> dict:
    """Load and cache a JSON schema by filename."""
    if schema_name not in _schema_cache:
        path = SCHEMAS_DIR / schema_name
        with open(path) as f:
            _schema_cache[schema_name] = json.load(f)
    return _schema_cache[schema_name]


def validate_idea_output(data: dict) -> tuple:
    """Validate data against idea_schema.json.

    Returns (is_valid: bool, errors: list[str]).
    """
    schema = load_schema("idea_schema.json")
    validator = jsonschema.Draft7Validator(schema)
    errors = [e.message for e in validator.iter_errors(data)]
    return len(errors) == 0, errors


def validate_innovation(data: dict) -> tuple:
    """Validate a single innovation against innovation_schema.json.

    Returns (is_valid: bool, errors: list[str]).
    """
    schema = load_schema("innovation_schema.json")
    validator = jsonschema.Draft7Validator(schema)
    errors = [e.message for e in validator.iter_errors(data)]
    return len(errors) == 0, errors


def validate_innovations_list(data: list) -> tuple:
    """Validate an array of innovations.

    Returns (is_valid: bool, errors: list[str]).
    """
    all_errors = []
    for i, item in enumerate(data):
        valid, errors = validate_innovation(item)
        if not valid:
            all_errors.extend([f"Item {i} ({item.get('innovation_id', '?')}): {e}" for e in errors])
    return len(all_errors) == 0, all_errors


def next_innovation_id(existing: list) -> str:
    """Return the next REAL-NNN ID based on existing entries."""
    max_num = 0
    for item in existing:
        iid = item.get("innovation_id", "")
        if iid.startswith("REAL-"):
            try:
                num = int(iid.split("-")[1])
                max_num = max(max_num, num)
            except (ValueError, IndexError):
                pass
    return f"REAL-{max_num + 1:03d}"


def next_idea_id(existing: list) -> str:
    """Return the next IDEA-NNN ID based on existing entries."""
    max_num = 0
    for item in existing:
        iid = item.get("idea_id", "")
        if iid.startswith("IDEA-"):
            try:
                num = int(iid.split("-")[1])
                max_num = max(max_num, num)
            except (ValueError, IndexError):
                pass
    return f"IDEA-{max_num + 1:03d}"


def load_existing_innovations() -> list:
    """Load existing innovations from reference/real_innovations.json.

    Returns empty list if file doesn't exist.
    """
    path = PROJECT_ROOT / "reference" / "real_innovations.json"
    if not path.exists() or path.stat().st_size == 0:
        return []
    with open(path) as f:
        return json.load(f)


def save_innovations(innovations: list) -> None:
    """Save innovations list to reference/real_innovations.json."""
    path = PROJECT_ROOT / "reference" / "real_innovations.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w") as f:
        json.dump(innovations, f, indent=2)
