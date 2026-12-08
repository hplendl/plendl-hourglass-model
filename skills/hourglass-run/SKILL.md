---
name: hourglass-run
description: Run the Plendl Hourglass Model (Treasury/OMB net-interest edition with the v4 forecast section and the v3 sensitivity), sanity-check it against the last run, and publish the weekly refresh.
---
# Plendl Hourglass Model: weekly run

## Steps
1. `pip install -r requirements.txt` (once; the PDF also needs google-chrome or chromium).
2. `python -m pytest -q tests` must pass.
3. `python -m hourglass.run --out outputs/latest --refresh` (add `--refresh-v4` to re-run the v4 forecast model, the acceleration correction and the record scoring and `--refresh-v3` for the v3 sensitivity). It writes `Predictive_Hourglass_<date>.md` and `.pdf`, three charts, a 6-post thread draft and `build_result.json`.
4. Sanity-check against the previous `outputs/runs/<date>/build_result.json`:
   - FY2026 net I/R is 19.5% (net interest $1.052 T / receipts $5.403 T). Gross I/R (25.2%) is the labelled secondary line only.
   - A paradigm-shift month that moves more than about a year, or P(break) that moves more than a few points, needs an explanation (usually a data revision). The v4 section is the forecast (acceleration-corrected is the headline, uncorrected v4 is shown beside it); the build also scores every archived forecast against actuals (Debt to the Penny from the fiscaldata API, OMB/MTS) and archives this run's v4 record in `data/forecast_records/`. Never rewrite an archived record; add a new one. The deleted 2023-2025 X forecasts are not recoverable and not part of the archive. The v4 section is the forecast; P(break) by 2035 moving more than about 5 points needs the same.
5. To publish: `./update.sh` (tests, refresh, rebuild `outputs/latest`, archive `outputs/runs/<date>/`, commit, push).

## Rules
- Report calculated values only. No narrative, no adjectives like crisis or collapse.
- Net interest is the headline; gross interest is always labelled secondary. The three cases A/B/C stay equal-weight; the v4 model is the forecast section and the v3 model is a sensitivity section. Do not use the word "breaks" in the report (the build rejects it); write "break month".
- Every run produces the PDF as well as the markdown.
- Keep the disclaimer: not a Treasury, Federal Reserve, or CBO product; not financial, investment, budget, or policy advice.
- FRED is used only for CPI, M2 and the 10-year yield. State every approximation. FY2026 is preliminary; bump the hard-coded newest year when FY2027 data lands.
- Posting is never automatic; see hourglass-x-thread.
