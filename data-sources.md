---
title: Data Sources
---

# Free data sources

[Home](index.md) · [Curriculum](curriculum.md) · [Framework](framework.md)

| Lens | Source | What you get | Access |
|---|---|---|---|
| Macro | **FRED** (fred.stlouisfed.org) | Rates, inflation, labor, credit spreads, VIX, NFCI, recession dates | CSV, no key: `fredgraph.csv?id=SERIES` (loader in `src/quantlab/data.py`) |
| Macro (real-time) | **ALFRED** | Historical vintages, avoids look-ahead from revisions | API key (free) |
| Macro (euro area) | **ECB Data Portal** (data.ecb.europa.eu) | Euro rates, HICP, money, bank lending | REST API, no key |
| Macro (global) | OECD Data Explorer, IMF, World Bank | Leading indicators, GDP, trade | APIs, no key |
| Factors | **Kenneth French Data Library** | Fama-French factors, momentum, industry portfolios | Zip CSV (loader included) |
| Factors | AQR datasets (aqr.com/Insights/Datasets) | Quality-minus-junk, betting-against-beta, TSMOM | Excel |
| Long history | Robert Shiller data | S&P 500 prices, earnings, CAPE since 1871 | Excel |
| Prices | yfinance (unofficial Yahoo wrapper), Stooq | Daily equity/ETF/FX prices | Python package / CSV |
| Balance sheets | **SEC EDGAR XBRL API** (data.sec.gov) | Every 10-K/10-Q fact, with filing dates | JSON, no key, User-Agent required |
| Geopolitics | **GPR index** (matteoiacoviello.com/gpr.htm) | Geopolitical risk, threats vs acts, by country | Excel |
| Geopolitics | GDELT | Global news events and tone | BigQuery / CSV |
| Policy | **EPU index** (policyuncertainty.com) | Economic policy uncertainty, by country and category | CSV; US series also on FRED (`USEPUINDXD`, `USEPUINDXM`) |
| Policy | Fed / ECB calendars and statements | FOMC and ECB meeting dates for event studies | Websites |
| Sentiment | AAII Sentiment Survey | Weekly bull/bear/neutral | Excel (members) |
| Sentiment | U. Michigan consumer sentiment | Monthly | FRED `UMCSENT` |
| Sentiment | Baker-Wurgler sentiment index | Monthly investor sentiment | Jeffrey Wurgler's NYU page |
| Sentiment | Google Trends | Search attention | `pytrends` (unofficial) |
| Sentiment | Loughran-McDonald dictionary | Finance word lists for text tone | sraf.nd.edu |
| Positioning | CFTC Commitments of Traders | Futures positioning | CSV |

## Data hygiene rules

1. **Point-in-time:** use the date the data became public (filing date, release date), not the period it describes.
2. **Survivorship:** free price data mostly covers today's survivors. Be explicit about this bias.
3. **Adjustments:** use total-return (dividend-adjusted) prices for returns.
4. **Cache raw downloads** in `data/raw/` (git-ignored) so results are reproducible.
