"""Sensitivity / validation checks for the Hourglass model. NOT headline cases.

  python -m hourglass.sensitivity --out outputs/sensitivity [--refresh]

The three main cases (A, B, C), their equal weighting and the paradigm-shift test are those of
hourglass.model / hourglass.run and are not altered here. This module only adds:

 1. Fed remittance resumption (sensitivity). Fed deposits of earnings are a line inside total receipts (OMB Table 2.5,
    MTS Table 4 line 805), so the receipts series R already includes them; at FY2026 they are 0.19% of receipts.
    In the main cases they stay a constant share of R (they grow with R). Here the remittance part follows a
    sourced path instead, and the difference is carried through both sides:
        R'_t = R_t + d_t,   d_t = Rem_scn(t) - Rem0 (1+g_R)^(t/12)
        P'_t = P_t - d_t    (outlays unchanged, so the primary deficit falls by the extra revenue)
        D_t+1 = D_t + (I_t + P'_t)/12 ;  q'_t = I_t / R'_t
    The same paradigm-shift test is applied to q'.
 2. Effective-rate catch-up check (validation). Compares r_t of the three cases with the rate implied by repricing
    marketable debt at the current Treasury par yield curve over the average maturity of the debt.
"""
import argparse, csv, datetime as dt, json, math, os
from dataclasses import replace
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from .legacy import fred
from . import sens_data as sd
from .legacy.data import build_history
from .legacy.model import Trend, run, paradigm_shift, ols, first_cross, add_months

CASE_NAMES = ("A", "B", "C")
COLORS = {"A": "#1f2a44", "B": "#2e7d32", "C": "#b03a2e"}

# ---------------------------------------------------------------- main cases (same construction as run.py)
def build_cases(raw, first=2000, years=40):
    H = build_history(raw, first); Y = H["years"]; L = H["last"]
    _, bR, _ = ols(Y, [math.log(H["REC"][y]) for y in Y]); gR = math.exp(bR) - 1
    ry = [y for y in Y if y in H["RATE"]]; _, dr, _ = ols(ry, [H["RATE"][y] for y in ry])
    rc = [y for y in ry if y >= L - 5]; _, drC, _ = ols(rc, [H["RATE"][y] for y in rc])
    _, bS, _ = ols(Y, [H["PRIM"][y] / H["REC"][y] for y in Y])
    base = Trend(D0=H["D0"], r0=H["RATE"][L], R0=H["REC"][L], s0=H["PRIM"][L] / H["REC"][L], gR=gR, bs=bS, dr=dr,
                 start=dt.date(L, 10, 1), months=12 * years)
    cases = {"A": base, "B": replace(base, dr=0.0), "C": replace(base, dr=drC)}
    return H, cases, dict(gR=gR, dr=dr, drC=drC, bS=bS, L=L)

# ---------------------------------------------------------------- recurrence with an added revenue term
def _growth(rows):
    for i, x in enumerate(rows):
        ok = i + 1 < len(rows) and x["q"] > 0 and rows[i + 1]["q"] > 0
        x["gq"] = math.log(rows[i + 1]["q"] / x["q"]) * 12 if ok else None
        x["acc"] = (x["gq"] - rows[i - 1]["gq"]) if (i > 0 and x["gq"] is not None and rows[i - 1]["gq"] is not None) else None
    return rows

def run_delta(t: Trend, delta, feedback=True):
    """Same recurrence as hourglass.model.run with extra revenue d_t (annualized $T/yr) added to R.
    feedback=True: outlays unchanged, so the primary deficit falls by d_t and debt accrues less.
    feedback=False: ratio-only (revenue denominator changes, debt path unchanged). delta=[0]*n reproduces model.run."""
    D, r, R, s = t.D0, t.r0, t.R0, t.s0
    mR = (1 + t.gR) ** (1 / 12); rows = []
    for m in range(t.months):
        d = delta[m]; I = D * r / 100; Rt = R + d; P = s * R - (d if feedback else 0.0)
        rows.append(dict(month=add_months(t.start, m), D=D, I=I, R=Rt, P=P, s=P / Rt, r=r, q=I / Rt * 100))
        D += (I + P) / 12; R *= mR; s += t.bs / 12; r += t.dr / 12
    return _growth(rows)

# ---------------------------------------------------------------- 1. Fed remittances
def piecewise(points, m, gR, last_m):
    """points {m: value} (m = months after the projection start); linear between points; after the last point
    the value grows at g_R (the model's revenue growth)."""
    ks = sorted(points)
    if m >= ks[-1]: return points[ks[-1]] * (1 + gR) ** ((m - ks[-1]) / 12)
    for a, b in zip(ks, ks[1:]):
        if a <= m <= b: return points[a] + (points[b] - points[a]) * (m - a) / (b - a)

SMOOTH_W, SMOOTH_PASSES = 6, 3     # three centered 13-month moving averages

def smooth(d, gR, w=SMOOTH_W, passes=SMOOTH_PASSES):
    """Remove the slope kinks of the fiscal-year interpolation (they create one-month spikes in the second difference of
    ln q, which the paradigm-shift test reads). d is zero before the start; beyond the horizon it is extended at g_R."""
    x = np.array(d, float); pad = w * passes
    ext = x[-1] * (1 + gR) ** (np.arange(1, pad + 1) / 12)
    x = np.concatenate([np.zeros(pad), x, ext]); k = np.ones(2 * w + 1) / (2 * w + 1)
    for _ in range(passes): x = np.convolve(x, k, "same")
    return list(x[pad:-pad])

def remittance_scenarios(H, P, base: Trend):
    """Return {name: dict(path=[$T/yr per month], label, assumption)} and the history table."""
    gR, L, n = P["gR"], P["L"], base.months
    mts = sd.mts_fed_deposits(); omb, omb_est = sd.omb_table_2_5(); cbo = sd.cbo_remittances()
    rem0 = mts[L]                                    # FY2026 actual, MTS Table 4 line 805
    Rb = [base.R0 * (1 + gR) ** (m / 12) for m in range(n)]
    embedded = [rem0 * (1 + gR) ** (m / 12) for m in range(n)]       # what the main cases implicitly carry
    def path(fy_vals):
        pts = {0: rem0}; pts.update({12 * (fy - L): v for fy, v in fy_vals.items() if fy > L})
        return [piecewise(pts, m, gR, max(pts)) for m in range(n)]
    hist_years = [y for y in range(2000, 2023)]
    share = sum(omb[y] / H["REC"][y] for y in hist_years) / len(hist_years)
    upper = [(1 - min(m / 12, 1)) * embedded[m] + min(m / 12, 1) * share * Rb[m] for m in range(n)]
    sc = {
        "CBO": dict(path=path(cbo), label="CBO Feb 2026 baseline path",
                    assumption="Fed remittances follow CBO Table 4-3 for FY2027-FY2036 ($9B, 9, 15, 38, 94, 130, 141, 153, 165, 176B); "
                               "after FY2036 they grow at g_R. Timing and level are CBO's: net profitability returns in 2026, deferred asset "
                               "is paid down through about 2031, then remittances return toward 0.3-0.4% of GDP."),
        "OMB": dict(path=path({fy: v for fy, v in omb.items() if fy > L and fy <= 2031}), label="OMB FY2027 Budget path",
                    assumption="Fed remittances follow OMB Table 2.5 estimates for FY2027-FY2031 ($20.2B, 26.2, 31.3, 36.5, 41.6B); "
                               "after FY2031 they grow at g_R. A lower, slower resumption than CBO's."),
        "UPPER": dict(path=upper, label=f"Upper bound: back to FY2000-FY2022 mean share ({share*100:.2f}% of receipts) within 12 months",
                      assumption=f"Stated assumption, not a projection: remittances return to the FY2000-FY2022 mean share of receipts "
                                 f"({share*100:.2f}%, OMB Table 2.5 / FRED FYFR) in a 12-month linear ramp and stay at that share."),
    }
    for v in sc.values():
        v["delta_lin"] = [a - b for a, b in zip(v["path"], embedded)]
        v["delta"] = smooth(v["delta_lin"], gR)
    hv = {y: (mts[y] if y in mts else omb[y]) for y in range(2000, L + 1) if y in omb}      # MTS actual where available (FY2015+)
    hist = [(y, hv[y], H["REC"][y], hv[y] / H["REC"][y] * 100) for y in sorted(hv)]
    return sc, hist, dict(rem0=rem0, share=share, embedded=embedded, mts=mts, omb=omb, omb_est=omb_est, cbo=cbo)

def summarize(rows, base_rows=None):
    s = paradigm_shift(rows)
    c30, c40 = first_cross(rows, 30), first_cross(rows, 40)
    at = lambda m: rows[m]["q"]
    out = dict(shift=(s["month"], s["q"]) if s else None, c30=c30["month"] if c30 else None, c40=c40["month"] if c40 else None,
               q_2036=at(120), q_2046=at(240), q_end=rows[-1]["q"], D_2036=rows[120]["D"], R_2036=rows[120]["R"], D_2046=rows[240]["D"])
    return out

def months_between(a, b): return (b.year - a.year) * 12 + (b.month - a.month)

def run_remittance_check(H, cases, P):
    sc, hist, aux = remittance_scenarios(H, P, cases["A"])
    n = cases["A"].months
    zero = [0.0] * n
    # integrity: zero delta reproduces the main model exactly
    for k, t in cases.items():
        a, b = run(t), run_delta(t, zero)
        assert all(math.isclose(x["q"], y["q"], rel_tol=1e-12) for x, y in zip(a, b)), "run_delta(0) differs from model.run"
    res = {}
    for k, t in cases.items():
        base_rows = run(t); res[(k, "base")] = (base_rows, summarize(base_rows))
        for name, v in sc.items():
            rows = run_delta(t, v["delta"], feedback=True); res[(k, name)] = (rows, summarize(rows))
        rows = run_delta(t, sc["CBO"]["delta"], feedback=False); res[(k, "CBO-ratio-only")] = (rows, summarize(rows))
        rows = run_delta(t, sc["CBO"]["delta_lin"], feedback=True); res[(k, "CBO-unsmoothed")] = (rows, summarize(rows))
    # fragility sweep: scale the CBO delta (negative = less revenue than the main trend); smoothed
    sweep = {}
    for f in (-0.25, -0.1, 0.0, 0.1, 0.25, 0.5, 1.0, 2.0):
        for k, t in cases.items():
            sweep[(f, k)] = summarize(run_delta(t, [f * d for d in sc["CBO"]["delta"]]))["shift"]
    aux["sweep"] = sweep
    # acceleration margin at the Case C main shift (units: change in annualized g_q per month)
    rb = res[("C", "base")][0]; sh = paradigm_shift(rb); i = rb.index(sh)
    aux["acc_margin_C"] = (sh["month"], sh["acc"], rb[i + 12]["acc"], rb[i + 12]["gq"])
    return sc, hist, aux, res

# ---------------------------------------------------------------- 2. effective-rate catch-up
def catchup_check(H, cases, P, raw):
    L = P["L"]; r0 = H["RATE"][L]
    curve_date, curve = sd.par_curve()
    fd5 = sd.fd5(); M_months = fd5[0][1]; M = M_months / 12
    mkt = sd.monthly_rate("avg_rate_total_marketable.csv")
    fy = [v for d, v in mkt if f"{L-1}-10" <= d[:7] <= f"{L}-09"]
    r_fy_avg = sum(fy) / len(fy); r_now_date, r_now = mkt[-1]
    rows = sd.mspd_rows(); mdate = rows[0]["date"]
    live = [x for x in rows if x["out"] and x["mat"] and not x["cusip"].startswith("Total")]
    D_mkt = next(x["out"] for x in rows if x["class_"] == "Total Marketable") * 1e-6
    dtp = {d: v for d, v in raw["DEBT_TO_PENNY"]}
    D_tot = dtp.get(mdate.isoformat()) * 1e-12
    k = D_mkt / D_tot
    y_star = sd.interp(curve, M)
    r_impl_mkt = y_star
    r_model_now = r0 + k * (r_now - r_fy_avg)
    r_model_impl = r0 + k * (y_star - r_fy_avg)
    # maturity ladder from MSPD Table III (CUSIP level), all marketable securities outstanding
    first_issue = {}
    for x in rows:
        if x["issue"]: first_issue[x["cusip"]] = min(first_issue.get(x["cusip"], x["issue"]), x["issue"])
    sec = []
    for x in live:
        T = (x["mat"] - mdate).days / 365.25
        coupon = x["coupon"] if x["coupon"] is not None else x["yld"]            # bills: rate = yield at issue
        tenor = (x["mat"] - first_issue[x["cusip"]]).days / 365.25
        if x["class_"].startswith("Bills") or x["class_"] in ("Notes", "Bonds"):
            new = sd.interp(curve, tenor)
        elif x["class_"].startswith("Floating"):                               # FRN: index (13-week bill yield) + spread, already floating
            coupon = new = sd.interp(curve, 0.25) + (x["coupon"] or 0.0)
        else:                                                                  # TIPS (real coupon): held, not repriced here
            new = coupon
        sec.append((x["out"], T, coupon, new, x["class_"]))
    W = sum(s[0] for s in sec)
    wam = sum(s[0] * max(s[1], 0) for s in sec) / W * 12
    ladder = []
    for hm in range(0, 12 * 31):
        h = hm / 12
        ladder.append((h, sum(s[0] * (s[3] if s[1] <= h else s[2]) for s in sec) / W))
    l0 = ladder[0][1]
    def lad_at(h): return ladder[min(int(round(h * 12)), len(ladder) - 1)][1]
    # anchor the ladder to the published average rate at the same date (removes TIPS/FRN/bill-discount conventions)
    lad_model = lambda h: r_model_now + k * (lad_at(h) - l0)
    out = dict(r0=r0, curve_date=curve_date, M_months=M_months, M=M, y_star=y_star, r_fy_avg=r_fy_avg, r_now=r_now, r_now_date=r_now_date,
               D_mkt=D_mkt, D_tot=D_tot, k=k, mdate=mdate, r_model_now=r_model_now, r_model_impl=r_model_impl,
               wam_all_marketable_months=wam, ladder0=l0, ladder_M=lad_at(M), ladder_full=ladder[-1][1], ladder=ladder,
               lad_model_M=lad_model(M), lad_model_full=lad_model(30), lad_model=lad_model, cases={})
    dr = {"A": P["dr"], "B": 0.0, "C": P["drC"]}
    cross = next((h for h in [i / 12 for i in range(1, 12 * 30)] if r0 + P["drC"] * h >= lad_model(h)), None)
    out["C_ladder_cross_y"] = cross; out["C_minus_ladder_at_M"] = r0 + P["drC"] * M - lad_model(M)
    for c in CASE_NAMES:
        rM = r0 + dr[c] * M
        hstar = (r_model_impl - r0) / dr[c] if dr[c] > 0 else None
        out["cases"][c] = dict(slope=dr[c], r_M=rM, gap_start=r_model_impl - r0, gap_at_M=rM - r_model_impl, h_star=hstar,
                               date_star=add_months(dt.date(L, 10, 1), int(round(hstar * 12))) if hstar else None)
    return out

# ---------------------------------------------------------------- outputs
fm = lambda d: f"{d:%b %Y}" if d else "none"
def fshift(s): return f"{s[0]:%b %Y} (I/R {s[1]:.1f}%)" if s else "none through 2066"

def charts(out, sc, hist, aux, res, cu, P, H):
    # chart 1: remittance history and scenario paths
    fig, ax = plt.subplots(1, 2, figsize=(14, 5.2), dpi=120)
    yrs = [h[0] for h in hist]; a = ax[0]
    a.bar(yrs, [h[1] * 1000 for h in hist], color="#8a8d93", label="Actual / OMB estimate (FY2026+ est.)", width=.7)
    L = P["L"]
    a.plot([L] + list(range(L + 1, L + 11)), [aux["rem0"] * 1000] + [aux["cbo"][y] * 1000 for y in range(L + 1, L + 11)], color="#b03a2e", marker="o", ms=3, label="CBO Feb 2026 (Table 4-3)")
    a.plot([L] + [y for y in range(L + 1, 2032)], [aux["rem0"] * 1000] + [aux["omb"][y] * 1000 for y in range(L + 1, 2032)], color="#2e7d32", marker="s", ms=3, label="OMB FY2027 Budget (Table 2.5)")
    a.axhline(0, color="#444", lw=.6); a.set_ylabel("Fed deposits of earnings, $B per fiscal year"); a.grid(alpha=.3); a.legend(fontsize=8)
    a.set_title("Fed remittances to Treasury (inside total receipts)")
    a = ax[1]
    for c in CASE_NAMES:
        rows, _ = res[(c, "base")]; cut = rows[:12 * 20]
        a.plot([x["month"] for x in cut], [x["q"] for x in cut], color=COLORS[c], lw=1.8, label=f"Case {c} (main)")
        rows2, s2 = res[(c, "CBO")]; cut = rows2[:12 * 20]
        a.plot([x["month"] for x in cut], [x["q"] for x in cut], color=COLORS[c], lw=1.4, ls="--", label=f"Case {c} + CBO remittance path")
        for rr, ls in ((res[(c, "base")], "-"), (res[(c, "CBO")], "--")):
            if rr[1]["shift"] and rr[1]["shift"][0].year <= 2046:
                a.plot([rr[1]["shift"][0]], [rr[1]["shift"][1]], marker="o", color=COLORS[c], ms=6, mfc="white" if ls == "--" else COLORS[c])
    for lv in (25, 30, 40): a.axhline(lv, ls=":", lw=1, color="#777")
    a.set_ylim(0, 100); a.set_ylabel("Interest / revenue, %"); a.grid(alpha=.3); a.legend(fontsize=7.5, loc="upper left")
    a.set_title("Sensitivity: I/R with CBO remittance path (circles = paradigm-shift point)")
    fig.tight_layout(); f1 = os.path.join(out, "chart_remittance_sensitivity.png"); fig.savefig(f1); plt.close(fig)
    # chart 2: rate catch-up
    fig, a = plt.subplots(figsize=(11, 6), dpi=120)
    hs = [i / 12 for i in range(0, 12 * 12)]
    for c in CASE_NAMES:
        s = cu["cases"][c]["slope"]; a.plot(hs, [cu["r0"] + s * h for h in hs], color=COLORS[c], lw=1.8, label=f"Case {c}: r0 {s:+.3f} pp/yr")
    a.plot(hs, [cu["lad_model"](h) for h in hs], color="#555", lw=2, ls="-.", label="Rolling marketable debt at 3 Dec 2026 par yields (maturity ladder, model basis)")
    a.axhline(cu["r_model_impl"], color="#e08a00", lw=1.5, ls="--", label=f"Implied at average maturity ({cu['M_months']} mo): {cu['r_model_impl']:.2f}%")
    a.axvline(cu["M"], color="#999", lw=1, ls=":"); a.text(cu["M"] + .05, cu["r0"] - .25, f"average maturity {cu['M']:.2f} y", fontsize=8, color="#555")
    a.scatter([0], [cu["r0"]], color="k", zorder=5); a.set_xlabel("Years after 1 Oct 2026"); a.set_ylabel("Effective rate on total debt, %")
    a.grid(alpha=.3); a.legend(fontsize=8, loc="upper left"); a.set_title("Effective-rate catch-up check (model basis: interest / total public debt)")
    fig.tight_layout(); f2 = os.path.join(out, "chart_rate_catchup.png"); fig.savefig(f2); plt.close(fig)
    return f1, f2

def write_outputs(out, sc, hist, aux, res, cu, P, H, raw):
    os.makedirs(out, exist_ok=True)
    f1, f2 = charts(out, sc, hist, aux, res, cu, P, H)
    L = P["L"]
    # csv: remittance table
    with open(os.path.join(out, "remittance_sensitivity.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["case", "scenario", "shift_month", "shift_IR_pct", "shift_delta_months_vs_main", "first_IR_ge_30", "first_IR_ge_40", "IR_2036_pct", "IR_2046_pct", "IR_2066_pct", "debt_2036_T", "debt_2046_T"])
        for (c, name), (rows, s) in res.items():
            b = res[(c, "base")][1]["shift"]
            dm = months_between(b[0], s["shift"][0]) if (b and s["shift"]) else ""
            w.writerow([c, name, s["shift"][0] if s["shift"] else "none", f"{s['shift'][1]:.2f}" if s["shift"] else "", dm,
                        s["c30"] or "none", s["c40"] or "none", f"{s['q_2036']:.2f}", f"{s['q_2046']:.2f}", f"{s['q_end']:.2f}", f"{s['D_2036']:.3f}", f"{s['D_2046']:.3f}"])
    with open(os.path.join(out, "rate_catchup.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["years_from_2026-10-01", "case_A_pct", "case_B_pct", "case_C_pct", "ladder_model_basis_pct", "implied_at_avg_maturity_pct"])
        for i in range(0, 12 * 12 + 1, 6):
            h = i / 12; w.writerow([f"{h:.1f}"] + [f"{cu['r0'] + cu['cases'][c]['slope'] * h:.3f}" for c in CASE_NAMES] + [f"{cu['lad_model'](h):.3f}", f"{cu['r_model_impl']:.3f}"])
    # markdown
    comps = sd.mts_receipt_components(L)
    comp_sum = sum(v[1] for k_, v in comps.items() if k_ in ("120", "130", "286", "314", "350", "405", "820"))
    md = [f"# Hourglass sensitivity and validation checks, {dt.date.today():%d %B %Y}", "",
          "Sensitivity and validation only. Cases A, B, C, their equal weighting and the paradigm-shift test are unchanged; "
          "nothing below enters a headline case. Not a Treasury, Federal Reserve, or CBO product. Not financial, investment, budget, or policy advice.", "",
          "## Method note: the revenue series includes Fed remittances", "",
          f"Receipts R (FRED FYFR, and MTS total receipts for the newest fiscal year) are total federal receipts. Fed deposits of earnings are a component: "
          f"OMB Historical Table 2.5 lists them under Miscellaneous Receipts, and MTS Table 4 line 805 sits inside Total Receipts. "
          f"Check on FY{L} (MTS Table 4): the seven receipt categories sum to ${comp_sum:.4f} T against Total Receipts ${comps['830'][1]:.4f} T; "
          f"the Fed line is ${aux['rem0']*1000:.2f} B, {aux['rem0']/H['REC'][L]*100:.2f}% of receipts. "
          f"The FY2000-FY{L} receipts trend therefore contains the high-remittance years (FY2010-FY2022, ${min(aux['omb'][y] for y in range(2010,2023))*1000:.0f}-${max(aux['omb'][y] for y in range(2010,2023))*1000:.0f} B a year) "
          f"and the near-zero years since FY2023. In the main cases the Fed line stays inside R and grows with R (about {aux['rem0']*1000:.1f} B in FY{L}).", "",
          "## 1. Fed remittance resumption (sensitivity)", "",
          "Recurrence (monthly, per case): R' = R + d, P' = P - d, D+1 = D + (I + P')/12, q' = I/R'. d = scenario remittances minus the share already carried inside R. "
          "Annualized (trailing-12-month) flow at month m after 1 Oct 2026; FY values are placed at fiscal-year ends (month 12k = FY2026+k) and interpolated linearly, "
          f"then d is smoothed with {SMOOTH_PASSES} centered {2*SMOOTH_W+1}-month moving averages. Reason: the paradigm-shift test reads the second difference of ln q, and the slope kinks of a "
          "linear interpolation put one-month spikes in it; the unsmoothed result is shown in the last column. Outlays unchanged.", ""]
    for name, v in sc.items(): md.append(f"- **{name}** ({v['label']}): {v['assumption']}")
    md += ["", "### Paradigm-shift point (first month from which g_q > 0 and a > 0 through the 40-year horizon)", "",
           "| Case | Main case | + CBO path | + OMB path | + Upper bound | + CBO, ratio only (no debt effect) | + CBO, unsmoothed linear path |", "| --- | --- | --- | --- | --- | --- | --- |"]
    for c in CASE_NAMES:
        cells = []
        b = res[(c, "base")][1]["shift"]
        for name in ("base", "CBO", "OMB", "UPPER", "CBO-ratio-only", "CBO-unsmoothed"):
            s = res[(c, name)][1]["shift"]
            t = fshift(s)
            if name != "base" and b and s: t += f", {months_between(b[0], s[0]):+d} mo"
            cells.append(t)
        md.append(f"| {c} | " + " | ".join(cells) + " |")
    am = aux["acc_margin_C"]
    md += ["", f"Fragility note. In Case C the test margin at the main-case shift ({am[0]:%b %Y}) is a(t) = {am[1]:.1e} per month (annualized g_q changes by that much each month; "
                f"12 months later a = {am[2]:.1e}, g_q = {am[3]*100:.2f}%/yr). A small revenue change therefore moves the shift month by several months. "
                "CBO remittance increments by fiscal year ($B): " + ", ".join(f"FY{y} {aux['cbo'][y]*1000-aux['cbo'][y-1]*1000:+.0f}" for y in range(2027, 2037)) +
                f". Case C + CBO: shift {fshift(res[('C','CBO')][1]['shift'])}; the 40% reference line is first crossed {fm(res[('C','CBO')][1]['c40'])} versus {fm(res[('C','base')][1]['c40'])} without it. "
                "Scaling the CBO remittance delta (negative = less revenue than the main trend, smoothed):", "",
           "| Scale of CBO delta | Case A | Case B | Case C |", "| --- | --- | --- | --- |"]
    for f in (-0.25, -0.1, 0.0, 0.1, 0.25, 0.5, 1.0, 2.0):
        md.append(f"| {f:+.2f} | " + " | ".join(fshift(aux["sweep"][(f, c)]) for c in CASE_NAMES) + " |")
    md += ["", "### Reference rows (I/R, %, and first month at the 30% / 40% reference lines)", "",
           "| Case | Scenario | I/R Oct 2036 | I/R Oct 2046 | I/R Oct 2066 | First >= 30% | First >= 40% | Debt Oct 2036 $T |", "| --- | --- | --- | --- | --- | --- | --- | --- |"]
    for c in CASE_NAMES:
        for name in ("base", "CBO", "OMB", "UPPER", "CBO-ratio-only", "CBO-unsmoothed"):
            s = res[(c, name)][1]
            md.append(f"| {c} | {name} | {s['q_2036']:.1f} | {s['q_2046']:.1f} | {s['q_end']:.1f} | {fm(s['c30'])} | {fm(s['c40'])} | {s['D_2036']:.2f} |")
    md += ["", "### Fed deposits of earnings, history ($B; OMB Table 2.5 to FY2014, MTS Table 4 line 805 from FY2015) and share of receipts", "", "| FY | Fed deposits $B | Receipts $T | Share % |", "| --- | --- | --- | --- |"]
    for y, v, r, sh in hist: md.append(f"| {y} | {v*1000:.1f} | {r:.3f} | {sh:.2f} |")
    md += ["", f"FY2015-FY{L} cross-check against MTS Table 4 line 805 ($B): " + ", ".join(f"{y}: {v*1000:.1f}" for y, v in sorted(aux['mts'].items())) + ".", "",
           f"![Remittance sensitivity]({os.path.basename(f1)})", "",
           "## 2. Effective-rate catch-up check (validation)", "",
           "Question: is the model's effective rate (interest / total public debt, 3.50% for FY2026) still below the rate that repricing the debt at today's yields implies, and by how much.", "",
           "| Input | Value | Source |", "| --- | --- | --- |",
           f"| Average length of marketable debt (privately held) | {cu['M_months']} months ({cu['M']:.2f} y) | Treasury Bulletin Dec 2026, Table FD-5, Sep 2026 |",
           f"| Par yield at that maturity (interpolated 5Y/7Y) | {cu['y_star']:.3f}% | Treasury daily par yield curve, {cu['curve_date']:%d %b %Y} |",
           f"| Avg rate on marketable debt, FY{L} mean of month-ends / latest ({cu['r_now_date']}) | {cu['r_fy_avg']:.3f}% / {cu['r_now']:.3f}% | Fiscal Data, Average Interest Rates |",
           f"| Marketable debt outstanding {cu['mdate']} / total public debt | ${cu['D_mkt']:.3f} T / ${cu['D_tot']:.3f} T (share k = {cu['k']:.3f}) | MSPD Table III; Debt to the Penny |",
           f"| Model effective rate r0, FY{L} | {cu['r0']:.3f}% | model (net interest / average of fiscal-year-end debt) |", "",
           "Conversion to the model's basis (total debt): implied rate = r0 + k x (par yield at average maturity - FY mean marketable average rate). Only marketable debt reprices; "
           "intragovernmental and nonmarketable debt are held at their current rate.", "",
           f"- Rate implied by rolling the debt at current yields (model basis): **{cu['r_model_impl']:.2f}%**, which is {cu['r_model_impl']-cu['r0']:+.2f} pp versus r0 {cu['r0']:.2f}%.",
           f"- Model-basis rate at the latest published average rate ({cu['r_now_date']}): {cu['r_model_now']:.2f}% ({cu['r_model_now']-cu['r0']:+.2f} pp versus r0 from stock turnover already under way); remaining gap to implied {cu['r_model_impl']-cu['r_model_now']:+.2f} pp.",
           f"- Cross-check, maturity ladder (MSPD Table III, {len(sd.mspd_rows())} lines, nominal notes, bonds and bills repriced at the par yield for their original term; TIPS held, FRNs at 13-week yield + spread): "
           f"marketable average {cu['ladder0']:.2f}% now -> {cu['ladder_M']:.2f}% after {cu['M']:.2f} y and {cu['ladder_full']:.2f}% after full turnover; model basis {cu['lad_model_M']:.2f}% at {cu['M']:.2f} y. "
           f"Outstanding-weighted remaining maturity of all marketable debt from the same file: {cu['wam_all_marketable_months']:.0f} months (includes Fed-held; FD-5's {cu['M_months']} is privately held only).", "",
           f"- Case C versus the ladder path: Case C is at or above it from {cu['C_ladder_cross_y']:.1f} y after 1 Oct 2026; at {cu['M']:.2f} y, Case C minus ladder = {cu['C_minus_ladder_at_M']:+.2f} pp.", "",
           "| Case | Slope pp/yr | Rate at average maturity | Versus implied | Years until it reaches implied | Date |", "| --- | --- | --- | --- | --- | --- |"]
    for c in CASE_NAMES:
        z = cu["cases"][c]
        md.append(f"| {c} | {z['slope']:+.3f} | {z['r_M']:.2f}% | {z['gap_at_M']:+.2f} pp | " + (f"{z['h_star']:.1f}" if z['h_star'] else "never (slope <= 0)") + f" | {fm(z['date_star'])} |")
    md += ["", f"![Rate catch-up]({os.path.basename(f2)})", "",
           "## Sources", "",
           "- Fed deposits, history: OMB Historical Table 2.5 (FY2027 Budget) https://www.whitehouse.gov/omb/information-resources/budget/historical-tables/ (file data/sensitivity/omb_hist02z5_fy2027.xlsx); MTS Table 4 line 805 https://fiscaldata.treasury.gov/datasets/monthly-treasury-statement/receipts-of-the-u-s-government",
           "- Fed deferred asset / remittances context: H.4.1 'Earnings Remittances Due to the U.S. Treasury' https://fred.stlouisfed.org/series/RESPPLLOPNWW",
           "- CBO projection: The Budget and Economic Outlook: 2026 to 2036 (Feb 2026), Table 4-3 and text on remittances https://www.cbo.gov/publication/62105 (values transcribed to data/sensitivity/cbo_fed_remittances_2026-02.csv; cbo.gov refuses scripted downloads, so the figures were read from a text copy of Chapter 4 and should be re-checked against the CBO page)",
           "- OMB projection: OMB Historical Table 2.5 estimates, FY2026-FY2031 (same file)",
           "- Average length of marketable debt: Treasury Bulletin Table FD-5 https://fiscaldata.treasury.gov/static-data/published-reports/treasury_bulletin/Treasury_Bulletin_2026_12.pdf",
           "- Par yield curve: https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve",
           "- Average interest rates: https://fiscaldata.treasury.gov/datasets/average-interest-rates-treasury-securities/",
           "- Maturity ladder: https://fiscaldata.treasury.gov/datasets/monthly-statement-public-debt/ (Table III, marketable)",
           "- Debt to the Penny: https://fiscaldata.treasury.gov/datasets/debt-to-the-penny/", ""]
    open(os.path.join(out, "sensitivity_report.md"), "w").write("\n".join(md))
    summ = dict(run_date=dt.date.today().isoformat(),
                remittance={f"{c}|{n}": dict(shift=(s['shift'][0].isoformat(), s['shift'][1]) if s['shift'] else None, IR_2036=s['q_2036'], IR_2046=s['q_2046'])
                            for (c, n), (_, s) in res.items()},
                catchup={k_: (v.isoformat() if hasattr(v, "isoformat") else v) for k_, v in cu.items() if k_ not in ("ladder", "lad_model", "cases")} | {"cases": {c: {k_: (v.isoformat() if hasattr(v, "isoformat") else v) for k_, v in z.items()} for c, z in cu["cases"].items()}})
    json.dump(summ, open(os.path.join(out, "sensitivity_summary.json"), "w"), indent=2, default=str)
    return summ

def main(argv=None):
    ap = argparse.ArgumentParser(description="Hourglass sensitivity/validation checks")
    ap.add_argument("--out", default="outputs/sensitivity"); ap.add_argument("--refresh", action="store_true", help="re-download cached public inputs")
    a = ap.parse_args(argv)
    if a.refresh: print("refreshed MSPD month-end", sd.refresh())
    raw = fred.fetch_all(); H, cases, P = build_cases(raw)
    sc, hist, aux, res = run_remittance_check(H, cases, P)
    cu = catchup_check(H, cases, P, raw)
    summ = write_outputs(a.out, sc, hist, aux, res, cu, P, H, raw)
    print(open(os.path.join(a.out, "sensitivity_report.md")).read())

if __name__ == "__main__":
    main()
