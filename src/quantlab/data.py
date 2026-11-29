"""Small, key-free data loaders for the labs.

Sources: FRED (macro), Kenneth French Data Library (factors),
Yahoo Finance via yfinance (prices), SEC EDGAR XBRL API (fundamentals).
"""
from __future__ import annotations

import io
import zipfile

import pandas as pd
import requests

# SEC asks every client to identify itself. Put your own name and email here.
SEC_USER_AGENT = "Your Name your.email@example.com"


# --------------------------------------------------------------------------- #
# FRED
# --------------------------------------------------------------------------- #
def fred(series: str | list[str], start: str = "1960-01-01") -> pd.DataFrame:
    """Download one or more FRED series as a DataFrame (no API key needed)."""
    ids = [series] if isinstance(series, str) else list(series)
    frames = []
    for sid in ids:
        url = f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={sid}"
        df = pd.read_csv(url, index_col=0, parse_dates=True, na_values=".")
        df.columns = [sid]
        frames.append(df)
    out = pd.concat(frames, axis=1).sort_index()
    out.index.name = "date"
    return out.loc[start:]


# --------------------------------------------------------------------------- #
# Kenneth French Data Library
# --------------------------------------------------------------------------- #
def ff_factors(dataset: str = "F-F_Research_Data_5_Factors_2x3") -> pd.DataFrame:
    """Monthly Fama-French factors in decimals, indexed by month-end.

    Other useful datasets: "F-F_Research_Data_Factors" (3 factors),
    "F-F_Momentum_Factor".
    """
    url = (
        "https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/"
        f"{dataset}_CSV.zip"
    )
    r = requests.get(url, timeout=60, headers={"User-Agent": "Mozilla/5.0"})
    r.raise_for_status()
    with zipfile.ZipFile(io.BytesIO(r.content)) as z:
        raw = z.read(z.namelist()[0]).decode("latin-1")

    header, rows = None, []
    for line in raw.splitlines():
        parts = [p.strip() for p in line.split(",")]
        if header is None:
            if len(parts) > 1 and parts[0] == "" and parts[1]:
                header = parts[1:]
            continue
        if parts[0].isdigit() and len(parts[0]) == 6:  # YYYYMM = monthly block
            rows.append(parts[: len(header) + 1])
        elif rows:  # first non-monthly line after the block ends it
            break

    idx = pd.to_datetime([r[0] for r in rows], format="%Y%m") + pd.offsets.MonthEnd(0)
    df = pd.DataFrame([r[1:] for r in rows], index=idx, columns=header).astype(float)
    df.index.name = "date"
    return df / 100.0


# --------------------------------------------------------------------------- #
# Prices
# --------------------------------------------------------------------------- #
def prices(tickers: str | list[str], start: str = "2000-01-01") -> pd.DataFrame:
    """Dividend/split-adjusted daily close prices from Yahoo Finance."""
    import yfinance as yf

    tickers = [tickers] if isinstance(tickers, str) else list(tickers)
    px = yf.download(tickers, start=start, auto_adjust=True, progress=False)["Close"]
    if isinstance(px, pd.Series):
        px = px.to_frame(tickers[0])
    px.index = pd.to_datetime(px.index).tz_localize(None)
    return px[tickers]


def monthly_returns(px: pd.DataFrame) -> pd.DataFrame:
    """Month-end simple returns from daily prices."""
    return px.resample("ME").last().pct_change().dropna(how="all")


# --------------------------------------------------------------------------- #
# SEC EDGAR XBRL
# --------------------------------------------------------------------------- #
def _sec_get(url: str) -> dict:
    r = requests.get(url, headers={"User-Agent": SEC_USER_AGENT}, timeout=60)
    r.raise_for_status()
    return r.json()


def sec_cik(ticker: str) -> int:
    table = _sec_get("https://www.sec.gov/files/company_tickers.json")
    for row in table.values():
        if row["ticker"].upper() == ticker.upper():
            return int(row["cik_str"])
    raise KeyError(f"Ticker {ticker} not found in SEC list")


def sec_companyfacts(ticker: str) -> dict:
    """All XBRL facts a company has ever filed."""
    cik = sec_cik(ticker)
    return _sec_get(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik:010d}.json")


def sec_annual(facts: dict, tags: str | list[str], unit: str = "USD") -> pd.Series:
    """Annual (10-K, full fiscal year) values for the first tag that exists.

    Keeps the latest filed value per fiscal period end, and also returns
    the filing date in ``series.attrs['filed']`` for point-in-time work.
    """
    tags = [tags] if isinstance(tags, str) else list(tags)
    gaap = facts.get("facts", {}).get("us-gaap", {})
    pieces = []
    for tag in tags:
        items = gaap.get(tag, {}).get("units", {}).get(unit)
        if not items:
            continue
        df = pd.DataFrame(items)
        df = df[df["form"].isin(["10-K", "10-K/A"]) & (df["fp"] == "FY")].copy()
        df["end"] = pd.to_datetime(df["end"])
        if "start" in df.columns:  # duration facts: keep ~1-year periods only
            days = (df["end"] - pd.to_datetime(df["start"])).dt.days
            df = df[days.isna() | (days > 300)]
        pieces.append(df)
    if not pieces:
        return pd.Series(dtype=float, name=tags[0])
    df = pd.concat(pieces).sort_values("filed").drop_duplicates("end", keep="last")
    df = df.set_index("end").sort_index()
    s = df["val"].astype(float).rename(tags[0])
    s.attrs["filed"] = pd.to_datetime(df["filed"])
    return s
