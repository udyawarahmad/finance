# Quantitative Finance — Curriculum

> 12 modules. Each: outcomes → free video → notes → worked example → practice → checkpoint → mini-project.

## QF-1 — Probability for Finance

**Outcomes:** Compute expectations, variance, joint distributions; apply Bayes.

**Video:** Topics in Mathematics with Applications in Finance (18.S096) — MIT OpenCourseWare, Lecture Videos index
  - URL: https://ocw.mit.edu/courses/mathematics/18-s096-topics-in-mathematics-with-applications-in-finance-fall-2013/resources/lecture-videos/
  - access: A
  - last_verified: 2026-12-07
  - Watch Lecture 3: Probability Theory from the index.

**Notes:** Finance is probability with money attached. Expectation = probability-weighted average. Variance = spread. Bayes updates beliefs with evidence.

**Worked example:** Stock: +20% (p=0.3), −10% (p=0.7). E = 0.3×20 + 0.7×(−10) = −1%. σ ≈ 13.7%.

**Practice:** Compute E/σ for 3 outcomes. *Solution: E = Σx·p; σ² = Σ(x−E)²·p.*

**Checkpoint — Move on when you can…** compute E/σ and apply Bayes in Python.

**Mini-project:** Distribution notebook (feeds Capstone 1).

## QF-2 — Linear Algebra & Regression

**Outcomes:** Use matrices for portfolios; fit OLS; interpret β/R².

**Video:** Topics in Mathematics with Applications in Finance (18.S096) — MIT OpenCourseWare, Lecture Videos index
  - URL: https://ocw.mit.edu/courses/mathematics/18-s096-topics-in-mathematics-with-applications-in-finance-fall-2013/resources/lecture-videos/
  - access: A
  - last_verified: 2026-12-07
  - Watch Lectures 2 (Linear Algebra) and 6 (Regression Analysis) from the index.

**Notes:** Portfolios are vectors; risk is quadratic form wᵀΣw. Regression estimates sensitivities. R² = explained variance — never proof of causation.

**Worked example:** y = 1 + 2x. At x=3, ŷ=7. β=2 means +2 y per +1 x.

**Practice:** Fit returns on market in Python. *Solution: np.polyfit; report β, R².*

**Checkpoint — Move on when you can…** fit and interpret a regression with diagnostics.

**Mini-project:** Beta notebook (feeds Capstone 1).

## QF-3 — Time Series & Volatility

**Outcomes:** Analyse returns series; estimate volatility; detect autocorrelation.

**Video:** Topics in Mathematics with Applications in Finance (18.S096) — MIT OpenCourseWare, Lecture Videos index
  - URL: https://ocw.mit.edu/courses/mathematics/18-s096-topics-in-mathematics-with-applications-in-finance-fall-2013/resources/lecture-videos/
  - access: A
  - last_verified: 2026-12-07
  - Watch Lectures 8 (Time Series Analysis I) and 9 (Volatility Modeling) from the index.

**Notes:** Returns cluster in volatility; levels do not. ACF shows persistence. GARCH intuition: today's vol predicts tomorrow's vol.

**Worked example:** Daily σ 1% → annualised ≈ 1%×√252 ≈ 15.9%.

**Practice:** Compute rolling vol. *Solution: rolling std × √252.*

**Checkpoint — Move on when you can…** analyse a returns series and state its properties.

**Mini-project:** Vol notebook (feeds Capstone 3).

## QF-4 — Stochastic Processes & Itô

**Outcomes:** Explain Brownian motion; state Itô's lemma; simulate paths.

**Video:** Financial Markets — Lecture 23: Options Markets — Yale Open Courses, Prof. Robert Shiller
  - URL: https://oyc.yale.edu/economics/econ-252-11/lecture-23
  - access: A
  - last_verified: 2026-12-07
  - Covers options pricing including Black-Scholes framework and stochastic concepts.

**Notes:** Brownian motion = random walk with continuous paths. Itô's lemma = chain rule for stochastic processes (extra ½σ² term). Intuition: randomness has a drift correction.

**Worked example:** dS = μS dt + σS dW. E[S_T] = S₀e^{μT}. Simulate 1,000 paths in Python.

**Practice:** Simulate GBM. *Solution: S_{t+1} = S_t·exp((μ−σ²/2)dt + σ√dt·Z).*

**Checkpoint — Move on when you can…** simulate GBM and explain the −σ²/2 term.

**Mini-project:** Simulation notebook (feeds Capstone 2).

## QF-5 — Derivatives Pricing (Black-Scholes)

**Outcomes:** Explain risk-neutral pricing; compute Black-Scholes; hedge delta.

**Video:** Financial Markets — Lecture 23: Options Markets — Yale Open Courses, Prof. Robert Shiller
  - URL: https://oyc.yale.edu/economics/econ-252-11/lecture-23
  - access: A
  - last_verified: 2026-12-07
  - Covers options, Black-Scholes framework, and derivatives pricing concepts.

**Notes:** Price = discounted expected payoff under risk-neutral measure. Delta = ∂V/∂S. Hedging = offsetting delta. Models are wrong; know how.

**Worked example:** S=100, K=100, T=1, σ=20%, r=5%. BS call ≈ $10.45. Delta ≈ 0.64.

**Practice:** Price a call; compute delta. *Solution: BS formula in Python.*

**Checkpoint — Move on when you can…** price and hedge a European call.

**Mini-project:** Pricing notebook (feeds Capstone 2).

## QF-6 — Monte Carlo & Simulation

**Outcomes:** Price path-dependent payoffs; estimate VaR by simulation.

**Video:** Topics in Mathematics with Applications in Finance (18.S096) — MIT OpenCourseWare, Lecture Videos index
  - URL: https://ocw.mit.edu/courses/mathematics/18-s096-topics-in-mathematics-with-applications-in-finance-fall-2013/resources/lecture-videos/
  - access: A
  - last_verified: 2026-12-07
  - Watch Lectures 8 (Time Series Analysis I) and 9 (Volatility Modeling) from the index; simulation concepts are covered across the series.

**Notes:** Simulate many paths → average discounted payoff. Standard error falls as 1/√N. Antithetic variates reduce variance.

**Worked example:** Asian option: average of 10,000 paths estimates price; SE = σ/√N.

**Practice:** Price an Asian call. *Solution: simulate GBM paths, average payoff.*

**Checkpoint — Move on when you can…** price a path-dependent payoff with SE.

**Mini-project:** MC notebook (feeds Capstone 2).

## QF-7 — Portfolio Optimisation

**Outcomes:** Compute efficient frontier; optimise weights; constrain realistically.

**Video:** Finance Theory I (15.401) — MIT OpenCourseWare, Prof. Andrew Lo, Lecture Videos index
  - URL: https://ocw.mit.edu/courses/15-401-finance-theory-i-fall-2008/resources/lecture-videos/
  - access: A
  - last_verified: 2026-12-07
  - Watch the Portfolio Theory sessions from the index.

**Notes:** Frontier = max return per risk. Optimisation overfits; constrain weights, shrink estimates, test out-of-sample.

**Worked example:** 2 assets, ρ=0.2 → frontier bends left; optimum interior, not corner.

**Practice:** Optimise 3 stocks. *Solution: scipy or grid search; report weights.*

**Checkpoint — Move on when you can…** optimise and critique your own portfolio.

**Mini-project:** Optimisation notebook (feeds Capstone 1).

## QF-8 — Backtesting & Overfitting

**Outcomes:** Backtest a strategy; measure Sharpe; detect overfitting.

**Video:** Machine Learning Fundamentals: Cross Validation — StatQuest with Josh Starmer (YouTube)
  - URL: https://www.youtube.com/watch?v=fSytzGwwBVw
  - access: A
  - last_verified: 2026-12-07

**Notes:** In-sample ≠ out-of-sample. Data snooping inflates Sharpe. Walk-forward and hold-out tests help. Transaction costs kill many strategies.

**Worked example:** Strategy Sharpe 2.0 in-sample, 0.3 out-of-sample → overfit. Report both.

**Practice:** Backtest momentum. *Solution: signals → returns → Sharpe, with costs.*

**Checkpoint — Move on when you can…** backtest with costs and hold-out.

**Mini-project:** Backtest notebook (feeds Capstone 1).

## QF-9 — Risk Analytics (VaR, ES, Stress)

**Outcomes:** Compute VaR/ES historically and parametrically; run stress tests.

**Video:** Topics in Mathematics with Applications in Finance (18.S096) — MIT OpenCourseWare, Lecture Videos index
  - URL: https://ocw.mit.edu/courses/mathematics/18-s096-topics-in-mathematics-with-applications-in-finance-fall-2013/resources/lecture-videos/
  - access: A
  - last_verified: 2026-12-07
  - Watch Lecture 7: Value At Risk (VAR) Models from the index.

**Notes:** VaR = quantile; ES = average beyond VaR (better tail measure). Stress = what-if scenarios. All risk models fail in crises — state limits.

**Worked example:** Returns 5th percentile −2% → 1-day 95% VaR 2%. ES = mean of returns < −2%.

**Practice:** Compute VaR/ES. *Solution: historical simulation in Python.*

**Checkpoint — Move on when you can…** compute VaR/ES and run a stress.

**Mini-project:** Risk notebook (feeds Capstone 3).

## QF-10 — Data Engineering & SQL

**Outcomes:** Query prices/fundamentals in SQL; build reproducible pipelines.

**Video:** Data Analysis with Python — freeCodeCamp: https://www.freecodecamp.org/learn/data-analysis-with-python/ · access: A · last_verified: 2026-12-07. SQL reading section.

**Notes:** Clean data > clever models. Pipelines: ingest → validate → transform → analyse. Version data and code.

**Worked example:** SQL: SELECT ticker, AVG(close) FROM prices GROUP BY ticker HAVING AVG(close) > 100;

**Practice:** Build a price pipeline. *Solution: CSV → SQLite → Pandas → chart.*

**Checkpoint — Move on when you can…** query and pipeline data reproducibly.

**Mini-project:** Pipeline repo (feeds all capstones).

## QF-11 — Machine Learning for Finance (Careful)

**Outcomes:** Apply regression/trees cautiously; validate strictly.

**Video:** StatQuest: Random Forests Part 1 — Building, Using and Evaluating — StatQuest with Josh Starmer (YouTube)
  - URL: https://www.youtube.com/watch?v=J4Wdy0Wc_xQ
  - access: A
  - last_verified: 2026-12-07

**Notes:** ML overfits faster than linear models. Time-series CV, not random CV. Feature leakage is the #1 error. Interpretability matters for risk.

**Worked example:** Predict next-day direction: 52% accuracy with costs → likely unprofitable. Report costs.

**Practice:** Train/test split by time. *Solution: no shuffling; report out-of-sample.*

**Checkpoint — Move on when you can…** train a model with time-based validation.

**Mini-project:** ML notebook (feeds Capstone 1).

## QF-12 — Capstones

**Outcomes:** Deliver backtest, pricing model, and risk engine.

**Video:** Topics in Mathematics with Applications in Finance (18.S096) — MIT OpenCourseWare, Lecture Videos index
  - URL: https://ocw.mit.edu/courses/mathematics/18-s096-topics-in-mathematics-with-applications-in-finance-fall-2013/resources/lecture-videos/
  - access: A
  - last_verified: 2026-12-07

**Checkpoint — Move on when you can…** defend all three capstones with code and limitations.

**Mini-project:** Capstones 1–3 (see projects.md).
