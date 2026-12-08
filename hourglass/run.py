"""CLI: python -m hourglass.run --out outputs/latest [--date YYYY-MM-DD] [--refresh] [--refresh-v3] [--refresh-v4]

--refresh     re-download Debt to the Penny, Historical Debt Outstanding, Average Interest Rates (Treasury) and CPI, M2, GS10 (FRED);
              rebuild the receipts/CPI/M2 supplement table.
--refresh-v3  re-run the v3 inflation/rollover model (a few seconds) before building the report section.
--refresh-v4  re-run the v4 forecast model and its report/PDF (about 10 s) before building the forecast section.
Builds Predictive_Hourglass_<date>.md and .pdf, charts, a 6-post thread draft, plus stable-name copies (report.md,
Plendl_Hourglass_Model_report.pdf). Nothing is posted."""
import argparse, datetime as dt, os, runpy, shutil

def main(argv=None):
    ap = argparse.ArgumentParser(description="Plendl Hourglass Model (Treasury/OMB edition)")
    ap.add_argument("--out", default="outputs/latest"); ap.add_argument("--date", default=dt.date.today().isoformat())
    ap.add_argument("--refresh", action="store_true"); ap.add_argument("--refresh-v3", action="store_true"); ap.add_argument("--refresh-v4", action="store_true")
    a = ap.parse_args(argv)
    if a.refresh:
        from . import treasury, fred
        print("Treasury:", treasury.refresh()); print("FRED (CPI/M2/GS10 only):", fred.refresh())
        from . import supplement; supplement.build()
    os.environ["HG_RUN_DATE"] = a.date; os.environ["HG_OUT"] = os.path.abspath(a.out)
    if a.refresh_v3: os.environ["HG_REFRESH_V3"] = "1"
    if a.refresh_v4: os.environ["HG_REFRESH_V4"] = "1"
    runpy.run_module("hourglass.build", run_name="hourglass_build")
    tag = f"Predictive_Hourglass_{a.date}"
    shutil.copy(os.path.join(a.out, tag + ".md"), os.path.join(a.out, "report.md"))
    shutil.copy(os.path.join(a.out, tag + ".pdf"), os.path.join(a.out, "Plendl_Hourglass_Model_report.pdf"))

if __name__ == "__main__":
    main()
