"""FRED (St. Louis Fed) is used ONLY for supplementary series: CPI-U (CPIAUCSL), M2 (M2SL) and the 10-year yield (GS10).
Receipts, outlays, interest and debt come from Treasury and OMB (see treasury.py). No API key is needed."""
import csv, io, os, time
import requests
from .paths import DATA

SERIES = {"CPIAUCSL": "CPI-U, all items, seasonally adjusted (monthly)", "M2SL": "M2 money stock (monthly)", "GS10": "10-year Treasury constant maturity yield (monthly)"}

def _get(url, tries=4):
    for i in range(tries):
        try:
            # FRED's CDN stalls some default library user agents; a plain curl-style header works.
            r = requests.get(url, headers={"User-Agent": "curl/8.5.0", "Accept": "*/*"}, timeout=60); r.raise_for_status(); return r.text
        except Exception:
            if i == tries - 1: raise
            time.sleep(2 * (i + 1))

def refresh(series=SERIES, data=DATA):
    """Download each series and cache it as data/<ID>.csv (observation_date,<ID>). Returns {id: last observation date}."""
    out = {}
    for s in series:
        txt = _get(f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={s}")
        rows = [r for r in csv.reader(io.StringIO(txt))]
        assert rows[0][1] == s and len(rows) > 100, s
        open(os.path.join(data, f"{s}.csv"), "w", newline="").write(txt if txt.endswith("\n") else txt + "\n")
        out[s] = max(r[0] for r in rows[1:] if r[1] not in ("", "."))
    return out
