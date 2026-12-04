import datetime as dt, math
from hourglass.model import Trend, run, paradigm_shift, ols

def test_identity_and_debt_step():
    t = Trend(D0=40.0, r0=3.0, R0=5.0, s0=0.2, gR=0.04, bs=0.0, dr=0.0, months=24)
    rows = run(t)
    assert math.isclose(rows[0]["I"], 1.2)                       # I = D x r
    assert math.isclose(rows[1]["D"], 40 + (1.2 + 0.2 * 5) / 12)  # D += (I + sR)/12
    assert math.isclose(rows[12]["R"], 5 * 1.04, rel_tol=1e-9)    # R compounds at g_R

def test_paradigm_shift_rising_rate_vs_flat():
    base = dict(D0=40.0, r0=3.0, R0=5.0, s0=0.2, gR=0.04, bs=0.0, months=480)
    assert paradigm_shift(run(Trend(dr=0.4, **base))) is not None
    assert paradigm_shift(run(Trend(dr=-0.1, **base))) is None

def test_ols():
    a, b, r2 = ols([0, 1, 2, 3], [1, 3, 5, 7])
    assert math.isclose(b, 2) and math.isclose(r2, 1)

def test_purchasing_power_display_only():
    from hourglass.data import purchasing_power
    raw = {"CPIAUCSL": [("1999-12-01", 1.0), ("2000-01-01", 100.0), ("2000-07-01", 100.0), ("2010-01-01", 125.0), ("2026-10-01", 200.0)]}
    pp = purchasing_power(raw, 2000)
    assert pp[0] == ("2000-01-01", 100.0) and math.isclose(pp[-1][1], 50.0) and math.isclose(pp[2][1], 80.0)
