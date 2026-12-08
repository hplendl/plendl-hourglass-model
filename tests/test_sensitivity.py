# FRED-edition validation check (legacy modules in hourglass/legacy); not part of the weekly Treasury/OMB pipeline.
import math
from hourglass.legacy.model import Trend, run, paradigm_shift
from hourglass import sens_data as sd
from hourglass.sensitivity import run_delta, piecewise, smooth

T = Trend(D0=40.0, r0=3.0, R0=5.0, s0=0.2, gR=0.04, bs=0.0, dr=0.2, months=240)

def test_zero_delta_reproduces_main_model():
    a, b = run(T), run_delta(T, [0.0] * T.months)
    assert all(math.isclose(x["q"], y["q"], rel_tol=1e-12) and math.isclose(x["D"], y["D"], rel_tol=1e-12) for x, y in zip(a, b))
    assert paradigm_shift(a)["month"] == paradigm_shift(b)["month"]

def test_extra_revenue_lowers_ratio_and_debt():
    d = [0.05] * T.months
    a, b = run(T), run_delta(T, d)
    assert b[-1]["q"] < a[-1]["q"] and b[-1]["D"] < a[-1]["D"]
    ratio_only = run_delta(T, d, feedback=False)
    assert math.isclose(ratio_only[-1]["D"], a[-1]["D"], rel_tol=1e-12) and ratio_only[-1]["q"] < a[-1]["q"]

def test_piecewise_and_smooth():
    pts = {0: 1.0, 12: 3.0}
    assert math.isclose(piecewise(pts, 6, 0.04, 12), 2.0)
    assert math.isclose(piecewise(pts, 24, 0.04, 12), 3.0 * 1.04, rel_tol=1e-12)
    assert all(abs(v) < 1e-15 for v in smooth([0.0] * 100, 0.04))

def test_cached_public_inputs():
    cbo = sd.cbo_remittances()
    assert cbo[2031] == 0.094 and cbo[2036] == 0.176
    date, curve = sd.par_curve()
    y5, y7 = sd.interp(curve, 5.0), sd.interp(curve, 7.0)
    assert y5 <= sd.interp(curve, 65 / 12) <= y7 or y7 <= sd.interp(curve, 65 / 12) <= y5
    assert sd.fd5()[0][1] == 65

def test_fed_line_is_inside_total_receipts():
    c = sd.mts_receipt_components(2026)
    parts = sum(v[1] for k, v in c.items() if k in ("120", "130", "286", "314", "350", "405", "820"))
    assert math.isclose(parts, c["830"][1], rel_tol=1e-9) and c["805"][1] < c["820"][1]
