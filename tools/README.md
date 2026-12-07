# Tools

> Automated checks that keep the curriculum trustworthy. Run them locally before every PR; CI runs them on every push.

## check_links.py — broken-link check

```bash
python tools/check_links.py
python tools/check_links.py --timeout 20 --root .
```

Scans all Markdown files for external URLs and verifies each one responds. Exits non-zero on any broken link. Standard library only.

## check_content.py — content check

```bash
python tools/check_content.py
```

Verifies:

1. Every Core module has all 7 template sections.
2. Every file listing video URLs records `access: A|B` and `last_verified: YYYY-MM-DD`.
3. No banned phrases (trials/previews/paid access presented as content).
4. Every internal relative link resolves to a real file.

## CI

- `.github/workflows/link-check.yml` — runs `check_links.py` on push/PR (weekly scheduled re-verification too).
- `.github/workflows/content-check.yml` — runs `check_content.py` on push/PR.

If a check fails because a university page moved, update the URL, re-verify, and bump `last_verified`. Never delete a check to make CI green.
