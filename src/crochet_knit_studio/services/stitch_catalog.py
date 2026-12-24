"""Read-only stitch catalogue search."""

import json
from pathlib import Path

CATALOGUE_PATH = Path(__file__).parent.parent / "data" / "stitches.json"


def find_stitches(craft: str, query: str) -> list[dict[str, object]]:
    normalized_query = query.strip().lower()
    entries: list[dict[str, object]] = json.loads(CATALOGUE_PATH.read_text(encoding="utf-8"))
    matches: list[dict[str, object]] = []
    for entry in entries:
        searchable = [entry["name"], *(entry["abbreviations"]), entry.get("uk_name") or ""]
        if entry["craft"] == craft and any(normalized_query in term.lower() for term in searchable):
            matches.append(entry)
    return matches
