# Drawbacks and gaps — honest limitations of this repo

> Every self-study repo has limitations. This page lists ours, explains why they exist, and tells you exactly how to work around each one. It also covers gaps common to similar free finance repos and how this repo tries to close them.

---

## A. Limitations of this repository (and how to work around them)

### 1. No pre-built Excel/Python model files are shipped
**The gap:** Modules tell you to build models in Excel/Python, but the repo does not contain finished `.xlsx` or `.ipynb` files for you to copy.
**Why:** Building the model yourself is where the learning happens. A finished file you copy teaches nothing; debugging your own formula teaches a lot.
**Workaround:** Each module's worked example shows the exact numbers you should get. Recreate the model in your own file, then check your result against the worked example. If they differ, find the error before moving on.

### 2. All video lessons live on external platforms (YouTube, MIT OCW, Open Yale)
**The gap:** If a video is removed, region-blocked, or the platform changes, that link breaks. The repo does not host videos.
**Why:** We cannot re-host university lectures (copyright) and we do not claim access we cannot verify.
**Workaround:**
- Every video records `access: A|B` and `last_verified: YYYY-MM-DD` so you know how fresh the link is.
- If a link breaks, search the course/instructor name + lecture title — MIT OCW, Yale OYC, and Damodaran all mirror their content on YouTube.
- Run `python3 tools/check_links.py` to find broken links, and report them via an issue or PR (see CONTRIBUTING.md).

### 3. No auto-graded assessments or certificates from this repo
**The gap:** Checkpoints, exercises, and final assessments are self-checked against provided solutions. The repo issues no certificate.
**Why:** This curriculum is not an accredited degree and does not grant credentials. Official credentials (CFA, FRM, CFP, CPA, etc.) are issued by their own bodies — see [03-certifications](03-certifications/README.md).
**Workaround:** Treat each capstone as your "certificate." Publish the model + write-up + SOURCES.md on GitHub or a free portfolio site. That public work is stronger evidence than a self-issued certificate.

### 4. No live mentor, community, or accountability structure
**The gap:** You study alone. There is no instructor to answer questions, no cohort, and no enforced schedule.
**Why:** A fully free, open repo cannot sustain live support without funding.
**Workaround:** Use the learning method (00-start-here/04-learning-method.md) to self-test. Join free communities (e.g. r/finance, r/securityanalysis, local CFA/CFA-society events) for discussion. Set your own weekly hours and track them in a progress log.

### 5. Some regions block YouTube or MIT OCW
**The gap:** Learners in countries where YouTube is restricted cannot watch the core videos.
**Why:** Outside our control.
**Workaround:** MIT OCW videos can be downloaded directly from ocw.mit.edu (no YouTube needed) — access: A · last_verified: 2026-12-07. Where possible, each module lists the OCW lecture page as the primary link and the YouTube mirror as an alternative. If both are blocked, use the lecture notes and problem sets (also on OCW) and work the worked examples without the video.

### 6. Examples are US-centric where they cite regulation/tax
**The gap:** Tax, accounting standards (US GAAP), and SEC filings examples assume a US context.
**Why:** The most accessible free public data (SEC EDGAR, Damodaran US datasets, FRED) is US-based.
**Workaround:** The concepts (DCF, WACC, double-entry, ratios) apply everywhere. Swap US GAAP for IFRS/your local GAAP, SEC EDGAR for your local regulator's filings, and FRED for your central bank's data. The methodology stays identical.

### 7. No mobile app or offline mode
**The gap:** The repo is Markdown on GitHub; there is no dedicated app and no one-click offline download.
**Why:** Markdown is the most durable, future-proof format and works on any device with a browser.
**Workaround:** Clone the repo (`git clone`) for offline reading. Videos must still be streamed (or downloaded from OCW directly).

---

## B. Gaps common to similar free finance repos (and how this repo addresses them)

| Common gap in free finance repos | How this repo addresses it |
|---|---|
| Just a list of links, no sequence | Every track is a **sequenced curriculum** with prerequisites and estimated hours per module |
| No way to know if you understood | Every module has a **checkpoint** ("Move on when you can…") + exercises with solutions |
| All theory, no practice | Every module has **Excel/Python exercises** and a **mini-project** tied to the track capstone |
| No portfolio output | Every track ends in **≥3 capstones** with rubrics, SOURCES.md, and model-answer outlines |
| Links rot and no one knows | Every video records **access + last_verified**; automated link checker + CI workflow included |
| Unclear what's free vs paid | Strict **Access A/B policy**; no trials, previews, or paid certificates required for content |
| Claims to be a "degree" or guarantees jobs | Explicit **honest positioning**: not an accredited degree, no job guarantee, not professional advice |
| No credential path | **Certification maps** (CFA, FRM, CFP, CPA/CA/ACCA/CMA, actuarial, CAIA, ESG) with honest limits |
| US-only examples | Methodology is jurisdiction-neutral; worked examples flag where data/standards are US-based |

---

## C. What "university-level but easy to follow" means here

- **University-level:** concepts match MIT OCW 15.401/18.S096, Yale ECON 252, and NYU Stern Damodaran content — TVM, DCF, WACC, CAPM, portfolio theory, derivatives, accounting, econometrics, stochastic processes.
- **Easy to follow:** each module leads with plain-language intuition, then states the formula, then walks one fully worked example with actual numbers, then flags common mistakes and model limitations before any interview/application material.
- **No secret words or numbers:** every worked example shows the full calculation; no step is skipped; every assumption is stated.

---

## D. How to help close these gaps

- Found a broken link? Run `python3 tools/check_links.py`, then open an issue or send a PR with the fixed URL (CONTRIBUTING.md).
- Want a worked example in your local currency/standards? Fork, adapt, and submit a PR.
- Built a capstone and want it listed as a model answer? Submit a PR to the relevant track's `projects.md`.
- Translate a module? Keep the structure, add your language folder, and link it from the track README.
