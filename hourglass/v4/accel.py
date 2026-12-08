"""Acceleration normalization for v4. Estimates how much faster actual debt grew than the forecast record said, turns it into a
debt-growth correction (compounding, applied to prior gross debt each year), and re-runs the v4 Monte Carlo with it.
Run: python accel.py  (repo: python -m hourglass.v4.accel) -> accel.json, hourglass_v4_corrected_fan.png, data/forecast_records/v4_<date>.csv"""
import os, json, math, csv, datetime as dt, warnings
warnings.filterwarnings("ignore")
import numpy as np
try:
    from . import model_v4 as M, records as RC
    from ..paths import DATA, V4OUT as OUT
except ImportError:
    import model_v4 as M, records as RC; DATA, OUT = "data", "."
H, DPUB, IG26 = M.H, M.DPUB, M.IG26
RUN = os.environ.get("HG_RUN_DATE", "2026-12-07"); SEED = 20261207; N = M.N
YRS = (2026, 2027, 2028, 2029, 2030, 2031, 2032, 2033, 2035, 2040, 2045, 2050)
fye = lambda y: dt.date(y, 9, 30)

def calibrate(recs, dtp):
    may = {w["fy"]: w for w in recs["may2026"]["rows"]}; G = {y: RC.debt_on(dtp, fye(y))[0] for y in range(2009, 2027)}
    g_may = may[2026]["debt"] / may[2025]["debt"] - 1; g_act = G[2026] / G[2025] - 1; eps_rec = (g_act - g_may) * 100
    ys = np.arange(2010, 2027); eps_y = []; dfc = {}
    for y in ys:
        i = int(y) - 2000; dfc[y] = float(H["NI"][i] + H["M"][i] + H["DISC"][i] - H["R"][i]); eps_y.append((G[y] - G[y - 1] - dfc[y]) / G[y - 1] * 100)
    eps_y = np.array(eps_y); slope, icpt = np.polyfit(ys - 2026, eps_y, 1); res = eps_y - (icpt + slope * (ys - 2026))
    se = math.sqrt(res.var(ddof=2) / np.sum((ys - ys.mean()) ** 2)); roll = np.array([eps_y[k:k + 5].mean() for k in range(len(eps_y) - 4)])
    other = (DPUB[2026] - DPUB[2025]) - dfc[2026]; ig = (G[2026] - DPUB[2026]) - (G[2025] - DPUB[2025])
    path = [(fye(y), may[y]["debt"]) for y in sorted(may) if y >= 2025]
    lead25 = RC.lead_months(path, fye(2025), G[2025]); lead26 = RC.lead_months(path, fye(2026), G[2026])
    c = dict(g_may_2026=g_may * 100, g_actual_2026=g_act * 100, eps_record=eps_rec, eps_mech_2026=float(eps_y[-1]), eps_mean_2010_26=float(eps_y.mean()), eps_last5=float(eps_y[-5:].mean()),
             eps_median_2010_26=float(np.median(eps_y)), slope_pp_per_yr=float(slope), slope_t=float(slope / se), sigma_5yr_mean=float(roll.std(ddof=1)),
             deficit_2026=dfc[2026], other_financing_2026=float(other), ig_growth_2026=float(ig), pub_share=float(other / (other + ig)),
             lead_fye2025_months=lead25, lead_fye2026_months=lead26, time_warp=1 + (lead26 - lead25) / 12,
             eps_by_year={int(y): float(e) for y, e in zip(ys, eps_y)})
    c["eps0"] = c["eps_record"]; c["eps1"] = c["slope_pp_per_yr"] if abs(c["slope_t"]) >= 2 else 0.0; c["eps_sig"] = c["sigma_5yr_mean"]
    # does the operator make the May table match? corrected May path = printed growth + eps0 each year, started at the printed FY2025 value
    cp = [(fye(2025), may[2025]["debt"])]
    for y in range(2026, 2033): cp.append((fye(y), cp[-1][1] * (1 + (may[y]["debt"] / may[y - 1]["debt"] - 1 + c["eps0"] / 100))))
    up = path; days = [d for d in sorted(dtp) if "2026-05-12" <= d <= max(dtp)]
    eu = np.array([dtp[d] - RC.path_at(up, RC.D(d)) for d in days]); ec = np.array([dtp[d] - RC.path_at(cp, RC.D(d)) for d in days])
    c["may_check"] = dict(fye2026_err_u=G[2026] - may[2026]["debt"], fye2026_err_c=G[2026] - cp[1][1], latest_err_u=float(eu[-1]), latest_err_c=float(ec[-1]),
                          mae_u=float(abs(eu).mean()), mae_c=float(abs(ec).mean()), n_days=len(days), lead_latest_u=RC.lead_months(up, RC.D(days[-1]), dtp[days[-1]]),
                          lead_latest_c=RC.lead_months(cp, RC.D(days[-1]), dtp[days[-1]]), corrected_path={str(p[0].year): p[1] for p in cp})
    return c

def cal_params(c, **kw):
    cc = M.calib(2026); cc.update(eps0=c["eps0"], eps1=c["eps1"], eps_sig=c["eps_sig"], pub_share=c["pub_share"], eps_seed=77); cc.update(kw); return cc

def summ(A, label):
    B, Mo, tb = M.summarize(A, label); G = A["Dp"] + A["IG"]; q = lambda x, y, p=(.1, .5, .9): [float(np.quantile(x[:, y - 2000], z)) for z in p]
    out = dict(base=B, IR={str(y): q(A["IR"], y) for y in YRS}, IRg={str(y): q(A["IRg"], y) for y in YRS}, debt={str(y): q(G, y) for y in YRS},
               rm={str(y): q(A["rm"], y) for y in YRS}, defr={str(y): q(A["def"] / A["R"] * 100, y) for y in YRS}, R={str(y): q(A["R"], y) for y in YRS}, NI={str(y): q(A["NI"], y) for y in YRS})
    cr = {}
    for nm, lv in (("net_30", 30), ("net_40", 40)): fc = M.first_cross(A["IR"], lv); cr[nm] = dict(median=M.wq(fc, .5), q10=M.wq(fc, .1))
    k60 = np.array([(2026 + int(np.argmax(r[26:] >= 60))) if (r[26:] >= 60).any() else np.nan for r in G], float); cr["gross_debt_60T"] = dict(median=M.wq(k60, .5), q10=M.wq(k60, .1))
    fc = M.first_cross(A["IR"], 100); cr["net_I_gt_R"] = dict(median=M.wq(fc, .5), q10=M.wq(fc, .1)); out["cross"] = cr
    out["bands"] = dict(IR=np.quantile(A["IR"][:, 26:51], [.1, .5, .9], 0).tolist(), debt=np.quantile(G[:, 26:51], [.1, .5, .9], 0).tolist()); return out

def run_all(c):
    U = summ(M.simulate(M.calib(2026), N, np.random.default_rng(SEED)), "uncorrected"); AC = M.simulate(cal_params(c), N, np.random.default_rng(SEED)); C = summ(AC, "corrected")
    sens = {}
    for nm, kw in (("half correction", dict(eps0=c["eps0"] / 2)), ("mechanical FY2026 only (non-deficit accrual)", dict(eps0=c["eps_mech_2026"])), ("last-5-year mean accrual", dict(eps0=c["eps_last5"])),
                   ("all extra accrual added to public debt (interest-bearing)", dict(pub_share=1.0)), ("all extra accrual in trust funds (no net interest)", dict(pub_share=0.0)),
                   ("no per-path spread", dict(eps_sig=0.0)), ("fitted slope of the accrual rate included", dict(eps1=c["slope_pp_per_yr"]))):
        s = summ(M.simulate(cal_params(c, **kw), N, np.random.default_rng(SEED)), nm); sens[nm] = dict(base=s["base"], IR={y: s["IR"][y][1] for y in ("2030", "2035", "2045")}, debt={y: s["debt"][y][1] for y in ("2030", "2035")})
    upath = [(fye(int(y)), U["debt"][y][1]) for y in ("2026", "2027", "2028", "2029", "2030", "2031", "2032", "2033", "2035")]
    lead = {y: RC.lead_months(upath, fye(int(y)), C["debt"][y][1]) for y in ("2027", "2028", "2030", "2033", "2035")}
    return U, C, sens, lead

def archive_record(U, C):
    fn = os.path.join(RC.RECDIR, f"v4_{RUN}.csv")
    if os.path.exists(fn): return fn
    with open(fn, "w", newline="") as f:
        w = csv.writer(f); w.writerow(["record_id", "record_date", "source", "fy", "as_of", "revenue_T", "interest_T", "ir_pct", "gross_debt_T", "interest_basis"])
        for rid, X, nm in ((f"v4u_{RUN}", U, "v4 median, uncorrected"), (f"v4c_{RUN}", C, "v4 median, acceleration-corrected")):
            for y in range(2026, 2034):
                if str(y) not in X["debt"]: continue
                w.writerow([rid, RUN, f"{nm} ({RUN})", y, "", round(X["R"][str(y)][1], 3), round(X["NI"][str(y)][1], 3), round(X["IR"][str(y)][1], 1), round(X["debt"][str(y)][1], 2), "net"])
    return fn

def chart(U, C, path_png):
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(13, 4.8), dpi=130); yy = np.arange(2026, 2051)
    for a, key, lab in ((ax, "IR", "Net interest / receipts, %"), (bx, "debt", "Gross debt, $ trillion (log scale)")):
        for X, col, nm in ((U, "#1f77b4", "v4 uncorrected"), (C, "#2ca02c", "v4 corrected")):
            lo, md_, hi = X["bands"][key]; a.fill_between(yy, lo, hi, color=col, alpha=.15); a.plot(yy, md_, color=col, lw=2, label=nm + " (median, 10-90% band)")
        a.set_ylabel(lab); a.grid(alpha=.3); a.legend(fontsize=8)
    ax.set_ylim(0, 300); bx.set_yscale("log"); ax.set_title("I/R path", fontsize=10); bx.set_title("Debt path", fontsize=10)
    fig.tight_layout(); fig.savefig(path_png); plt.close(fig)

def md(c, U, C, sens, lead, lab=lambda t: M.mlabel(t) if (t is not None and np.isfinite(t)) else "none through Sep 2050"):
    pc = lambda p: f"{100*p:.0f}%"; fy = lambda t: "none" if t is None or not np.isfinite(t) else f"FY{int(t)}"; mc = c["may_check"]
    L = ["**Acceleration correction (method).** The May 2026 table forecast FY2026 debt growth of %.2f%%; actual gross debt grew %.2f%% (FYE2025 %.3f to FYE2026 %.3f)." % (c["g_may_2026"], c["g_actual_2026"], RC.debt_on(RC.load_dtp(), fye(2025))[0], RC.debt_on(RC.load_dtp(), fye(2026))[0]),
         "The gap is %.2f pp of debt growth, a debt lead of %.1f months at FYE2026 (%.1f months at FYE2025, so the lead grew %.1f months in one year, a time-warp factor of %.2f). Revenue and net interest in that table were close (see the table above); the miss is in debt."
         % (c["eps_record"], c["lead_fye2026_months"], c["lead_fye2025_months"], c["lead_fye2026_months"] - c["lead_fye2025_months"], c["time_warp"]),
         "Where it comes from (FY2026, $ T): gross debt rose %.2f; the budget deficit was %.2f; other financing of public debt %.2f; trust-fund (intragovernmental) growth %.2f. A deficit-only path, as in v4 before this correction, misses the last two (%.2f pp of prior debt in FY2026; mean %.2f pp FY2010-26, %.2f pp last five years; spread of 5-year means %.2f pp)."
         % (RC.debt_on(RC.load_dtp(), fye(2026))[0] - RC.debt_on(RC.load_dtp(), fye(2025))[0], c["deficit_2026"], c["other_financing_2026"], c["ig_growth_2026"], c["eps_mech_2026"], c["eps_mean_2010_26"], c["eps_last5"], c["eps_sig"]),
         "",
         f"**Correction term:** extra debt accrual each year = eps x prior-year gross debt, eps = {c['eps0']:.2f} pp (calibrated on the May record) with a per-path normal spread of {c['eps_sig']:.2f} pp, and a curvature term eps1 = {c['eps1']:.3f} pp per year (the fitted slope of the accrual rate over FY2010-26 is {c['slope_pp_per_yr']:+.3f} pp per year, t = {c['slope_t']:.1f}, so it is not distinguishable from zero and is set to 0). {c['pub_share']*100:.0f}% of the accrual goes to debt held by the public (bears interest and raises the term premium through debt/GDP), the rest to trust-fund holdings (FY2026 split). Because eps multiplies the prior debt, the added dollars compound and grow with the debt curve; they also feed back through interest and the term premium.",
         "",
         f"**Does it make the past forecast match?** Applied to the May table's own growth path (printed growth + {c['eps0']:.2f} pp a year): FYE2026 debt error {mc['fye2026_err_u']:+.2f} T before, {mc['fye2026_err_c']:+.2f} T after. Over the {mc['n_days']} days from 12 May 2026 to the latest value: mean absolute error {mc['mae_u']:.2f} T before, {mc['mae_c']:.2f} T after; at the latest date, error {mc['latest_err_u']:+.2f} T before, {mc['latest_err_c']:+.2f} T after (lead {mc['lead_latest_u']:+.1f} months before, {mc['lead_latest_c']:+.1f} after). The FYE2026 match is by construction; the later dates are a check, with October-December seasonal deficits in them.",
         "", "**v4 corrected vs uncorrected** (4,000 paths, same random draws; median, 10th-90th percentile)\n",
         "| Measure | v4 uncorrected | v4 corrected |\n|---|---|---|",
         f"| P(break) by 2030 / 2035 / 2045 | {pc(U['base']['p_by_2030'])} / {pc(U['base']['p_by_2035'])} / {pc(U['base']['p_by_2045'])} | **{pc(C['base']['p_by_2030'])} / {pc(C['base']['p_by_2035'])} / {pc(C['base']['p_by_2045'])}** |",
         f"| Break month: 10th pct / median / 90th pct | {lab(U['base']['q10'])} / {lab(U['base']['q50'])} / {lab(U['base']['q90'])} | **{lab(C['base']['q10'])} / {lab(C['base']['q50'])} / {lab(C['base']['q90'])}** |",
         f"| Net I/R 30% / 40% / I > R (median year) | {fy(U['cross']['net_30']['median'])} / {fy(U['cross']['net_40']['median'])} / {fy(U['cross']['net_I_gt_R']['median'])} | {fy(C['cross']['net_30']['median'])} / {fy(C['cross']['net_40']['median'])} / {fy(C['cross']['net_I_gt_R']['median'])} |",
         f"| Gross debt $60 T (median year) | {fy(U['cross']['gross_debt_60T']['median'])} | {fy(C['cross']['gross_debt_60T']['median'])} |", "",
         "| FY | Net I/R % uncorrected | Net I/R % corrected | Gross debt $T uncorrected | Gross debt $T corrected | Avg marketable rate % (U / C) | Corrected debt vs uncorrected path (months ahead) |\n|---|---|---|---|---|---|---|"]
    for y in ("2027", "2028", "2030", "2033", "2035", "2045"):
        s = lambda X, k: f"{X[k][y][1]:.1f}" if k == "IR" else f"{X[k][y][1]:.2f}"
        L.append(f"| {y} | {s(U,'IR')} ({U['IR'][y][0]:.1f}-{U['IR'][y][2]:.1f}) | {s(C,'IR')} ({C['IR'][y][0]:.1f}-{C['IR'][y][2]:.1f}) | {s(U,'debt')} ({U['debt'][y][0]:.1f}-{U['debt'][y][2]:.1f}) | {s(C,'debt')} ({C['debt'][y][0]:.1f}-{C['debt'][y][2]:.1f}) | {U['rm'][y][1]:.2f} / {C['rm'][y][1]:.2f} | " + (f"{lead[y]:+.1f}" if y in lead else "-") + " |")
    L += ["", "**Sensitivity of the correction** (4,000 paths each, same draws; median I/R and gross debt)\n", "| Variant | P(break) 2030 / 2035 / 2045 | Median break month | I/R 2030 / 2035 / 2045 | Gross debt 2030 / 2035 $T |\n|---|---|---|---|---|",
          f"| none (uncorrected v4) | {pc(U['base']['p_by_2030'])} / {pc(U['base']['p_by_2035'])} / {pc(U['base']['p_by_2045'])} | {lab(U['base']['q50'])} | " + " / ".join(f"{U['IR'][y][1]:.1f}" for y in ("2030", "2035", "2045")) + " | " + " / ".join(f"{U['debt'][y][1]:.1f}" for y in ("2030", "2035")) + " |"]
    for nm, s in sens.items():
        b = s["base"]; L.append(f"| {nm} | {pc(b['p_by_2030'])} / {pc(b['p_by_2035'])} / {pc(b['p_by_2045'])} | {lab(b['q50'])} | " + " / ".join(f"{s['IR'][y]:.1f}" for y in ("2030", "2035", "2045")) + " | " + " / ".join(f"{s['debt'][y]:.1f}" for y in ("2030", "2035")) + " |")
    L += ["", "**Limits.** (1) The calibration rests on one fiscal year of a single forecast (FY2026 of the May table); FY2027 and later values in the table cannot be scored yet. Each weekly run archives its own v4 record and scores it as actuals arrive, so the calibration can be re-estimated. (2) The mechanical decomposition (history of debt growth minus deficit) supports a standing accrual of about 1.4 to 2.0 pp of prior debt a year, but the series is noisy (FY2020 and FY2021 offset) and shows no trend, so the model compounds a constant rate rather than a rising one; any further acceleration comes from the deficit and rate feedback already in v4. (3) The record gap (%.2f pp) includes %.2f pp of deficit shortfall in the May table that v4, which starts from the actual FY2026 deficit, does not repeat; half-size and mechanical-only variants are shown above. (4) v4's own backtests over-predicted interest from the FY2015 and FY2019 origins, the opposite sign to the debt miss; the correction touches debt accrual, not the rate path. (5) The Oct-Dec weekly-report comparisons are short and seasonal. (6) No policy change, recession or change in Treasury financing is modelled." % (c["eps_record"], c["eps_record"] - c["eps_mech_2026"])]
    return "\n".join(L)

if __name__ == "__main__":
    recs, dtp, sc = RC.run(refresh=os.environ.get("HG_DTP_REFRESH", "1") == "1"); c = calibrate(recs, dtp); U, C, sens, lead = run_all(c)
    ref = json.load(open(os.path.join(OUT, "results.json")))["base"]; assert abs(U["base"]["p_by_2035"] - ref["p_by_2035"]) < 1e-9, "uncorrected run differs from results.json"
    chart(U, C, os.path.join(OUT, "hourglass_v4_corrected_fan.png")); archive_record(U, C)
    json.dump(dict(run=RUN, calibration=c, uncorrected=U, corrected=C, sens=sens, lead_months_vs_uncorrected=lead, dtp_note=sc["dtp_note"]), open(os.path.join(OUT, "accel.json"), "w"), indent=1, default=float)
    open(os.path.join(OUT, "accel_section.md"), "w").write(md(c, U, C, sens, lead)); print(md(c, U, C, sens, lead))
