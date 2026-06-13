#!/usr/bin/env python3
"""Emit compact Consulter context for Codex hooks.

Default behavior reads profile context only. Diary content is read only when
the user prompt contains /consulter.
"""

from __future__ import annotations

import json
import os
import sys
from datetime import datetime
from pathlib import Path


MAX_PROFILE_CHARS = int(os.environ.get("CONSULTER_MAX_PROFILE_CHARS", "6000"))
MAX_DIARY_CHARS = int(os.environ.get("CONSULTER_MAX_DIARY_CHARS", "8000"))


def default_resource_dir() -> Path:
    configured = os.environ.get("CONSULTER_RESOURCE_DIR")
    if configured:
        return Path(configured).expanduser()
    if os.name == "nt":
        return Path(r"D:\resource_daily")
    return Path.home() / "resource_daily"


def read_stdin_payload() -> tuple[str, dict]:
    raw = sys.stdin.read()
    if not raw.strip():
        return "", {}
    try:
        payload = json.loads(raw)
    except json.JSONDecodeError:
        return raw, {}
    prompt = (
        payload.get("prompt")
        or payload.get("userPrompt")
        or payload.get("message")
        or payload.get("input")
        or ""
    )
    return str(prompt), payload


def modified(path: Path) -> str:
    if not path.exists():
        return "missing"
    return datetime.fromtimestamp(path.stat().st_mtime).astimezone().isoformat(timespec="seconds")


def read_text(path: Path, limit: int) -> str:
    if not path.exists():
        return ""
    text = path.read_text(encoding="utf-8", errors="replace").strip()
    if len(text) <= limit:
        return text
    return text[:limit].rstrip() + "\n...[truncated]"


def fenced(label: str, text: str) -> str:
    if not text:
        return f"{label}: not found or empty"
    return f"{label}:\n```markdown\n{text}\n```"


def main() -> int:
    prompt, _payload = read_stdin_payload()
    wants_diary = "/consulter" in prompt.lower()

    root = default_resource_dir()
    profile = root / "profile.md"
    profile_summary = root / "profile_summary.md"
    diary = root / "diary.md"

    now = datetime.now().astimezone().isoformat(timespec="seconds")
    profile_source = profile_summary if profile_summary.exists() else profile
    profile_text = read_text(profile_source, MAX_PROFILE_CHARS)

    lines = [
        "Consulter context:",
        f"- Current local time: {now}",
        f"- Resource directory: {root}",
        f"- Profile source: {profile_source}",
        f"- Profile modified: {modified(profile_source)}",
        "- Diary policy: diary.md is not loaded by default. It is loaded only when the prompt contains /consulter.",
        "- Profile update policy: if the current conversation reveals durable personal facts, update profile.md with scripts/update_profile.py. Ask first for sensitive, ambiguous, or emotional facts. Never write diary.md.",
        fenced("Profile context", profile_text),
    ]

    if wants_diary:
        diary_text = read_text(diary, MAX_DIARY_CHARS)
        lines.extend(
            [
                "",
                "Consulter /consulter mode is active.",
                f"- Diary path: {diary}",
                f"- Diary modified: {modified(diary)}",
                "- Diary is read-only. Do not edit, rewrite, append to, or normalize diary.md.",
                fenced("Diary context", diary_text),
            ]
        )

    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
