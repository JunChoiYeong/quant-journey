---
title: Phase 0 quiz
---

# Phase 0 quiz (15 questions, pass = 12)

[Phase 0](README.md) · Answers: `phase0/solutions/quiz_answers.md` (after you finish)

1. A stock goes from 100 to 110 and back to 100. What are the two simple returns and the two log returns? Which pair sums to the total return?
2. Daily volatility is 1.5%. What is the annualized volatility (252 days)? What assumption makes this scaling valid?
3. Why do we usually model log returns but report simple returns to clients?
4. Write the pandas one-liner for the maximum drawdown of a price Series `px`.
5. What does `git add` do that `git commit` does not?
6. Why work on a branch and open a pull request even when you are the only author?
7. In OLS, what does the normal equation `X'Xb = X'y` say geometrically about the residuals?
8. Why is `np.linalg.solve(X.T @ X, X.T @ y)` preferred over `np.linalg.inv(X.T @ X) @ X.T @ y`?
9. Two regressors have correlation 0.999. What happens to their coefficient standard errors and why?
10. Five stocks have a first principal component explaining 62% of variance. What does that mean for diversification?
11. Asset A vol 20%, asset B vol 30%, correlation 0.4, weights 60/40. Compute portfolio volatility.
12. Daily returns have kurtosis 9. Is a normal-distribution 99% VaR too high or too low? Why?
13. The standard error of a sample mean is σ/√n. A strategy has true monthly Sharpe 0.1 (annual ~0.35). Roughly how many months until its t-stat is about 2?
14. What does maximum likelihood choose, in one sentence?
15. Write the closed-form minimum-variance weights and state the first-order condition they satisfy.
