# Phase 0 quiz - answers

1. Simple: +10%, -9.09% (sum +0.91%, wrong). Log: +9.53%, -9.53% (sum 0 = correct total). Log returns add over time.
2. 1.5% × √252 ≈ 23.8%. Valid if daily returns are independent and identically distributed (no autocorrelation, constant variance).
3. Log returns add across time and are closer to symmetric, convenient for models; simple returns add across assets in a portfolio and are what investors actually earn.
4. `(px / px.cummax() - 1).min()`
5. `add` stages changes (chooses what goes in the next snapshot); `commit` records the staged snapshot in history.
6. You get a reviewable diff, a clean main branch that always works, and a record of why each change was made.
7. Residuals are orthogonal to every column of X: the fitted values are the projection of y onto the column space of X.
8. Numerically more stable and faster; explicit inverses amplify rounding error, especially when X'X is ill-conditioned.
9. They explode. The data cannot separate the two effects, so (X'X) is near-singular and its inverse, which scales the variance, has huge entries.
10. The stocks behave mostly like one bet: one common driver explains most risk, so holding five of them diversifies far less than five independent bets would.
11. var = 0.6²·0.2² + 0.4²·0.3² + 2·0.6·0.4·0.4·0.2·0.3 = 0.0144 + 0.0144 + 0.01152 = 0.04032 → vol ≈ 20.1%.
12. Too low (understates losses): fat tails put more probability in extreme losses than the normal assumes.
13. t ≈ SR_monthly × √n → 2 = 0.1 × √n → n = 400 months ≈ 33 years.
14. The parameter values that make the observed data most probable under the assumed model.
15. w = Σ⁻¹1 / (1'Σ⁻¹1). First-order condition: Σw = λ1, i.e. every asset has the same marginal contribution to portfolio variance.
