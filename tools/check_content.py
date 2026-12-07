#!/usr/bin/env python3
"""Content checks for the finance curriculum repo.

Usage:
    python tools/check_content.py [--root PATH]

Checks (all offline, standard library only):
1. Every module README under 01-core/ contains the 7 required template sections.
2. Every video resource entry records `access: A|B` and `last_verified: YYYY-MM-DD`.
3. No banned phrases implying trials/previews/paid access as recommended content.
4. Internal relative Markdown links resolve to existing files.

Exits non-zero if any check fails.
"""

import argparse
import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = [
    "Purpose and learning outcomes",
    "Prerequisites and estimated hours",
    "Core free video course",
    "Original notes",
    "Practice",
    "Move on when you can",
    "Mini-project",
]

BANNED_PHRASES = [
    "trial version",
    "preview only",
    "paid certificate required",
    "subscribe to access",
]

ACCESS_RE = re.compile(r"access:\s*[AB]\b")
VERIFIED_RE = re.compile(r"last_verified:\s*\d{4}-\d{2}-\d{2}")
LINK_RE = re.compile(r"\]\(([^)]+)\)")


def check_modules(root: Path, errors: list[str]) -> None:
    core = root / "01-core"
    for readme in sorted(core.glob("*/README.md")):
        text = readme.read_text(encoding="utf-8", errors="ignore")
        for section in REQUIRED_SECTIONS:
            if section.lower() not in text.lower():
                errors.append(f"{readme.relative_to(root)}: missing section '{section}'")


def check_resource_metadata(root: Path, errors: list[str]) -> None:
    # Every Markdown file that lists a video resource must carry access + last_verified.
    for md in sorted(root.rglob("*.md")):
        if ".git" in md.parts:
            continue
        text = md.read_text(encoding="utf-8", errors="ignore")
        if "youtube.com" in text or "ocw.mit.edu" in text or "oyc.yale.edu" in text:
            if not ACCESS_RE.search(text):
                errors.append(f"{md.relative_to(root)}: lists video URLs but no 'access: A|B'")
            if not VERIFIED_RE.search(text):
                errors.append(f"{md.relative_to(root)}: lists video URLs but no 'last_verified: YYYY-MM-DD'")


def check_banned_phrases(root: Path, errors: list[str]) -> None:
    for md in sorted(root.rglob("*.md")):
        if ".git" in md.parts:
            continue
        text = md.read_text(encoding="utf-8", errors="ignore").lower()
        for phrase in BANNED_PHRASES:
            if phrase in text:
                errors.append(f"{md.relative_to(root)}: contains banned phrase '{phrase}'")


def check_internal_links(root: Path, errors: list[str]) -> None:
    for md in sorted(root.rglob("*.md")):
        if ".git" in md.parts:
            continue
        text = md.read_text(encoding="utf-8", errors="ignore")
        for target in LINK_RE.findall(text):
            target = target.strip()
            if not target or target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            path_part = target.split("#")[0]
            if not path_part:
                continue
            resolved = (md.parent / path_part).resolve()
            if not resolved.exists():
                errors.append(f"{md.relative_to(root)}: broken internal link '{target}'")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=str, default=".", help="Repository root")
    args = parser.parse_args()
    root = Path(args.root).resolve()

    errors: list[str] = []
    check_modules(root, errors)
    check_resource_metadata(root, errors)
    check_banned_phrases(root, errors)
    check_internal_links(root, errors)

    if errors:
        print(f"Content check FAILED with {len(errors)} error(s):")
        for err in errors:
            print(f"  - {err}")
        return 1
    print("Content check passed: modules, resource metadata, banned phrases, internal links OK.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
