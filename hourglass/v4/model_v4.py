"""Predictive Hourglass Model v4: v3 rollover model + ex-ZIRP real-rate anchor + bond-market feedback (term premium)
+ correlated draws (real rate tied to real growth; receipts real growth capped at the outlay real trend: no deficit decline
without a policy change). Run: python model_v4.py  (repo: python -m hourglass.v4.model_v4)  -> results.json, fan_cache.npz"""
import os, json, math, csv, collections, warnings
warnings.filterwarnings("ignore")
import numpy as np
try:                                                     # inside the plendl-hourglass-model package
    from ..v3 import model_v3 as M3
    from ..paths import DATA, V4OUT as OUT
except ImportError:                                      # standalone folder
    import model_v3 as M3
    DATA, OUT = "data", "."
H, YEARS, PI, GREAL, DPUB, IG26, RATE = M3.H, M3.YEARS, M3.PI, M3.GREAL, M3.DPUB, M3.IG26, M3.RATE
ft, TM, P0, mlabel = M3.ft, M3.TM, M3.P0, M3.mlabel
YEND, HZ, N = 2060, 2050, 4000

# ---------- long FY series: CPI-U, GS10, nominal and real GDP (FRED) ----------
def _fy_avg(path, col, monthly=True):
    acc = collections.defaultdict(list)
    for r in csv.DictReader(open(path)):
        v = r[col]
        if v in ("", "."): continue
        y, m = int(r["observation_date"][:4]), int(r["observation_date"][5:7]); acc[y + (m >= 10)].append(float(v))
    return {y: float(np.mean(v)) for y, v in acc.items() if len(v) >= (11 if monthly else 4)}
CPI_FY = _fy_avg(f"{DATA}/CPIAUCSL.csv", "CPIAUCSL")
GS_FY = _fy_avg(f"{DATA}/GS10_full.csv", "GS10")
GDP_FY = _fy_avg(f"{DATA}/GDP_full.csv", "GDP", monthly=False)          # $B SAAR, FY average of 4 quarters
RGDP_FY = _fy_avg(f"{DATA}/GDPC1_full.csv", "GDPC1", monthly=False)
INFL = {y: (CPI_FY[y] / CPI_FY[y - 1] - 1) * 100 for y in CPI_FY if y - 1 in CPI_FY}
REAL10 = {y: GS_FY[y] - INFL[y] for y in GS_FY if y in INFL and y <= 2026}   # ex-post real 10y, pp
GY = {y: RGDP_FY[y] / RGDP_FY[y - 1] - 1 for y in RGDP_FY if y - 1 in RGDP_FY}
ZIRP = range(2009, 2022)                                                 # FY2009-FY2021 excluded from the anchor
def anchor(T, start=1990):
    ys = [y for y in REAL10 if start <= y <= T and y not in ZIRP]; return float(np.mean([REAL10[y] for y in ys])), (min(ys), max(ys), len(ys))
# Term-premium / supply coefficients (pp of 10y yield per pp of GDP). Central values from published ranges (stated from memory):
#  Laubach (2009, JEEA): ~3-4 bp per 1 pp debt/GDP; ~20-30 bp per 1 pp deficit/GDP (alternative specifications).
#  Gamber & Seliski (CBO Working Paper 2019-01): ~2-3 bp per 1 pp debt/GDP; CBO projections use ~2 bp.
BETA_D, BETA_S, LAMBDA = 0.025, 0.10, 1.0

def calib(T, beta_d=BETA_D, beta_s=BETA_S, lam=LAMBDA, anchor_mode="exzirp", cap=True):
    c = M3.calib(T); i = T - 2000; kk = np.arange(1, i + 1)
    a, span = anchor(T, 1963 if anchor_mode == "exzirp_1963" else 1990)
    rho_T = c["rhoT"]
    c["rho_anchor"], c["anchor_span"] = a, span
    c["rho_center"] = {"exzirp": max(a, rho_T), "exzirp_1963": max(a, rho_T), "today": rho_T, "v3": c["rho_mean"]}[anchor_mode]
    c["gy_hist"] = np.log1p(np.array([GY[y] for y in range(2001, T + 1)])); c["gy_mean"] = float(np.mean(c["gy_hist"]))
    c["GDP_T"] = GDP_FY[T] / 1000; c["d0"] = DPUB[T] / c["GDP_T"]; c["f0"] = c["defT"] / c["GDP_T"]
    c.update(beta_d=beta_d, beta_s=beta_s, lam=lam, cap=cap, anchor_mode=anchor_mode); return c

def draw(c, n, rng, fixed=False):
    pi_h, g_h, y_h = c["pi_hist"], c["g_hist"], c["gy_hist"]; m = len(pi_h)
    if fixed:
        pw, gw, yw = np.full(n, c["pi_mean"]), np.full(n, np.mean(g_h)), np.full(n, c["gy_mean"]); e = np.zeros(n)
        gM, gD = np.full(n, c["gM"]), np.full(n, c["gD"])
    else:
        L = np.minimum(rng.choice([8, 10, 12], n), m); a = (rng.random(n) * (m - L + 1)).astype(int)
        mean = lambda v: np.array([v[x:x + l].mean() for x, l in zip(a, L)])
        j = lambda v: rng.normal(0, .25 * v.std() / math.sqrt(10), n)
        pw, gw, yw = mean(pi_h) + j(pi_h), mean(g_h) + j(g_h), mean(y_h) + j(y_h); e = rng.normal(0, 0.4, n)
        gM, gD = c["gM"] + rng.normal(0, .005, n), c["gD"] + rng.normal(0, .005, n)
    gR = np.expm1(gw)
    w = c["Mv"] / (c["Mv"] + c["Dv"]); g_out = w * gM + (1 - w) * gD                 # real growth of non-interest outlays
    if c["cap"]: gR = np.minimum(gR, g_out)                                          # no deficit decline without a policy change
    rho = c["rho_center"] + e + c["lam"] * (np.expm1(yw) - math.expm1(c["gy_mean"])) * 100   # real rate tied to real growth
    return np.clip(pw, -.01, .12), gR, np.expm1(yw), rho, gM, gD

def simulate(c, n, rng, fixed=False):
    T, i = c["T"], c["T_idx"]; nY = YEND - 2000 + 1; s = c["s"]
    pis, gR, gY, rho, gM, gD = draw(c, n, rng, fixed)
    K = ("R", "NI", "M", "DI", "Dp", "GAS", "rm", "r", "g", "pi", "GDP", "m", "TP", "IG")
    A = {k: np.zeros((n, nY)) for k in K}
    for k, a in (("R", H["R"]), ("NI", H["NI"]), ("M", H["M"]), ("DI", H["DISC"])): A[k][:, :i + 1] = a[:i + 1]
    A["Dp"][:, :i + 1] = [DPUB[y] for y in range(2000, T + 1)]; A["GDP"][:, :i + 1] = [GDP_FY[y] / 1000 for y in range(2000, T + 1)]
    A["rm"][:, :i + 1] = [RATE.get(y, RATE[2001]) for y in range(2000, T + 1)]
    A["r"][:, :i + 1] = H["NI"][:i + 1] / np.array([DPUB[y - 1] for y in range(2000, T + 1)]) * 100
    A["g"][:, 1:i + 1] = (H["R"][1:i + 1] / H["R"][:i] - 1) * 100; A["pi"][:, :i + 1] = PI[:i + 1] * 100
    A["GAS"][:, :i + 1] = (H["GROSS"] - H["NI"])[:i + 1]; A["m"][:, :i + 1] = np.nan
    rm0 = np.full(n, c["rmT"]); rg = np.full(n, c["rgT"]); deficit = np.full(n, c["defT"]); IG = IG26 if T == 2026 else 0.0
    IGt = np.full(n, IG); A["IG"][:, :i + 1] = IG26
    # acceleration correction (accel.py): extra debt accrual = (eps0 + eps1 * years) % of prior gross debt, plus a persistent per-path draw; 0 = uncorrected v4
    eps0, eps1, pub = c.get("eps0", 0.0), c.get("eps1", 0.0), c.get("pub_share", 0.5)
    epsn = np.random.default_rng(c.get("eps_seed", 77)).normal(0, c.get("eps_sig", 0.0), n) if eps0 != 0 else np.zeros(n)
    for t in range(T + 1, YEND + 1):
        j = t - 2000; h = t - T
        pi_t = pis + (c["piT"] - pis) * 0.6 ** h; pibar = (pi_t + A["pi"][:, j - 1] / 100 + A["pi"][:, j - 2] / 100) / 3
        rho_t = rho + (c["rhoT"] - rho) * 0.8 ** h
        tp = c["beta_d"] * (A["Dp"][:, j - 1] / A["GDP"][:, j - 1] - c["d0"]) * 100 + c["beta_s"] * (deficit / A["GDP"][:, j - 1] - c["f0"]) * 100
        tp = np.clip(tp, -0.5, 10.0); m_t = rho_t + pibar * 100 + tp   # 10 pp = numeric guard only (a 4 pp cap created a kink in I/R); m_t = rho_t + pibar * 100 + tp
        R = A["R"][:, j - 1] * (1 + pi_t) * (1 + gR)
        M = A["M"][:, j - 1] * (1 + gM) * (1 + M3.PHI * pi_t + (1 - M3.PHI) * pibar)
        DI = A["DI"][:, j - 1] * (1 + gD) * (1 + pi_t)
        Dp0 = A["Dp"][:, j - 1]; nb = np.clip(deficit / Dp0, 0, 0.6)
        rm_new = ((1 - s) * rm0 + (s + nb) * m_t) / (1 + nb)
        NI = c["kappa"] * 0.5 * (rm0 + rm_new) / 100 * Dp0
        deficit = NI + M + DI - R
        ex = (eps0 + eps1 * h + epsn) / 100 * (Dp0 + IGt) if eps0 != 0 else 0.0
        Dp = np.clip(Dp0 + deficit + pub * ex, 0.1, 1e4); IGt = IGt + (1 - pub) * ex
        rg = (1 - M3.S_GAS) * rg + M3.S_GAS * m_t
        A["R"][:, j], A["NI"][:, j], A["M"][:, j], A["DI"][:, j], A["Dp"][:, j] = R, NI, M, DI, Dp
        A["GAS"][:, j], A["rm"][:, j], A["pi"][:, j], A["m"][:, j], A["TP"][:, j] = rg / 100 * IGt, rm_new, pi_t * 100, m_t, tp
        A["IG"][:, j] = IGt
        A["GDP"][:, j] = A["GDP"][:, j - 1] * (1 + pi_t) * (1 + gY)
        A["r"][:, j] = NI / Dp0 * 100; A["g"][:, j] = (R / A["R"][:, j - 1] - 1) * 100; rm0 = rm_new
    A["IR"] = A["NI"] / A["R"] * 100; A["IRg"] = (A["NI"] + A["GAS"]) / A["R"] * 100
    A["IRold"] = (A["Dp"] + A["IG"]) * A["rm"] / 100 / A["R"] * 100       # old-model identity: gross debt x avg marketable rate
    A["def"] = A["NI"] + A["M"] + A["DI"] - A["R"]; A["prim"] = A["M"] + A["DI"] - A["R"]
    A["_p"] = dict(pi_star=pis * 100, g_real=gR * 100, g_gdp=gY * 100, rho_star=rho, gM=gM * 100)
    return A

summarize, pct, wq, refine, ref_first, paradigm = M3.summarize, M3.pct, M3.wq, M3.refine, M3.ref_first, M3.paradigm
def first_cross(IR, lv):
    out = []
    for row in IR:
        k = np.argmax(row[26:] >= lv); out.append(2000 + 26 + k if row[26 + k] >= lv else np.nan)
    return np.array(out, float)

if __name__ == "__main__":
    rng = np.random.default_rng(20261207); c = calib(2026)
    res = dict(run=os.environ.get("HG_RUN_DATE", "2026-12-07"), coeffs=dict(beta_debt_pp_per_pp=BETA_D, beta_deficit_pp_per_pp=BETA_S, lambda_rate_growth=LAMBDA),
               calib={k: (float(v) if np.isscalar(v) and not isinstance(v, (str, bool)) else (v if isinstance(v, (str, bool, tuple)) else None))
                      for k, v in c.items() if k not in ("pi_hist", "g_hist", "rho_hist", "gy_hist")})
    A = simulate(c, N, rng); B, Mo, tb = summarize(A, "base"); res["base"] = B
    Y = (2026, 2030, 2035, 2045, 2050)
    for key, nm in (("IR", "fan"), ("IRg", "fan_gross"), ("IRold", "fan_old_identity"), ("rm", "rate_avg_marketable"), ("r", "rate_effective"),
                    ("m", "rate_market"), ("TP", "term_premium"), ("g", "receipts_growth")):
        res[nm] = {str(y): pct(A, key, y) for y in Y}
    q = lambda x, y: [float(np.nanquantile(x[:, y - 2000], p)) for p in (.1, .25, .5, .75, .9)]
    res["deficit_over_receipts"] = {str(y): q(A["def"] / A["R"] * 100, y) for y in Y}
    res["primary_over_receipts"] = {str(y): q(A["prim"] / A["R"] * 100, y) for y in Y}
    res["debt_pub_gdp"] = {str(y): q(A["Dp"] / A["GDP"] * 100, y) for y in Y}
    sh = A["NI"] / np.where(A["def"] > 0, A["def"], np.nan) * 100; res["interest_share_of_deficit"] = {str(y): q(sh, y) for y in Y}
    res["deficit_trend_down_share"] = float(np.mean((A["def"][:, 45] / A["R"][:, 45]) < (A["def"][:, 26] / A["R"][:, 26])))
    for nm, lv in (("net_25", 25), ("net_30", 30), ("net_40", 40), ("net_eq_old30", 30 / 1.383), ("net_eq_old40", 40 / 1.383)):
        fc = first_cross(A["IR"], lv); res.setdefault("cross", {})[nm] = dict(level=lv, median=wq(fc, .5), q10=wq(fc, .1), q90=wq(fc, .9))
    gd = A["Dp"] + IG26; k60 = [(2026 + int(np.argmax(r[26:] >= 60))) if (r[26:] >= 60).any() else np.nan for r in gd]
    res["cross"]["gross_debt_60T"] = dict(level=60, median=wq(np.array(k60, float), .5), q10=wq(np.array(k60, float), .1), q90=wq(np.array(k60, float), .9))
    fc = first_cross(A["IR"], 100); res["cross"]["net_I_gt_R"] = dict(level=100, median=wq(fc, .5), q10=wq(fc, .1), q90=wq(fc, .9))
    for nm, lv in (("old_identity_30", 30), ("old_identity_40", 40), ("old_identity_I_gt_R", 100)):
        fc = first_cross(A["IRold"], lv); res["cross"][nm] = dict(level=lv, median=wq(fc, .5), q10=wq(fc, .1), q90=wq(fc, .9))
    Ac = simulate(c, 1, rng, fixed=True); cs, Mc, tbc = summarize(Ac, "central"); trc, bnd = refine(Mc, float(tbc[0]))
    res["central"] = dict(break_t=None if np.isnan(tbc[0]) else trc, binding=bnd, IR={str(y): float(Ac["IR"][0, y - 2000]) for y in Y},
                          rm={str(y): float(Ac["rm"][0, y - 2000]) for y in Y}, m={str(y): float(Ac["m"][0, y - 2000]) for y in Y if y > 2026},
                          refs={f"I/R {lv}%": ref_first(Mc["IR"][0], lv) for lv in (25, 30, 40)}, paradigm=paradigm(Mc["IR"][0]))
    drv = {}
    for k, v in A["_p"].items():
        lo, hi = np.quantile(v, [1 / 3, 2 / 3]); grp = {"low": v <= lo, "mid": (v > lo) & (v <= hi), "high": v > hi}
        drv[k] = {g: dict(p_break=float(np.mean(~np.isnan(tb[mm]))), median_param=float(np.median(v[mm])), IR2045=float(np.median(A["IR"][mm, 45]))) for g, mm in grp.items()}
    res["drivers"] = drv
    sens = {}
    for nm, kw in (("S1 no bond-market feedback (beta_debt=0, beta_deficit=0)", dict(beta_d=0, beta_s=0)),
                   ("S2 low feedback (1 bp per pp debt/GDP, no deficit term)", dict(beta_d=0.01, beta_s=0)),
                   ("S3 high feedback (4 bp per pp debt/GDP, 25 bp per pp deficit/GDP)", dict(beta_d=0.04, beta_s=0.25)),
                   ("S4 real rate centred on today's level (1.63 pp)", dict(anchor_mode="today")),
                   ("S5 anchor FY1963-2026 ex-ZIRP", dict(anchor_mode="exzirp_1963")),
                   ("S6 v3 anchor (FY2001-26 mean incl. ZIRP), feedback on", dict(anchor_mode="v3")),
                   ("S7 no correlation of real rate with growth (lambda=0)", dict(lam=0.0)),
                   ("S8 receipts real growth uncapped (v3 behaviour)", dict(cap=False))):
        cc = calib(2026, **kw); Ak = simulate(cc, N, np.random.default_rng(1)); sk, _, _ = summarize(Ak, nm)
        sk["IR"] = {str(y): float(np.median(Ak["IR"][:, y - 2000])) for y in (2030, 2035, 2045)}; sk["rm2045"] = float(np.median(Ak["rm"][:, 45]))
        sk["rho_center"] = cc["rho_center"]; sens[nm] = sk
    res["sens"] = sens
    bt = {}
    for T in (2010, 2015, 2019):
        cT = calib(T); AT = simulate(cT, 1000, np.random.default_rng(T)); yrs = np.arange(T + 1, 2027)
        med = np.median(AT["IR"][:, yrs - 2000], 0); lo, hi = np.quantile(AT["IR"][:, yrs - 2000], [.1, .9], 0); act = H["IR"][yrs - 2000]
        bt[str(T)] = dict(n=len(yrs), mae=float(np.mean(abs(med - act))), bias=float(np.mean(med - act)), cover=float(np.mean((act >= lo) & (act <= hi))),
                          pred2026=float(med[-1]), act2026=float(act[-1]), rho_center=cT["rho_center"], anchor_span=cT["anchor_span"])
    bt["mae_all"] = float(np.mean([bt[k]["mae"] for k in ("2010", "2015", "2019")])); res["backtest"] = bt
    np.savez(os.path.join(OUT, "fan_cache.npz"), tb=tb, IR=np.quantile(A["IR"], [.1, .25, .5, .75, .9], 0), IRg=np.quantile(A["IRg"], [.1, .25, .5, .75, .9], 0),
             IRold=np.quantile(A["IRold"], [.1, .5, .9], 0))
    json.dump(res, open(os.path.join(OUT, "results.json"), "w"), indent=1, default=lambda o: float(o) if np.isscalar(o) else str(o))
    print(json.dumps({k: res[k] for k in ("base", "central", "backtest", "cross")}, default=str)[:3500])
    for k in ("fan", "fan_gross", "fan_old_identity", "rate_avg_marketable", "rate_effective", "rate_market", "term_premium", "deficit_over_receipts", "debt_pub_gdp"):
        print(k, {y: [round(x, 1) for x in v] for y, v in res[k].items()})
    print("anchor", c["rho_anchor"], c["anchor_span"], "center", c["rho_center"], "rhoT", c["rhoT"], "d0", c["d0"], "f0", c["f0"], "GDP", c["GDP_T"], "trenddown", res["deficit_trend_down_share"])
    for k, v in sens.items(): print(k[:40], round(v["p_by_2030"], 3), round(v["p_by_2035"], 3), round(v["p_by_2045"], 3), v["q10"], v["q50"], v["IR"], round(v["rm2045"], 2))
