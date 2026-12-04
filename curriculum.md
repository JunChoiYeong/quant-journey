---
title: Curriculum
---

# Becoming a quant from scratch: a 12-month curriculum

Built for someone who wants **econometrics as the backbone**. Pace assumes ~10 hours a week. Each phase ends with a deliverable you commit to this repo. Do not skip the deliverables; they are the real curriculum.

[Home](index.md) · [Framework](framework.md) · [Data sources](data-sources.md)

---

## How to study

- **70 / 20 / 10 rule:** 70% doing (code, replicate, write up), 20% reading, 10% watching lectures.
- **Replicate before you innovate.** Reproduce a published table first, then change one thing.
- **One journal entry per study** in `journal/`, written before you look at results.
- **Weekly loop:** Mon-Wed theory and reading, Thu-Fri code, weekend write-up and commit.

---

## Phase 0 - Tooling and math refresh (weeks 1-4)

**Study pack:** [phase0/](phase0/README.md) (day-by-day plan, exercises with self-checks, quiz)

| Topic | What to know | Resource |
|---|---|---|
| Python | pandas, numpy, matplotlib, functions, virtual envs | McKinney, *Python for Data Analysis* (free online, 3rd ed.) |
| Git & GitHub | commit, branch, push, pull requests | GitHub Skills (skills.github.com) |
| Linear algebra | matrices, projections, eigen-decomposition, OLS as projection | Strang, *Introduction to Linear Algebra*; MIT 18.06 on OCW |
| Probability | distributions, conditional expectation, LLN, CLT | Blitzstein & Hwang, *Introduction to Probability* (Stat 110) |
| Calculus & optimization | gradients, Lagrangians, convexity | Any intro text; focus on constrained optimization |

**Deliverable:** run `labs/01_factor_regression.py` end to end and write your first journal entry explaining every line of output.

---

## Phase 1 - Econometrics core (weeks 5-12)

| Topic | Why it matters for investing |
|---|---|
| OLS, Gauss-Markov, inference | Every beta, alpha, and factor loading is an OLS estimate |
| Heteroskedasticity & autocorrelation, **Newey-West (HAC)** | Financial returns violate iid; default SEs lie |
| Maximum likelihood | Basis of GARCH, probit, regime models |
| IV and GMM | Endogeneity everywhere; GMM is the language of asset pricing tests |
| Panel data, fixed effects, **clustered SEs** | Cross-sections of stocks over time = panels |
| Causal inference basics (DiD, event studies) | Measuring the impact of policy decisions and news |

**Books:** Wooldridge, *Introductory Econometrics* (start here) → Hayashi, *Econometrics* (rigor) → Angrist & Pischke, *Mostly Harmless Econometrics* (causal thinking).
**Free:** QuantEcon lectures (quantecon.org) by Sargent & Stachurski.

**Deliverable:** re-run lab 01 with OLS vs HAC vs bootstrap SEs. Write up how and why the conclusions change.

---

## Phase 2 - Financial time series (weeks 13-20)

| Topic | Investing use |
|---|---|
| Stationarity, unit roots (ADF, KPSS) | Avoid spurious regressions on price levels |
| ARMA, forecasting, information criteria | Baseline forecasts every fancier model must beat |
| VAR, impulse responses, Granger causality | How a rate shock moves equities, FX, spreads |
| Cointegration (Engle-Granger, Johansen) | Pairs trading, long-run macro relationships |
| GARCH family (Engle 1982, Bollerslev 1986), DCC (Engle 2002) | Volatility forecasting, risk, correlation regimes |
| Regime switching (Hamilton 1989), state-space / Kalman filter | Bull/bear regimes, time-varying betas, nowcasting |

**Books:** Tsay, *Analysis of Financial Time Series*; Hamilton, *Time Series Analysis* (reference); Campbell, Lo & MacKinlay, *The Econometrics of Financial Markets*.

**Deliverable:** `labs/02_macro_regimes.py` extended with a 2-state Markov-switching model on market returns (statsmodels `MarkovRegression`).

---

## Phase 3 - Asset pricing and factor models (weeks 21-30)

| Topic | Key reference |
|---|---|
| CAPM, APT, stochastic discount factor | Cochrane, *Asset Pricing* |
| Fama-French 3 and 5 factors | Fama & French (1993, 2015) |
| Fama-MacBeth cross-sectional regressions | Fama & MacBeth (1973) |
| Momentum, value, quality, low-vol | Jegadeesh & Titman (1993); Asness, Moskowitz & Pedersen (2013); Novy-Marx (2013); Asness, Frazzini & Pedersen, "Quality Minus Junk" |
| Portfolio sorts and anomaly testing | Bali, Engle & Murray, *Empirical Asset Pricing* |
| The factor zoo and multiple testing | Harvey, Liu & Zhu (2016) |
| Return predictability (and its failure) | Welch & Goyal (2008); Campbell & Thompson (2008); Stambaugh (1999) |

**Deliverable:** build a quality factor from `labs/03_balance_sheet_scores.py` on 30+ stocks, run decile-style sorts and a Fama-MacBeth regression.

---

## Phase 4 - Portfolio construction and risk (weeks 31-38)

| Topic | Reference |
|---|---|
| Mean-variance and why it breaks (estimation error) | Grinold & Kahn, *Active Portfolio Management* |
| Covariance shrinkage | Ledoit & Wolf (2004) |
| Black-Litterman (blend views with equilibrium) | Black & Litterman (1992) |
| Risk parity, volatility targeting | Ang, *Asset Management* |
| VaR, Expected Shortfall, stress testing | Hull, *Risk Management and Financial Institutions* |
| Transaction costs, turnover, capacity | Grinold & Kahn; practitioner papers |

**Deliverable:** combine your macro regime signal (Phase 2) and quality factor (Phase 3) into a volatility-targeted portfolio with realistic costs.

---

## Phase 5 - Backtesting discipline and ML (weeks 39-46)

| Topic | Reference |
|---|---|
| Look-ahead, survivorship, point-in-time data | López de Prado, *Advances in Financial Machine Learning* |
| Walk-forward and purged cross-validation | same |
| Deflated Sharpe ratio, probability of backtest overfitting | Bailey & López de Prado (2014) |
| ML for the cross-section (trees, nets, regularization) | Gu, Kelly & Xiu (2020), "Empirical Asset Pricing via Machine Learning" |
| Text as data (sentiment) | Tetlock (2007); Loughran & McDonald (2011); FinBERT |

**Deliverable:** a walk-forward backtest of one strategy with a deflated Sharpe ratio and a cost sensitivity table.

---

## Phase 6 - Capstone and career (weeks 47-52)

- **Capstone:** one complete research paper in this repo: question, data, method, results, robustness, limitations. Publish it on the GitHub Pages site.
- **Credentials (optional, pick one):** CQF (practical quant), FRM (risk), CFA (broad investment). With an econometrics base, CQF or FRM adds the most.
- **Interview prep:** Zhou, *A Practical Guide to Quantitative Finance Interviews*; Joshi et al., *Quant Job Interview Questions and Answers*; probability puzzles daily.
- **Portfolio of work:** this repo *is* your CV. Keep labs clean, documented, reproducible.

---

## Milestone checklist

- [ ] Phase 0: environment works, lab 01 explained line by line
- [ ] Phase 1: OLS vs HAC vs bootstrap write-up
- [ ] Phase 2: Markov-switching regime model
- [ ] Phase 3: quality factor + Fama-MacBeth
- [ ] Phase 4: vol-targeted multi-signal portfolio with costs
- [ ] Phase 5: walk-forward backtest + deflated Sharpe
- [ ] Phase 6: capstone paper published on the site
