"""Build report.md, hourglass_v4_fan.png and Predictive_Hourglass_v4_report.pdf from results.json / fan_cache.npz."""
import os, json, shutil, subprocess, numpy as np, warnings; warnings.filterwarnings("ignore")
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
try:
    from . import model_v4 as M, records as RC, accel as AC
    from ..paths import V3OUT
except ImportError:
    import model_v4 as M, records as RC, accel as AC; V3OUT = "../model_v3"
H, YEARS, ft, mlabel, HZ, OUT = M.H, M.YEARS, M.ft, M.mlabel, M.HZ, M.OUT
P = lambda f: os.path.join(OUT, f)
R = json.load(open(P("results.json"))); C = np.load(P("fan_cache.npz")); B = R["base"]; c = R["calib"]; X = R["cross"]
R3 = json.load(open(os.path.join(V3OUT, "results.json")))
lab = lambda t: "none through Sep 2050" if t is None or (isinstance(t, float) and (np.isnan(t) or np.isinf(t))) else mlabel(t)
fy = lambda t: "none" if t is None or not np.isfinite(t) else f"FY{int(t)}"
pc = lambda p: f"{100*p:.0f}%"; ys = np.arange(2000, 2061); tt = ys + 0.75; pj = ys >= 2026
fig, (ax, bx) = plt.subplots(2, 1, figsize=(12, 9), dpi=130, gridspec_kw=dict(height_ratios=[3, 1.3]), sharex=True)
ax.plot(ft(YEARS), H["IR"], "k-o", ms=3, lw=2, label="Actual net I/R (net interest / receipts) - headline")
ax.plot(ft(YEARS), H["IRg"], color="#8a5a00", ls="--", lw=1.4, label="Actual gross I/R (incl. trust-fund interest) - secondary")
q = C["IR"]
ax.fill_between(tt[pj], q[0][pj], q[4][pj], color="#1f4e9c", alpha=.15, label="v4 10-90% (net I/R), 4,000 paths")
ax.fill_between(tt[pj], q[1][pj], q[3][pj], color="#1f4e9c", alpha=.25, label="25-75%")
ax.plot(tt[pj], q[2][pj], color="#1f4e9c", lw=2, label="v4 median net I/R")
ax.plot(tt[pj], C["IRg"][2][pj], color="#8a5a00", ls=":", lw=1.6, label="v4 median gross I/R (secondary)")
ax.plot(tt[pj], C["IRold"][1][pj], color="#7a1f1f", ls="-.", lw=1.2, label="v4 median on the old weekly identity (gross debt x avg marketable rate)")
q3 = np.load(os.path.join(V3OUT, "fan_cache.npz"))["IR"]
ax.plot(tt[pj], q3[2][pj], color="#888", lw=1.3, ls="--", label="v3 median net I/R (sensitivity)")
ax.plot([ft(2036) - .25], [71.4], "D", color="#b03a2e", ms=7, label="Template Case C paradigm shift, Jul 2036 (I/R 71.4%)")
for lv in (25, 30, 40): ax.axhline(lv, ls=":", lw=.9, color="#777"); ax.text(2000.9, lv + .8, f"{lv}% reference line", fontsize=8, color="#555")
ax.set_ylim(0, 120); ax.set_ylabel("Interest / receipts, %"); ax.grid(alpha=.3); ax.legend(loc="upper left", fontsize=7.5)
ax.set_title("Predictive Hourglass Model v4 - rollover + ex-ZIRP real rate + bond-market feedback (run 7 Dec 2026)")
tb = C["tb"]; ok = ~np.isnan(tb)
bx.hist(tb[ok], bins=np.arange(2026.75, HZ + 1, 0.5), weights=np.full(ok.sum(), 1 / len(tb)), color="#b03a2e", alpha=.85)
for v, ls in ((B["q10"], "--"), (B["q50"], "-"), (B["q90"], "--")):
    if np.isfinite(v): bx.axvline(v, color="k", ls=ls, lw=1)
bx.text(2001, bx.get_ylim()[1] * .55, f"Break month (through Sep {HZ}): 10th pct {lab(B['q10'])}; median {lab(B['q50'])}; 90th pct {lab(B['q90'])}\n"
        f"P(break by 2030) {pc(B['p_by_2030'])}, by 2035 {pc(B['p_by_2035'])}, by 2045 {pc(B['p_by_2045'])}; no break: {pc(B['p_nobreak'])}", fontsize=8.5)
bx.set_ylabel("Share of all paths"); bx.set_xlim(2000, 2061); bx.grid(alpha=.3); bx.set_xlabel("Calendar year")
fig.text(.5, .005, "Sources: OMB Historical Tables FY2027; Treasury Fiscal Data (MTS, MSPD, Interest Expense, Avg Interest Rates); Treasury Quarterly Release; FRED CPIAUCSL, GS10, GDP, GDPC1. Not financial or policy advice.", ha="center", fontsize=7, style="italic")
fig.tight_layout(rect=(0, .02, 1, 1)); fig.savefig(P("hourglass_v4_fan.png")); plt.close(fig)
L = []; A = L.append; f1 = lambda v: f"{v:.1f}"
row = lambda d, y: " / ".join(f1(v) for v in d[str(y)])
A("# Predictive Hourglass Model v4\n")
A("Run date: 7 Dec 2026. Last actual fiscal year: FY2026 (preliminary; Monthly Treasury Statement, Sep 2026). Monte Carlo: 4,000 paths, seed 20261207. Projection to FY2060; break test through Sep 2050. Net interest (Treasury/OMB) is the headline; gross interest is the secondary line. Not a Treasury, Federal Reserve or CBO product; not financial, investment, budget or policy advice.\n")
A("## 1. Changes from v3\n")
A("| Item | v3 | v4 |\n|---|---|---|")
A(f"| Real 10-yr rate anchor | FY2001-26 mean incl. FY2009-21 ({c['rho_mean']:.2f} pp) | ex-ZIRP mean FY{c['anchor_span'][0]}-{c['anchor_span'][1]} excluding FY2009-21 ({c['rho_anchor']:.2f} pp, {c['anchor_span'][2]} years); central = max(anchor, today {c['rhoT']:.2f} pp) = **{c['rho_center']:.2f} pp** |")
A(f"| Bond-market feedback | none | term premium = {R['coeffs']['beta_debt_pp_per_pp']*100:.1f} bp per pp of debt held by the public / GDP above FY2026 ({c['d0']*100:.1f}%) + {R['coeffs']['beta_deficit_pp_per_pp']*100:.0f} bp per pp of total deficit / GDP above FY2026 ({c['f0']*100:.1f}%) |")
A(f"| Draw correlation | inflation, real receipts growth, real rate drawn from windows independently of each other's economics | same windows; real rate = centre + {R['coeffs']['lambda_rate_growth']:.0f} x (real GDP growth - FY2001-26 mean) + N(0, 0.4 pp); high growth cannot pair with falling rates |")
A("| Receipts | real x CPI | real x CPI; real receipts growth capped at each path's real growth of non-interest outlays (no deficit decline without a stated policy change) |")
A(f"| Mandatory outlays | {c['gM']*100:.2f}% real trend, 60% COLA-indexed | unchanged |")
A("| GDP | not modelled | FY2026 nominal GDP (FRED GDP, FY average) x (1 + CPI) x (1 + real GDP growth from the same window, FRED GDPC1) |\n")
A("**Coefficient sources (stated from memory; exact figures not re-checked in this run):** Laubach, T. (2009), \"New Evidence on the Interest Rate Effects of Budget Deficits and Debt\", *Journal of the European Economic Association* 7(4): roughly 3-4 bp per 1 pp of projected debt/GDP, or 20-30 bp per 1 pp of projected deficit/GDP (alternative specifications). Gamber, E. and Seliski, J. (2019), \"The Effect of Government Debt on Interest Rates\", CBO Working Paper 2019-01: about 2-3 bp per 1 pp of debt/GDP; CBO's long-term projections use about 2 bp. The central 2.5 bp debt term is inside both ranges. The 10 bp deficit term is half of Laubach's low end, to limit double counting with the debt term. S1-S3 run 0, low (1 bp, 0) and high (4 bp, 25 bp). A 10 pp guard on the term premium is numeric only; it binds in the upper tail of S3.\n")
A("## 2. Break definition (unchanged)\n")
A("First month *t* such that in every month from *t* through Sep 2050: (a) net interest + mandatory outlays > receipts; (b) net interest / prior-FY debt held by the public > nominal receipts growth; (c) I/R first and second differences (12-month spans) > 0. PCHIP monthly interpolation; Brent root-finder on the binding condition.\n")
A("## 3. Results\n")
A(f"- **Break month:** 10th percentile **{lab(B['q10'])}**, median **{lab(B['q50'])}**, 90th percentile **{lab(B['q90'])}**. No break through Sep 2050: {pc(B['p_nobreak'])}.")
A(f"- **P(break) by Dec 2030 / Dec 2035 / Dec 2045: {pc(B['p_by_2030'])} / {pc(B['p_by_2035'])} / {pc(B['p_by_2045'])}.**")
A(f"- Central path (all draws at their means): break {lab(R['central']['break_t'])} (binding: {R['central']['binding']}). I/R reaches 25% / 30% / 40% in {lab(R['central']['refs']['I/R 25%'])} / {lab(R['central']['refs']['I/R 30%'])} / {lab(R['central']['refs']['I/R 40%'])}.")
A(f"- Paths on which the deficit/receipts ratio in FY2045 is below FY2026: {pc(R['deficit_trend_down_share'])}.\n")
A("Percentiles 10 / 25 / 50 / 75 / 90 across paths:\n")
A("| FY | Net I/R % (headline) | Gross I/R % (secondary) | Old-identity I/R % (gross debt x avg marketable rate) | Deficit / receipts % | Debt held by public / GDP % |\n|---|---|---|---|---|---|")
for y in (2030, 2035, 2045, 2050): A(f"| {y} | {row(R['fan'], y)} | {row(R['fan_gross'], y)} | {row(R['fan_old_identity'], y)} | {row(R['deficit_over_receipts'], y)} | {row(R['debt_pub_gdp'], y)} |")
A(f"| 2026 actual | {H['IR'][-1]:.1f} | {H['IRg'][-1]:.1f} | {R['fan_old_identity']['2026'][2]:.1f} | {R['deficit_over_receipts']['2026'][2]:.1f} | {c['d0']*100:.1f} |\n")
A("Rate path, median (10th-90th), %:\n")
A("| FY | Avg marketable rate | Effective rate (NI / prior public debt) | Market rate on new/repriced debt | Term premium (pp) |\n|---|---|---|---|---|")
rr = lambda k, y: f"{R[k][str(y)][2]:.2f} ({R[k][str(y)][0]:.2f}-{R[k][str(y)][4]:.2f})"
for y in (2026, 2030, 2035, 2045, 2050): A(f"| {y} | {rr('rate_avg_marketable', y)} | {rr('rate_effective', y)} | {'-' if y == 2026 else rr('rate_market', y)} | {rr('term_premium', y)} |")
A(f"\nInterest share of the deficit, median: FY2030 {R['interest_share_of_deficit']['2030'][2]:.0f}%, FY2035 {R['interest_share_of_deficit']['2035'][2]:.0f}%, FY2045 {R['interest_share_of_deficit']['2045'][2]:.0f}% (FY2026 {R['interest_share_of_deficit']['2026'][2]:.0f}%). Repricing: {c['s']*100:.1f}% of marketable debt per year (Treasury WAM 71 months, Jun 2026; bills 23.4%, MSPD 30 Nov 2026); about 90% of the Sep 2026 stock repriced by FY2032 on this rule (actual MSPD ladder: 90% within 19 years).\n")
A("## 4. Reconciliation with the original weekly model, the template, v3 and v4\n")
A("| Run (source) | Interest measure; FY2026 I/R | 30% I/R | 40% I/R | Gross debt > $60T | Interest > receipts | Shift / break date |\n|---|---|---|---|---|---|---|")
A("| 15 Sep 2026 weekly PDF | gross debt x avg rate; 25.2% | 2028 | - | 2033 | 2040 | - (accelerator model) |")
A("| 4 Oct 2026 weekly PDF | gross debt x avg rate; 25.3% (FY2027 opening) | FY2029 | FY2032 | opening FY2034 | - | - |")
A("| 4 Nov 2026 weekly PDF | gross debt x avg rate; 26.4% | 2030 | 2035 | 2033 | - | - |")
A("| 16 Nov 2026 weekly PDF | gross debt x avg rate; 26.4% | 2028 | 2030 | 2032 | - | - |")
A("| 23 Nov 2026 weekly PDF | gross debt x avg rate; 26.9% (I = $1.45T) | 2028 | 2031 | 2033 | - | - |")
A("| FRED edition, 27 Oct 2026 (repo outputs/runs) | FRED gross-type interest; Case C | May 2030 | Mar 2033 | - | - | Case C Jun 2036 (I/R 55.4%); A, B none |")
A("| FRED edition, 3 Nov-1 Dec 2026 (repo outputs/runs) | same; Case C | Mar-Apr 2028 | May-Jun 2031 | - | - | Case C Jan 2032 (I/R 42.3-42.5%); A, B none |")
A("| Template 7 Dec 2026 | net interest; 19.5% | Case C: I/R 35.9% in 2030 (A 18.4%, B 21.4%) | - | - | - | Case C Jul 2036 (I/R 71.4%); A, B none |")
B3 = R3["base"]
A(f"| v3 (7 Dec 2026) | net; 19.5% | median path not reached by 2045 (I/R {R3['fan']['2045'][2]:.1f}%) | - | - | - | median none through 2050; 10th pct {lab(B3['q10'])}; P 2030/35/45 {pc(B3['p_by_2030'])}/{pc(B3['p_by_2035'])}/{pc(B3['p_by_2045'])} |")
A(f"| **v4, net (headline)** | net; 19.5% | {fy(X['net_30']['median'])} ({fy(X['net_30']['q10'])}-{fy(X['net_30']['q90'])}) | {fy(X['net_40']['median'])} ({fy(X['net_40']['q10'])}-{fy(X['net_40']['q90'])}) | {fy(X['gross_debt_60T']['median'])} | {fy(X['net_I_gt_R']['median'])} | median {lab(B['q50'])}; 10th pct {lab(B['q10'])} |")
A(f"| **v4 on the old identity** (gross debt x avg marketable rate) | old basis; {R['fan_old_identity']['2026'][2]:.1f}% | {fy(X['old_identity_30']['median'])} ({fy(X['old_identity_30']['q10'])}-{fy(X['old_identity_30']['q90'])}) | {fy(X['old_identity_40']['median'])} ({fy(X['old_identity_40']['q10'])}-{fy(X['old_identity_40']['q90'])}) | {fy(X['gross_debt_60T']['median'])} | {fy(X['old_identity_I_gt_R']['median'])} | same paths |\n")
A("Old-report figures are as printed in the PDFs (calendar or fiscal year as each report stated). \"-\" = not stated in that report.\n")
A("**Mechanical sources of the gaps:**\n")
A(f"1. **Interest measure.** The weekly PDFs used I = gross debt x average rate: $40.71T x 3.57% = $1.45T (23 Nov), 26.9% of receipts. Treasury net interest for FY2026 is $1.052T (19.5%). The ratio is 1.38. A 30% / 40% line on the old basis corresponds to {30/1.383:.1f}% / {40/1.383:.1f}% on the net basis. v4 reaches those net levels in {fy(X['net_eq_old30']['median'])} / {fy(X['net_eq_old40']['median'])} (median). The gap comes from intragovernmental debt (about $7.7T earning interest paid to trust funds, which nets out of net interest) and other interest income.")
A("2. **Rate path.** The 23 Nov weekly run raised the effective rate by about +0.3 pp per year plus accelerators (3.57% in 2026, 4.79% in 2030, 12.19% in 2045 in its table). The template's Case C used +0.424 pp per year. v3 let the real rate revert to 0.69 pp, so the average marketable rate fell to about 3.1% by 2035. v4's median average marketable rate is " + ", ".join(f"{R['rate_avg_marketable'][str(y)][2]:.2f}% in {y}" for y in (2026, 2030, 2035, 2045)) + ": slower than the weekly accelerator path to 2035 and of similar size by 2045.")
A(f"3. **Deficit path.** The weekly runs grew the primary deficit at 5.5% a year, mandatory at 6.1% and revenue at 4.5% nominal, plus accelerators. v4 grows mandatory at {c['gM']*100:.2f}% real plus CPI and caps real receipts growth at the outlay trend, giving median deficit/receipts of " + ", ".join(f"{R['deficit_over_receipts'][str(y)][2]:.0f}% in FY{y}" for y in (2030, 2035, 2045)) + " (36.9% in FY2026). v3's lower tail fell to 22% by 2035; v4's 10th percentile is " + f"{R['deficit_over_receipts']['2035'][0]:.0f}% in 2035.")
A(f"4. **Where v4 lands.** On the old identity, v4 reaches 30% in {fy(X['old_identity_30']['median'])} and 40% in {fy(X['old_identity_40']['median'])} (10th-90th percentile {fy(X['old_identity_40']['q10'])}-{fy(X['old_identity_40']['q90'])}), and gross debt passes $60T in {fy(X['gross_debt_60T']['median'])}. The weekly PDFs placed these at 2028-2030, 2030-2035 and 2032-2034. Interest exceeding receipts arrives in {fy(X['old_identity_I_gt_R']['median'])} on the old identity against 2040 in the 15 Sep run. On the net basis the 30% and 40% lines arrive later ({fy(X['net_30']['median'])}, {fy(X['net_40']['median'])}) because net interest is 1.38x smaller in FY2026. v4's median break month ({lab(B['q50'])}) is earlier than the template Case C shift (Jul 2036) and later than the FRED-edition Case C (Jan 2032) by the amounts shown; Case C extrapolates the 2021-26 rate slope, while v4 derives the rate from repricing, the real-rate anchor and the term premium.\n")
A("## 5. Sensitivities (4,000 paths each)\n")
A("| Case | Real-rate centre (pp) | 10th pct | Median break | P by 2030 / 2035 / 2045 | Median net I/R 2030 / 2035 / 2045 | Avg marketable rate 2045 |\n|---|---|---|---|---|---|---|")
A(f"| Base | {c['rho_center']:.2f} | {lab(B['q10'])} | {lab(B['q50'])} | {pc(B['p_by_2030'])} / {pc(B['p_by_2035'])} / {pc(B['p_by_2045'])} | {R['fan']['2030'][2]:.1f} / {R['fan']['2035'][2]:.1f} / {R['fan']['2045'][2]:.1f} | {R['rate_avg_marketable']['2045'][2]:.2f} |")
for k, v in R["sens"].items():
    A(f"| {k} | {v['rho_center']:.2f} | {lab(v['q10'])} | {lab(v['q50'])} | {pc(v['p_by_2030'])} / {pc(v['p_by_2035'])} / {pc(v['p_by_2045'])} | {v['IR']['2030']:.1f} / {v['IR']['2035']:.1f} / {v['IR']['2045']:.1f} | {v['rm2045']:.2f} |")
A("\nBreak timing is not monotone in the feedback strength: the break test needs I/R to accelerate in every later month, and paths whose term premium reaches the 10 pp guard stop accelerating, which defers the qualifying month (S3).\n")
A("## 6. Drivers (base case, terciles of each drawn parameter)\n")
A("| Parameter | Low third: median / P(break) / I/R 2045 | Middle third | High third |\n|---|---|---|---|")
for k, g in R["drivers"].items():
    A(f"| {k} | " + " | ".join(f"{g[t]['median_param']:.2f} / {pc(g[t]['p_break'])} / {g[t]['IR2045']:.0f}" for t in ("low", "mid", "high")) + " |")
A("\n## 7. Backtest (calibration through the origin FY only; 1,000 paths)\n")
A("| Origin | Years | MAE pp | Bias pp | Actuals inside 10-90% | Predicted FY2026 I/R | Actual | Real-rate centre (anchor span) |\n|---|---|---|---|---|---|---|---|")
for T in ("2010", "2015", "2019"):
    b = R["backtest"][T]; A(f"| FY{T} | {b['n']} | {b['mae']:.1f} | {b['bias']:+.1f} | {pc(b['cover'])} | {b['pred2026']:.1f} | {b['act2026']:.1f} | {b['rho_center']:.2f} ({b['anchor_span'][0]}-{b['anchor_span'][1]}) |")
A(f"\nv3 backtest MAE for the same origins: {R3['backtest']['2010']['mae']:.1f} / {R3['backtest']['2015']['mae']:.1f} / {R3['backtest']['2019']['mae']:.1f} pp. The FY2010 origin extrapolates FY2000-10 trends (falling real receipts, rising mandatory growth) with a pre-2008 real rate and diverges; it is not informative about the 2010s. The FY2015 and FY2019 origins over-forecast FY2026 I/R ({R['backtest']['2015']['pred2026']:.1f}% and {R['backtest']['2019']['pred2026']:.1f}% vs 19.5%) because the 2015-2021 real rates stayed below the ex-ZIRP anchor.\n")
A("## 8. Assumptions not taken from a source\n")
for t in ["Term-premium coefficients: literature ranges quoted from memory (section 1); sensitivities S1-S3.",
          "Real rate tied one-for-one to real GDP growth deviations (lambda = 1); S7 sets lambda = 0.",
          "Real receipts growth cap at the outlay real trend (no policy change); S8 removes it.",
          "CPI-U used for GDP inflation (the GDP deflator typically runs slightly lower).",
          "From v3: 60% COLA-indexed mandatory share; 3-month average bill maturity; intragovernmental holdings flat at $7.747T; trust-fund rate moves 10% a year toward the market rate; FY2026 values preliminary; mandatory FY2026 a residual.",
          "Paths are smooth (window means); recessions and policy changes are not simulated."]: A(f"- {t}")
A("\n## 9. Sources\n")
for t in ["OMB Budget FY2027 Historical Tables 1.1, 3.1, 7.1, 8.1 (April 2026).",
          "U.S. Treasury Fiscal Data: Monthly Treasury Statement Tables 1 and 9 (Sep 2026); MSPD Table 3 (30 Nov 2026); Interest Expense on the Debt Outstanding; Average Interest Rates; Historical Debt Outstanding; Debt to the Penny.",
          "U.S. Treasury Quarterly Release Data 2026 Q3 (average maturity of marketable debt, 71 months, Jun 2026); GAO-26-107529.",
          "FRED: CPIAUCSL, GS10 (1953-Nov 2026), GDP and GDPC1 (through 2026Q3), retrieved 7 Dec 2026.",
          "Laubach (2009), JEEA 7(4); Gamber and Seliski (2019), CBO Working Paper 2019-01 (coefficients from memory).",
          "Earlier Hourglass reports: weekly PDFs of 15 Sep, 4 Oct, 4 Nov, 16 Nov and 23 Nov 2026; FRED-edition runs 27 Oct-1 Dec 2026 (plendl-hourglass-model outputs/runs); template run 7 Dec 2026."]: A(f"- {t}")
if os.path.exists(P("accel.json")):          # forecast record vs actual + acceleration correction (records.py, accel.py)
    X = json.load(open(P("accel.json"))); recs, dtp, sc = RC.run(refresh=False); XU, XC, cal = X["uncorrected"], X["corrected"], X["calibration"]
    yv = [str(y) for y in range(2026, 2034)]; v4c = dict(dates=[AC.fye(int(y)) for y in yv], u=[XU["debt"][y][1] for y in yv], c=[XC["debt"][y][1] for y in yv])
    RC.chart(recs, dtp, P("forecast_record_vs_actual.png"), v4c)
    A("\n## 10. Forecast record vs actual\n"); A(RC.md_tables(sc)); A("\n![Forecast record vs actual](forecast_record_vs_actual.png)\n")
    A("\n## 11. Acceleration correction and corrected v4\n"); A(open(P("accel_section.md")).read()); A("\n![Corrected v4](hourglass_v4_corrected_fan.png)\n")
    i1 = next(i for i, t in enumerate(L) if t.startswith("## 1"))
    L.insert(i1, f"**Acceleration-corrected v4 (sections 10-11): P(break) by 2030 / 2035 / 2045 = {pc(XC['base']['p_by_2030'])} / {pc(XC['base']['p_by_2035'])} / {pc(XC['base']['p_by_2045'])}; break month 10th percentile {lab(XC['base']['q10'])}, median {lab(XC['base']['q50'])}. Uncorrected v4 (this report, sections 1-9): {pc(B['p_by_2030'])} / {pc(B['p_by_2035'])} / {pc(B['p_by_2045'])}; {lab(B['q10'])}, {lab(B['q50'])}.** Correction: +{cal['eps0']:.2f} pp a year of debt accrual on prior gross debt, calibrated on the May 2026 table (debt {cal['lead_fye2026_months']:.1f} months ahead of its path at FYE2026).\n")
A("\n![v4 fan chart](hourglass_v4_fan.png)\n")
open(P("report.md"), "w").write("\n".join(L))
# PDF (headless Chrome), same method as hourglass/pdf.py
import markdown
CSS = "body{font-family:'DejaVu Sans',Arial,sans-serif;font-size:9.5pt;line-height:1.35;color:#111}h1{font-size:17pt;color:#1f2a44}h2{font-size:13pt;color:#1f2a44;border-bottom:1px solid #1f2a44}table{border-collapse:collapse;width:100%;font-size:7.8pt;margin:6px 0}tr{page-break-inside:avoid}th{background:#1f2a44;color:#fff;text-align:left;padding:2px 4px}td{border-bottom:1px solid #ddd;padding:2px 4px;vertical-align:top}img{max-width:100%}@page{size:Letter;margin:0.55in}"
html = P(".report_v4.html"); open(html, "w").write(f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{markdown.markdown(open(P('report.md')).read(), extensions=['tables'])}</body></html>")
chrome = next(c for c in ("google-chrome", "chromium", "chromium-browser") if shutil.which(c))
subprocess.run([chrome, "--headless", "--no-sandbox", "--no-pdf-header-footer", f"--print-to-pdf={os.path.abspath(P('Predictive_Hourglass_v4_report.pdf'))}", "file://" + os.path.abspath(html)], check=True, capture_output=True)
os.remove(html); assert os.path.getsize(P("Predictive_Hourglass_v4_report.pdf")) > 20000; print("ok")
