# Quantitative Finance — Interview Prep

## Technical core

1. **Explain Black-Scholes assumptions.** (GBM, constant vol/rates, no arbitrage, frictionless.)
2. **What is delta and how do you hedge?** (∂V/∂S; offset with underlying.)
3. **VaR vs ES?** (Quantile vs tail average; ES is coherent, VaR is not.)
4. **How do you avoid overfitting?** (Hold-out, walk-forward, costs, simplicity.)
5. **Explain Itô's lemma.** (Chain rule + ½σ² correction.)
6. **How does Monte Carlo converge?** (SE ∝ 1/√N.)
7. **Walk me through your backtest.** (Signals → returns → Sharpe → costs → hold-out.)
8. **Why is random CV wrong for time series?** (Leakage; use time-based splits.)

## Traps

- "Sharpe 2.0 means great strategy." Check costs, hold-out, and data snooping.
- "The model is correct." Models are wrong; state how.
- "More features = better." Usually overfitting.

## Case prompts

- *Your backtest Sharpe collapses out-of-sample. What do you do?* (Diagnose overfit, simplify, re-test.)
- *Price an Asian option. How?* (Monte Carlo; show SE; compare to European.)
- *VaR says $2m but you lost $10m. Explain.* (Tail beyond VaR; ES; stress; model limits.)

## Capstone story

**Situation → Approach → Numbers → Judgement → Risks.** E.g. "I backtested [strategy]: Sharpe [X] net of costs, [Y] out-of-sample, drawdown [Z]. I conclude [C] because [reason], limited by [L]."
