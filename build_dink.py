#!/usr/bin/env python3
"""Flatten grouped Team420-DINK source JSON into import-ready Dink configs and lint for secrets/bad values."""

import json
import re
import sys
from pathlib import Path

WEBHOOK_REGEX = re.compile(r"https://(?:ptb\.|canary\.)?discord(?:app)?\.com/api/webhooks/\d+/[A-Za-z0-9_-]+")
SOURCE_FILE = Path("Team420-DINK-v2.json")
DIST_FILE = Path("team420-core.json")


def lint_and_flatten(source_path: Path, dist_path: Path) -> None:
    raw = source_path.read_text(encoding="utf-8")

    if WEBHOOK_REGEX.search(raw):
        print("ERROR: Live Discord webhook URL detected in source JSON! Aborting.", file=sys.stderr)
        sys.exit(1)

    data = json.loads(raw)
    flat = {}
    for key, value in data.items():
        if key.startswith("_meta_"):
            continue
        if isinstance(value, dict):
            flat.update(value)
        else:
            flat[key] = value

    # Sanity checks
    if flat.get("deathIgnoredRegions") == "false":
        print("ERROR: deathIgnoredRegions must be '' or comma-separated region IDs, not 'false'.", file=sys.stderr)
        sys.exit(1)

    if flat.get("notifyChat") and "CLAN" in flat.get("chatMessageTypes", []):
        print("WARNING: notifyChat is enabled with CLAN chat message types; verify this won't spam.", file=sys.stderr)

    dist_path.write_text(json.dumps(flat, indent=2) + "\n", encoding="utf-8")
    print(f"OK: Flattened {len(flat)} keys -> {dist_path}")


if __name__ == "__main__":
    lint_and_flatten(SOURCE_FILE, DIST_FILE)
