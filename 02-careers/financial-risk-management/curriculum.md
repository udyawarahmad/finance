# Financial Risk Management — Curriculum

> 10 modules. Each: outcomes → free video → notes → worked example → practice → checkpoint → mini-project.

## RM-1 — Risk Taxonomy & Risk Registers

**Outcomes:** Classify market/credit/operational/liquidity risks; build a register.

**Video:** Financial Markets — Lecture 2: The Universal Principle of Risk Management: Pooling and the Hedging of Risks — Yale Open Courses, Prof. Robert Shiller
  - URL: https://oyc.yale.edu/economics/econ-252-11/lecture-2
  - access: A
  - last_verified: 2026-12-07

**Notes:** Market = prices move. Credit = counterparty fails. Operational = process/people/system failure. Liquidity = cannot trade/fund. Register: risk, owner, likelihood, impact, controls, residual.

**Worked example:** Risk: single supplier (operational). Likelihood medium, impact high → dual-source + buffer stock.

**Practice:** Build a 10-risk register. *Solution: each risk has owner and control.*

**Checkpoint — Move on when you can…** classify 10 risks and assign controls.

**Mini-project:** Risk register (feeds Capstone 1).

## RM-2 — Market Risk: VaR, ES, Stress

**Outcomes:** Compute VaR/ES; run historical stress; interpret limits.

**Video:** Topics in Mathematics with Applications in Finance (18.S096) — MIT OpenCourseWare, Lecture Videos index
  - URL: https://ocw.mit.edu/courses/mathematics/18-s096-topics-in-mathematics-with-applications-in-finance-fall-2013/resources/lecture-videos/
  - access: A
  - last_verified: 2026-12-07
  - Watch Lecture 7: Value At Risk (VAR) Models from the index.

**Notes:** VaR = quantile loss. ES = tail average (better). Stress = historical/what-if scenarios. All models fail in crises — state limits.

**Worked example:** 1-day 95% VaR $2m; ES $3.5m. Stress 2008: P&L −$8m. Report all three.

**Practice:** Compute VaR/ES. *Solution: historical simulation.*

**Checkpoint — Move on when you can…** compute VaR/ES and run a stress.

**Mini-project:** Market-risk sheet (feeds Capstone 2).

## RM-3 — Credit Risk

**Outcomes:** Explain PD/LGD/EAD; compute expected loss; assess concentration.

**Video:** Financial Markets — Lecture 10: Debt Markets: Term Structure — Yale Open Courses, Prof. Robert Shiller
  - URL: https://oyc.yale.edu/economics/econ-252-11/lecture-10
  - access: A
  - last_verified: 2026-12-07
**Video:** Financial Markets — Lecture 13: Banking: Successes and Failures — Yale Open Courses, Prof. Robert Shiller
  - URL: https://oyc.yale.edu/economics/econ-252-11/lecture-13
  - access: A
  - last_verified: 2026-12-07

**Notes:** Expected loss = PD × LGD × EAD. Concentration = too much to one name/sector. Ratings are inputs, not truth.

**Worked example:** EAD $10m, PD 2%, LGD 50% → EL $100k. Provision accordingly.

**Practice:** Compute EL for 3 loans. *Solution: EL each; sum; check concentration.*

**Checkpoint — Move on when you can…** compute EL and flag concentration.

**Mini-project:** Credit sheet (feeds Capstone 2).

## RM-4 — Operational Risk & Controls

**Outcomes:** Map processes; design controls; track KRIs.

**Video:** Financial Markets — Lecture 12: Real Estate Finance and Its Vulnerability to Crisis — Yale Open Courses, Prof. Robert Shiller
  - URL: https://oyc.yale.edu/economics/econ-252-11/lecture-12
  - access: A
  - last_verified: 2026-12-07

**Notes:** Operational risk = loss from failed processes/people/systems. Controls: segregation, reconciliation, limits, backups. KRIs warn before losses.

**Worked example:** Payment process: maker-checker + daily reconciliation. KRI: break count > 5 → review.

**Practice:** Design controls for onboarding. *Solution: verify → approve → record, segregated.*

**Checkpoint — Move on when you can…** design controls and KRIs for a process.

**Mini-project:** Controls matrix (feeds Capstone 1).

## RM-5 — Liquidity & Funding Risk

**Outcomes:** Assess funding profiles; run liquidity stress; plan contingencies.

**Video:** Financial Markets — Lecture 13: Banking: Successes and Failures — Yale Open Courses, Prof. Robert Shiller
  - URL: https://oyc.yale.edu/economics/econ-252-11/lecture-13
  - access: A
  - last_verified: 2026-12-07

**Notes:** Liquidity risk = cannot meet cash needs. Match asset/liability maturities; hold buffers; diversify funding. Stress: assume markets close.

**Worked example:** $100m maturing in 30 days, $20m cash, $30m committed lines → gap $50m. Action: term-out funding.

**Practice:** Build a funding ladder. *Solution: maturities vs sources; flag gaps.*

**Checkpoint — Move on when you can…** assess a funding profile and propose actions.

**Mini-project:** Liquidity sheet (feeds Capstone 2).

## RM-6 — Model Risk & Validation

**Outcomes:** Validate models; document assumptions; set model limits.

**Video:** Topics in Mathematics with Applications in Finance (18.S096) — MIT OpenCourseWare, Lecture Videos index
  - URL: https://ocw.mit.edu/courses/mathematics/18-s096-topics-in-mathematics-with-applications-in-finance-fall-2013/resources/lecture-videos/
  - access: A
  - last_verified: 2026-12-07
  - Watch Lecture 7: Value At Risk (VAR) Models from the index.

**Notes:** Model risk = loss from wrong models. Validation: conceptual soundness, backtesting, sensitivity. Every model needs an owner and a review date.

**Worked example:** VaR backtest: 250 days, expect 12.5 breaches at 95%. Observe 20 → model understates risk. Escalate.

**Practice:** Backtest VaR. *Solution: count breaches; compare to expected.*

**Checkpoint — Move on when you can…** validate a model and state its limits.

**Mini-project:** Validation memo (feeds Capstone 3).

## RM-7 — Regulatory & Reporting

**Outcomes:** Explain capital/liquidity regulation purpose; produce a risk report.

**Video:** Financial Markets — Lecture 12: Real Estate Finance and Its Vulnerability to Crisis — Yale Open Courses, Prof. Robert Shiller
  - URL: https://oyc.yale.edu/economics/econ-252-11/lecture-12
  - access: A
  - last_verified: 2026-12-07

**Notes:** Regulation sets minimum capital/liquidity and reporting. Risk reports must be accurate, timely, and decision-useful — not just compliant.

**Worked example:** Capital ratio = capital / risk-weighted assets. Below minimum → restrict distributions.

**Practice:** Draft a 1-page risk report. *Solution: top risks, metrics, breaches, actions.*

**Checkpoint — Move on when you can…** write a board-level risk report.

**Mini-project:** Risk report (feeds Capstone 3).

## RM-8 — Risk Culture & Governance

**Outcomes:** Explain three lines of defence; promote risk culture; escalate.

**Video:** Financial Markets — Lecture 12: Real Estate Finance and Its Vulnerability to Crisis — Yale Open Courses, Prof. Robert Shiller
  - URL: https://oyc.yale.edu/economics/econ-252-11/lecture-12
  - access: A
  - last_verified: 2026-12-07

**Notes:** Three lines: business owns risk, risk function challenges, audit assures. Culture = incentives + speak-up + no retaliation. Escalation is a duty, not a career risk.

**Worked example:** Trader breaches limit → risk escalates → position reduced → post-mortem. Document all steps.

**Practice:** Role-play an escalation. *Solution: facts, impact, recommendation, record.*

**Checkpoint — Move on when you can…** explain three lines and escalate a breach.

**Mini-project:** Escalation log (feeds Capstone 3).

## RM-9 — Crisis & Incident Response

**Outcomes:** Run a tabletop crisis; communicate under pressure.

**Video:** Financial Markets — Lecture 2: The Universal Principle of Risk Management: Pooling and the Hedging of Risks — Yale Open Courses, Prof. Robert Shiller
  - URL: https://oyc.yale.edu/economics/econ-252-11/lecture-2
  - access: A
  - last_verified: 2026-12-07

**Notes:** Crisis plan: triggers, decision rights, communications, liquidity actions. Tabletop exercises reveal gaps before real crises do.

**Worked example:** Market −10% in a day → trigger: halt new risk, review limits, brief board, prepare client comms.

**Practice:** Tabletop a cyber outage. *Solution: timeline, decisions, comms.*

**Checkpoint — Move on when you can…** run a tabletop and produce an action log.

**Mini-project:** Crisis playbook (feeds Capstone 3).

## RM-10 — Capstones

**Outcomes:** Deliver risk register, VaR/stress pack, and board risk report.

**Video:** Topics in Mathematics with Applications in Finance (18.S096) — MIT OpenCourseWare, Lecture Videos index
  - URL: https://ocw.mit.edu/courses/mathematics/18-s096-topics-in-mathematics-with-applications-in-finance-fall-2013/resources/lecture-videos/
  - access: A
  - last_verified: 2026-12-07

**Checkpoint — Move on when you can…** defend all three capstones.

**Mini-project:** Capstones 1–3 (see projects.md).
