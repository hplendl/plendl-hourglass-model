"""Build report.md and hourglass_v3_fan.png from results.json / fan_cache.npz (run model_v3.py first)."""
import json, numpy as np, warnings; warnings.filterwarnings("ignore")
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from .model_v3 import *
from ..paths import V3OUT
R = json.load(open(V3OUT + "/results.json")); C = np.load(V3OUT + "/fan_cache.npz"); B = R["base"]; c = R["calib"]
lab = lambda t: "none through Sep 2050" if t is None or (isinstance(t, float) and (np.isnan(t) or np.isinf(t))) else mlabel(t)
pc = lambda p: f"{100*p:.0f}%"; ys = np.arange(2000, 2061); tt = ys + 0.75
# ---------- chart ----------
fig, (ax, bx) = plt.subplots(2, 1, figsize=(12, 9), dpi=130, gridspec_kw=dict(height_ratios=[3, 1.3]), sharex=True)
ax.plot(ft(YEARS), H["IR"], "k-o", ms=3, lw=2, label="Actual net I/R (net interest / receipts) - headline")
ax.plot(ft(YEARS), H["IRg"], color="#8a5a00", ls="--", lw=1.4, label="Actual gross I/R (incl. trust-fund interest) - secondary")
pj = ys >= 2026; q = C["IR"]
ax.fill_between(tt[pj], q[0][pj], q[4][pj], color="#1f4e9c", alpha=.15, label="v3 Monte Carlo 10-90% (net I/R), 4,000 paths")
ax.fill_between(tt[pj], q[1][pj], q[3][pj], color="#1f4e9c", alpha=.25, label="25-75%")
ax.plot(tt[pj], q[2][pj], color="#1f4e9c", lw=2, label="Median net I/R")
ax.plot(tt[pj], C["IRg"][2][pj], color="#8a5a00", ls=":", lw=1.6, label="Median gross I/R (secondary)")
for lv in (25, 30, 40): ax.axhline(lv, ls=":", lw=.9, color="#777"); ax.text(2000.9, lv + .8, f"{lv}% reference line", fontsize=8, color="#555")
ax.set_ylim(0, 100); ax.set_ylabel("Interest / receipts, %"); ax.grid(alpha=.3); ax.legend(loc="upper left", fontsize=7.8)
ax.set_title("Predictive Hourglass Model v3 - inflation-aware rollover model: I/R fan chart and break-month distribution (run 7 Dec 2026)")
tb = C["tb"]; ok = ~np.isnan(tb)
bx.hist(tb[ok], bins=np.arange(2026.75, HZ + 1, 0.5), weights=np.full(ok.sum(), 1 / len(tb)), color="#b03a2e", alpha=.85)
if np.isfinite(B["q10"]): bx.axvline(B["q10"], color="k", ls="--", lw=1)
bx.text(2001, bx.get_ylim()[1] * .55, f"Break month (primary definition, through Sep {HZ}): 10th pct {lab(B['q10'])}; median {lab(B['q50'])}; 90th pct {lab(B['q90'])}\n"
        f"P(break by 2030) {pc(B['p_by_2030'])}, by 2035 {pc(B['p_by_2035'])}, by 2045 {pc(B['p_by_2045'])}; no break through {HZ}: {pc(B['p_nobreak'])} of paths", fontsize=8.5)
bx.set_ylabel("Share of all paths"); bx.set_xlim(2000, 2061); bx.grid(alpha=.3); bx.set_xlabel("Calendar year")
fig.text(.5, .005, "Sources: OMB Historical Tables FY2027 (1.1, 3.1, 7.1, 8.1); Treasury Fiscal Data (MTS Sep 2026, MSPD, Interest Expense, Avg Interest Rates); Treasury Quarterly Release; FRED CPIAUCSL, GS10. Not financial or policy advice.", ha="center", fontsize=7, style="italic")
fig.tight_layout(rect=(0, .02, 1, 1)); fig.savefig(V3OUT + "/hourglass_v3_fan.png"); plt.close(fig)
# ---------- report ----------
L = []; A = L.append; rp = R["repricing"]; ld = R["ladder"]; ce = R["central"]
f1 = lambda v: f"{v:.1f}"
fq = lambda d, y, idx=None: " / ".join(f1(v) for v in (d[str(y)] if idx is None else [d[str(y)][i] for i in idx]))
A("# Predictive Hourglass Model v3: inflation-aware rollover model\n")
A("Calibrated on FY2026 data as of 7 Dec 2026. Last actual fiscal year: FY2026 (preliminary; Monthly Treasury Statement, Sep 2026). Monte Carlo: 4,000 paths, seed 20261207. Projection to FY2060; break test evaluated through Sep 2050 (Sep 2059 shown as a check). Not financial or policy advice.\n")
A("## 1. Model structure\n")
A("Receipts = real growth x CPI-U inflation; effective rate = rollover of marketable debt (share *s* reprices each year to market rate = real rate + inflation); mandatory outlays COLA-indexed; interest base = debt held by the public (OMB Table 7.1); uncertainty = joint random 8-, 10- or 12-year historical windows for inflation, real receipts growth and the real rate, plus jitter.\n")
A("## 2. Break-point definition\n")
A("First month *t* such that in every month from *t* through the horizon: **(a)** net interest + mandatory outlays > receipts; **(b)** effective net-interest rate on debt held by the public (NI / prior-FY public debt) > nominal receipts growth; **(c)** I/R has a positive first difference and a positive second difference (12-month spans). Annual FY values are PCHIP-interpolated to months; a Brent root-finder locates the crossing of the binding condition inside the last failing month. Paths that never satisfy all three are recorded as **no break**.\n")
A("## 3. Results (net interest = headline)\n")
A(f"- **Break month (all 4,000 paths):** 10th percentile **{lab(B['q10'])}**; median **{lab(B['q50'])}**; 90th percentile **{lab(B['q90'])}**.")
A(f"- **P(break) by Dec 2030 / Dec 2035 / Dec 2045:** **{pc(B['p_by_2030'])} / {pc(B['p_by_2035'])} / {pc(B['p_by_2045'])}**. No break through Sep 2050: **{pc(B['p_nobreak'])}** (through Sep 2059: {pc(B['p_nobreak_2059'])}).")
A(f"- **Central path** (all parameters at FY2001-FY2026 means): break {lab(ce['break_t'])}. I/R reaches 25% / 30% / 40% in {lab(ce['refs']['I/R 25%'])} / {lab(ce['refs']['I/R 30%'])} / {lab(ce['refs']['I/R 40%'])}; template-style paradigm-shift point: {lab(ce['paradigm']) if ce['paradigm'] else 'none through the horizon'}.")
A(f"- Condition (a) holds in every month through Sep 2050 on {pc(B['cond']['a_all'])} of paths. Condition (b) (rate above nominal receipts growth) holds in at least one month on {pc(B['cond']['b_ever'])} of paths. FY2026 actual: r = {H['NI'][-1]/DPUB[2025]*100:.2f}%, nominal receipts growth = {(H['R'][-1]/H['R'][-2]-1)*100:.2f}%.\n")
A("### I/R and related ratios (percentiles 10 / 25 / 50 / 75 / 90 across paths)\n")
A("| FY | Net I/R % | Gross I/R % (secondary) | Deficit / receipts % | Primary deficit / receipts % | Interest share of deficit % (10 / 50 / 90) | Effective rate r % (10 / 50 / 90) | Nominal receipts growth % (10 / 50 / 90) |\n|---|---|---|---|---|---|---|---|")
for y in (2030, 2035, 2045):
    A(f"| {y} | {fq(R['fan'], y)} | {fq(R['fan_gross'], y)} | {fq(R['deficit_over_receipts'], y)} | {fq(R['primary_over_receipts'], y)} | {' / '.join(f1(v) for v in R['interest_share_of_deficit'][str(y)])} | {fq(R['fan_r'], y, (0, 2, 4))} | {fq(R['fan_g'], y, (0, 2, 4))} |")
A(f"| 2026 actual | {H['IR'][-1]:.1f} | {H['IRg'][-1]:.1f} | {R['deficit_over_receipts']['2026'][2]:.1f} | {(H['M'][-1]+H['DISC'][-1]-H['R'][-1])/H['R'][-1]*100:.1f} | {R['interest_share_of_deficit']['2026'][1]:.1f} | {H['NI'][-1]/DPUB[2025]*100:.2f} | 3.2 |")
A("\nDeficit / receipts and interest's share of the deficit are shown without recession shocks: every path follows a smooth trend (window-mean growth), so these are non-recession ratios. Total deficit = net interest + mandatory + discretionary - receipts. Deficit-to-receipts ratios above 100% reflect compounding of the primary deficit in the upper tail.\n")
A("### Marketable-debt repricing\n")
A(f"- Treasury weighted average maturity of marketable debt: **71 months** (Jun 2026; Treasury Quarterly Release Data, 2026 Q3, press release 16 Jul 2026). GAO-26-107529 cites 71 months for Sep 2025 from the same Treasury series.")
A(f"- Bills: {pc(BILLS26)} of marketable debt (MSPD Table 3, 30 Nov 2026: $7.609T of $32.494T). Bills reprice within the year. Non-bill maturity = (5.92 yr - {BILLS26}x0.25 yr) / (1 - {BILLS26}) = 7.65 yr (bill average maturity of 3 months is an assumption).")
A(f"- Annual repricing share *s* = {BILLS26} + (1 - {BILLS26}) / 7.65 = **{rp['s']*100:.1f}%** of the stock per year. Plain 1/WAM would give {rp['s_plain_1_over_wam']*100:.1f}%.")
A(f"- **Year by which ~90% of the Sep 2026 debt has repriced (model, constant share):** {rp['n90_model']:.1f} years, i.e. **FY2032** (unrepriced share after 6 years = {100*(1-rp['s'])**6:.0f}%).")
A(f"- Actual maturity ladder (MSPD Table 3, 30 Nov 2026; FRNs counted within a year): {pc(ld['within_1y'])} matures within 1 year, {pc(ld['cum']['2'])} within 2, {pc(ld['cum']['5'])} within 5, {pc(ld['within_10y'])} within 10, and 90% within **{ld['n90']} years (about {2026+ld['n90']})**. The constant-share rule is faster than the ladder beyond about year 5. GAO-26-107529 Figure 5 shows 33% of marketable debt due within one year at Sep 2025.")
A(f"- Median average marketable rate path (%, FY2026-FY2035): " + ", ".join(f"{y}: {v:.2f}" for y, v in R["rm_path"].items()) + ".\n")
A("## 3. Assumptions and calibration\n")
A("| Input | Value | Source / basis |\n|---|---|---|")
A(f"| Real receipts growth | {c['g_real_trend']*100:.2f}%/yr (mean log growth FY2001-26); paths: window means | FRED CPIAUCSL; OMB/MTS receipts |")
A(f"| CPI-U inflation | mean {c['pi_mean']*100:.2f}%/yr FY2001-26; FY2026 {c['piT']*100:.2f}% (11 published months); paths: window means, decaying from FY2026 level with 0.6/yr persistence | FRED CPIAUCSL, FY averages |")
A(f"| Real 10-yr rate | mean {c['rho_mean']:.2f} pp (FY-average GS10 minus FY CPI-U growth, FY2001-26); FY2026 start {c['rhoT']:.2f} pp (GS10 4.97%, Nov 2026, minus 3.34%); mean-reverting at 0.8/yr | FRED GS10 |")
A(f"| Market rate for repricing/new debt | real rate + 3-yr average inflation | model assumption |")
A(f"| Repricing share | {rp['s']*100:.1f}%/yr | Treasury WAM 71 months; MSPD bills share |")
A(f"| Rate-to-interest scale (kappa) | {c['kappa']:.3f} = FY2026 net interest / (avg marketable rate x FY2025 public debt) | MTS Table 9; Avg Interest Rates (Sep FY2025 3.406%, Sep FY2026 3.518%); OMB Table 7.1 |")
A(f"| Mandatory outlays | real trend {c['gM']*100:.2f}%/yr (FY2000-26 log trend, FY2020-21 pandemic spike replaced by interpolation for fitting), sd 0.5 pp across paths; {int(PHI*100)}% COLA-indexed to current inflation (assumption), remainder to 3-yr average inflation | OMB Table 8.1 (mandatory); FY2026 mandatory = MTS outlays - net interest - OMB FY2026 discretionary estimate |")
A(f"| Discretionary outlays | real trend {c['gD']*100:.2f}%/yr, plus current inflation | OMB Table 8.1 |")
A(f"| Intragovernmental debt | ${IG26:.3f}T held flat in nominal terms; all deficits financed by debt held by the public | Debt to the Penny / dtp_ref, 30 Sep 2026 (assumption: flat) |")
A(f"| Trust-fund (gross) interest | intragov. holdings x rate; FY2026 ${GAS_INT26:.3f}T (3.77%); rate moves 10%/yr toward market rate | Fiscal Data Interest Expense (GAS); share 10% is an assumption |\n")
A("## 4. What drives the result (Monte Carlo, base case)\n")
A("Break probability through Sep 2050 by tercile of each drawn parameter (4,000 paths); median net I/R in FY2035 and FY2045 in each group:\n")
A("| Parameter | Tercile | Median value | P(break by 2050) | Median I/R 2035 % | Median I/R 2045 % |\n|---|---|---|---|---|---|")
nm = {"pi_star": "Inflation, %/yr", "g_real": "Real receipts growth, %/yr", "rho_star": "Long-run real rate, pp", "gM": "Mandatory real growth, %/yr"}
for k, g in R["drivers"].items():
    for t, d in g.items(): A(f"| {nm[k]} | {t} | {d['median_param']:.2f} | {pc(d['p_break_by_2050'])} | {d['I_R_2035']:.1f} | {d['I_R_2045']:.1f} |")
A("\n### Sensitivities (4,000 paths each)\n")
A("| Case | 10th pct break | Median break | P by 2030 / 2035 / 2045 | No break through 2050 | Median net I/R 2030 / 2035 / 2045 |\n|---|---|---|---|---|---|")
A(f"| Base | {lab(B['q10'])} | {lab(B['q50'])} | {pc(B['p_by_2030'])} / {pc(B['p_by_2035'])} / {pc(B['p_by_2045'])} | {pc(B['p_nobreak'])} | {R['fan']['2030'][2]:.1f} / {R['fan']['2035'][2]:.1f} / {R['fan']['2045'][2]:.1f} |")
for k, v in R["sens"].items():
    A(f"| {k} | {lab(v['q10'])} | {lab(v['q50'])} | {pc(v['p_by_2030'])} / {pc(v['p_by_2035'])} / {pc(v['p_by_2045'])} | {pc(v['p_nobreak'])} | {v['IR']['2030']:.1f} / {v['IR']['2035']:.1f} / {v['IR']['2045']:.1f} |")
A("\n## 5. Backtest (pseudo-out-of-sample)\n")
A("Calibration (inflation, real growth and real-rate windows, outlay trends, repricing share from Treasury WAM at the origin, kappa) uses data through the origin FY only. 1,000 paths; median net I/R is compared with actual for each later FY through FY2026. The origin-year repricing share uses the Sep WAM (59 / 70 / 70 months) with the FY2026 bills share, because bills shares for earlier years were not fetched.\n")
A("| Origin FY | Years scored | MAE, pp | Bias, pp | Share of actuals inside 10-90% | Predicted FY2026 I/R | Actual FY2026 | MAE with outlays growing at the receipts real trend |\n|---|---|---|---|---|---|---|---|")
for T in ("2010", "2015", "2019"):
    b = R["backtest"][T]; A(f"| {T} | {b['n']} | {b['mae']:.1f} | {b['bias']:+.1f} | {pc(b['cover'])} | {b['pred2026']:.1f} | {b['act2026']:.1f} | {b['mae_neutral_outlays']:.1f} |")
A(f"\nMean MAE over the three origins: {R['backtest']['mae_all']:.1f} pp. The FY2010 origin extrapolates FY2000-2010 trends (real receipts growth below zero, mandatory growth rising); its forecast diverges and dominates the mean. MAE for the FY2015 and FY2019 origins is {R['backtest']['2015']['mae']:.1f} and {R['backtest']['2019']['mae']:.1f} pp. Three origins is a small sample.\n")
A("## 6. Data gaps and limitations\n")
for t in ["FY2026 values are preliminary (Sep 2026 MTS); mandatory FY2026 is a residual.",
 "CPI-U FY2026 average uses 11 months (no October 2025 CPI was published).",
 "The 1/WAM-style constant repricing share is faster than the actual maturity ladder beyond about 5 years (section 3). The ladder is used for reporting only; sensitivities S2 and S3 bracket the share.",
 "Intragovernmental holdings are held flat in nominal terms; trust-fund drawdown or growth is not modelled. Gross-interest I/R depends on this and on the 10%/yr GAS repricing assumption.",
 "Paths are smooth (window-mean parameters); recessions, wars, term-premium shocks and policy changes are not simulated, so the strict test (c) is applied to trend-like paths.",
 "Mandatory real growth is the FY2000-26 trend and is a large driver of the deficit; S1 shows the case where it equals real receipts growth.",
 "The market rate uses one rate for bills and coupons (no term spread). Average bill maturity (3 months) and the 60% COLA-indexed share are assumptions, not sourced figures.",
 "CBO baseline projections were not used. Backtest bills share for FY2010-2019 not fetched; monthly MTS history before FY2026 not used (monthly resolution from PCHIP of annual values).",
 "The Treasury Quarterly Release table was read from a republished copy of the 16 Jul 2026 Treasury press release (ebs.publicnow.com); the original treasury.gov page was not retrieved. Data through Jun 2026 only."]: A(f"- {t}")
A("\n## 7. Sources\n")
for t in ["OMB, Budget FY2027 Historical Tables 1.1, 3.1, 7.1, 8.1 (files dated 2026-04), https://www.whitehouse.gov/omb/information-resources/budget/historical-tables/",
 "U.S. Treasury, Monthly Treasury Statement Tables 1 and 9, Sep 2026; Historical Debt Outstanding; Average Interest Rates; Interest Expense on the Debt Outstanding; Debt to the Penny (Fiscal Data API, retrieved 3-7 Dec 2026).",
 "U.S. Treasury, Monthly Statement of the Public Debt, Table 3 (Marketable), record date 30 Nov 2026 (Fiscal Data API v1 debt/mspd/mspd_table_3_market, retrieved 7 Dec 2026).",
 "U.S. Treasury, Quarterly Release Data 2026 - 3rd Quarter, average maturity of marketable securities (press release 16 Jul 2026; republished at ebs.publicnow.com).",
 "GAO-26-107529, Federal Debt Management (maturity distribution Sep 2025; WAM 71 months), https://www.gao.gov/assets/890/885502.pdf",
 "FRED (St. Louis Fed): CPIAUCSL, GS10 (GS10 through Nov 2026), M2SL (supplementary); receipts, interest and debt are from OMB and Treasury, not FRED."]: A(f"- {t}")
A("\nCode: hourglass/v3/ (data_v2.py, ladder.py, model_v3.py, report_v3.py). Run: `python -m hourglass.v3.model_v3 && python -m hourglass.v3.report_v3`.\n")
open(V3OUT + "/report.md", "w").write("\n".join(L)); print("ok")
