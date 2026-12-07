# Roadmap

> Where this curriculum is going, what V1 covers, and how new tracks get added. Updated as milestones ship.

## V1 — Now (this release)

**Goal:** a complete, end-to-end path from zero to portfolio-ready for three pilot careers.

- [x] Foundation: README, ROADMAP, CONTRIBUTING, free-resource policy, module template, link-check workflow
- [x] `00-start-here/` — how to use, math diagnostic, Excel/Python setup, learning method
- [x] `01-core/` — all 7 modules with substantive starter content:
  1. Financial Orientation
  2. Math & Statistics
  3. Accounting
  4. Economics
  5. Corporate Finance
  6. Markets & Instruments
  7. Excel, Python & SQL
- [x] Three pilot tracks, end-to-end (curriculum, projects, interview prep, resources):
  - Investment Banking & M&A
  - Corporate Finance & FP&A
  - Equity Research & Asset Management
- [x] Capstone datasets, rubrics, and model answers for all three tracks
- [x] `03-certifications/`, `04-projects/`, `05-resources/`, `06-career-guide/`
- [x] Automated broken-link and content checks (`tools/` + `.github/workflows/`)

**V1 success criteria:** a learner can go from the diagnostic to a finished capstone using only free resources, with every video link verified and every module checkpointed.

## V1.1 — Next (planned)

- Expand each Core module with additional worked examples and a second problem set.
- Add per-module self-check quizzes (Markdown + optional auto-grader).
- Add 2–3 more free datasets (FRED, Yahoo Finance via `yfinance`, Damodaran archives) with reproducible notebooks.
- Improve accessibility: transcripts guidance, alt-text conventions, reading-level checks.

## V2 — Expansion (candidate tracks)

Structure is ready for more tracks. Candidates, in priority order:

1. **Risk Management & Treasury**
2. **Quantitative Finance (foundations)**
3. **Private Equity & Venture Capital**
4. **Wealth Management & Financial Planning**
5. **Commercial Banking & Credit**
6. **Fintech & Digital Assets** (with careful free-resource vetting)

Each new track must ship with: `README.md`, `curriculum.md`, `projects.md`, `interview-prep.md`, `resources.md`, a capstone with dataset + rubric + model answer, and verified free resources only.

## How to propose a track or module

1. Open an issue describing the career, target roles, and the free university backbone you would use.
2. Draft the five track files following the [module template](05-resources/module-template.md).
3. Submit a PR. Maintainers check: free-resource compliance, verified URLs, checkpoint quality, and capstone feasibility.

See [CONTRIBUTING.md](CONTRIBUTING.md) for the full workflow.

## Non-goals

- No accredited degrees, no job guarantees, no paid partnerships.
- No link dumps: every resource must be embedded in original explanations, exercises, and projects.
- No paywalled, trial, or preview-only content — ever.
