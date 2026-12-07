#!/usr/bin/env python3
"""Check that every external URL in the repo's Markdown files is reachable.

Usage:
    python tools/check_links.py [--timeout SECONDS] [--root PATH]

- Scans all *.md files for http(s) URLs.
- Makes a HEAD request (falls back to GET) with a browser User-Agent.
- Reports broken links (HTTP >= 400 or network error) and exits non-zero if any fail.
- Standard library only; no third-party dependencies.
"""

import argparse
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

URL_RE = re.compile(r"https?://[^\s\)\]\[\"'<>]+")

USER_AGENT = (
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/120.0 Safari/537.36"
)


def extract_urls(root: Path):
    """Yield (file, url) pairs for every external URL in Markdown files."""
    for md in sorted(root.rglob("*.md")):
        if ".git" in md.parts:
            continue
        text = md.read_text(encoding="utf-8", errors="ignore")
        for match in URL_RE.finditer(text):
            url = match.group(0).rstrip(".,;:!?")
            yield md, url


def check_url(url: str, timeout: int) -> tuple[bool, str]:
    """Return (ok, message) for a single URL."""
    req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return True, f"HTTP {resp.status}"
    except urllib.error.HTTPError as exc:
        # Some servers reject HEAD; retry with GET before declaring failure.
        if exc.code in (403, 405, 501):
            get_req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
            try:
                with urllib.request.urlopen(get_req, timeout=timeout) as resp:
                    return True, f"HTTP {resp.status} (via GET)"
            except Exception as get_exc:  # noqa: BLE001
                return False, f"HTTP {exc.code}; GET failed: {get_exc}"
        return False, f"HTTP {exc.code}"
    except Exception as exc:  # noqa: BLE001
        return False, str(exc)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--timeout", type=int, default=15, help="Per-URL timeout in seconds")
    parser.add_argument("--root", type=str, default=".", help="Repository root to scan")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    pairs = list(extract_urls(root))
    unique_urls = sorted({url for _, url in pairs})
    print(f"Found {len(pairs)} URL occurrences, {len(unique_urls)} unique URLs.")

    failures = []
    for url in unique_urls:
        ok, msg = check_url(url, args.timeout)
        status = "OK  " if ok else "FAIL"
        print(f"[{status}] {url} -> {msg}")
        if not ok:
            failures.append(url)

    if failures:
        print(f"\n{len(failures)} broken link(s):")
        for url in failures:
            print(f"  - {url}")
        return 1
    print("\nAll links OK.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
