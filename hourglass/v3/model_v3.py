"""Predictive Hourglass Model v3: inflation-aware rollover model. Run: python -m hourglass.v3.model_v3 -> outputs/v3_cache/results.json
Receipts = real growth x CPI; effective rate = rollover of marketable debt to a market rate (real rate + inflation);
mandatory outlays COLA-indexed; Monte Carlo ~4,000 paths; break month per the three-part definition (a)(b)(c)."""
import os, json, math, warnings, datetime as dt, csv, collections
warnings.filterwarnings("ignore")
import numpy as np, openpyxl
from scipy.interpolate import PchipInterpolator
from scipy.optimize import brentq
from ..paths import DATA, V3OUT
from . import data_v2 as V
from .data_v2 import H, YEARS, RATE, DEBT
from .ladder import ladder
RNG = np.random.default_rng(20261207)
YEND, HZ, N = 2060, 2050, 4000
ft = lambda y: y + 0.75
TM = np.round(np.arange(ft(2000), ft(YEND) + 1e-9, 1 / 12), 6); P0 = int(np.argmin(abs(TM - ft(2026))))
def mlabel(t):
    y = math.floor(t + 1e-9); m = int(round((t - y) * 12)); y, m = (y - 1, 12) if m == 0 else (y, m)
    return dt.date(y, m, 1).strftime("%b %Y")
# ---------- extra data ----------
SX = {int(r["FY"]): r for r in csv.DictReader(open(DATA + "/receipts_cpi_m2_fy2000_2026.csv"))}
PI = np.array([float(SX[y]["CPI-U_FY_growth_%"]) / 100 for y in YEARS])             # CPI-U FY-average growth (FRED CPIAUCSL)
GREAL = np.array([float(SX[y]["real_growth_%"]) / 100 for y in YEARS])              # real receipts growth
CPIX = np.cumprod(1 + PI)                                                          # price index, FY2000 growth-based
gs = collections.defaultdict(list)
for r in csv.DictReader(open(DATA + "/GS10.csv")):
    if r["GS10"] not in ("", "."):
        y, m = int(r["observation_date"][:4]), int(r["observation_date"][5:7]); gs[y + (m >= 10)].append(float(r["GS10"]))
GS10 = np.array([np.mean(gs[y]) for y in YEARS]); GS10_LATEST = 4.97                 # FRED GS10, Nov 2026
GS10_SEP = {2010: 2.65, 2015: 2.17, 2019: 1.63}                                    # placeholder, overwritten below
for r in csv.DictReader(open(DATA + "/GS10.csv")):
    d = r["observation_date"]
    if d[5:7] == "09" and int(d[:4]) in GS10_SEP: GS10_SEP[int(d[:4])] = float(r["GS10"])
RHO = GS10 - PI * 100                                                              # real 10y yield, pp
# Dpub (OMB Table 7.1, $T) and FY2026 from Debt to the Penny history file
DPUB = {}
for r in openpyxl.load_workbook(DATA + "/omb_hist07z1_fy2027.xlsx", data_only=True).active.iter_rows(values_only=True):
    if r[0] and str(r[0]).isdigit() and 1999 <= int(r[0]) <= 2025: DPUB[int(r[0])] = r[3] / 1e6
DPUB[2026] = 32.425012546390 ; IG26 = 7.746812554949
WAM = {2010: 59, 2015: 70, 2019: 70, 2026: 71}      # Treasury Quarterly Release: avg maturity of marketable debt (months); Sep values, 2026 = Jun 2026
BILLS26, BILL_MAT = 0.234, 0.25                      # bills share of marketable debt (MSPD 30 Nov 2026); avg bill maturity ~3 months (assumption)
PHI = 0.6                                            # COLA-indexed share of mandatory outlays (assumption)
GAS_INT26 = 0.292; S_GAS = 0.10
M_FIT = H["M"].copy(); M_FIT[20:22] = H["M"][19] * (H["M"][22] / H["M"][19]) ** (np.array([1, 2]) / 3)
def rep_share(wam_m, b=BILLS26):
    w = wam_m / 12; wnb = (w - b * BILL_MAT) / (1 - b); return b + (1 - b) / wnb
def trend(y, T):
    k = YEARS <= T; return float(np.polyfit(YEARS[k], np.log(y[k]), 1)[0])
def calib(T, s=None, gM_override=None, rho_star=None, kappa_mode="T"):
    k = YEARS <= T; i = T - 2000; kk = np.arange(1, i + 1)                         # growth years 2001..T
    Dp_prev = DPUB[T - 1]; rm = lambda y: RATE[y]
    kappa = H["NI"][i] / (0.5 * (rm(T - 1) + rm(T)) / 100 * Dp_prev)
    c = dict(T=T, kappa=kappa, rmT=rm(T), rmT1=rm(T - 1), DpT=DPUB[T], piT=PI[i], R=H["R"][i], Mv=H["M"][i], Dv=H["DISC"][i],
             s=s if s is not None else rep_share(WAM[T] if T in WAM else 70),
             gM=gM_override if gM_override is not None else math.exp(trend(M_FIT / CPIX, T)) - 1,
             gD=math.exp(trend(H["DISC"] / CPIX, T)) - 1, rhoT=(GS10_LATEST if T == 2026 else GS10_SEP[T]) - PI[i] * 100,
             pi_hist=PI[kk], g_hist=np.log1p(GREAL[kk]), rho_hist=RHO[kk], pi_prev=PI[i - 1], pi_prev2=PI[i - 2],
             IG=IG26 if T == 2026 else None, rgT=GAS_INT26 / IG26 * 100, defT=H["NI"][i] + H["M"][i] + H["DISC"][i] - H["R"][i], T_idx=i)
    c["g_real_trend"] = math.exp(np.mean(c["g_hist"])) - 1; c["rho_mean"] = float(np.mean(c["rho_hist"])) if rho_star is None else rho_star
    c["pi_mean"] = float(np.mean(c["pi_hist"])); return c
def draw_params(c, n, rng, fixed=False):
    pi_h, g_h, r_h = c["pi_hist"], c["g_hist"], c["rho_hist"]; m = len(pi_h)
    if fixed: return (np.full(n, c["pi_mean"]), np.full(n, c["g_real_trend"]), np.full(n, c["rho_mean"]), np.full(n, c["gM"]), np.full(n, c["gD"]))
    L = rng.choice([8, 10, 12], n); L = np.minimum(L, m); a = (rng.random(n) * (m - L + 1)).astype(int)
    mean = lambda v: np.array([v[x:x + l].mean() for x, l in zip(a, L)])
    pw, gw, rw = mean(pi_h), mean(g_h), mean(r_h)
    pw = pw + rng.normal(0, .25 * pi_h.std() / math.sqrt(10), n); gw = gw + rng.normal(0, .25 * g_h.std() / math.sqrt(10), n)
    rw = rw + rng.normal(0, .25 * r_h.std() / math.sqrt(10), n)
    if c["rho_mean"] != float(np.mean(r_h)): rw = rw - np.mean(r_h) + c["rho_mean"]
    gM = c["gM"] + rng.normal(0, .005, n); gD = c["gD"] + rng.normal(0, .005, n)
    return np.clip(pw, -.01, .12), np.expm1(gw), rw, gM, gD
def simulate(c, n, rng, fixed=False, ig_growth=0.0):
    T, i = c["T"], c["T_idx"]; nY = YEND - 2000 + 1
    pis, gR, rho, gM, gD = draw_params(c, n, rng, fixed)
    A = {k: np.zeros((n, nY)) for k in ("R", "NI", "M", "DI", "Dp", "GAS", "rm", "r", "g", "pi")}
    for k, a in (("R", H["R"]), ("NI", H["NI"]), ("M", H["M"]), ("DI", H["DISC"])): A[k][:, :i + 1] = a[:i + 1]
    dpub_h = np.array([DPUB[y] for y in range(2000, T + 1)]); A["Dp"][:, :i + 1] = dpub_h
    A["rm"][:, i - 1], A["rm"][:, i] = c["rmT1"], c["rmT"]
    dpp = np.array([DPUB[y - 1] for y in range(2000, T + 1)]); A["r"][:, :i + 1] = H["NI"][:i + 1] / dpp * 100
    g_nom = np.r_[H["R"][1:i + 1] / H["R"][:i] - 1, ][:]; A["g"][:, 1:i + 1] = g_nom * 100; A["g"][:, 0] = 1.6
    pi_t = np.full(n, c["piT"]); pi1, pi2 = np.full(n, c["pi_prev"]), np.full(n, c["pi_prev2"])
    rm1, rm0 = np.full(n, c["rmT1"]), np.full(n, c["rmT"]); rg = np.full(n, c["rgT"]); deficit = np.full(n, c["defT"])
    IG = np.full(n, IG26 if T == 2026 else 0.0); s = c["s"]
    A["GAS"][:, :i + 1] = (H["GROSS"] - H["NI"])[:i + 1]; A["pi"][:, :i + 1] = PI[:i + 1] * 100; sh = np.zeros((n, nY)); sh[:] = np.nan
    for t in range(T + 1, YEND + 1):
        j = t - 2000; h = t - T
        pi_t = pis + (c["piT"] - pis) * 0.6 ** h if False else pis + (c["piT"] - pis) * 0.6 ** h
        pi_prev = A["pi"][:, j - 1] / 100; pibar = (pi_t + pi_prev + A["pi"][:, j - 2] / 100) / 3 if j >= 2 else pi_t
        rho_t = rho + (c["rhoT"] - rho) * 0.8 ** h; m_t = rho_t + pibar * 100                      # market rate, %
        R = A["R"][:, j - 1] * (1 + pi_t) * (1 + gR)
        M = A["M"][:, j - 1] * (1 + gM) * (1 + PHI * pi_t + (1 - PHI) * pibar)
        DI = A["DI"][:, j - 1] * (1 + gD) * (1 + pi_t)
        Dp0 = A["Dp"][:, j - 1]; nb = np.clip(deficit / Dp0, 0, 0.6)
        rm_new = ((1 - s) * rm0 + (s + nb) * m_t) / (1 + nb)
        NI = c["kappa"] * 0.5 * (rm0 + rm_new) / 100 * Dp0
        deficit = NI + M + DI - R; Dp = np.clip(Dp0 + deficit, 0.1, 1e4)
        rg = (1 - S_GAS) * rg + S_GAS * m_t; GAS = rg / 100 * IG
        A["R"][:, j], A["NI"][:, j], A["M"][:, j], A["DI"][:, j], A["Dp"][:, j] = R, NI, M, DI, Dp
        A["GAS"][:, j], A["rm"][:, j], A["pi"][:, j] = GAS, rm_new, pi_t * 100
        A["r"][:, j] = NI / Dp0 * 100; A["g"][:, j] = (R / A["R"][:, j - 1] - 1) * 100; rm0 = rm_new
    A["IR"] = A["NI"] / A["R"] * 100; A["IRg"] = (A["NI"] + A["GAS"]) / A["R"] * 100; A["IG"] = IG26
    A["def"] = (A["NI"] + A["M"] + A["DI"] - A["R"]); A["prim"] = A["M"] + A["DI"] - A["R"]
    A["_p"] = dict(pi_star=pis * 100, g_real=gR * 100, rho_star=rho, gM=gM * 100, gD=gD * 100)
    return A
def monthly(A):
    xa = ft(np.arange(2000, 2000 + A["R"].shape[1])); P = lambda v: PchipInterpolator(xa, v, axis=1)
    fa, fb, fR, fN = P(A["NI"] + A["M"] - A["R"]), P(A["r"] - A["g"]), P(A["R"]), P(A["NI"])
    return dict(a=fa(TM), b=fb(TM), IR=fN(TM) / fR(TM) * 100, fa=fa, fb=fb, fR=fR, fN=fN)
def breaks(Mo, hz=HZ):
    ir = Mo["IR"]; idx = np.arange(P0, int(np.argmin(abs(TM - ft(hz)))) + 1)
    d1 = ir[:, idx + 12] - ir[:, idx]; d2 = ir[:, idx + 12] - 2 * ir[:, idx] + ir[:, idx - 12]
    ok = (Mo["a"][:, idx] > 0) & (Mo["b"][:, idx] > 0) & (d1 > 0) & (d2 > 0)
    suf = np.flip(np.logical_and.accumulate(np.flip(ok, 1), 1), 1); first = np.where(suf.any(1), suf.argmax(1), -1)
    return np.where(first >= 0, TM[idx][np.maximum(first, 0)], np.nan), ok, idx
def refine(Mo, tb):
    if np.isnan(tb) or tb <= TM[P0]: return tb, None
    t0 = tb - 1 / 12
    for nm, f in (("(a) NI+M-R", lambda t: float(Mo["fa"](t)[0])), ("(b) r-g", lambda t: float(Mo["fb"](t)[0])),
                  ("(c) dI/R", lambda t: float(Mo["fN"](t + 1)[0] / Mo["fR"](t + 1)[0] - Mo["fN"](t)[0] / Mo["fR"](t)[0])),
                  ("(c) d2I/R", lambda t: float(Mo["fN"](t + 1)[0] / Mo["fR"](t + 1)[0] - 2 * Mo["fN"](t)[0] / Mo["fR"](t)[0] + Mo["fN"](t - 1)[0] / Mo["fR"](t - 1)[0]))):
        if f(t0) <= 0 < f(tb): return brentq(f, t0, tb), nm
    return tb, "edge"
def ref_first(ir, lv):
    seg = ir[P0:]; k = int(np.argmax(seg >= lv)); return float(TM[P0:][k]) if seg[k] >= lv else None
def paradigm(ir):
    lq = np.log(np.maximum(ir, 1e-6)); idx = np.arange(P0, len(TM) - 12)
    gq = lq[idx + 12] - lq[idx]; ac = gq - (lq[idx] - lq[idx - 12]); ok = (gq > 0) & (ac > 0)
    suf = np.flip(np.logical_and.accumulate(np.flip(ok))); return float(TM[idx][suf.argmax()]) if suf.any() else None
def wq(x, q):
    x = np.where(np.isnan(x), np.inf, x); return float(np.sort(x)[min(int(np.ceil(q * len(x))) - 1, len(x) - 1)])
def summarize(A, label=""):
    Mo = monthly(A); tb, ok, idx = breaks(Mo); tb60, _, _ = breaks(Mo, 2059); out = dict(label=label, n=len(tb))
    out.update(q10=wq(tb, .1), q50=wq(tb, .5), q90=wq(tb, .9), p_nobreak=float(np.isnan(tb).mean()), p_nobreak_2059=float(np.isnan(tb60).mean()),
               q50_2059=wq(tb60, .5))
    for Y in (2030, 2035, 2045): out[f"p_by_{Y}"] = float((tb <= Y + 1 + 1e-6).mean())
    cond = {k: float(np.mean(v)) for k, v in dict(a_all=(Mo["a"][:, idx] > 0).all(1), b_ever=(Mo["b"][:, idx] > 0).any(1)).items()}
    out["cond"] = cond; return out, Mo, tb
def pct(A, key, y, qs=(.1, .25, .5, .75, .9)): return [float(np.quantile(A[key][:, y - 2000], q)) for q in qs]
if __name__ == "__main__":
    c = calib(2026); res = dict(run="2026-12-07", calib={k: (float(v) if np.isscalar(v) else None) for k, v in c.items() if k not in ("pi_hist", "g_hist", "rho_hist")})
    s_wam = c["s"]; res["repricing"] = dict(s=s_wam, wam_months=71, bills_share=BILLS26, n90_model=math.log(.1) / math.log(1 - s_wam),
                                           s_plain_1_over_wam=1 / (71 / 12))
    L = ladder(); res["ladder"] = dict(total=L["total"], within_1y=L["cum"][1], within_5y=L["cum"][5], within_10y=L["cum"][10],
                                      n90=next((n for n in range(1, 41) if L["cum"][n] >= .9), None), cum={n: L["cum"][n] for n in (1, 2, 3, 5, 10, 20, 30)})
    # base MC
    A = simulate(c, N, RNG); base, Mo, tb = summarize(A, "base"); res["base"] = base
    res["fan"] = {str(y): pct(A, "IR", y) for y in (2026, 2030, 2035, 2045, 2050, 2060)}
    res["fan_gross"] = {str(y): pct(A, "IRg", y) for y in (2030, 2035, 2045, 2050)}
    for k in ("r", "g", "pi"): res["fan_" + k] = {str(y): pct(A, k, y) for y in (2030, 2035, 2045)}
    dr = A["def"] / A["R"] * 100; res["deficit_over_receipts"] = {str(y): pct({"x": dr}, "x", y) for y in (2026, 2030, 2035, 2045)}
    pr = A["prim"] / A["R"] * 100; res["primary_over_receipts"] = {str(y): pct({"x": pr}, "x", y) for y in (2030, 2035, 2045)}
    sh = A["NI"] / np.where(A["def"] > 0, A["def"], np.nan) * 100; res["interest_share_of_deficit"] = {str(y): [float(np.nanquantile(sh[:, y - 2000], q)) for q in (.1, .5, .9)] for y in (2026, 2030, 2035, 2045)}
    res["debt_pub"] = {str(y): pct(A, "Dp", y) for y in (2030, 2035, 2045)}
    res["rm_path"] = {str(y): float(np.median(A["rm"][:, y - 2000])) for y in range(2026, 2036)}
    # central (fixed-mean) path
    Ac = simulate(c, 1, RNG, fixed=True); cs, Mc, tbc = summarize(Ac, "central"); trc, bnd = refine(Mc, float(tbc[0]))
    res["central"] = dict(break_t=None if np.isnan(tbc[0]) else trc, binding=bnd, IR={str(y): float(Ac["IR"][0, y - 2000]) for y in (2030, 2035, 2045)},
                          refs={f"I/R {lv}%": ref_first(Mc["IR"][0], lv) for lv in (25, 30, 40)}, paradigm=paradigm(Mc["IR"][0]),
                          r_minus_g={str(y): float(Ac["r"][0, y - 2000] - Ac["g"][0, y - 2000]) for y in (2026, 2028, 2030, 2035, 2045)},
                          first_b=float(TM[P0:][np.argmax(Mc["b"][0][P0:] > 0)]) if (Mc["b"][0][P0:] > 0).any() else None)
    res["ref_dist"] = {f"I/R {lv}%": dict(p_by_2035=float(np.mean([(ref_first(Mo["IR"][j], lv) or 1e9) <= 2036 for j in range(0, N, 8)])),
                                          med=wq(np.array([(ref_first(Mo["IR"][j], lv) or np.nan) for j in range(0, N, 8)]), .5)) for lv in (25, 30, 40)}
    # break by draw parameters (what drives it)
    drv = {}
    for k, v in A["_p"].items():
        if k in ("gD",): continue
        lo, hi = np.quantile(v, [1 / 3, 2 / 3]); grp = {"low third": v <= lo, "middle third": (v > lo) & (v <= hi), "high third": v > hi}
        drv[k] = {g: dict(p_break_by_2050=float(np.mean(~np.isnan(tb[m]))), median_param=float(np.median(v[m])), I_R_2035=float(np.median(A["IR"][m, 35])),
                          I_R_2045=float(np.median(A["IR"][m, 45]))) for g, m in grp.items()}
    res["drivers"] = drv
    # sensitivities
    sens = {}
    for nm, kw in (("S1 mandatory real growth = receipts real growth", dict(gM_override=None)), ("S2 repricing share 1/WAM only (16.9%/yr, bills not repriced faster)", dict(s=1 / (71 / 12))),
                   ("S3 repricing share = observed 12-month maturing share (35.5%)", dict(s=L["cum"][1])), ("S4 real rate fixed at today's level (1.6%)", dict(rho_star=c["rhoT"]))):
        cc = calib(2026, **kw)
        if nm.startswith("S1"): cc["gM"] = cc["g_real_trend"]; cc["gD"] = cc["g_real_trend"]
        Ak = simulate(cc, N, np.random.default_rng(1)); sk, _, _ = summarize(Ak, nm); sk["IR"] = {str(y): float(np.median(Ak["IR"][:, y - 2000])) for y in (2030, 2035, 2045)}; sens[nm] = sk
    res["sens"] = sens
    # backtest
    bt = {}
    for T in (2010, 2015, 2019):
        cT = calib(T); AT = simulate(cT, 1000, np.random.default_rng(T)); yrs = np.arange(T + 1, 2027)
        med = np.median(AT["IR"][:, yrs - 2000], 0); lo, hi = np.quantile(AT["IR"][:, yrs - 2000], [.1, .9], 0); act = H["IR"][yrs - 2000]
        bt[str(T)] = dict(mae=float(np.mean(abs(med - act))), cover=float(np.mean((act >= lo) & (act <= hi))), bias=float(np.mean(med - act)), s=cT["s"],
                          kappa=cT["kappa"], pred2026=float(med[-1]), act2026=float(act[-1]), n=len(yrs))
    for T in (2010, 2015, 2019):          # rate-mechanism-only check: outlays and receipts both grow at the real receipts trend
        cT = calib(T); cT["gM"] = cT["g_real_trend"]; cT["gD"] = cT["g_real_trend"]; AT = simulate(cT, 1000, np.random.default_rng(T)); yrs = np.arange(T + 1, 2027)
        med = np.median(AT["IR"][:, yrs - 2000], 0); act = H["IR"][yrs - 2000]
        bt[str(T)]["mae_neutral_outlays"] = float(np.mean(abs(med - act))); bt[str(T)]["pred2026_neutral"] = float(med[-1])
    bt["mae_all"] = float(np.mean([bt[k]["mae"] for k in ("2010", "2015", "2019")])); res["backtest"] = bt
    os.makedirs(V3OUT, exist_ok=True)
    np.savez(V3OUT + "/fan_cache.npz", tb=tb, IR=np.quantile(A["IR"], [.1, .25, .5, .75, .9], 0), IRg=np.quantile(A["IRg"], [.1, .25, .5, .75, .9], 0))
    json.dump(res, open(V3OUT + "/results.json", "w"), indent=1, default=float)
    print(json.dumps({k: res[k] for k in ("repricing", "ladder", "base", "central", "backtest")}, indent=1, default=float)[:5000])
    print(json.dumps({k: res[k] for k in ("fan", "fan_gross", "deficit_over_receipts", "interest_share_of_deficit", "rm_path")}, default=float)[:3000])
    for k, v in sens.items(): print(k, {a: (round(b, 3) if isinstance(b, float) else b) for a, b in v.items() if a != "cond"})
