# Contributing

> Thank you for helping make university-level finance free for everyone. This guide keeps quality high and resources genuinely free.

## 1. Ground rules

- **Free only.** Only Access A (fully open, no account) or Access B (free account, clearly tagged) resources. No trials, previews, expiring access, or paid certificates required for content. See [05-resources/free-resource-policy.md](05-resources/free-resource-policy.md).
- **Verify every URL.** Open the link, confirm it is the canonical course page (not a mirror, not a search result), and record `access` + `last_verified: YYYY-MM-DD`.
- **Original first.** Write intuitive explanations in your own words. Link to lectures; do not copy lecture transcripts or slides.
- **Global English.** Use international English, define jargon on first use, and prefer examples that work across regions (note where US-specific rules apply).
- **Honest positioning.** Never imply accreditation, guaranteed employment, or guaranteed returns.

## 2. What to contribute

| Contribution | Where | Notes |
|---|---|---|
| Fix a broken link | The file containing it | Update `last_verified`. Run `python tools/check_links.py` locally. |
| Add a free resource | `05-resources/` + relevant module/track `resources.md` | Must meet the free-resource policy and include access + verified date. |
| Improve a module | `01-core/<module>/README.md` | Follow the [module template](05-resources/module-template.md). Keep checkpoints measurable. |
| New exercise / solution | Module `Practice` section | Include a worked solution or model answer. |
| New track | `02-careers/<track>/` (5 files) | See [ROADMAP.md](ROADMAP.md) "How to propose a track". |
| Fix tooling / CI | `tools/`, `.github/workflows/` | Keep checks fast and dependency-light. |

## 3. Module template (required sections)

Every module must include:

1. Purpose and measurable learning outcomes
2. Prerequisites and estimated hours
3. Core free video course (title, institution, instructor, level, full URL, access A/B, last verified)
4. Original notes: intuition, formulas, worked example, common mistakes
5. Practice: problems plus Excel/Python exercises with solutions
6. Checkpoint: "Move on when you can…"
7. Mini-project connected to the track capstone

Use [05-resources/module-template.md](05-resources/module-template.md) as the skeleton.

## 4. Resource entry format

```markdown
- **Title** — Institution, Instructor (Level)
  - URL: https://example.com/course
  - access: A | B
  - last_verified: YYYY-MM-DD
  - Why it fits: one sentence on what it teaches and where in the module it is used.
```

Prefer canonical YouTube / MIT OCW / Open Yale URLs over aggregators. Do not assume Coursera/edX "audit" is free.

## 5. Pull request workflow

1. Fork and branch from `main` (or work on the assigned branch in Arena).
2. Make focused changes; run checks locally:
   ```bash
   python tools/check_links.py
   python tools/check_content.py
   ```
3. Open a PR with: what changed, which URLs you verified (and when), and how you tested exercises.
4. CI (`.github/workflows/`) runs the same checks. Address feedback; keep commits small and descriptive.

## 6. Code style

- Markdown: ATX headings, fenced code blocks with language tags, relative links inside the repo, absolute URLs for external resources.
- Python in `tools/`: standard library only where possible, `python3`, clear docstrings.
- Datasets: CSV preferred; document source, date, and licence in the capstone README.

## 7. Licence

- Repository code and tooling: Apache-2.0 ([LICENSE](LICENSE)).
- Original curriculum text: share and adapt with attribution.
- Third-party lecture content: remains under its original licence; we link, we do not re-host.
