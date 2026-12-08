"""Forecast section (v4 model: rollover rate, ex-ZIRP real-rate anchor, bond-market feedback). The v3 section stays as a sensitivity.
Reads outputs/v4_cache/results.json. `do_refresh=True` re-runs hourglass.v4.model_v4 and hourglass.v4.report_v4 first (about 10 s)."""
import json, os, shutil, subprocess, sys
from .paths import V4OUT, ROOT

def mlabel(t):
    import datetime as dt, math
    if t is None or t != t or t == float("inf"): return "none through Sep 2050"
    y = math.floor(t + 1e-9); m = int(round((t - y) * 12)); y, m = (y - 1, 12) if m == 0 else (y, m)
    return dt.date(y, m, 1).strftime("%b %Y")

def refresh():
    for m in ("hourglass.v4.model_v4", "hourglass.v4.report_v4"): subprocess.run([sys.executable, "-m", m], cwd=ROOT, check=True, capture_output=True)

def build(out_dir, tag, do_refresh=False):
    if do_refresh: refresh()
    R = json.load(open(f"{V4OUT}/results.json")); B = R["base"]; c = R["calib"]; X = R["cross"]
    shutil.copy(f"{V4OUT}/hourglass_v4_fan.png", os.path.join(out_dir, f"{tag}_v4_fan.png"))
    pc = lambda p: f"{p*100:.0f}%"; fy = lambda t: "none" if t is None or t != t or t == float("inf") else f"FY{int(t)}"
    q = lambda k, y: R[k][str(y)]
    rows = "\n".join(f"| {y} | {q('fan', y)[2]:.1f} ({q('fan', y)[0]:.1f}-{q('fan', y)[4]:.1f}) | {q('fan_gross', y)[2]:.1f} | {q('fan_old_identity', y)[2]:.1f} | "
                     f"{q('rate_avg_marketable', y)[2]:.2f} | {q('deficit_over_receipts', y)[2]:.0f} ({q('deficit_over_receipts', y)[0]:.0f}-{q('deficit_over_receipts', y)[4]:.0f}) |"
                     for y in (2030, 2035, 2045))
    md = f"""## Forecast (v4 model)

The forecast uses the v4 model (code in `hourglass/v4/`; full report `outputs/v4_cache/report.md` and `Predictive_Hourglass_v4_report.pdf`). Monte Carlo, 4,000 paths, seed 20261207. Receipts are real growth x CPI-U. Interest follows a rollover rate: {c['s']*100:.1f}% of marketable debt reprices each year to a market rate = real 10-year rate + inflation + term premium. The real-rate centre is {c['rho_center']:.2f} pp (FY1990-2026 average excluding FY2009-2021, floored at today's {c['rhoT']:.2f} pp). Term premium: {R['coeffs']['beta_debt_pp_per_pp']*100:.1f} bp per pp of public debt/GDP plus {R['coeffs']['beta_deficit_pp_per_pp']*100:.0f} bp per pp of deficit/GDP above FY2026 levels (ranges from Laubach 2009 and Gamber and Seliski, CBO 2019; quoted from memory, with sensitivities). The real rate moves with real GDP growth; real receipts growth is capped at the real growth of non-interest outlays (no policy change assumed). Net interest is the headline; gross interest is the secondary line.

- **P(break) by 2030 / 2035 / 2045: {pc(B['p_by_2030'])} / {pc(B['p_by_2035'])} / {pc(B['p_by_2045'])}.** Break month: 10th percentile {mlabel(B['q10'])}, median {mlabel(B['q50'])}, 90th percentile {mlabel(B['q90'])}.
- Test (all three, every later month through Sep 2050): interest plus mandatory outlays above receipts; effective rate above nominal receipts growth; I/R first and second differences positive.
- Net I/R reaches 30% in {fy(X['net_30']['median'])} and 40% in {fy(X['net_40']['median'])} (median). On the original weekly identity (gross debt x average marketable rate), 30% in {fy(X['old_identity_30']['median'])} and 40% in {fy(X['old_identity_40']['median'])}; gross debt passes $60 T in {fy(X['gross_debt_60T']['median'])}.

| FY | Net I/R % median (10th-90th) | Gross I/R % (secondary) | Old-identity I/R % | Avg marketable rate % | Deficit / receipts % median (10th-90th) |
| --- | --- | --- | --- | --- | --- |
{rows}

Sensitivities (no feedback, low and high feedback, other real-rate anchors, no correlation, uncapped receipts) and backtests from FY2010, FY2015 and FY2019 are in `outputs/v4_cache/report.md`, with a reconciliation against the September-November 2026 weekly reports, the FRED edition and the template cases.

![v4 fan chart]({tag}_v4_fan.png)

*Median and percentile bands of net I/R across 4,000 paths (v4); grey dashed line = v3 median.*

"""
    facts = dict(p2030=B["p_by_2030"], p2035=B["p_by_2035"], p2045=B["p_by_2045"], q10=mlabel(B["q10"]), q50=mlabel(B["q50"]), q90=mlabel(B["q90"]),
                 ir2030=q("fan", 2030)[2], ir2035=q("fan", 2035)[2], ir2045=q("fan", 2045)[2], rho_center=c["rho_center"])
    return md, facts
