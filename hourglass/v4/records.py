"""Forecast-record archive, scoring against actuals, and the "Forecast record vs actual" table and chart.
Records: data/forecast_records/*.csv. Actuals: OMB/MTS series (model H arrays) and Treasury Debt to the Penny (fiscaldata API,
cached in data/dtp_daily.csv; refreshed at each weekly run, the cache is used if the API is unreachable).
Run: python records.py  (repo: python -m hourglass.v4.records)"""
import os, csv, json, math, datetime as dt, urllib.request, urllib.parse, glob
import numpy as np
try:
    from . import model_v4 as M4
    from ..paths import DATA, V4OUT as OUT
except ImportError:
    import model_v4 as M4; DATA, OUT = "data", "."
RECDIR = os.path.join(DATA, "forecast_records"); DTP_CSV = os.path.join(DATA, "dtp_daily.csv")
API = "https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v2/accounting/od/debt_to_penny"
H = M4.H
D = lambda s: dt.date.fromisoformat(s)

# ---------- Debt to the Penny ----------
def load_dtp():
    return {r["record_date"]: float(r["total_public_debt_usd"]) / 1e12 for r in csv.DictReader(open(DTP_CSV))}

def refresh_dtp():
    """Append days after the last cached date from the fiscaldata API. Returns (ok, message)."""
    last = max(load_dtp())
    q = f"{API}?fields=record_date,tot_pub_debt_out_amt&filter=record_date:gt:{last}&sort=record_date&page[size]=10000"
    try:
        rows = json.load(urllib.request.urlopen(urllib.request.Request(q.replace("[", "%5B").replace("]", "%5D"), headers={"User-Agent": "plendl-hourglass"}), timeout=30))["data"]
    except Exception as e:
        return False, f"fiscaldata API not reachable ({type(e).__name__}); cached data through {last} used"
    with open(DTP_CSV, "a", newline="") as f:
        w = csv.writer(f)
        for r in rows: w.writerow([r["record_date"], r["tot_pub_debt_out_amt"]])
    return True, f"fiscaldata API: {len(rows)} new daily values; latest {max(load_dtp())}"

def debt_on(dtp, date):          # last published value on or before date
    d = date
    for _ in range(10):
        if d.isoformat() in dtp: return dtp[d.isoformat()], d
        d -= dt.timedelta(days=1)
    raise KeyError(date)

# ---------- paths: log-linear interpolation, forecast lead ----------
def path_at(path, d):
    t = np.array([p[0].toordinal() for p in path], float); v = np.log([p[1] for p in path]); x = d.toordinal()
    i = int(np.clip(np.searchsorted(t, x) - 1, 0, len(t) - 2))
    return float(np.exp(v[i] + (v[i + 1] - v[i]) * (x - t[i]) / (t[i + 1] - t[i])))

def reach_date(path, val):
    t = np.array([p[0].toordinal() for p in path], float); v = np.log([p[1] for p in path]); x = math.log(val)
    i = int(np.clip(np.searchsorted(v, x) - 1, 0, len(v) - 2))
    return dt.date.fromordinal(int(round(t[i] + (x - v[i]) / (v[i + 1] - v[i]) * (t[i + 1] - t[i]))))

def lead_months(path, d, actual):    # months by which the actual debt is ahead of the forecast path (positive = actual ahead)
    return (reach_date(path, actual) - d).days / 30.4375

# ---------- records ----------
def add_years(d, k): return d.replace(year=d.year + int(k)) if k == int(k) else d + dt.timedelta(days=round(365.25 * k))

def load_records(dtp=None):
    dtp = dtp or load_dtp(); recs = {}
    for fn in sorted(glob.glob(os.path.join(RECDIR, "*.csv"))):
        if os.path.basename(fn).startswith("report_summaries"): continue
        for r in csv.DictReader(open(fn)):
            rec = recs.setdefault(r["record_id"], dict(id=r["record_id"], date=D(r["record_date"]), source=r["source"], rows=[], file=os.path.basename(fn)))
            fy = int(r["fy"]); a = r["as_of"]
            if not a: asof, note = dt.date(fy, 9, 30), "FYE"
            elif "+" in a: s, k = a.split("+"); asof, note = add_years(D(s), int(k[:-1])), "path"
            else: asof, note = D(a), "date"
            f = lambda k: float(r[k]) if r[k] != "" else None
            rec["rows"].append(dict(fy=fy, as_of=asof, note=note, rev=f("revenue_T"), intr=f("interest_T"), ir=f("ir_pct"), debt=f("gross_debt_T"), basis=r["interest_basis"]))
    for rec in recs.values():          # history rows of a table: take the year end (30 Sep or 31 Dec) that matches the stated debt
        for w in rec["rows"]:
            if w["note"] == "FYE" and w["fy"] <= 2025 and w["debt"]:
                c = [dt.date(w["fy"], 9, 30), dt.date(w["fy"], 12, 31)]
                best = min(c, key=lambda d: abs(debt_on(dtp, d)[0] - w["debt"]))
                if best != c[0]: w["as_of"], w["note"] = best, "calendar year end (matches 31 Dec)"
    return recs

def actual_fy(y):
    i = y - 2000; R, NI, G = float(H["R"][i]), float(H["NI"][i]), float(H["GROSS"][i])
    return dict(rev=R, ni=NI, gross_int=G, ir=NI / R * 100)

# ---------- scoring ----------
def score(recs, dtp):
    latest = max(dtp); dl = D(latest); first40 = next(k for k in sorted(dtp) if dtp[k] > 40 and k > "2025-06"); d40 = D(first40)
    out = dict(latest=latest, latest_debt=dtp[latest], first_40T=first40, records={})
    for rid, rec in recs.items():
        rows = rec["rows"]; s = dict(id=rid, date=rec["date"].isoformat(), source=rec["source"], fy=[], debt=[])
        for w in rows:
            if w["fy"] <= 2026 and w["rev"] is not None and (w["note"] != "path" or w["fy"] == 2026):
                a = actual_fy(w["fy"]); s["fy"].append(dict(fy=w["fy"], rev=[w["rev"], a["rev"]], ni=[w["intr"], a["ni"]], gross_int_actual=a["gross_int"],
                                                          ir=[w["ir"], a["ir"]], basis=w["basis"]))
            if w["debt"] and w["as_of"] <= dl and w["note"] != "path":
                act, dd = debt_on(dtp, w["as_of"]); s["debt"].append(dict(fy=w["fy"], as_of=w["as_of"].isoformat(), note=w["note"], fc=w["debt"], act=act, err=act - w["debt"]))
        path = [(w["as_of"], w["debt"]) for w in rows if w["debt"]]
        if len(path) >= 2 and path[0][0] <= dl:
            at = {}
            for nm, d in (("latest", dl), ("first_40T", d40)):
                if d < path[0][0]: continue
                act = dtp[d.isoformat()]; fc = path_at(path, d); at[nm] = dict(date=d.isoformat(), fc=fc, act=act, err=act - fc, lead_months=lead_months(path, d, act))
            fye = [w for w in rows if w["note"] == "FYE" and w["fy"] == 2026]
            if fye:
                act = debt_on(dtp, dt.date(2026, 9, 30))[0]; fc = path_at(path, dt.date(2026, 9, 30)); at["fye2026"] = dict(date="2026-09-30", fc=fc, act=act, err=act - fc, lead_months=lead_months(path, dt.date(2026, 9, 30), act))
            s["at"] = at
        out["records"][rid] = s
    return out

# ---------- markdown, chart ----------
LBL = {"may2026": "Harry's 12 May 2026 table"}
f2 = lambda x: "-" if x is None else f"{x:.2f}"
def md_tables(sc, tag=None, chart_name=None):
    L = []; may = sc["records"].get("may2026"); L.append(f"Actuals through {sc['latest']}: Debt to the Penny ${sc['latest_debt']:.4f} T (first above $40 T on {sc['first_40T']}); FY2026 receipts, net interest and I/R from OMB and the Monthly Treasury Statement (FY2026 preliminary). Error = actual minus forecast. Lead = months by which the actual debt is ahead of the forecast path (the forecast path reaches the actual value that many months later).\n")
    if may:
        L.append("**Harry's 12 May 2026 table vs actuals** ($ T; I/R in %)\n")
        L.append("| FY | Revenue fc / act / err | Net interest fc / act / err | I/R fc / act / err (pp) | Gross debt fc / act / err | Debt as of |\n|---|---|---|---|---|---|")
        fyr = {r["fy"]: r for r in may["fy"]}; dr = {r["fy"]: r for r in may["debt"]}
        for y in sorted(set(fyr) | set(dr)):
            a = fyr.get(y); b = dr.get(y)
            cell = lambda p, n=2: "-" if p is None else f"{p[0]:.{n}f} / {p[1]:.{n}f} / {p[1]-p[0]:+.{n}f}"
            L.append(f"| {y} | {cell(a['rev']) if a else '-'} | {cell(a['ni']) if a else '-'} | {cell(a['ir'], 1) if a else '-'} | " +
                     (f"{b['fc']:.2f} / {b['act']:.2f} / {b['err']:+.2f}" if b else "-") + f" | {b['as_of'] if b else '-'}{' (' + b['note'] + ')' if b and b['note'] not in ('FYE',) else ''} |")
        L.append("\nThe 2010 interest value (0.41) is gross interest on the debt (net interest was 0.196); the 2020 debt value (27.75) is the 31 December 2020 level (FYE2020 was 26.945). Values are shown as transcribed.\n")
    L.append("**Debt path check: each record's forecast path vs actual debt**\n")
    L.append("| Record | Date | Actual at FYE2026 vs path: err / lead (months) | At first $40 T day (" + sc["first_40T"] + "): path / err / lead | At latest (" + sc["latest"] + "): path / actual / err / lead |\n|---|---|---|---|---|")
    for rid, s in sc["records"].items():
        a = s.get("at")
        if not a: continue
        g = lambda k, fmt: ("-" if k not in a else fmt(a[k]))
        L.append(f"| {LBL.get(rid, s['source'])} | {s['date']} | " + g("fye2026", lambda x: f"{x['err']:+.2f} / {x['lead_months']:+.1f}") + " | " + g("first_40T", lambda x: f"{x['fc']:.2f} / {x['err']:+.2f} / {x['lead_months']:+.1f}") + " | " +
                 g("latest", lambda x: f"{x['fc']:.2f} / {x['act']:.2f} / {x['err']:+.2f} / {x['lead_months']:+.1f}") + " |")
    L.append("\nThe weekly reports are scored on the path they printed, starting from their own initialization debt, so their error is the shortfall in growth since that date. October to December carries seasonal deficits, so the short-window lead overstates the annual pace; the FYE2026 comparison (one full fiscal year) is the cleaner measure.\n")
    wk = [(s, r) for s in sc["records"].values() if s["id"].startswith("wk") for r in s["fy"] if r["fy"] == 2026]
    if wk:
        L.append("**Weekly reports: FY2026 interest and I/R as printed vs actual** (printed on gross debt x rate; actual net interest is the headline, gross interest the secondary line)\n")
        L.append("| Report | Printed interest | Actual net (error) | Actual gross | Printed I/R | Actual net I/R (error pp) |\n|---|---|---|---|---|---|")
        for s, r in wk: L.append(f"| {LBL.get(s['id'], s['source'])} | {r['ni'][0]:.2f} | {r['ni'][1]:.3f} ({r['ni'][1]-r['ni'][0]:+.2f}) | {r['gross_int_actual']:.3f} | {r['ir'][0]:.1f} | {r['ir'][1]:.1f} ({r['ir'][1]-r['ir'][0]:+.1f}) |")
        L.append("")
    return "\n".join(L)

def chart(recs, dtp, path_png, v4=None):
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt, matplotlib.dates as md
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(13, 5), dpi=130, gridspec_kw=dict(width_ratios=[1.25, 1]))
    dts = [D(k) for k in sorted(dtp) if k >= "2025-06-01"]; vals = [dtp[k.isoformat()] for k in dts]
    for a, lo, hi in ((ax, dt.date(2025, 6, 1), dt.date(2033, 1, 1)), (bx, dt.date(2026, 4, 1), dt.date(2027, 7, 1))):
        a.plot(dts, vals, color="black", lw=2.6, label="Actual (Debt to the Penny)", zorder=5)
        for rid, rec in recs.items():
            p = [(w["as_of"], w["debt"]) for w in rec["rows"] if w["debt"] and w["as_of"] >= dt.date(2025, 6, 1)]
            if len(p) < 2: continue
            x = [q[0] for q in p]; y = [q[1] for q in p]
            if rid == "may2026": a.plot(x, y, "o-", color="#c0392b", lw=2, ms=4, label="Harry's 12 May 2026 table", zorder=4)
            elif rid.startswith("wk"): a.plot(x, y, "-", color="#7f8c8d", lw=1, alpha=.8, label="Weekly reports (Sep-Nov)" if rid == "wk2026-09-15" else None)
        if v4:
            a.plot(v4["dates"], v4["u"], "--", color="#1f77b4", lw=1.8, label="v4 uncorrected median (7 Dec)")
            a.plot(v4["dates"], v4["c"], "-", color="#2ca02c", lw=1.8, label="v4 acceleration-corrected median (7 Dec)")
        a.set_xlim(lo, hi); a.grid(alpha=.3); a.set_ylabel("Gross debt, $ trillion")
    ax.set_ylim(36, 66); bx.set_ylim(38.3, 44.2); ax.set_title("Debt: forecast records vs actual", fontsize=10); bx.set_title("Zoom: Apr 2026 - Jun 2027", fontsize=10)
    ax.legend(fontsize=7.5, loc="upper left"); fig.autofmt_xdate(); fig.tight_layout(); fig.savefig(path_png); plt.close(fig)

def run(refresh=True):
    msg = ""
    if refresh: ok, msg = refresh_dtp()
    dtp = load_dtp(); recs = load_records(dtp); sc = score(recs, dtp); sc["dtp_note"] = msg
    return recs, dtp, sc

if __name__ == "__main__":
    recs, dtp, sc = run(refresh=bool(os.environ.get("HG_DTP_REFRESH", "1") == "1")); print(sc["dtp_note"])
    json.dump(sc, open(os.path.join(OUT, "scorecard.json"), "w"), indent=1, default=str); print(md_tables(sc))
