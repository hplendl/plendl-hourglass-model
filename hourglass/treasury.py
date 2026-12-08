"""Treasury Fiscal Data (keyless API) refresh of the weekly-changing source files. OMB Historical Tables and the Monthly Treasury
Statement files change once a year / once a month and are refreshed by hand (see README, "Data")."""
import json, os, urllib.parse, urllib.request
from .paths import DATA

FD = "https://api.fiscaldata.treasury.gov/services/api/fiscal_service"
FILES = {
    "dtp_latest.json": "/v2/accounting/od/debt_to_penny?sort=-record_date&page[size]=1",
    "hist_debt_outstanding.json": "/v2/accounting/od/debt_outstanding?filter=record_fiscal_year:gte:1999&sort=record_date&page[size]=100",
    "hist_avg_rates_sep.json": "/v2/accounting/od/avg_interest_rates?filter=security_desc:eq:Total Marketable,record_calendar_month:eq:09&sort=record_date&page[size]=100",
}

def refresh(data=DATA):
    """Download each file; keep the cached copy if a download fails or comes back empty. Returns {file: newest record_date or error}."""
    got = {}
    for f, path in FILES.items():
        url = FD + urllib.parse.quote(path, safe="/?=&:,-_.")
        try:
            j = json.load(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "curl/8.5.0"}), timeout=60))
            assert j.get("data"), "empty"
            json.dump(j, open(os.path.join(data, f), "w")); got[f] = max(x["record_date"] for x in j["data"])
        except Exception as e:
            got[f] = f"FAILED (cached copy kept): {e!r}"[:140]
    return got
