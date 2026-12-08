import json, os, numpy as np
from hourglass.paths import V4OUT

def test_v4_cache_consistent():
    R = json.load(open(os.path.join(V4OUT, "results.json"))); B = R["base"]
    assert B["n"] == 4000 and B["p_by_2030"] <= B["p_by_2035"] <= B["p_by_2045"] <= 1
    assert abs(R["fan"]["2026"][2] - 19.465) < 0.01                      # FY2026 net I/R, headline
    assert abs(R["fan_gross"]["2026"][2] - 25.18) < 0.05                 # gross, secondary
    assert R["deficit_trend_down_share"] == 0.0                          # no deficit decline without a policy change
    assert R["calib"]["rho_center"] >= R["calib"]["rhoT"]                # real-rate centre floored at today's level
    for f in ("hourglass_v4_fan.png", "report.md", "Predictive_Hourglass_v4_report.pdf"): assert os.path.getsize(os.path.join(V4OUT, f)) > 10000

def test_v4_simulate_small():
    from hourglass.v4 import model_v4 as M
    c = M.calib(2026); A = M.simulate(c, 200, np.random.default_rng(0))
    assert np.allclose(A["IR"][:, 26], 19.465, atol=0.01)
    assert (A["TP"][:, 27:] >= -0.5).all() and (A["rm"][:, 30] > 3.5).mean() > 0.9   # rates rise from 3.52% as debt reprices
    nofb = M.calib(2026, beta_d=0, beta_s=0); A0 = M.simulate(nofb, 200, np.random.default_rng(0))
    assert np.median(A0["rm"][:, 45]) < np.median(A["rm"][:, 45])         # feedback raises the rate path
