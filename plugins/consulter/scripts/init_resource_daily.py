#!/usr/bin/env python3
"""Create starter Consulter resource files."""

from __future__ import annotations

import argparse
import os
from pathlib import Path


PROFILE_TEMPLATE = """# Personal Profile

## Stable Summary

- Name:
- Education:
- Fields:
- Skills:
- Current goals:
- Response preferences:

## Education

## Skills

## Projects

## Awards And Applications

## Personality And Preferences

## Recently Learned

## Pending Confirmation
"""


DIARY_TEMPLATE = """# Diary

Write entries manually. Codex may read this file only in /consulter mode and must not modify it.
"""


def default_resource_dir() -> Path:
    configured = os.environ.get("CONSULTER_RESOURCE_DIR")
    if configured:
        return Path(configured).expanduser()
    if os.name == "nt":
        return Path(r"D:\resource_daily")
    return Path.home() / "resource_daily"


def write_if_missing(path: Path, text: str) -> bool:
    if path.exists():
        return False
    path.write_text(text, encoding="utf-8")
    return True


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dir", default=str(default_resource_dir()))
    args = parser.parse_args()

    root = Path(args.dir).expanduser()
    root.mkdir(parents=True, exist_ok=True)

    created = []
    for name, text in {
        "profile.md": PROFILE_TEMPLATE,
        "diary.md": DIARY_TEMPLATE,
    }.items():
        path = root / name
        if write_if_missing(path, text):
            created.append(str(path))

    print(f"Resource directory: {root}")
    if created:
        print("Created:")
        for path in created:
            print(f"- {path}")
    else:
        print("No files created; existing files were preserved.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
