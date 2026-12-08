"""Load FY2000-FY2026 annual history for Hourglass v2 (cached copies in data/)."""
import json, collections, openpyxl, numpy as np
from ..paths import DATA
Y0, Y1 = 2000, 2026
YEARS = np.arange(Y0, Y1 + 1)
def _rows(p): return list(openpyxl.load_workbook(p, data_only=True).active.iter_rows(values_only=True))
REC, OUT, NI, MAND, DISC = {}, {}, {}, {}, {}
for r in _rows(DATA + "/omb_hist01z1_fy2027.xlsx"):                       # OMB Table 1.1, $M
    if r[0] and str(r[0]).isdigit() and Y0 <= int(r[0]) <= 2025:
        REC[int(r[0])] = r[1] / 1e6; OUT[int(r[0])] = r[2] / 1e6
r31 = _rows(DATA + "/omb_hist03z1_fy2027.xlsx"); hdr = r31[1]                # OMB Table 3.1, $M
ni = next(r for r in r31 if r[0] == "Net interest")
for i in range(1, len(hdr)):
    if hdr[i] and str(hdr[i]).isdigit() and Y0 <= int(hdr[i]) <= 2025: NI[int(hdr[i])] = ni[i] / 1e6
T81 = _rows(DATA + "/omb_hist08z1_fy2027.xlsx")                              # OMB Table 8.1, $B
for r in T81:
    k = str(r[0]).strip() if r[0] else ""
    if k.isdigit() and Y0 <= int(k) <= 2025:
        DISC[int(k)] = r[2] / 1e3; MAND[int(k)] = r[6] / 1e3              # col 6 = Mandatory, Total
DISC26_EST = next(r for r in T81 if str(r[0]).startswith("2026 estimate"))[2] / 1e3
# FY2026 preliminary actuals: MTS Sep 2026 (Table 1 YTD; Table 9 Net Interest FYTD)
fy26 = [x for x in json.load(open(DATA + "/mts1_sep.json"))["data"]
        if x["record_date"] == "2026-09-30" and x["classification_desc"] == "Year-to-Date"][1]
REC[2026] = float(fy26["current_month_gross_rcpt_amt"]) / 1e12
OUT[2026] = float(fy26["current_month_gross_outly_amt"]) / 1e12
MTS9 = json.load(open(DATA + "/mts9_latest.json"))["data"]
NI[2026] = float(next(x for x in MTS9 if x["classification_desc"] == "Net Interest" and x["record_date"] == "2026-09-30")["current_fytd_rcpt_outly_amt"]) / 1e12
DISC[2026] = DISC26_EST                                                   # OMB FY2026 estimate (Table 8.1)
MAND[2026] = OUT[2026] - NI[2026] - DISC[2026]                            # derived residual
DEBT = {int(x["record_date"][:4]): float(x["debt_outstanding_amt"]) / 1e12
        for x in json.load(open(DATA + "/hist_debt_outstanding.json"))["data"]}
RATE = {int(x["record_date"][:4]): float(x["avg_interest_rate_amt"]) for x in json.load(open(DATA + "/hist_avg_rates_sep.json"))["data"]}
# Gross interest (incl. interest credited to Government Account Series = trust funds): Fiscal Data
# "Interest Expense on the Debt Outstanding", full FYs 2011+; FY2000-2010 proxy = gross debt(t-1) x avg marketable rate.
GROSS, GROSS_SRC = {}, {}
_ie = collections.defaultdict(float)
for x in json.load(open(DATA + "/interest_expense.json"))["data"]:
    _ie[int(x["record_fiscal_year"])] += float(x["month_expense_amt"]) / 1e12
for y in YEARS:
    if 2011 <= y <= 2026: GROSS[y] = _ie[y]; GROSS_SRC[y] = "Treasury interest expense"
    else: GROSS[y] = DEBT[y - 1] * RATE.get(y, RATE.get(2001)) / 100; GROSS_SRC[y] = "proxy: gross debt x avg rate"
GROSS_FY27_FYTD = _ie[2027]
# FY2026 monthly FYTD from MTS Table 9 (receipts total, net interest)
MTS_MONTHLY = []
for d in sorted(set(x["record_date"] for x in MTS9)):
    rows = [x for x in MTS9 if x["record_date"] == d]
    try:
        rec = float(next(x for x in rows if x["classification_desc"] == "Total" and x["parent_id"] != "null" and float(x["current_fytd_rcpt_outly_amt"]) < 6e12 and x["line_code_nbr"] < "500" )["current_fytd_rcpt_outly_amt"]) / 1e12
    except StopIteration: rec = None
    nii = next((float(x["current_fytd_rcpt_outly_amt"]) / 1e12 for x in rows if x["classification_desc"] == "Net Interest"), None)
    MTS_MONTHLY.append((d, rec, nii))
DTP = json.load(open(DATA + "/dtp_latest.json"))["data"][0]
def arr(d): return np.array([d[y] for y in YEARS], float)
H = dict(R=arr(REC), OUT=arr(OUT), NI=arr(NI), M=arr(MAND), DISC=arr(DISC), D=arr(DEBT), GROSS=arr(GROSS))
H["Dprev"] = np.array([DEBT[y - 1] for y in YEARS])
H["r"] = H["NI"] / H["Dprev"] * 100
H["IR"] = H["NI"] / H["R"] * 100; H["IRg"] = H["GROSS"] / H["R"] * 100
if __name__ == "__main__":
    for i, y in enumerate(YEARS):
        print(y, " ".join(f"{k} {H[k][i]:.3f}" for k in ("R", "NI", "M", "DISC", "OUT", "D", "r", "IR", "IRg")),
              f"chk {H['OUT'][i]-H['NI'][i]-H['M'][i]-H['DISC'][i]:+.3f}")
    print(MTS_MONTHLY); print("gross FY27 FYTD", GROSS_FY27_FYTD, DTP["record_date"], DTP["tot_pub_debt_out_amt"])
