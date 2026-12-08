import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")            # cached source files (Treasury, OMB, FRED CPI/M2/GS10)
V3OUT = os.path.join(ROOT, "outputs", "v3_cache")   # v3 results.json, fan_cache.npz, fan chart, report.md
V4OUT = os.path.join(ROOT, "outputs", "v4_cache")   # v4 results.json, fan_cache.npz, fan chart, report.md, PDF
