---
title: Phase 0 - Tooling and math refresh
---

# Phase 0: Tooling and math refresh (4 weeks, ~10 h/week)

[Home](../index.md) · **[Start here: coding from zero](start-here.md)** · [Curriculum](../curriculum.md) · [Quiz](quiz.md) · [Week 2 guide](week2_git_and_lab01.md)

**Started:** 2026-11-30 · **Target finish:** 2026-12-27

By the end you can: run and explain a factor regression, use git like a professional,
see OLS as a projection, and reason about risk with probability and simulation.

> **New to coding?** Read [Start here: coding from zero](start-here.md) first (30 min).

## How each exercise file works

```bash
python phase0/week1_python.py
```

Every function marked `TODO` raises `NotImplementedError`. Fill them in until every line
prints `PASS`. Solutions live in `phase0/solutions/`; open them only after a real attempt.
Log each day in `journal/phase0-log.md`.

---

## Week 1 - Python, numpy, pandas (Nov 30 - Dec 6)

| Day | Study (60-75 min) | Do (45-60 min) |
|---|---|---|
| 1 | Setup: Python 3.12, VS Code (+ Python & Jupyter extensions), Git | Clone this repo, create `.venv`, install requirements, run `week1_python.py` (all TODO is fine) |
| 2 | Python basics: types, lists, dicts, loops, functions. QuantEcon *Python Programming for Economics and Finance*, ch. "An Introductory Example" + "Python Essentials" | Write 5 tiny functions in a scratch file: mean, variance, compound growth |
| 3 | numpy: arrays, vectorization, broadcasting. McKinney *Python for Data Analysis* ch. 4 | Implement `simple_returns`, `log_returns`, `annualized_vol` |
| 4 | pandas: Series, DataFrame, DatetimeIndex, `resample`, `rolling`. McKinney ch. 5, 11 | Implement the remaining week 1 functions |
| 5 | Review: log vs simple returns, why vol scales with sqrt(time) | All PASS. Bonus with real SPY/QQQ data. Journal entry |

## Week 2 - Git, GitHub, first real lab (Dec 7 - Dec 13)

| Day | Study | Do |
|---|---|---|
| 1 | *Pro Git* ch. 2 (free at git-scm.com/book) | `status / add / commit / log / diff` on your week 1 work |
| 2 | Branches and pull requests | Branch `phase0-week1`, push, open and merge your own PR |
| 3 | How to read a regression table ([guide](week2_git_and_lab01.md)) | Run `labs/01_factor_regression.py` |
| 4 | OLS vs HAC standard errors (Wooldridge ch. 2-3, 12.5 skim) | Do Lab 01 exercises 1-2 |
| 5 | Review | Journal: explain every number in the FF5 summary table |

## Week 3 - Linear algebra for econometrics (Dec 14 - Dec 20)

| Day | Study | Do |
|---|---|---|
| 1 | Vectors, dot product, norms. 3Blue1Brown *Essence of Linear Algebra* ep. 1-3, 9 | `cosine_similarity`, `correlation_via_cosine` |
| 2 | Matrices, inverse, rank. Boyd & Vandenberghe *VMLS* (free PDF) ch. 6-11 skim | Prove to yourself why we `solve` instead of `inv` |
| 3 | Least squares = projection. VMLS ch. 12; Strang 18.06 lecture 15-16 | `ols_normal_equations`, `ols_residuals`, `hat_matrix`, `ols_r2` |
| 4 | Eigenvalues, PCA. 3Blue1Brown ep. 14 | `pca_variance_shares` |
| 5 | Review | All PASS + journal questions |

## Week 4 - Probability, statistics, optimization (Dec 21 - Dec 27)

| Day | Study | Do |
|---|---|---|
| 1 | Expectation, variance, covariance. Blitzstein & Hwang *Introduction to Probability* (free at probabilitybook.net) ch. 4, 7 | `portfolio_variance` |
| 2 | Normal vs fat-tailed distributions | `sample_kurtosis`; compare with real daily returns |
| 3 | Law of large numbers, central limit theorem (ch. 10) | `clt_sample_means` |
| 4 | Maximum likelihood; Lagrangian optimization | `normal_loglik`, `normal_mle`, `min_variance_weights` |
| 5 | Phase 0 [quiz](quiz.md) (aim for 12/15) | Checkpoint review below |

---

## Phase 0 checkpoint (all must be true)

- [ ] `week1`, `week3`, `week4` files print all PASS without looking at solutions first
- [ ] At least one merged pull request in this repo
- [ ] Lab 01 runs; journal explains coefficient, std error, t, p, R2 and why HAC differs from OLS
- [ ] Quiz score >= 12/15
- [ ] 15+ journal entries in `journal/phase0-log.md`

If you get stuck for more than 30 minutes on one thing: write down exactly what you tried, then ask your quant manager.
