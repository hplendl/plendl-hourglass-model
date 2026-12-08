---
name: hourglass-run
description: Run the Plendl Hourglass Model (Treasury/OMB net-interest edition with the inflation and rollover check), sanity-check it against the last run, and publish the weekly refresh.
---
# Plendl Hourglass Model: weekly run

## Steps
1. `pip install -r requirements.txt` (once; the PDF also needs google-chrome or chromium).
2. `python -m pytest -q tests` must pass.
3. `python -m hourglass.run --out outputs/latest --refresh` (add `--refresh-v3` to re-run the inflation/rollover model). It writes `Predictive_Hourglass_<date>.md` and `.pdf`, two charts, a 6-post thread draft and `build_result.json`.
4. Sanity-check against the previous `outputs/runs/<date>/build_result.json`:
   - FY2026 net I/R is 19.5% (net interest $1.052 T / receipts $5.403 T). Gross I/R (25.2%) is the labelled secondary line only.
   - A paradigm-shift month that moves more than about a year, or P(break) that moves more than a few points, needs an explanation (usually a data revision).
5. To publish: `./update.sh` (tests, refresh, rebuild `outputs/latest`, archive `outputs/runs/<date>/`, commit, push).

## Rules
- Report calculated values only. No narrative, no adjectives like crisis or collapse.
- Net interest is the headline; gross interest is always labelled secondary. The three cases A/B/C stay equal-weight; the inflation and rollover check is a report section only.
- Every run produces the PDF as well as the markdown.
- Keep the disclaimer: not a Treasury, Federal Reserve, or CBO product; not financial, investment, budget, or policy advice.
- FRED is used only for CPI, M2 and the 10-year yield. State every approximation. FY2026 is preliminary; bump the hard-coded newest year when FY2027 data lands.
- Posting is never automatic; see hourglass-x-thread.
