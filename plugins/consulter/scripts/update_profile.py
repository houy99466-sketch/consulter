#!/usr/bin/env python3
"""Append durable personal facts to Consulter profile.md."""

from __future__ import annotations

import argparse
import os
import re
from datetime import datetime
from pathlib import Path


SECTION_ALIASES = {
    "summary": "Stable Summary",
    "stable": "Stable Summary",
    "education": "Education",
    "skill": "Skills",
    "skills": "Skills",
    "project": "Projects",
    "projects": "Projects",
    "award": "Awards And Applications",
    "awards": "Awards And Applications",
    "application": "Awards And Applications",
    "applications": "Awards And Applications",
    "personality": "Personality And Preferences",
    "preference": "Personality And Preferences",
    "preferences": "Personality And Preferences",
    "recent": "Recently Learned",
    "recently-learned": "Recently Learned",
    "pending": "Pending Confirmation",
}


def default_resource_dir() -> Path:
    configured = os.environ.get("CONSULTER_RESOURCE_DIR")
    if configured:
        return Path(configured).expanduser()
    if os.name == "nt":
        return Path(r"D:\resource_daily")
    return Path.home() / "resource_daily"


def normalize_section(section: str, pending: bool) -> str:
    if pending:
        return "Pending Confirmation"
    key = section.strip().lower().replace("_", "-")
    return SECTION_ALIASES.get(key, section.strip())


def ensure_profile(path: Path) -> None:
    if path.exists():
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        "# Personal Profile\n\n## Stable Summary\n\n## Education\n\n## Skills\n\n"
        "## Projects\n\n## Awards And Applications\n\n"
        "## Personality And Preferences\n\n## Recently Learned\n\n"
        "## Pending Confirmation\n",
        encoding="utf-8",
    )


def append_to_section(text: str, section: str, bullet: str) -> str:
    heading = f"## {section}"
    pattern = re.compile(rf"(^##\s+{re.escape(section)}\s*$)", re.MULTILINE)
    match = pattern.search(text)
    if not match:
        suffix = "" if text.endswith("\n") else "\n"
        return f"{text}{suffix}\n{heading}\n\n{bullet}\n"

    next_heading = re.search(r"^##\s+", text[match.end() :], re.MULTILINE)
    insert_at = len(text) if next_heading is None else match.end() + next_heading.start()
    before = text[:insert_at].rstrip()
    after = text[insert_at:]
    return f"{before}\n{bullet}\n{after}"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dir", default=str(default_resource_dir()))
    parser.add_argument("--section", default="recent")
    parser.add_argument("--fact", required=True)
    parser.add_argument("--source", default="conversation")
    parser.add_argument("--pending", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    root = Path(args.dir).expanduser()
    profile = root / "profile.md"
    ensure_profile(profile)

    section = normalize_section(args.section, args.pending)
    now = datetime.now().astimezone().isoformat(timespec="seconds")
    fact = " ".join(args.fact.split())
    source = " ".join(args.source.split())
    bullet = f"- {fact} (updated: {now}; source: {source})"

    text = profile.read_text(encoding="utf-8", errors="replace")
    if bullet in text:
        print("No change: identical fact already exists.")
        return 0
    updated = append_to_section(text, section, bullet)

    if args.dry_run:
        print(updated)
        return 0

    profile.write_text(updated, encoding="utf-8")
    print(f"Updated {profile}")
    print(f"Section: {section}")
    print(bullet)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
