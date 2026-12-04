"""Inputs for the sensitivity / validation checks (hourglass.sensitivity).

Everything here is public data. Machine-readable sources are cached under data/sensitivity/ so a run is
reproducible offline; `python -m hourglass.sensitivity --refresh` re-downloads them. Two inputs are
transcribed by hand from published tables and live in small CSVs with their citation in each row:
  cbo_fed_remittances_2026-02.csv   CBO, Budget and Economic Outlook 2026-2036 (Feb 2026), Table 4-3
  treasury_bulletin_fd5_avg_length.csv  Treasury Bulletin Table FD-5, average length of marketable debt
"""
import csv, io, json, os, datetime as dt
import requests

DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "sensitivity")
UA = {"User-Agent": "Mozilla/5.0", "Accept": "*/*"}
FD = "https://api.fiscaldata.treasury.gov/services/api/fiscal_service"
URLS = {
    "mts4": FD + "/v1/accounting/mts/mts_table_4",
    "avg_rates": FD + "/v2/accounting/od/avg_interest_rates",
    "mspd3": FD + "/v1/debt/mspd/mspd_table_3_market",
    "omb25": "https://www.whitehouse.gov/wp-content/uploads/2026/04/hist02z5_fy2027.xlsx",
    "yield": "https://home.treasury.gov/resource-center/data-chart-center/interest-rates/daily-treasury-rates.csv/{y}/all"
             "?type=daily_treasury_yield_curve&field_tdr_date_value={y}&page&_format=csv",
}
def p(name): return os.path.join(DIR, name)

def _get(url, params=None):
    r = requests.get(url, params=params, headers=UA, timeout=120); r.raise_for_status(); return r

def refresh(year=None):
    """Re-download the machine-readable inputs into data/sensitivity/."""
    os.makedirs(DIR, exist_ok=True); year = year or dt.date.today().year
    # MTS Table 4, September records only (fiscal-year-to-date = full fiscal year): Fed deposit line + all level-1 totals
    d = _get(URLS["mts4"], {"filter": "record_calendar_month:eq:09", "page[size]": 10000, "sort": "record_date"}).json()["data"]
    keep = [x for x in d if x["line_code_nbr"] in ("120", "130", "286", "314", "350", "405", "805", "820", "830")]
    with open(p("mts4_september_fytd.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["record_date", "line_code", "classification", "fytd_net_receipts_usd"])
        for x in keep:
            if x["current_fytd_net_rcpt_amt"] != "null":
                w.writerow([x["record_date"], x["line_code_nbr"], x["classification_desc"], x["current_fytd_net_rcpt_amt"]])
    # Average interest rate on Total Marketable and Total Interest-bearing Debt, monthly
    for desc, fn in (("Total Marketable", "avg_rate_total_marketable.csv"), ("Total Interest-bearing Debt", "avg_rate_total_interest_bearing.csv")):
        d = _get(URLS["avg_rates"], {"filter": f"security_desc:eq:{desc},record_date:gte:2025-09-01", "sort": "record_date",
                                     "page[size]": 100, "fields": "record_date,avg_interest_rate_amt"}).json()["data"]
        with open(p(fn), "w", newline="") as f:
            w = csv.writer(f); w.writerow(["record_date", "avg_interest_rate_pct"])
            for x in d: w.writerow([x["record_date"], x["avg_interest_rate_amt"]])
    # OMB Historical Table 2.5 (FY2027 Budget)
    open(p("omb_hist02z5_fy2027.xlsx"), "wb").write(_get(URLS["omb25"]).content)
    # Treasury daily par yield curve, calendar year to date
    open(p("treasury_par_yield_curve.csv"), "wb").write(_get(URLS["yield"].format(y=year)).content)
    # MSPD Table III (marketable securities, CUSIP level): latest month-end
    last = _get(URLS["mspd3"], {"sort": "-record_date", "page[size]": 1}).json()["data"][0]["record_date"]
    d = _get(URLS["mspd3"], {"filter": f"record_date:eq:{last}", "page[size]": 10000}).json()["data"]
    with open(p(f"mspd_table3_marketable.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["record_date", "class", "cusip", "coupon_pct", "yield_pct", "issue_date", "maturity_date", "outstanding_musd"])
        for x in d:
            w.writerow([x["record_date"], x["security_class1_desc"], x["security_class2_desc"], x["interest_rate_pct"], x["yield_pct"],
                        x["issue_date"], x["maturity_date"], x["outstanding_amt"]])
    return last

# ---------------------------------------------------------------- loaders
def _num(s):
    try: return float(s)
    except (TypeError, ValueError): return None

def mts_fed_deposits():
    """{FY: $T} Deposit of Earnings, Federal Reserve System (MTS Table 4 line 805), FY2015+."""
    out = {}
    for r in csv.DictReader(open(p("mts4_september_fytd.csv"))):
        if r["line_code"] == "805": out[int(r["record_date"][:4])] = float(r["fytd_net_receipts_usd"]) * 1e-12
    return out

def mts_receipt_components(fy):
    """Level-1 receipt categories and total for one FY (MTS Table 4, $T) to show the Fed line sits inside total receipts."""
    rows = [r for r in csv.DictReader(open(p("mts4_september_fytd.csv"))) if r["record_date"].startswith(str(fy))]
    comp = {r["line_code"]: (r["classification"], float(r["fytd_net_receipts_usd"]) * 1e-12) for r in rows}
    return comp

def omb_table_2_5():
    """OMB Historical Table 2.5 -> ({FY: Fed deposits $T}, {FY: is_estimate}). Includes OMB's FY2026-31 estimates."""
    import openpyxl, warnings
    warnings.simplefilter("ignore")
    ws = openpyxl.load_workbook(p("omb_hist02z5_fy2027.xlsx"), data_only=True).active
    val, est = {}, {}
    for r in ws.iter_rows(values_only=True):
        k = str(r[0] or "")
        if k[:4].isdigit() and len(k) >= 4 and isinstance(r[5], (int, float)):
            y = int(k[:4]); val[y] = r[5] * 1e-6; est[y] = "estimate" in k
    return val, est

def cbo_remittances():
    """{FY: $T} CBO Feb 2026 baseline, Federal Reserve remittances (Table 4-3)."""
    return {int(r["fiscal_year"]): float(r["billions_usd"]) * 1e-3 for r in csv.DictReader(open(p("cbo_fed_remittances_2026-02.csv")))}

def par_curve():
    """Latest Treasury par yield curve: (date, [(tenor_years, pct)])."""
    rows = list(csv.reader(open(p("treasury_par_yield_curve.csv"))))
    hdr, row = rows[0], rows[1]
    def ten(h):
        h = h.strip()
        n, u = h.split()
        return float(n) / 12 if u.startswith("Mo") or u.startswith("Month") else float(n)
    pts = [(ten(h), float(v)) for h, v in zip(hdr[1:], row[1:]) if v not in ("", "N/A")]
    m, d, y = row[0].split("/")
    return dt.date(int(y), int(m), int(d)), sorted(pts)

def interp(curve, tau):
    pts = curve
    if tau <= pts[0][0]: return pts[0][1]
    if tau >= pts[-1][0]: return pts[-1][1]
    for (a, ya), (b, yb) in zip(pts, pts[1:]):
        if a <= tau <= b: return ya + (yb - ya) * (tau - a) / (b - a)

def monthly_rate(fn):
    return [(r["record_date"], float(r["avg_interest_rate_pct"])) for r in csv.DictReader(open(p(fn)))]

def fd5():
    return [(r["period"], int(r["average_length_months"]), r["source"]) for r in csv.DictReader(open(p("treasury_bulletin_fd5_avg_length.csv")))]

def mspd_rows():
    out = []
    for r in csv.DictReader(open(p("mspd_table3_marketable.csv"))):
        out.append(dict(class_=r["class"], cusip=r["cusip"], coupon=_num(r["coupon_pct"]), yld=_num(r["yield_pct"]),
                        issue=dt.date.fromisoformat(r["issue_date"]) if r["issue_date"] != "null" else None,
                        mat=dt.date.fromisoformat(r["maturity_date"]) if r["maturity_date"] != "null" else None,
                        out=_num(r["outstanding_musd"]), date=dt.date.fromisoformat(r["record_date"])))
    return out
