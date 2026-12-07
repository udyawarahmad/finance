# Core 02 — Math & Statistics

## 1. Purpose and learning outcomes

**Purpose:** Build the quantitative language of finance. Every valuation, risk measure, and forecast in later modules is algebra, probability, or statistics in disguise.

By the end of this module you can:

- [ ] Manipulate percentages, ratios, and exponentials fluently (growth, decay, compounding).
- [ ] Compute and interpret mean, median, variance, standard deviation, and correlation.
- [ ] Use basic probability: expected value, independence, Bayes' rule in simple cases.
- [ ] Read and fit a simple linear regression (slope, intercept, R²) and state its limits.
- [ ] Explain risk as volatility and interpret a normal distribution (±1σ, ±2σ).

## 2. Prerequisites and estimated hours

- **Prerequisites:** Core 01. Algebra basics (see [diagnostic](../../00-start-here/02-math-diagnostic.md)).
- **Estimated hours:** 25–35 (video 10 hrs + notes 5 hrs + practice 8 hrs + mini-project 5 hrs)
- **Suggested pace:** 3 weeks at ~10 hrs/week.

## 3. Core free video course

**Primary course:**

- **18.S096 — Lecture 2: Linear Algebra** — MIT OpenCourseWare
  - URL: https://ocw.mit.edu/courses/mathematics/18-s096-topics-in-mathematics-with-applications-in-finance-fall-2013/video-lectures/lecture-2-linear-algebra/
  - access: A
  - last_verified: 2026-12-07
- **18.S096 — Lecture 3: Probability Theory** — MIT OpenCourseWare
  - URL: https://ocw.mit.edu/courses/mathematics/18-s096-topics-in-mathematics-with-applications-in-finance-fall-2013/video-lectures/lecture-3-probability-theory/
  - access: A
  - last_verified: 2026-12-07
- **18.S096 — Lecture 6: Regression Analysis** — MIT OpenCourseWare
  - URL: https://ocw.mit.edu/courses/mathematics/18-s096-topics-in-mathematics-with-applications-in-finance-fall-2013/video-lectures/lecture-6-regression-analysis/
  - access: A
  - last_verified: 2026-12-07
- **18.S096 — Lecture 7: Value At Risk (VAR) Models** — MIT OpenCourseWare
  - URL: https://ocw.mit.edu/courses/mathematics/18-s096-topics-in-mathematics-with-applications-in-finance-fall-2013/video-lectures/lecture-7-value-at-risk-var-models/
  - access: A
  - last_verified: 2026-12-07
- **18.S096 — Lecture 8: Time Series Analysis I** — MIT OpenCourseWare
  - URL: https://ocw.mit.edu/courses/mathematics/18-s096-topics-in-mathematics-with-applications-in-finance-fall-2013/video-lectures/lecture-8-time-series-analysis-i/
  - access: A
  - last_verified: 2026-12-07
- **18.S096 — Lecture 9: Volatility Modeling** — MIT OpenCourseWare
  - URL: https://ocw.mit.edu/courses/mathematics/18-s096-topics-in-mathematics-with-applications-in-finance-fall-2013/video-lectures/lecture-9-volatility-modeling/
  - access: A
  - last_verified: 2026-12-07

**Supplementary (foundations):**

- **Statistics and Probability** — Khan Academy
  - URL: https://www.khanacademy.org/math/statistics-probability
  - access: B
  - last_verified: 2026-12-07
  - Use for descriptive statistics, probability rules, and confidence intervals if needed.

- **Topics in Mathematics with Applications in Finance (18.S096)** — MIT OpenCourseWare, Lecture Videos index
  - URL: https://ocw.mit.edu/courses/mathematics/18-s096-topics-in-mathematics-with-applications-in-finance-fall-2013/resources/lecture-videos/
  - access: A
  - last_verified: 2026-12-07
  - Watch Lectures 2 (Linear Algebra) and 3 (Probability Theory) from the index.

## 4. Original notes

### 4.1 Intuition

Finance is mostly three mathematical ideas wearing different clothes:

1. **Compounding** — money grows (or shrinks) by multiplication, not addition. Small rate differences become huge over time. This is why time value of money dominates valuation.
2. **Averaging with uncertainty** — we rarely know the future, so we describe it with distributions: what is likely, what is extreme, and what is the average? Mean tells you the centre; standard deviation tells you the spread.
3. **Relationships** — how do two things move together? Correlation and regression answer that. A stock that moves with the market is less surprising (and less diversifiable) than one that moves alone.

If you understand multiplication over time, averages with spread, and "moves together," you understand 80% of the maths in finance.

### 4.2 Formulas

- **Compounding:** `FV = PV × (1 + r)ⁿ` · **Discounting:** `PV = FV / (1 + r)ⁿ`
- **Mean:** `μ = (x₁ + … + xₙ)/n` · **Variance:** `σ² = Σ(xᵢ − μ)²/n` · **Std dev:** `σ = √σ²`
- **Expected value:** `E[X] = Σ xᵢ·P(xᵢ)`
- **Independence:** `P(A and B) = P(A)·P(B)`
- **Correlation:** `ρ = Cov(X,Y)/(σₓ·σ_y)`, ranging from −1 to +1.
- **Linear regression:** `y = α + βx + ε`. β is the slope (sensitivity); R² is the share of variance explained.
- **Normal rule:** ~68% within ±1σ, ~95% within ±2σ.

### 4.3 Worked example

Five annual returns: +10%, −5%, +20%, +5%, −10%.

- Mean = (10 − 5 + 20 + 5 − 10)/5 = 4%.
- Deviations from mean: +6, −9, +16, +1, −14. Squared: 36, 81, 256, 1, 196. Sum = 570. Variance = 570/5 = 114. σ = √114 ≈ 10.7%.
- Interpretation: average return 4% with typical spread ±10.7%. A ±2σ band is roughly −17% to +25%. The average alone would mislead you — the spread is the story.
- Note the trap: compounding these returns gives 1.10×0.95×1.20×1.05×0.90 ≈ 1.185, i.e. ~18.5% total, not 5×4% = 20%. Arithmetic mean overstates compounded growth.

### 4.4 Common mistakes

- **Adding returns instead of compounding.** +10% then −10% is −1%, not 0%.
- **Confusing variance with standard deviation.** Variance is in squared units; σ is in return units. Report σ.
- **Reading correlation as causation.** Two series can move together because of a third factor.
- **Over-trusting R².** A high R² in-sample does not guarantee out-of-sample prediction.
- **Ignoring units.** A slope of 2 means "2 units of y per 1 unit of x" — always state the units.

## 5. Practice

### 5.1 Problems (with solutions)

**P1.** $5,000 grows at 8% for 5 years. FV?
*Solution: 5,000 × 1.08⁵ ≈ $7,346.64.*

**P2.** What is the PV of $10,000 in 4 years at 7%?
*Solution: 10,000 / 1.07⁴ ≈ $7,629.45.*

**P3.** Returns are 6, 8, 10, 12, 14 (%). Mean and σ?
*Solution: Mean = 10%. Deviations −4,−2,0,2,4; squares 16,4,0,4,16; variance = 8; σ ≈ 2.83%.*

**P4.** P(rain) = 0.2, P(cloudy) = 0.5, independent. P(both)?
*Solution: 0.2 × 0.5 = 0.10.*

**P5.** A regression of stock returns on market returns gives β = 1.2, R² = 0.64. Interpret both.
*Solution: β = 1.2 means the stock's return moves ~1.2% per 1% market move (higher market sensitivity than average). Beta measures sensitivity to market movements, not total volatility by itself — a low-beta stock can still be highly volatile if it has large idiosyncratic swings. R² = 0.64 means 64% of variance is explained by the market; 36% is stock-specific.*

### 5.2 Excel / Python exercises (with solutions)

**Excel:** Enter the 5 returns from §4.3. Use `AVERAGE` and `STDEV.P`. Then compute compounded growth with `PRODUCT(1+range)-1`. *Expected: mean 4%, σ ≈ 10.7%, compounded ≈ 18.5%.*

**Python:**

```python
import numpy as np
r = np.array([0.10, -0.05, 0.20, 0.05, -0.10])
print("Mean:", r.mean())          # 0.04
print("Std (population):", r.std(ddof=0))  # ~0.107
print("Compounded:", np.prod(1 + r) - 1)   # ~0.185
# Simple regression: y = a + b*x
x = np.array([0.01, 0.02, -0.01, 0.03, 0.00])
y = np.array([0.015, 0.022, -0.008, 0.04, 0.001])
b, a = np.polyfit(x, y, 1)
print(f"Slope={b:.3f}, Intercept={a:.4f}")
```

## 6. Checkpoint — "Move on when you can…"

Move on when you can:

- Compound and discount any cash flow without notes, and explain why adding returns is wrong.
- Compute mean, σ, and correlation in Excel/Python and interpret them in one sentence each.
- Fit a simple regression, state what β and R² mean, and name one reason the model might fail out-of-sample.

## 7. Mini-project

**Deliverable:** A 2-page "Returns Lab" (Excel + Python): download 2 years of daily prices for 2 companies (Yahoo Finance via `yfinance`), compute daily returns, mean, σ (annualised), and correlation. Include one chart and a 5-sentence interpretation.

**Rubric:** correct return calculation (30%), correct statistics (30%), chart + interpretation (25%), sources/dates cited (15%).

**Capstone link:** This is the exact workflow the ER/AM capstone uses for risk analysis. Save your notebook — you will extend it.
