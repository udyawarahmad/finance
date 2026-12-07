# Core 06 — Markets & Instruments

## 1. Purpose and learning outcomes

**Purpose:** Learn how markets work and what the instruments are. You cannot value, trade, or advise without knowing what a bond, share, future, and option actually are.

By the end of this module you can:

- [ ] Explain primary vs secondary markets and how exchanges, brokers, and dealers fit.
- [ ] Price a bond from its cash flows and explain duration intuition.
- [ ] Explain shares, dividends, and market capitalisation; compute a simple return.
- [ ] Distinguish forwards, futures, and options and state payoff diagrams in words.
- [ ] Explain diversification, CAPM intuition, and efficient-markets hypothesis (and its limits).

## 2. Prerequisites and estimated hours

- **Prerequisites:** Core 01–05.
- **Estimated hours:** 15–20 (video 6 hrs + notes 3 hrs + practice 4 hrs + mini-project 4 hrs)
- **Suggested pace:** 2 weeks at ~10 hrs/week.

## 3. Core free video course

**Primary course:**

- **Financial Markets — Lecture 4: Portfolio Diversification and Supporting Financial Institutions (CAPM Model)** — Yale Open Courses, Prof. Robert Shiller (Undergraduate)
  - URL: https://oyc.yale.edu/economics/econ-252-11/lecture-4
  - access: A
  - last_verified: 2026-12-07
- **Financial Markets — Lecture 6: Efficient Markets vs. Excess Volatility** — Yale Open Courses, Prof. Robert Shiller (Undergraduate)
  - URL: https://oyc.yale.edu/economics/econ-252-11/lecture-6
  - access: A
  - last_verified: 2026-12-07
- **Financial Markets — Lecture 9: Corporate Stocks** — Yale Open Courses, Prof. Robert Shiller (Undergraduate)
  - URL: https://oyc.yale.edu/economics/econ-252-11/lecture-9
  - access: A
  - last_verified: 2026-12-07
- **Financial Markets — Lecture 21: Forwards and Futures** — Yale Open Courses, Prof. Robert Shiller (Undergraduate)
  - URL: https://oyc.yale.edu/economics/econ-252-11/lecture-21
  - access: A
  - last_verified: 2026-12-07
- **Financial Markets — Lecture 23: Options Markets** — Yale Open Courses, Prof. Robert Shiller (Undergraduate)
  - URL: https://oyc.yale.edu/economics/econ-252-11/lecture-23
  - access: A
  - last_verified: 2026-12-07
- **Financial Markets — Lecture 17: Investment Banking and Secondary Markets** — Yale Open Courses, Prof. Robert Shiller (Undergraduate)
  - URL: https://oyc.yale.edu/economics/econ-252-11/lecture-17
  - access: A
  - last_verified: 2026-12-07

**Supplementary (theory):**

- **Finance Theory I (15.401) — Part I of Fixed-Income Securities** — MIT OpenCourseWare, Prof. Andrew Lo (Graduate)
  - URL: https://ocw.mit.edu/courses/15-401-finance-theory-i-fall-2008/resources/part-i-of-fixed-income-securities/
  - access: A
  - last_verified: 2026-12-07
- **Finance Theory I (15.401) — Equities** — MIT OpenCourseWare, Prof. Andrew Lo (Graduate)
  - URL: https://ocw.mit.edu/courses/15-401-finance-theory-i-fall-2008/resources/equities/
  - access: A
  - last_verified: 2026-12-07
- **Finance Theory I (15.401) — Part I of Portfolio Theory** — MIT OpenCourseWare, Prof. Andrew Lo (Graduate)
  - URL: https://ocw.mit.edu/courses/15-401-finance-theory-i-fall-2008/resources/part-ii-of-risk-and-return-1/
  - access: A
  - last_verified: 2026-12-07
- **Finance Theory I (15.401) — Part I of Options** — MIT OpenCourseWare, Prof. Andrew Lo (Graduate)
  - URL: https://ocw.mit.edu/courses/15-401-finance-theory-i-fall-2008/resources/part-ii-of-forward-and-futures-contracts-1/
  - access: A
  - last_verified: 2026-12-07

## 4. Original notes

### 4.1 Intuition

Markets solve two problems: **price discovery** (what is this worth right now?) and **liquidity** (can I buy/sell quickly without moving the price much?).

- **Primary markets** issue new securities (IPOs, bond issues). **Secondary markets** trade existing ones (exchanges). Most trading is secondary.
- **Bonds** are loans: fixed cash flows, price falls when yields rise.
- **Shares** are ownership: variable cash flows (dividends + growth), price reflects expectations.
- **Derivatives** (forwards, futures, options) derive value from an underlying asset. They transfer risk — they do not eliminate it.
- **Diversification** can lower portfolio volatility below the weighted average of individual risks when assets are imperfectly correlated — but it does not guarantee lower risk than every individual asset, and changing weights changes expected return. Combine imperfectly correlated assets so extremes cancel; expect lower risk for a similar return level, not a free lunch.

### 4.2 Formulas

- **Bond price:** `P = Σ Coupon/(1+y)ᵗ + Face/(1+y)ⁿ`
- **Share return:** `(P₁ + Dividend − P₀)/P₀`
- **Market cap:** `Price × Shares outstanding`
- **Portfolio return:** `R_p = Σ wᵢ·Rᵢ` (weighted average)
- **Portfolio variance (2 assets):** `σ_p² = w₁²σ₁² + w₂²σ₂² + 2w₁w₂ρσ₁σ₂`
- **CAPM:** `E[Rᵢ] = Rf + βᵢ·(E[R_m] − Rf)`
- **Call payoff at expiry:** `max(S − K, 0)`. **Put payoff:** `max(K − S, 0)`.

### 4.3 Worked example

Two assets: A (σ = 20%, expected 10%), B (σ = 10%, expected 6%), correlation ρ = 0.2. Equal weights (50/50).

- Portfolio expected return = 0.5×10% + 0.5×6% = 8%.
- Portfolio variance = 0.25×0.04 + 0.25×0.01 + 2×0.25×0.2×0.20×0.10 = 0.01 + 0.0025 + 0.002 = 0.0145. σ_p ≈ 12.0%.
- Compare: holding A alone gives 10% at 20% risk. The portfolio gives 8% at 12% risk — lower return but *much* lower risk. That trade is the power of diversification. If ρ were 1.0, σ_p would be 15% — less benefit. Lower correlation = more benefit.

### 4.4 Common mistakes

- **Confusing primary with secondary markets.** IPOs typically create new shares (primary), but can also include sales of existing shares by current shareholders; exchange trading transfers shares between investors.
- **Thinking derivatives create value from nothing.** They transfer risk between parties; someone always bears it.
- **Believing diversification removes all risk.** It removes diversifiable (idiosyncratic) risk, not market risk.
- **Reading CAPM as a prediction machine.** It is a benchmark model with strong assumptions — useful, not perfect.
- **Ignoring liquidity.** A "fair" price means little if you cannot trade at it.

## 5. Practice

### 5.1 Problems (with solutions)

**P1.** Bond: face $1,000, coupon $50/year, 5 years, yield 5%. Price?
*Solution: $1,000 (par — coupon rate equals yield).*

**P2.** Share: P₀ = $40, P₁ = $46, dividend $2. Return?
*Solution: (46 + 2 − 40)/40 = 20%.*

**P3.** 10m shares at $25. Market cap?
*Solution: $250m.*

**P4.** Call strike $100, stock at expiry $115. Payoff? At $90?
*Solution: $15 at $115; $0 at $90 (option expires worthless).*

**P5.** Two assets each σ = 15%, ρ = 0. Equal weights. Portfolio σ?
*Solution: σ_p² = 0.25×0.0225×2 = 0.01125 → σ_p ≈ 10.6%. Diversification cut risk by ~30%.*

### 5.2 Excel / Python exercises (with solutions)

**Excel:** Price the §4.3 portfolio: compute expected return and σ for weights 0%, 25%, 50%, 75%, 100% in A. Chart return vs risk. *Expected: risk is non-monotonic — σ falls from 10.0% at wA=0% to about 9.8% at wA=25% (the minimum-variance weight), then rises to 12.0% at wA=50%, 15.7% at wA=75%, and 20.0% at wA=100%. With Rf = 4%, the best risk-adjusted point (max Sharpe) is near wA ≈ 25%–30%; “near 50%” is wrong for these inputs.*

**Python:**

```python
import numpy as np
w = np.array([0.0, 0.25, 0.5, 0.75, 1.0])  # weight in A
mu = w * 0.10 + (1 - w) * 0.06
var = w**2 * 0.20**2 + (1 - w)**2 * 0.10**2 + 2 * w * (1 - w) * 0.2 * 0.20 * 0.10
rf = 0.04
sharpe = (mu - rf) / np.sqrt(var)
print("wA    E[R]   sigma   Sharpe")
for wi, m, s, sh in zip(w, mu, np.sqrt(var), sharpe):
    print(f"{wi:.0%}  {m:.1%}  {s:.1%}  {sh:.2f}")
```
*Expected output:*
```
wA    E[R]   sigma   Sharpe
0%    6.0%   10.0%   0.20
25%   7.0%    9.8%   0.31
50%   8.0%   12.0%   0.33
75%   9.0%   15.7%   0.32
100% 10.0%   20.0%   0.30
```
Sharpe peaks near wA ≈ 25%–50% depending on rounding; with these rounded outputs, 50% is highest (0.33), but the exact minimum-variance weight is ≈25%. The key insight: risk is **not** monotonic — it bottoms around wA=25%, then rises.

## 6. Checkpoint — "Move on when you can…"

Move on when you can:

- Price a bond, compute a share return, and sketch call/put payoffs without notes.
- Explain diversification with numbers (show σ falling as correlation falls).
- Describe primary vs secondary markets and the roles of exchange, broker, and dealer.

## 7. Mini-project

**Deliverable:** A 1-page "Instrument Guide": one paragraph + payoff sketch (described in words or chart) for a bond, share, forward, future, call, and put — plus a 2-asset diversification table. 

**Rubric:** all 6 instruments correct (40%), diversification numbers correct (30%), plain-language clarity (30%).

**Capstone link:** ER/AM capstone requires bond/share fluency; IB requires market context for deals. Keep this guide as a reference.
