# Quant Journey: from econometrics to quantitative investing

A personal research lab for learning quantitative finance from scratch, built on an econometrics foundation.

**Live site:** https://junchoiyeong.github.io/quant-journey/

## What this repo is

1. **A curriculum** that takes you from math and statistics basics to running your own factor and macro models. See [curriculum.md](curriculum.md).
2. **A quant framework** that turns the five big investment lenses (balance sheet, macro, geopolitics, policy decisions, social sentiment) into measurable, testable signals. See [framework.md](framework.md).
3. **Runnable labs** in `labs/`. Each one teaches one econometric idea on real, free data.
4. **A research journal** in `journal/`. Every idea gets a written hypothesis *before* you look at results.

> Scope note: this is the **quantitative** side. Narrative and judgment-based analysis lives with a separate qualitative manager. Here, every claim needs data, a model, an estimate, and an uncertainty band.

## Repo layout

```
quant-journey/
├── curriculum.md          # 12-month roadmap, books, milestones
├── framework.md           # how the 5 lenses become quant signals
├── data-sources.md        # free data: FRED, Ken French, SEC EDGAR, EPU, GPR...
├── src/quantlab/data.py   # small, key-free data loaders
├── labs/
│   ├── 01_factor_regression.py      # CAPM -> Fama-French 5, HAC errors, rolling beta
│   ├── 02_macro_regimes.py          # yield-curve recession probit, Sahm rule, credit stress
│   ├── 03_balance_sheet_scores.py   # Piotroski F, Altman Z'', Sloan accruals from EDGAR XBRL
│   └── 04_uncertainty_predictive.py # policy uncertainty vs returns, predictive-regression pitfalls
├── journal/TEMPLATE.md    # pre-registration style research log
└── requirements.txt
```

## Quick start

```bash
git clone https://github.com/JunChoiYeong/quant-journey.git
cd quant-journey
python -m venv .venv
# Windows: .venv\Scripts\activate    macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
pip install -e .          # makes `import quantlab` work everywhere
python labs/01_factor_regression.py
```

The labs use `# %%` cell markers, so they open as interactive notebooks in VS Code or Jupyter (with `jupytext`).

Before running lab 03, edit `SEC_USER_AGENT` in `src/quantlab/data.py` to your name and email (SEC requires it).

## Ground rules for every study

- Write the hypothesis in `journal/` before running the test.
- Out-of-sample or it did not happen.
- Report standard errors that respect the data (HAC / clustered), not default OLS ones.
- Count how many things you tried. Adjust for it.
- Include costs. A signal that dies after 20 bps of trading cost is not a signal.

## Disclaimer

Educational research only. Not investment advice.
