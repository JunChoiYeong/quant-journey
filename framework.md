---
title: Quant Framework
---

# The quant framework: five lenses, measured

[Home](index.md) · [Curriculum](curriculum.md) · [Data sources](data-sources.md)

The qualitative manager asks *"what is the story?"* The quant manager asks *"what is the number, how sure are we, and has it worked out of sample?"*
Every lens below is turned into **signals** (things you can compute), **methods** (how you test them), and **failure modes** (how you fool yourself).

---

## 1. Balance sheet → accounting factors

| Signal | Construction | Evidence |
|---|---|---|
| Piotroski F-score | 9 binary tests: profitability, leverage/liquidity, efficiency | Piotroski (2000) |
| Altman Z / Z'' | Weighted ratios of working capital, retained earnings, EBIT, equity to assets/liabilities | Altman (1968) |
| Accruals | (Net income − operating cash flow) / average assets | Sloan (1996) |
| Gross profitability | Gross profit / total assets | Novy-Marx (2013) |
| Earnings manipulation | Beneish M-score (8 ratios) | Beneish (1999) |
| Quality composite | Profitability + growth + safety + payout, z-scored | Asness, Frazzini & Pedersen, "Quality Minus Junk" |

**Methods:** cross-sectional z-scores, decile sorts, Fama-MacBeth regressions with controls for size, value, and momentum.
**Failure modes:** using restated (not point-in-time) data, ignoring reporting lags (use filing date, not period end), sector differences (banks break most ratios).
**Lab:** `labs/03_balance_sheet_scores.py`

## 2. Macroeconomics → regimes and surprises

| Signal | Construction | Evidence |
|---|---|---|
| Yield-curve recession probability | Probit of recession 12m ahead on 10y-3m spread | Estrella & Mishkin (1998) |
| Sahm rule | 3m avg unemployment minus its prior-12m low; ≥ 0.5 pp flags recession | Sahm (2019) |
| Credit stress | High-yield OAS, Chicago Fed NFCI, z-scored | |
| Policy rule gap | Fed funds minus a Taylor-rule rate | Taylor (1993) |
| Nowcasts | Dynamic factor model on mixed-frequency data | Giannone, Reichlin & Small (2008) |
| Macro surprises | Actual minus consensus, standardized | |
| Time-series momentum | Sign of trailing 12m return per asset | Moskowitz, Ooi & Pedersen (2012) |

**Methods:** probit/logit, Markov-switching, VAR impulse responses, conditional performance of assets by regime.
**Failure modes:** using revised macro data that was not available at the time (use ALFRED vintages), few recessions = tiny effective sample.
**Lab:** `labs/02_macro_regimes.py`

## 3. Geopolitics → risk indices and event studies

| Signal | Construction | Evidence |
|---|---|---|
| Geopolitical Risk (GPR) index | Share of newspaper articles on geopolitical tensions | Caldara & Iacoviello (2022) |
| Event-study abnormal returns | Market-model residuals around conflicts, sanctions, tariff dates | Campbell, Lo & MacKinlay, ch. 4 |
| Commodity and FX shock betas | Asset sensitivity to oil, gold, USD shocks | |
| News volume / tone | GDELT event counts and tone by country | |

**Methods:** event studies with cumulative abnormal returns (CAR) and proper test statistics; regressions of returns on GPR innovations; country exposure via revenue mix.
**Failure modes:** event clustering (many firms hit on the same day breaks independence), picking events after seeing the outcome.

## 4. Administration and policy decisions → policy shocks

| Signal | Construction | Evidence |
|---|---|---|
| Economic Policy Uncertainty (EPU) | Newspaper-based uncertainty index, also by category (trade, fiscal, monetary) | Baker, Bloom & Davis (2016) |
| Monetary policy surprises | Fed funds futures move in a tight window around FOMC | Kuttner (2001); Gürkaynak, Sack & Swanson (2005) |
| Tariff / export-control event dates | Announcement-day abnormal returns by exposure | Event-study design |
| Fiscal / regulatory exposure | Firm-level exposure from filings text | Hassan, Hollander, van Lent & Tahoun (2019), firm-level political risk |

**Methods:** high-frequency identification, difference-in-differences (exposed vs unexposed firms), local projections.
**Failure modes:** anticipation (markets price it before the announcement), confounding news on the same day.
**Lab:** `labs/04_uncertainty_predictive.py`

## 5. Social sentiment → measurable mood

| Signal | Construction | Evidence |
|---|---|---|
| Investor sentiment index | First principal component of sentiment proxies | Baker & Wurgler (2006) |
| News tone | Loughran-McDonald finance dictionary or FinBERT on headlines | Tetlock (2007); Loughran & McDonald (2011) |
| Survey sentiment | AAII bull-bear spread, U. Michigan consumer sentiment | |
| Attention | Google Trends search volume | Da, Engelberg & Gao (2011) |
| Positioning | CFTC Commitments of Traders, put/call ratios, VIX term structure | |

**Methods:** contrarian vs momentum tests, sentiment-conditioned factor returns, text regressions.
**Failure modes:** dictionary words that are not negative in finance ("liability", "tax"), look-ahead in timestamping, survivorship in social data.

---

## How a quant recommendation is written

Every view from this desk follows one template:

1. **Question:** e.g. "Is the US equity risk premium higher than average over the next 12 months?"
2. **Signals used** with current values and their historical percentile.
3. **Model:** specification, sample, estimation method, standard errors.
4. **Estimate + uncertainty:** point estimate, confidence interval, out-of-sample R² or hit rate.
5. **Backtest evidence:** walk-forward performance, after costs, deflated Sharpe.
6. **Risk:** volatility forecast, drawdown in stress regimes, correlation to existing holdings.
7. **Position implication:** direction, risk-budget share, invalidation level.
8. **What the qualitative manager should check:** the narrative risks a model cannot see.

## Combining the lenses

- Standardize each signal (z-score, winsorize at ±3).
- Combine with weights that are **set in advance** (equal weight is a hard benchmark to beat) or estimated **only on past data**.
- Size by risk (volatility targeting), not conviction.
- Review monthly; re-estimate quarterly; never re-fit after a bad month.
