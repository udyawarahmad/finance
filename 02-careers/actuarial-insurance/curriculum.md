# Actuarial Science & Insurance — Curriculum

> 10 modules. Each: outcomes → free video → notes → worked example → practice → checkpoint → mini-project.

## AI-1 — Probability Foundations for Actuarial Work

**Outcomes:** Compute probabilities, expectations, distributions; apply to insurance events.

**Video:** Topics in Mathematics with Applications in Finance (18.S096) — MIT OpenCourseWare, Lecture Videos index
  - URL: https://ocw.mit.edu/courses/mathematics/18-s096-topics-in-mathematics-with-applications-in-finance-fall-2013/resources/lecture-videos/
  - access: A
  - last_verified: 2026-12-07
  - Watch Lecture 3: Probability Theory from the index.
**Video:** SOA Exam P Study Page — Society of Actuaries
  - URL: https://www.soa.org/education/exam-req/edu-exam-p-detail/study/
  - access: A
  - last_verified: 2026-12-07

**Notes:** Insurance = pooling risk. Probability of loss event × severity = expected cost. Use Poisson for claim counts, exponential/Weibull for severity, normal for aggregates with caveats.

**Worked example:** Claim count Poisson(λ=5) per year. P(0 claims) = e^(−5) ≈ 0.0067.

**Practice:** Compute claim-count probabilities. *Solution: Poisson formula.*

**Checkpoint — Move on when you can…** model claim counts and compute expected cost.

**Mini-project:** Distribution notebook (feeds Capstone 1).

## AI-2 — Time Value & Life Contingencies Basics

**Outcomes:** Discount cash flows; explain survival probabilities; compute annuity values.

**Video:** Finance Theory I (15.401) — Part I of Present Value Relations — MIT OpenCourseWare, Prof. Andrew Lo
  - URL: https://ocw.mit.edu/courses/15-401-finance-theory-i-fall-2008/resources/part-i-of-present-value-relations/
  - access: A
  - last_verified: 2026-12-07

**Notes:** Life contingencies combine time value with survival probability. Present value of annuity-certain vs life annuity (payment only while alive). Mortality tables q_x = probability of dying between ages x and x+1.

**Worked example:** $1,000 in 1 year at 5% → PV $952.38. Life annuity: payment × survival probability × discount.

**Practice:** Compute PV of a 3-year annuity-certain. *Solution: Σ CF_t / (1+r)^t.*

**Checkpoint — Move on when you can…** discount and explain survival weighting.

**Mini-project:** TVM notebook (feeds Capstone 1).

## AI-3 — Pricing Basics: Pure Premium & Loss Ratio

**Outcomes:** Compute pure premium; add expense loading; explain loss ratio.

**Video:** Financial Markets — Lecture 5: Insurance: The Archetypal Risk Management Institution — Yale Open Courses, Prof. Robert Shiller
  - URL: https://oyc.yale.edu/economics/econ-252-11/lecture-5
  - access: A
  - last_verified: 2026-12-07

**Notes:** Pure premium = expected loss cost per exposure. Gross premium = pure premium + expense loading + profit + risk margin. Loss ratio = incurred losses / earned premium. Combined ratio = loss ratio + expense ratio (>100% = underwriting loss).

**Worked example:** 1,000 policies, expected losses $500k → pure premium $500. Loading 30% → gross $650.

**Practice:** Price a policy. *Solution: pure premium + loading + margin.*

**Checkpoint — Move on when you can…** price and compute loss/combined ratio.

**Mini-project:** Pricing model (feeds Capstone 1).

## AI-4 — Reserving: IBNR & Case Reserves

**Outcomes:** Explain case vs IBNR reserves; run a basic chain-ladder; assess adequacy.

**Video:** SOA Exam P study page — Society of Actuaries: https://www.soa.org/education/exam-req/edu-exam-p-detail/study/ · access: A · last_verified: 2026-12-07. Reserving context.

**Notes:** Case reserve = known claim estimate. IBNR (incurred but not reported) = claims happened, not yet reported. Chain-ladder uses development triangles to project ultimate losses. Reserves must be adequate — understating is dangerous.

**Worked example:** Triangle: development months 12/24/36; ultimate = paid × development factor. Compute ultimate for one accident year.

**Practice:** Complete a 3-year triangle. *Solution: factors, ultimate, IBNR = ultimate − paid.*

**Checkpoint — Move on when you can…** run a simple chain-ladder and compute IBNR.

**Mini-project:** Reserving model (feeds Capstone 2).

## AI-5 — Risk Pooling & the Law of Large Numbers

**Outcomes:** Explain pooling; compute standard error of mean loss; state LLN limits.

**Video:** Topics in Mathematics with Applications in Finance (18.S096) — MIT OpenCourseWare, Lecture Videos index
  - URL: https://ocw.mit.edu/courses/mathematics/18-s096-topics-in-mathematics-with-applications-in-finance-fall-2013/resources/lecture-videos/
  - access: A
  - last_verified: 2026-12-07
  - Watch Lectures 2 (Linear Algebra) and 3 (Probability Theory) from the index.

**Notes:** Pooling makes average loss predictable (LLN), but correlation (catastrophes) breaks independence. Standard error = σ/√n. Catastrophe risk needs reinsurance/capital, not just pooling.

**Worked example:** n=10,000 policies, σ per policy $1,000 → SE $10. But a hurricane hits all → pooling fails.

**Practice:** Compute SE for 2 portfolios. *Solution: σ/√n each.*

**Checkpoint — Move on when you can…** explain pooling and its failure modes.

**Mini-project:** Pooling analysis (feeds Capstone 2).

## AI-6 — Reinsurance & Capital

**Outcomes:** Explain reinsurance types; compute solvency capital need; explain risk-based capital.

**Video:** Financial Markets — Lecture 5: Insurance: The Archetypal Risk Management Institution — Yale Open Courses, Prof. Robert Shiller
  - URL: https://oyc.yale.edu/economics/econ-252-11/lecture-5
  - access: A
  - last_verified: 2026-12-07

**Notes:** Reinsurance transfers risk: proportional (share premium/loss), non-proportional (excess of loss). Solvency capital = capital to survive 1-in-200-year event (approx). Regulation sets minimums (Solvency II, RBC, etc. — know your jurisdiction).

**Worked example:** Excess-of-loss: insurer retains first $1m, reinsurer covers above up to $5m.

**Practice:** Compare reinsurance structures. *Solution: retention, limit, cost.*

**Checkpoint — Move on when you can…** explain reinsurance and capital need.

**Mini-project:** Reinsurance note (feeds Capstone 2).

## AI-7 — Product Design: Life, Health, P&C

**Outcomes:** Compare product designs; explain underwriting; assess moral hazard/adverse selection.

**Video:** Financial Markets — Lecture 5: Insurance: The Archetypal Risk Management Institution — Yale Open Courses, Prof. Robert Shiller
  - URL: https://oyc.yale.edu/economics/econ-252-11/lecture-5
  - access: A
  - last_verified: 2026-12-07
**Video:** Financial Markets — Lecture 11: Stocks — Yale Open Courses, Prof. Robert Shiller
  - URL: https://oyc.yale.edu/economics/econ-252-11/lecture-11
  - access: A
  - last_verified: 2026-12-07

**Notes:** Life = death benefit; health = medical expense; P&C = property/casualty. Underwriting = risk selection. Adverse selection = high-risk buys more. Moral hazard = insured takes more risk. Deductibles/co-pays mitigate moral hazard.

**Worked example:** Term life vs whole life: term = pure protection, whole = protection + cash value. Premium differs hugely.

**Practice:** Design a product for a segment. *Solution: benefit, price, underwriting, mitigants.*

**Checkpoint — Move on when you can…** design a product and name adverse-selection controls.

**Mini-project:** Product note (feeds Capstone 3).

## AI-8 — Regulation, Solvency & Ethics

**Outcomes:** Explain solvency regulation; actuarial obligations; professional ethics.

**Video:** SOA Exam P study page — Society of Actuaries: https://www.soa.org/education/exam-req/edu-exam-p-detail/study/ · access: A · last_verified: 2026-12-07. Professionalism context.

**Notes:** Actuaries owe duties to the public, not just employers. Signing opinions requires competence and independence. Reserving/pricing must be defensible. Conflicts of interest must be disclosed.

**Worked example:** Actuary flags reserve deficiency → must disclose, not hide. Consequences: regulator action, professional discipline.

**Practice:** Draft an ethics note. *Solution: duty, disclosure, escalation.*

**Checkpoint — Move on when you can…** state obligations and escalate a concern.

**Mini-project:** Ethics note (feeds Capstone 3).

## AI-9 — Excel & Python for Actuarial Work

**Outcomes:** Build triangular models in Excel; replicate key calcs in Python/Pandas.

**Video:** Data Analysis with Python — freeCodeCamp: https://www.freecodecamp.org/learn/data-analysis-with-python/ · access: A · last_verified: 2026-12-07. Pandas section.

**Notes:** Actuarial work = triangles, distributions, cash-flow models. Excel for communicating; Python for scale and reproducibility. Validate both against each other.

**Worked example:** Chain-ladder in Excel; reproduce ultimate in Pandas; compare within 0.1%.

**Practice:** Build one model in both tools. *Solution: matching outputs.*

**Checkpoint — Move on when you can…** build and cross-validate a model.

**Mini-project:** Dual-tool model (feeds all capstones).

## AI-10 — Capstones

**Outcomes:** Deliver pricing model, reserving analysis, and product/portfolio review.

**Video:** SOA Exam P study page — Society of Actuaries: https://www.soa.org/education/exam-req/edu-exam-p-detail/study/ · access: A · last_verified: 2026-12-07.

**Checkpoint — Move on when you can…** defend all three capstones.

**Mini-project:** Capstones 1–3 (see projects.md).
