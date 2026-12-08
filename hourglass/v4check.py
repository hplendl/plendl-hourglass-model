"""Forecast section: v4 model with the acceleration correction (headline), uncorrected v4 for comparison, the forecast-record scoring step,
and the v3 section as a sensitivity (build.py). Reads outputs/v4_cache/{results,accel}.json.
`do_refresh=True` re-runs model_v4, accel (scores the records, fetches Debt to the Penny, archives this run's v4 record) and report_v4 (about 15 s)."""
import json, os, shutil, subprocess, sys, datetime as dt, math
import numpy as np
from .paths import V4OUT, ROOT
from .v4 import records as RC, accel as AC

def mlabel(t):
    if t is None or t != t or t == float("inf"): return "none through Sep 2050"
    y = math.floor(t + 1e-9); m = int(round((t - y) * 12)); y, m = (y - 1, 12) if m == 0 else (y, m)
    return dt.date(y, m, 1).strftime("%b %Y")

def refresh():
    for m in ("hourglass.v4.model_v4", "hourglass.v4.accel", "hourglass.v4.report_v4"): subprocess.run([sys.executable, "-m", m], cwd=ROOT, check=True, capture_output=True)

def build(out_dir, tag, do_refresh=False):
    if do_refresh: refresh()
    R = json.load(open(f"{V4OUT}/results.json")); X = json.load(open(f"{V4OUT}/accel.json")); c = R["calib"]; cal = X["calibration"]; U, C = X["uncorrected"], X["corrected"]
    recs, dtp, sc = RC.run(refresh=not os.environ.get("HG_NO_NET"))                      # scoring step: Debt to the Penny (fiscaldata API) + OMB/MTS actuals
    json.dump(sc, open(f"{V4OUT}/scorecard.json", "w"), indent=1, default=str)
    for src, dst in (("hourglass_v4_fan.png", "v4_fan.png"), ("hourglass_v4_corrected_fan.png", "v4_corrected_fan.png"), ("forecast_record_vs_actual.png", "forecast_record.png")):
        shutil.copy(f"{V4OUT}/{src}", os.path.join(out_dir, f"{tag}_{dst}"))
    pc = lambda p: f"{p*100:.0f}%"; fy = lambda t: "none" if t is None or t != t or t == float("inf") else f"FY{int(t)}"; B, Bu = C["base"], U["base"]
    rows = "\n".join(f"| {y} | {C['IR'][y][1]:.1f} ({C['IR'][y][0]:.1f}-{C['IR'][y][2]:.1f}) | {U['IR'][y][1]:.1f} | {C['IRg'][y][1]:.1f} | {C['debt'][y][1]:.1f} | {U['debt'][y][1]:.1f} | "
                     f"{C['rm'][y][1]:.2f} | {C['defr'][y][1]:.0f} ({C['defr'][y][0]:.0f}-{C['defr'][y][2]:.0f}) |" for y in ("2030", "2035", "2045"))
    mc = cal["may_check"]; a = sc["records"]["may2026"]["at"]
    md = f"""## Forecast (v4 model, acceleration-corrected)

The forecast uses the v4 model (code in `hourglass/v4/`; full report `outputs/v4_cache/report.md` and `Predictive_Hourglass_v4_report.pdf`). Monte Carlo, 4,000 paths, seed 20261207. Receipts are real growth x CPI-U. Interest follows a rollover rate: {c['s']*100:.1f}% of marketable debt reprices each year to a market rate = real 10-year rate + inflation + term premium. The real-rate centre is {c['rho_center']:.2f} pp (FY1990-2026 average excluding FY2009-2021, floored at today's {c['rhoT']:.2f} pp). Term premium: {R['coeffs']['beta_debt_pp_per_pp']*100:.1f} bp per pp of public debt/GDP plus {R['coeffs']['beta_deficit_pp_per_pp']*100:.0f} bp per pp of deficit/GDP above FY2026 levels (ranges from Laubach 2009 and Gamber and Seliski, CBO 2019; quoted from memory, with sensitivities). The real rate moves with real GDP growth; real receipts growth is capped at the real growth of non-interest outlays (no policy change assumed). Net interest is the headline; gross interest is the secondary line.

**Acceleration correction.** The forecast record shows actual debt growing faster than forecast: the 12 May 2026 table had FY2026 debt growth of {cal['g_may_2026']:.2f}% against an actual {cal['g_actual_2026']:.2f}%, with actual debt {a['fye2026']['lead_months']:.1f} months ahead of the table's path at FYE2026 and {a['latest']['lead_months']:.1f} months ahead on {a['latest']['date']}. The correction adds {cal['eps0']:.2f} pp of debt accrual a year on prior gross debt (calibrated so the May table would have matched FY2026), compounding with the debt curve; method, checks and limits are below. The uncorrected v4 is shown for comparison.

- **P(break) by 2030 / 2035 / 2045 (corrected): {pc(B['p_by_2030'])} / {pc(B['p_by_2035'])} / {pc(B['p_by_2045'])}** (uncorrected {pc(Bu['p_by_2030'])} / {pc(Bu['p_by_2035'])} / {pc(Bu['p_by_2045'])}).
- Break month, corrected: 10th percentile {mlabel(B['q10'])}, median {mlabel(B['q50'])}, 90th percentile {mlabel(B['q90'])} (uncorrected {mlabel(Bu['q10'])}, {mlabel(Bu['q50'])}, {mlabel(Bu['q90'])}).
- Test (all three, every later month through Sep 2050): interest plus mandatory outlays above receipts; effective rate above nominal receipts growth; I/R first and second differences positive.
- Net I/R reaches 30% in {fy(C['cross']['net_30']['median'])} and 40% in {fy(C['cross']['net_40']['median'])} (median; uncorrected {fy(U['cross']['net_30']['median'])} and {fy(U['cross']['net_40']['median'])}). Gross debt passes $60 T in {fy(C['cross']['gross_debt_60T']['median'])} (uncorrected {fy(U['cross']['gross_debt_60T']['median'])}).

| FY | Net I/R % corrected, median (10th-90th) | Net I/R % uncorrected | Gross I/R % corrected (secondary) | Gross debt $T corrected | Gross debt $T uncorrected | Avg marketable rate % corrected | Deficit / receipts % corrected |
| --- | --- | --- | --- | --- | --- | --- | --- |
{rows}

![v4 corrected and uncorrected paths]({tag}_v4_corrected_fan.png)

*Median and 10th-90th percentile bands of net I/R and gross debt, v4 uncorrected (blue) and acceleration-corrected (green).*

## Forecast record vs actual

{RC.md_tables(sc)}
![Forecast record vs actual]({tag}_forecast_record.png)

*Gross debt: actual (black), the 12 May 2026 table (red), the weekly reports (grey) and the v4 medians of this run.*

## Acceleration correction: method, check and limits

{open(f"{V4OUT}/accel_section.md").read()}

![v4 fan chart (uncorrected)]({tag}_v4_fan.png)

*Median and percentile bands of net I/R across 4,000 paths, uncorrected v4; grey dashed line = v3 median.*

Sensitivities of the uncorrected model (no feedback, low and high feedback, other real-rate anchors, no correlation, uncapped receipts) and backtests from FY2010, FY2015 and FY2019 are in `outputs/v4_cache/report.md`, with a reconciliation against the September-November 2026 weekly reports, the FRED edition and the template cases.

"""
    facts = dict(p2030=B["p_by_2030"], p2035=B["p_by_2035"], p2045=B["p_by_2045"], q10=mlabel(B["q10"]), q50=mlabel(B["q50"]), q90=mlabel(B["q90"]),
                 ir2030=C["IR"]["2030"][1], ir2035=C["IR"]["2035"][1], ir2045=C["IR"]["2045"][1], debt2030=C["debt"]["2030"][1], debt2035=C["debt"]["2035"][1],
                 u_p2030=Bu["p_by_2030"], u_p2035=Bu["p_by_2035"], u_p2045=Bu["p_by_2045"], u_q10=mlabel(Bu["q10"]), u_q50=mlabel(Bu["q50"]),
                 u_ir2030=U["IR"]["2030"][1], u_ir2035=U["IR"]["2035"][1], u_ir2045=U["IR"]["2045"][1], rho_center=c["rho_center"],
                 eps0=cal["eps0"], eps_sig=cal["eps_sig"], pub_share=cal["pub_share"], may_fy2026_debt_err=a["fye2026"]["err"], may_fy2026_lead_months=a["fye2026"]["lead_months"],
                 may_latest_err=a["latest"]["err"], may_latest_lead_months=a["latest"]["lead_months"], dtp_latest=sc["latest"], dtp_latest_debt=sc["latest_debt"])
    return md, facts
