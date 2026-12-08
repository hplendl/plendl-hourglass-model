"""Build data/receipts_cpi_m2_fy2000_2026.csv for the inflation and rollover check.
Nominal receipts: OMB/MTS (history.py). CPI-U and M2: FRED monthly series averaged over each fiscal year (Oct-Sep).
Real receipts are in constant FY2025 dollars. The CPI average for a fiscal year uses the months that were published."""
import csv, collections
from .paths import DATA
from .history import REC, YEARS

def fy_avg(path, col):
    acc = collections.defaultdict(list)
    for r in csv.DictReader(open(path)):
        if r[col] in ("", "."): continue
        y, m = int(r["observation_date"][:4]), int(r["observation_date"][5:7]); acc[y + (m >= 10)].append(float(r[col]))
    return {y: sum(v) / len(v) for y, v in acc.items()}

def build(out=DATA + "/receipts_cpi_m2_fy2000_2026.csv"):
    cpi, m2 = fy_avg(DATA + "/CPIAUCSL.csv", "CPIAUCSL"), fy_avg(DATA + "/M2SL.csv", "M2SL")
    rows = []
    for y in YEARS:
        nom = REC[y] * 1000; g = (REC[y] / REC[y - 1] - 1) if y > 2000 else None
        if y == 2000: g = 0.1082                                  # FY1999 receipts $1,827.5B (OMB Table 1.1)
        pi = cpi[y] / cpi[y - 1] - 1; gm = m2[y] / m2[y - 1] - 1; real_g = (1 + g) / (1 + pi) - 1
        rows.append([y, f"{nom:.1f}", f"{nom * cpi[2025] / cpi[y]:.1f}", f"{g*100:.2f}", f"{real_g*100:.2f}", f"{pi*100:.2f}", f"{gm*100:.2f}"])
    with open(out, "w", newline="") as f:
        w = csv.writer(f); w.writerow(["FY", "nominal_receipts_$B", "real_receipts_FY2025$_$B", "nominal_growth_%", "real_growth_%", "CPI-U_FY_growth_%", "M2_FY_growth_%"]); w.writerows(rows)
    return rows

if __name__ == "__main__":
    build()
