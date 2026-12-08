# Forecast-record archive

Dated forecasts the Hourglass model is scored against. Nothing here is edited after the fact; a new record is added, never rewritten.

| File | Contents |
|---|---|
| `may_2026_table.csv`, `may_2026_table.pdf` | Harry Plendl's 12 May 2026 table (revenue, net interest, I/R, gross debt; 2010 and 2020 history, 2025-2032), transcribed exactly from the PDF |
| `weekly_reports.csv` | Debt, interest, revenue and I/R paths printed in the weekly reports of 15 Sep, 4 Oct, 4 Nov, 16 Nov and 23 Nov 2026 (row k = initialization date + k years; interest on the model identity gross debt x rate) |
| `report_summaries.csv` | Headline dates of those reports, the FRED-edition runs (27 Oct - 1 Dec 2026) and the 7 Dec 2026 template cases A/B/C |
| `v4_<date>.csv` | The v4 model's median paths on that date, uncorrected and acceleration-corrected (one file is added by each weekly run) |

Schema of the long files: `record_id, record_date, source, fy, as_of, revenue_T, interest_T, ir_pct, gross_debt_T, interest_basis`. A blank `as_of` means the fiscal year end (30 September of `fy`).
Earlier forecasts from 2023-2025 were published on X and have been deleted; they are not part of this archive and no attempt is made to recover them.

Actuals: OMB Historical Tables (FY2027 Budget), Monthly Treasury Statement, and Treasury Fiscal Data Debt to the Penny (`../dtp_daily.csv`, refreshed from the fiscaldata API each weekly run).
Not a Treasury, Federal Reserve, or CBO product. Not financial, investment, budget, or policy advice.
