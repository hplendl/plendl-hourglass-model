"""Maturity ladder of marketable debt from MSPD Table 3 (record 2026-11-30): share repricing/maturing within n years."""
import json, collections, datetime as dt
from ..paths import DATA
def fl(x):
    try: return float(x)
    except: return 0.0
def ladder(path=DATA + "/mspd3.json", rec=dt.date(2026, 11, 30)):
    d = json.load(open(path))["data"]; tot = collections.defaultdict(float); lad = collections.defaultdict(float)
    for r in d:
        a = fl(r["outstanding_amt"]) / 1e6; c = r["security_class1_desc"]
        if a <= 0 or r["maturity_date"] == "null" or "Discount" in c or "Premium" in c: continue
        yrs = (dt.date.fromisoformat(r["maturity_date"]) - rec).days / 365.25
        if "Floating" in c: yrs = min(yrs, 0.25)          # FRNs reset weekly/quarterly: treat as repricing within a year
        tot[c] += a; lad[max(1, int(yrs) + 1)] += a
    T = sum(lad.values()); cum = 0; out = {}
    for n in range(1, 41): cum += lad.get(n, 0); out[n] = cum / T
    return dict(total=T, by_class=dict(tot), cum=out)
if __name__ == "__main__":
    L = ladder(); print(L["total"], {k: round(v, 3) for k, v in L["by_class"].items()}); print({n: round(100 * v, 1) for n, v in L["cum"].items() if n <= 12})
