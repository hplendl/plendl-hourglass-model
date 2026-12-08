"""Checks on the cached Treasury/OMB data and the inflation/rollover section (no network)."""
import tempfile
from hourglass import history as H

def test_net_interest_headline_fy2026():
    assert abs(H.NI[2026] - 1.052) < 0.005 and abs(H.REC[2026] - 5.403) < 0.005
    assert abs(H.IR[2026] - 19.5) < 0.1                      # net interest / receipts (Treasury/OMB)

def test_v3_section_and_gross_secondary_line():
    from hourglass import v3check
    md, f = v3check.build(tempfile.mkdtemp(), "T", fit_gR=H.gR)
    assert abs(f["irg26"] - 25.2) < 0.1 and abs(f["gross26"] - 1.360) < 0.005   # gross incl. trust-fund interest
    assert 60 < f["cpi_share"] < 75 and f["p2035"] > f["p2030"]
    assert "does not replace the three cases" in md and "secondary" in md
