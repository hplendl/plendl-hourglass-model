"""Inflation and rollover check (report section only; does not replace the three cases).
Reads the cached v3 results (outputs/v3_cache/results.json). `refresh=True` re-runs hourglass.v3.model_v3 and hourglass.v3.report_v3 first
(about a minute; do this when new fiscal-year data lands or the Treasury/MSPD/CPI files are refreshed)."""
import csv, json, math, os, shutil, subprocess, sys
from .paths import DATA, V3OUT

def mlabel(t):                                   # fractional fiscal-year time -> "Mon YYYY" (same rule as model_v3)
    import datetime as dt
    y = math.floor(t + 1e-9); m = int(round((t - y) * 12)); y, m = (y - 1, 12) if m == 0 else (y, m)
    return dt.date(y, m, 1).strftime("%b %Y")

def refresh():
    for m in ("hourglass.v3.model_v3", "hourglass.v3.report_v3"): subprocess.run([sys.executable, "-m", m], cwd=os.path.dirname(os.path.dirname(V3OUT)), check=True, capture_output=True)

def _cagr(a, b, n): return ((b / a) ** (1 / n) - 1) * 100

def build(out_dir, tag, fit_gR=None, do_refresh=False):
    """Return (markdown_section, facts dict). Copies the v3 fan chart into out_dir."""
    if do_refresh: refresh()
    R = json.load(open(f"{V3OUT}/results.json")); B = R["base"]; c = R["calib"]; rp = R["repricing"]; ld = R["ladder"]
    shutil.copy(f"{V3OUT}/hourglass_v3_fan.png", os.path.join(out_dir, f"{tag}_v3_fan.png"))
    rows = {int(r["FY"]): r for r in csv.DictReader(open(f"{DATA}/receipts_cpi_m2_fy2000_2026.csv"))}
    n = 26; nom = _cagr(float(rows[2000]["nominal_receipts_$B"]), float(rows[2026]["nominal_receipts_$B"]), n)
    real = _cagr(float(rows[2000]["real_receipts_FY2025$_$B"]), float(rows[2026]["real_receipts_FY2025$_$B"]), n)
    cpi = (math.prod(1 + float(rows[y]["CPI-U_FY_growth_%"]) / 100 for y in range(2001, 2027))) ** (1 / n) * 100 - 100
    share = math.log1p(cpi / 100) / math.log1p(nom / 100) * 100
    from .v3 import model_v3 as M
    NI26 = float(M.H["NI"][26]); r26 = NI26 / M.DPUB[2025] * 100; g26 = float((M.H["R"][26] / M.H["R"][25] - 1) * 100)
    gross26 = float(M.H["GROSS"][26]); irg26 = float(M.H["IRg"][26]); ir26 = float(M.H["IR"][26])
    cpi_rows = [l.split(",") for l in open(f"{DATA}/CPIAUCSL.csv").read().strip().split("\n")[1:]]
    base_cpi = [float(v) for d, v in cpi_rows if d.startswith("2000-")]; last = cpi_rows[-1]
    cents = sum(base_cpi) / len(base_cpi) / float(last[1]) * 100
    f = lambda L: " / ".join(f"{x:.1f}" for x in L)
    fan, fg, dr, ish = R["fan"], R["fan_gross"], R["deficit_over_receipts"], R["interest_share_of_deficit"]
    sd = ("\n".join(f"| {y} | {fan[str(y)][2]:.1f} ({fan[str(y)][0]:.1f}-{fan[str(y)][4]:.1f}) | {fg[str(y)][2]:.1f} | "
                    f"{dr[str(y)][2]:.1f} ({dr[str(y)][0]:.1f}-{dr[str(y)][4]:.1f}) | {ish[str(y)][1]:.1f} |" for y in (2030, 2035, 2045)))
    s4 = next(v for k, v in R["sens"].items() if k.startswith("S4"))
    trend = f" The template's fitted receipts trend is {fit_gR*100:.2f}% per year nominal." if fit_gR else ""
    md = f"""## Inflation and rollover check (report section only; it does not replace the three cases)

This section separates inflation from real growth and lets the interest rate catch up as debt is refinanced. It uses the v3 model (Monte Carlo, 4,000 paths, seed 20261207; code in `hourglass/v3/`). Net interest is the headline; gross interest (including interest credited to trust funds) is the secondary line.

### Receipts: real versus nominal growth, FY2000-FY2026

- Nominal receipts growth: {nom:.2f}% per year (endpoint-to-endpoint, ${float(rows[2000]['nominal_receipts_$B'])/1000:.3f} T to ${float(rows[2026]['nominal_receipts_$B'])/1000:.3f} T).{trend}
- CPI-U inflation over the same fiscal years: {cpi:.2f}% per year.
- Real receipts growth: {real:.2f}% per year.
- **CPI share of nominal receipts growth: {share:.0f}%** (ratio of log growth rates). Inflation therefore supplies about two-thirds of the nominal growth that the three cases extend.
- Purchasing power of a year-2000 dollar: {cents:.1f} cents (CPI-U, {last[0][:7]}, BLS via FRED CPIAUCSL; display only).

### Effective rate versus receipts growth, FY2026

- Net interest / debt held by the public, prior year-end (effective rate r): **{r26:.2f}%**. Receipts growth in FY2026: **{g26:.2f}%**. Average marketable rate (Sep): {c['rmT']:.3f}%.
- Net interest ${NI26:.3f} T = {ir26:.1f}% of receipts (headline). Gross interest including trust-fund interest ${gross26:.3f} T = {irg26:.1f}% (secondary).
- Receipts growth in a single year ranges widely, so the r versus g comparison is one reading, not a trend.

### Repricing of the debt (why interest lags inflation)

- Treasury weighted average maturity of marketable debt: **{rp['wam_months']} months**; bills are {rp['bills_share']*100:.0f}% of marketable debt.
- Share of the stock that reprices per year: **{rp['s']*100:.1f}%** (1/WAM alone would give {rp['s_plain_1_over_wam']*100:.1f}%).
- About 90% of the September 2026 debt has repriced after {rp['n90_model']:.1f} years in the model (about FY2032). The actual maturity ladder (MSPD, 30 Nov 2026): {ld['within_1y']*100:.0f}% matures within 1 year, {ld['within_5y']*100:.0f}% within 5 years.

### Probability of a break and the deficit path

- Break test (all three required): interest plus mandatory outlays above receipts; effective rate above nominal receipts growth; I/R rising with a positive first difference, in every month from the break onward.
- **P(break) by 2030 / 2035 / 2045: {B['p_by_2030']*100:.0f}% / {B['p_by_2035']*100:.0f}% / {B['p_by_2045']*100:.0f}%.** Earliest 10% of paths: {mlabel(B['q10'])}. No break through Sep 2050: {B['p_nobreak']*100:.0f}% of paths.
- Sensitivity: with the real rate held at today's level, P(break) by 2035 is {s4['p_by_2035']*100:.0f}%.

| FY | Net I/R % median (10th-90th) | Gross I/R % median (secondary) | Deficit / receipts % median (10th-90th) | Interest share of deficit % median |
| --- | --- | --- | --- | --- |
| 2026 actual | {ir26:.1f} | {irg26:.1f} | {dr['2026'][2]:.1f} | {ish['2026'][1]:.1f} |
{sd}

Paths follow smooth trends with no recession shocks. Backtests from FY2010, FY2015 and FY2019 are in `outputs/v3_cache/report.md`; the model has under-forecast the 2022-24 rise in interest, so treat the figures as ranges.

![v3 fan chart]({tag}_v3_fan.png)

*Median and percentile bands of net I/R across paths (v3). Source files: `outputs/v3_cache/results.json`, `outputs/v3_cache/report.md`.*
"""
    facts = dict(nominal_growth=nom, cpi=cpi, real_growth=real, cpi_share=share, r26=r26, g26=g26, ir26=ir26, irg26=irg26, gross26=gross26,
                 p2030=B["p_by_2030"], p2035=B["p_by_2035"], p2045=B["p_by_2045"], q10=mlabel(B["q10"]), s=rp["s"], cents=cents)
    return md, facts
