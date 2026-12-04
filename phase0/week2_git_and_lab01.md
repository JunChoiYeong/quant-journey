---
title: Week 2 - Git and reading a regression
---

# Week 2: Git workflow and reading a regression table

[Phase 0](README.md)

## Part A - The 8 git commands you will use daily

```bash
git clone https://github.com/JunChoiYeong/quant-journey.git   # once
git status                      # what changed?
git add phase0/week1_python.py  # stage a file
git commit -m "week1: returns, vol, drawdown"   # save a snapshot
git log --oneline               # history
git diff                        # unstaged changes, line by line
git pull                        # get changes from GitHub
git push                        # send your commits to GitHub
```

**Branch + pull request workflow (do this once this week):**

```bash
git switch -c phase0-week1      # new branch
# ...edit, add, commit...
git push -u origin phase0-week1
```
Then on GitHub: *Compare & pull request* → read your own diff → *Merge*. Back locally:
`git switch main && git pull`.

**Rules:** commit small and often; one idea per commit; never commit data files or
secrets (`.gitignore` already blocks `data/raw/`, `.env`).

First-time setup:
```bash
git config --global user.name "Your Name"
git config --global user.email "choiricky9@gmail.com"
```
GitHub login from the command line: install GitHub CLI (`winget install GitHub.cli`), then `gh auth login`.

## Part B - Reading a statsmodels regression table

Run `python labs/01_factor_regression.py` and find these in the FF5 summary:

| Item | What it means | What to ask |
|---|---|---|
| `coef` | Estimated sensitivity (beta) to each factor; `const` = monthly alpha | Is the size economically meaningful? |
| `std err` | Uncertainty of the estimate (here HAC = robust to heteroskedasticity and autocorrelation) | How much would it move in another sample? |
| `z` / `t` | coef / std err | Above about 2 in absolute value is conventional significance; Harvey-Liu-Zhu argue for 3 in finance |
| `P>|z|` | Probability of a t this large if the true coef were 0 | Not the probability the hypothesis is true |
| `[0.025 0.975]` | 95% confidence interval | Does it include 0? Does it include economically important values? |
| `R-squared` | Share of return variance explained by the factors | High R2 + zero alpha = "it's just factor exposure" |
| `No. Observations` | Months used | 240 months is still only 20 years of evidence |
| `Cov Type: HAC` | Robust standard errors were used | Compare with the default OLS table |
| `Durbin-Watson` | Autocorrelation in residuals (2 = none) | Far from 2 → HAC matters more |
| `Jarque-Bera`, `Kurtosis` | Normality tests on residuals | Financial residuals are almost never normal |

**Journal task:** for your chosen stock, write 5 sentences: market beta, size/value/profitability/investment tilts,
alpha and whether it is significant, R2, and one reason not to trust the alpha.
