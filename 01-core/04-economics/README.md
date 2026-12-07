# Core 04 — Economics

## 1. Purpose and learning outcomes

**Purpose:** Understand the economy finance operates in: how prices, interest rates, inflation, and growth are determined — and why they move asset values.

By the end of this module you can:

- [ ] Explain supply/demand, elasticity, and market equilibrium in plain words.
- [ ] Describe how interest rates, inflation, and GDP growth interact (including real vs nominal rates).
- [ ] Explain monetary policy (central bank) and fiscal policy (government) and their transmission to markets.
- [ ] Interpret key macro data (CPI, GDP, unemployment, yield curve) and state why each matters for finance.
- [ ] Explain why rising rates generally lower bond prices and affect equity valuations.

## 2. Prerequisites and estimated hours

- **Prerequisites:** Core 01–03.
- **Estimated hours:** 15–20 (video 6 hrs + notes 3 hrs + practice 4 hrs + mini-project 4 hrs)
- **Suggested pace:** 2 weeks at ~10 hrs/week.

## 3. Core free video course

**Primary course:**

- **Financial Markets — Lecture 2: The Universal Principle of Risk Management: Pooling and the Hedging of Risks** — Yale Open Courses, Prof. Robert Shiller (Undergraduate)
  - URL: https://oyc.yale.edu/economics/econ-252-11/lecture-2
  - access: A
  - last_verified: 2026-12-07
- **Financial Markets — Lecture 10: Debt Markets: Term Structure** — Yale Open Courses, Prof. Robert Shiller (Undergraduate)
  - URL: https://oyc.yale.edu/economics/econ-252-11/lecture-10
  - access: A
  - last_verified: 2026-12-07
- **Financial Markets — Lecture 16: The Evolution and Perfection of Monetary Policy** — Yale Open Courses, Prof. Robert Shiller (Undergraduate)
  - URL: https://oyc.yale.edu/economics/econ-252-11/lecture-16
  - access: A
  - last_verified: 2026-12-07

**Supplementary (foundations):**

- **Khan Academy — Economics** (site search)
  - URL: https://www.khanacademy.org/
  - access: B
  - last_verified: 2026-12-07
  - Use the Economics units (supply/demand, GDP, inflation, monetary/fiscal policy) as needed. Search "economics" on the site.

## 4. Original notes

### 4.1 Intuition

Economics asks: **how do prices get set, and what happens when the rules change?**

- **Supply and demand** set prices. If demand rises faster than supply, prices rise. Elasticity tells you *how much* — inelastic goods (e.g. insulin) see large price moves from small shifts.
- **Interest rates** are the price of money over time. They reflect inflation expectations, growth, risk, and central-bank policy. When rates rise, future cash flows are worth less today — so bonds and growth stocks fall.
- **Inflation** erodes purchasing power. The *real* rate (nominal minus inflation, approximately) is what matters for decisions.
- **Growth** (GDP) lifts corporate earnings. Recessions cut them. Finance professionals watch macro data because earnings forecasts live or die by it.

### 4.2 Formulas

- **Real rate (approx.):** `r_real ≈ r_nominal − inflation`
- **Fisher equation:** `(1 + r_nominal) = (1 + r_real)(1 + inflation)`
- **GDP growth:** `(GDP_t − GDP_{t−1}) / GDP_{t−1}`
- **Bond price intuition:** `Price = Σ CF_t / (1 + y)ᵗ` — higher yield (y) → lower price.
- **Elasticity:** `E = (%Δ quantity) / (%Δ price)`. |E| > 1 elastic; |E| < 1 inelastic.

### 4.3 Worked example

Nominal rate 7%, inflation 4% → real rate ≈ 3% (Fisher: 1.07/1.04 − 1 ≈ 2.88%).

A 10-year bond pays $50/year and $1,000 at maturity. At yield 5%, price ≈ $1,000 (par, since coupon = yield). If yields rise to 7%:

- Price = 50×annuity(7%,10) + 1,000/1.07¹⁰ ≈ 50×7.024 + 508.3 ≈ $351 + $508 = $859.
- The bond lost ~14% in value when yields rose 2 points. That inverse relationship is why rate hikes hurt long-duration assets most.

### 4.4 Common mistakes

- **Confusing nominal with real.** A 7% return with 6% inflation is a 1% real gain, not 7%.
- **Thinking central banks "set all rates."** They set the policy rate; markets set the rest (term premium, credit spreads).
- **Ignoring expectations.** Markets price *expected* policy, not just current policy. Surprises move markets.
- **Treating GDP as welfare.** GDP measures output, not happiness, distribution, or sustainability.
- **Forgetting lags.** Monetary policy takes 12–18 months to fully transmit. Do not expect instant effects.

## 5. Practice

### 5.1 Problems (with solutions)

**P1.** Nominal rate 5%, inflation 2%. Approx real rate?
*Solution: ~3% (Fisher: 1.05/1.02 − 1 ≈ 2.94%).*

**P2.** Price rises 10%, quantity demanded falls 5%. Elasticity? Elastic or inelastic?
*Solution: E = −0.5. Inelastic (|E| < 1).*

**P3.** GDP rises from $20tn to $21tn. Growth rate?
*Solution: 5%.*

**P4.** Why does a rate hike usually lower bond prices? One sentence.
*Solution: Higher discount rates reduce the present value of fixed future cash flows.*

**P5.** A central bank raises rates to fight inflation. Name one transmission channel to households.
*Solution: Higher mortgage/loan rates → higher borrowing costs → lower spending → cooler demand → lower inflation pressure.*

### 5.2 Excel / Python exercises (with solutions)

**Excel:** Download 10-year Treasury yield and CPI inflation from FRED (https://fred.stlouisfed.org/), compute the real rate series, and chart both. *Expected: two lines with real rate = nominal − inflation.*

**Python:**

```python
import pandas as pd
# Illustrative data — replace with FRED download in the exercise
df = pd.DataFrame({"year": [2021, 2022, 2023, 2024], "nominal": [0.015, 0.039, 0.039, 0.042], "inflation": [0.047, 0.08, 0.041, 0.029]})
df["real"] = (1 + df["nominal"]) / (1 + df["inflation"]) - 1
print(df.to_string(index=False))
```

## 6. Checkpoint — "Move on when you can…"

Move on when you can:

- Explain supply/demand, real vs nominal rates, and monetary transmission without notes.
- Interpret a CPI print, a yield-curve shape, and a GDP release in one sentence each.
- Show with numbers why rising yields lower bond prices.

## 7. Mini-project

**Deliverable:** A 1-page "Macro Brief": pick one country, pull latest GDP, CPI, policy rate, and 10-year yield (FRED or national stats), and write 5 sentences on what they imply for investors and for a domestic firm.

**Rubric:** data accurate and dated (30%), correct interpretation (40%), clear writing (30%).

**Capstone link:** FP&A capstones need macro assumptions for forecasts; ER/AM needs them for earnings scenarios. Keep your brief as a template.
