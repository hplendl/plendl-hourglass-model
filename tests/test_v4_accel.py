import csv, json, os, datetime as dt
import numpy as np
from hourglass.paths import V4OUT, DATA
from hourglass.v4 import records as RC, accel as AC, model_v4 as M

MAY = [(2010, 2.16, .41, 19, 13.56), (2020, 3.42, .35, 10, 27.75), (2025, 5.24, .97, 19, 37.62), (2026, 5.40, 1.10, 20, 39.50), (2027, 5.50, 1.20, 22, 41.70),
       (2028, 5.60, 1.30, 23, 44.10), (2029, 5.70, 1.40, 25, 46.70), (2030, 5.80, 1.50, 26, 49.40), (2031, 5.90, 1.60, 27, 52.20), (2032, 6.00, 1.70, 28, 55.10)]

def test_may_table_transcribed_exactly():
    rows = list(csv.DictReader(open(os.path.join(RC.RECDIR, "may_2026_table.csv"))))
    got = [(int(r["fy"]), float(r["revenue_T"]), float(r["interest_T"]), float(r["ir_pct"]), float(r["gross_debt_T"])) for r in rows]
    assert got == MAY
    assert os.path.getsize(os.path.join(RC.RECDIR, "may_2026_table.pdf")) > 1000

def test_archive_has_weekly_reports_and_summaries():
    recs = RC.load_records(RC.load_dtp())
    assert {"may2026", "wk2026-09-15", "wk2026-10-04", "wk2026-11-04", "wk2026-11-16", "wk2026-11-23"} <= set(recs)
    assert any(k.startswith("v4u_") for k in recs) and any(k.startswith("v4c_") for k in recs)
    s = list(csv.DictReader(open(os.path.join(RC.RECDIR, "report_summaries.csv"))))
    assert {r["record_date"] for r in s} >= {"2026-09-15", "2026-11-23", "2026-12-07"}
    assert any(r["case_c"].startswith("July 2036") for r in s)

def test_scoring_may_table():
    dtp = RC.load_dtp(); recs = RC.load_records(dtp); sc = RC.score(recs, dtp); m = sc["records"]["may2026"]
    assert sc["first_40T"] == "2026-08-18" and abs(dtp["2026-12-04"] - 40.8077) < 1e-3
    d26 = next(d for d in m["debt"] if d["fy"] == 2026); assert abs(d26["err"] - 0.67) < 0.02
    f26 = next(r for r in m["fy"] if r["fy"] == 2026); assert abs(f26["rev"][1] - 5.403) < 0.002 and abs(f26["ni"][1] - 1.052) < 0.002
    assert 3.3 < m["at"]["fye2026"]["lead_months"] < 4.2 and m["at"]["latest"]["lead_months"] > m["at"]["fye2026"]["lead_months"]
    assert next(d for d in m["debt"] if d["fy"] == 2020)["as_of"] == "2020-12-31"          # the table's 2020 debt is the calendar-year-end level

def test_lead_helpers_invert():
    p = [(dt.date(2026, 9, 30), 39.5), (dt.date(2027, 9, 30), 41.7)]
    assert abs(RC.path_at(p, RC.reach_date(p, 40.5)) - 40.5) < 0.01 and RC.lead_months(p, dt.date(2026, 9, 30), 39.5) == 0

def test_calibration_and_corrected_shape():
    X = json.load(open(os.path.join(V4OUT, "accel.json"))); c = X["calibration"]; U, C = X["uncorrected"], X["corrected"]
    assert 1.5 < c["eps0"] < 1.95 and c["eps1"] == 0.0 and abs(c["slope_t"]) < 2 and 0.3 < c["pub_share"] < 0.7
    assert abs(c["may_check"]["fye2026_err_c"]) < 0.05 < abs(c["may_check"]["fye2026_err_u"])      # operator reproduces the May table's FY2026
    assert c["may_check"]["mae_c"] < c["may_check"]["mae_u"]
    for k in ("p_by_2030", "p_by_2035", "p_by_2045"): assert C["base"][k] >= U["base"][k] - 0.005
    ratio = [C["debt"][str(y)][1] / U["debt"][str(y)][1] for y in (2027, 2028, 2030, 2033, 2035, 2045)]
    assert all(b > a for a, b in zip(ratio, ratio[1:])) and ratio[0] > 1                             # compounding: the gap widens with the curve
    assert C["IR"]["2035"][1] > U["IR"]["2035"][1]

def test_zero_correction_is_uncorrected_v4():
    c = M.calib(2026); a = M.simulate(c, 200, np.random.default_rng(3)); c2 = M.calib(2026); c2.update(eps0=0.0, eps_sig=0.5)
    b = M.simulate(c2, 200, np.random.default_rng(3)); assert np.allclose(a["IR"], b["IR"]) and np.allclose(a["Dp"], b["Dp"])
    c3 = M.calib(2026); c3.update(eps0=1.7, eps_sig=0.0, pub_share=0.5); d = M.simulate(c3, 200, np.random.default_rng(3))
    assert (d["Dp"] + d["IG"])[:, 35].mean() > (a["Dp"] + a["IG"])[:, 35].mean() and np.allclose(a["R"], d["R"])

def test_uncorrected_headline_unchanged():
    R = json.load(open(os.path.join(V4OUT, "results.json")))["base"]; assert abs(R["p_by_2035"] - 0.77) < 0.02
