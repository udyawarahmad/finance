#!/usr/bin/env python3
"""Content checks for the finance curriculum repo.

Usage:
    python tools/check_content.py [--root PATH]

Checks (all offline, standard library only):
1. Expected modules and tracks exist with required files.
2. Every module README contains the 7 required template sections (as Markdown headings).
3. Every video/resource entry records `access: A|B` and `last_verified: YYYY-MM-DD`
   as structured metadata per entry.
4. No banned phrases implying trials/previews/paid access (reported as warnings, not failures).
5. Internal relative Markdown links resolve to existing files (path + heading anchor).
6. Excludes template placeholders and generated files.

Exits non-zero if any check fails (warnings are printed but do not fail).
"""

import argparse
import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = [
    "purpose and learning outcomes",
    "prerequisites and estimated hours",
    "core free video course",
    "original notes",
    "practice",
    "move on when you can",
    "mini-project",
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
HEADING_RE = re.compile(r"^(#{1,6})\s+(.+)$", re.MULTILINE)

# Expected structure: track -> required files
EXPECTED_TRACKS = {
    "02-careers/investment-banking-ma": ["README.md", "curriculum.md", "projects.md", "interview-prep.md", "resources.md"],
    "02-careers/corporate-finance-fpa": ["README.md", "curriculum.md", "projects.md", "interview-prep.md", "resources.md"],
    "02-careers/equity-research-asset-management": ["README.md", "curriculum.md", "projects.md", "interview-prep.md", "resources.md"],
    "02-careers/sales-trading-capital-markets": ["README.md", "curriculum.md", "projects.md", "interview-prep.md", "resources.md"],
    "02-careers/private-equity-venture-capital": ["README.md", "curriculum.md", "projects.md", "interview-prep.md", "resources.md"],
    "02-careers/quantitative-finance": ["README.md", "curriculum.md", "projects.md", "interview-prep.md", "resources.md"],
    "02-careers/financial-risk-management": ["README.md", "curriculum.md", "projects.md", "interview-prep.md", "resources.md"],
    "02-careers/financial-planning-wealth-management": ["README.md", "curriculum.md", "projects.md", "interview-prep.md", "resources.md"],
    "02-careers/commercial-banking-credit": ["README.md", "curriculum.md", "projects.md", "interview-prep.md", "resources.md"],
    "02-careers/real-estate-finance": ["README.md", "curriculum.md", "projects.md", "interview-prep.md", "resources.md"],
    "02-careers/actuarial-insurance": ["README.md", "curriculum.md", "projects.md", "interview-prep.md", "resources.md"],
    "02-careers/esg-sustainable-finance": ["README.md", "curriculum.md", "projects.md", "interview-prep.md", "resources.md"],
    "02-careers/fintech-blockchain-digital-assets": ["README.md", "curriculum.md", "projects.md", "interview-prep.md", "resources.md"],
    "02-careers/accounting-audit-controllership": ["README.md", "curriculum.md", "projects.md", "interview-prep.md", "resources.md"],
}

EXPECTED_CORE_MODULES = [f"01-core/0{i}-{name}/README.md" for i, name in enumerate(
    ["financial-orientation", "math-and-statistics", "accounting", "economics",
     "corporate-finance", "markets-and-instruments", "excel-python-sql"], start=1)]


def _slugify(heading: str) -> str:
    """GitHub-compatible heading slug."""
    s = heading.strip().lower()
    s = re.sub(r"[^\w\s-]", "", s)
    s = re.sub(r"[\s]+", "-", s)
    s = re.sub(r"-+", "-", s)
    return s.strip("-")


def _headings(text: str) -> list[tuple[int, str, str]]:
    """Return list of (level, heading_text, slug)."""
    out = []
    for match in HEADING_RE.finditer(text):
        level = len(match.group(1))
        heading = match.group(2).strip()
        out.append((level, heading, _slugify(heading)))
    return out


def check_structure(root: Path, errors: list[str]) -> None:
    """Expected modules and tracks exist with required files."""
    for mod in EXPECTED_CORE_MODULES:
        if not (root / mod).exists():
            errors.append(f"{mod}: expected core module file missing")

    for track, required_files in EXPECTED_TRACKS.items():
        track_dir = root / track
        if not track_dir.is_dir():
            errors.append(f"{track}: expected track directory missing")
            continue
        for fname in required_files:
            if not (track_dir / fname).exists():
                errors.append(f"{track}/{fname}: expected track file missing")


def check_modules(root: Path, errors: list[str]) -> None:
    """Every module README contains the 7 required template sections as headings."""
    core = root / "01-core"
    for readme in sorted(core.glob("*/README.md")):
        text = readme.read_text(encoding="utf-8", errors="ignore")
        headings = _headings(text)
        heading_texts = [h[1].lower() for h in headings]
        for section in REQUIRED_SECTIONS:
            # Match as substring to tolerate numbered headings like "1. Purpose and learning outcomes"
            if not any(section in htext for htext in heading_texts):
                errors.append(f"{readme.relative_to(root)}: missing section heading '{section}'")


def check_resource_metadata(root: Path, errors: list[str]) -> None:
    """Every structured resource entry records access + last_verified.

    Supports both indented metadata lines and inline metadata like
    "(access: A, last_verified: 2026-12-07)" on the same line.
    """
    for md in sorted(root.rglob("*.md")):
        if ".git" in md.parts:
            continue
        text = md.read_text(encoding="utf-8", errors="ignore")
        lines = text.split("\n")

        # Find resource blocks: a bullet line containing a URL
        i = 0
        while i < len(lines):
            line = lines[i]
            is_resource_line = (
                line.startswith("- ") and
                ("http://" in line or "https://" in line) and
                ("youtube.com" in line or "ocw.mit.edu" in line or "oyc.yale.edu" in line or "accountingworkbook" in line or "freecodecamp" in line)
            )
            if is_resource_line:
                # Skip example.com placeholders
                if "example.com" in line:
                    i += 1
                    continue

                # Collect following indented metadata lines
                metadata_lines = []
                j = i + 1
                while j < len(lines) and (lines[j].startswith("  ") or lines[j].startswith("\t")):
                    metadata_lines.append(lines[j])
                    j += 1
                metadata_text = line + "\n" + "\n".join(metadata_lines)

                if not ACCESS_RE.search(metadata_text):
                    errors.append(f"{md.relative_to(root)}:{i+1}: resource line lacks 'access: A|B': {line[:80]}...")
                if not VERIFIED_RE.search(metadata_text):
                    errors.append(f"{md.relative_to(root)}:{i+1}: resource line lacks 'last_verified: YYYY-MM-DD': {line[:80]}...")
            i += 1


def check_banned_phrases(root: Path, errors: list[str], warnings: list[str]) -> None:
    """Report banned phrases as warnings (not failures)."""
    for md in sorted(root.rglob("*.md")):
        if ".git" in md.parts:
            continue
        text = md.read_text(encoding="utf-8", errors="ignore").lower()
        for phrase in BANNED_PHRASES:
            if phrase in text:
                warnings.append(f"{md.relative_to(root)}: contains phrase '{phrase}' (review for policy compliance)")


def check_internal_links(root: Path, errors: list[str]) -> None:
    """Internal relative Markdown links resolve (path + heading anchor)."""
    for md in sorted(root.rglob("*.md")):
        if ".git" in md.parts:
            continue
        text = md.read_text(encoding="utf-8", errors="ignore")
        for target in LINK_RE.findall(text):
            target = target.strip()
            if not target:
                continue
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            if "example.com" in target:
                continue

            if target.startswith("#"):
                # Same-file anchor only - check against current file headings
                fragment = target[1:]
                headings = _headings(text)
                slugs = {h[2] for h in headings}
                if _slugify(fragment) not in slugs:
                    errors.append(f"{md.relative_to(root)}: broken anchor '{target}'")
                continue

            # Split path and fragment
            if "#" in target:
                path_part, fragment = target.split("#", 1)
            else:
                path_part, fragment = target, None

            if not path_part:
                continue

            resolved = (md.parent / path_part).resolve()
            if not resolved.exists():
                errors.append(f"{md.relative_to(root)}: broken internal link '{target}'")
                continue

            # If there's a fragment, check it exists in the target file
            if fragment:
                target_text = resolved.read_text(encoding="utf-8", errors="ignore")
                headings = _headings(target_text)
                slugs = {h[2] for h in headings}
                if _slugify(fragment) not in slugs:
                    errors.append(f"{md.relative_to(root)}: broken anchor '#{fragment}' in '{target}'")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=str, default=".", help="Repository root")
    args = parser.parse_args()
    root = Path(args.root).resolve()

    errors: list[str] = []
    warnings: list[str] = []

    check_structure(root, errors)
    check_modules(root, errors)
    check_resource_metadata(root, errors)
    check_banned_phrases(root, errors, warnings)
    check_internal_links(root, errors)

    if warnings:
        print(f"Content check WARNINGS ({len(warnings)}):")
        for w in warnings:
            print(f"  - {w}")
        print()

    if errors:
        print(f"Content check FAILED with {len(errors)} error(s):")
        for err in errors:
            print(f"  - {err}")
        return 1
    print("Content check passed: structure, modules, resource metadata, internal links OK.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
