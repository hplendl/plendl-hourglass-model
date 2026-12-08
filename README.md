# Plendl Hourglass Model (Treasury/OMB edition)

An open, reproducible US federal fiscal runway model by Harry Plendl. It reads public Treasury and OMB data, fits historic trend lines, extends
them with fixed accounting recurrences, and reports when the interest-to-revenue ratio "turns parabolic". Since 7 December 2026 it also reports an
**inflation and rollover check** that separates inflation from real growth and lets the interest rate catch up as debt is refinanced.

The goal is for anyone to **check the math and watch the trends**. Every number in a run comes from the cached source files in [`data/`](data/).

- Full prompt (do it yourself or with any AI assistant): [PROMPT.md](PROMPT.md)
- Latest run: [outputs/latest/Plendl_Hourglass_Model_report.pdf](outputs/latest/Plendl_Hourglass_Model_report.pdf) ([markdown](outputs/latest/report.md)); v4 forecast detail: [outputs/v4_cache/report.md](outputs/v4_cache/report.md) ([PDF](outputs/v4_cache/Predictive_Hourglass_v4_report.pdf)); v3 sensitivity detail: [outputs/v3_cache/report.md](outputs/v3_cache/report.md)
- Skills (agent instructions used to run and share the model): [skills/](skills/README.md)
- Archive of dated runs: [outputs/runs/](outputs/runs/) (refreshed weekly)

> **Not financial advice.** This is an arithmetic exercise on published series under pure status-quo inertia.
> It is not a Treasury, Federal Reserve, or CBO product and is not investment, budget, or policy advice.

## Video walkthrough

A 5.5-minute narrated explainer of the model, what the November 30, 2026 run's figures mean (recorded on the earlier FRED edition, before the 7 December 2026 switch to Treasury/OMB net interest), and the case for action.

- [Watch the video on GitHub](https://github.com/hplendl/plendl-hourglass-model/blob/main/docs/video/Hourglass_Explainer.mp4)
- [MP3](docs/video/Hourglass_Explainer.mp3)
- [Transcript](docs/video/transcript.md)

## Run it

```bash
git clone https://github.com/hplendl/plendl-hourglass-model
cd plendl-hourglass-model
pip install -r requirements.txt            # also needs google-chrome or chromium for the PDF
python -m hourglass.run --out my_run                 # builds from the cached data in data/
python -m hourglass.run --out my_run --refresh       # first re-download Treasury and FRED (CPI, M2, GS10) data
python -m hourglass.run --out my_run --refresh-v3    # also re-run the v3 sensitivity model (a few seconds)
python -m hourglass.run --out my_run --refresh-v4    # also re-run v4, the acceleration correction, its report and PDF, and archive this run's v4 record (about 15 s)
python -m pytest -q tests
```

Output (`Predictive_Hourglass_<date>`): `.md`, `.pdf`, `_chart.png`, `_v4_fan.png`, `_v3_fan.png`, a 6-post thread draft (`thread_<date>.txt`), `build_result.json`. No API key is needed. Nothing is posted anywhere.

## Net interest versus gross interest (read this first)

- **Headline: net interest** (Treasury/OMB). FY2026: $1.052 T on receipts of $5.403 T = **19.5%**. This is the measure OMB, CBO and Treasury report.
- **Secondary line: gross interest** = net interest plus interest the government credits to its own trust funds (Treasury Interest Expense dataset). FY2026: $1.360 T = **25.2%** of receipts. It is shown beside the headline and never replaces it.
- Why both: trust-fund interest is paid from one government account to another, so it is left out of the net figure. As Social Security and other funds draw down, the bonds they redeem are paid from general revenue, so that interest turns into a cash cost. The gap between the two lines is that pressure.
- Earlier editions of this repo (to 1 December 2026) used FRED's interest-outlay series, which counted trust-fund interest and so reported the 25.2% figure as the headline. Those runs remain in `outputs/runs/` for the record; they are not comparable with the net figures.

## Data

| Source | What | Role |
| --- | --- | --- |
| [OMB Historical Tables](https://www.whitehouse.gov/omb/information-resources/budget/historical-tables/) 1.1, 3.1, 7.1, 8.1 | Receipts, outlays, net interest, debt held by the public, mandatory and discretionary outlays, FY2000-FY2025 | Headline history |
| [Monthly Treasury Statement](https://fiscaldata.treasury.gov/datasets/monthly-treasury-statement/) Tables 1 and 9 | FY2026 receipts, outlays and net interest (preliminary, through September 2026) | Newest fiscal year |
| [Debt to the Penny](https://fiscaldata.treasury.gov/datasets/debt-to-the-penny/) | Total public debt, daily | Starting debt D0 |
| [Historical Debt Outstanding](https://fiscaldata.treasury.gov/datasets/historical-debt-outstanding/) | Gross debt at each 30 September | Debt history |
| [Average Interest Rates](https://fiscaldata.treasury.gov/datasets/average-interest-rates-treasury-securities/) | Total marketable, September | Rate trend |
| [Interest Expense on the Debt Outstanding](https://fiscaldata.treasury.gov/datasets/interest-expense-debt-outstanding/) | Interest incl. trust-fund interest | Gross-interest secondary line |
| [MSPD Table 3](https://fiscaldata.treasury.gov/datasets/monthly-statement-public-debt/), Treasury Quarterly Release | Maturity ladder, bills share, average maturity (71 months) | Repricing share |
| FRED: [CPIAUCSL](https://fred.stlouisfed.org/series/CPIAUCSL), [M2SL](https://fred.stlouisfed.org/series/M2SL), [GS10](https://fred.stlouisfed.org/series/GS10) | CPI-U, M2, 10-year yield | **Supplementary only** (inflation section). FRED is not used for receipts, outlays, interest or debt |

`--refresh` re-downloads Debt to the Penny, Historical Debt Outstanding, Average Interest Rates and the three FRED series. The OMB tables (annual), MTS Tables 1 and 9, Interest Expense and MSPD Table 3 are updated by hand when a new fiscal year or month is published (download with `curl -g`, because the API uses `page[size]`); `history.py` and `build.py` take FY2026 as the newest year and need a bump when FY2027 data lands.

## The math: three equal-weight cases

Fiscal years end 30 September; history runs FY2000 to FY2026.

- Primary deficit: `P_y = outlays_y - receipts_y - net_interest_y`; interest-to-revenue `q_y = net_interest_y / receipts_y`.
- Trend lines (OLS, FY2000-FY2026): receipts log-linear (`g_R = e^slope - 1`); September average marketable rate linear (`dr` pp/yr, FY2001-FY2026); primary-deficit share `s = P/R` linear (`b_s`/yr).

Recurrences, monthly, nominal:

```
I_t   = D_t * r_t
D_t+1 = D_t + (I_t + s_t * R_t) / 12
R_t+1 = R_t * (1 + g_R)^(1/12)
s_t+1 = s_t + b_s / 12
r_t+1 = r_t + dr / 12
q_t   = I_t / R_t
```

The start is Debt to the Penny (D0), FY2026 receipts, the actual FY2026 deficit share, and r0 = FY2026 net interest / average FY2025-FY2026 gross debt. Cases: **A** all trends fitted over the full window; **B** rate held flat; **C** rate slope fitted from FY2021 only.

**Paradigm-shift point:** with `g_q(t) = 12 ln(q_{t+1}/q_t)` and `a(t) = g_q(t) - g_q(t-1)`, the first month from which every remaining month of the 40-year horizon has `g_q > 0` and `a > 0`: interest growth outruns revenue growth and the gap itself keeps widening. 25/30/40% lines are reference only. 7 Dec 2026: A none, B none, C July 2036 (I/R 71.4%).

## Forecast: v4 model with acceleration correction (hourglass/v4)

The forecast section of each report comes from the v4 model ([`hourglass/v4/`](hourglass/v4/), Monte Carlo, 4,000 paths, seed 20261207). It keeps the v3 rollover machinery (33.4% of marketable debt reprices each year) and adds:

- **Real-rate anchor outside zero rates:** the average ex-post real 10-year rate (GS10 minus CPI-U, fiscal-year averages) over FY1990-2026 excluding FY2009-2021 = 2.05 pp; the centre is the larger of that and today's 1.63 pp, approached at 20% per year.
- **Bond-market feedback (term premium):** +2.5 bp per pp of debt held by the public / GDP and +10 bp per pp of deficit / GDP above FY2026 levels (100.6% and 6.2%), within the ranges of Laubach (2009) and Gamber and Seliski (CBO, 2019). Coefficients are quoted from memory of those papers; sensitivities at 0, half and double are in the v4 report.
- **Correlated draws:** the real rate moves one for one with the real GDP growth draw, so high growth does not pair with falling rates.
- **No deficit decline without policy:** real receipts growth is capped at the real growth of non-interest outlays; mandatory outlays follow their real trend (3.55% per year) with 60% COLA indexing.

Uncorrected, 7 Dec 2026: **P(break) by 2030 / 2035 / 2045 = 44% / 77% / 99%**; break month 10th percentile Dec 2029, median Mar 2031. Net I/R median 28% (2030), 39% (2035), 100% (2045).

**Forecast record and acceleration correction (added 7 Dec 2026).** [`data/forecast_records/`](data/forecast_records/) archives dated forecasts: Harry Plendl's 12 May 2026 table (with the source PDF), the weekly reports of 15 Sep to 23 Nov 2026, the FRED-edition runs, the 7 Dec template cases, and each run's v4 median paths. Every weekly run scores them (`hourglass/v4/records.py`): Debt to the Penny from the fiscaldata API (cached in `data/dtp_daily.csv`; `HG_NO_NET=1` uses the cache) and OMB/MTS actuals, with the error in debt, interest, receipts and I/R and the lead or lag in months. The May table's FY2026 revenue and net interest were close (5.40 vs 5.403; 1.10 vs 1.052), but its debt was low: 39.50 vs 40.17 at FYE2026, actual debt 3.7 months ahead of its path, 5.1 months ahead on 4 Dec 2026. `hourglass/v4/accel.py` turns that into a correction: extra debt accrual of 1.74 pp a year on prior gross debt (calibrated so the May table matches FY2026; it corresponds to FY2026 debt growth of 6.73% vs 5.00% forecast; the non-deficit part of debt growth averaged 1.46 pp over FY2010-26), half to interest-bearing public debt and half to trust funds, with a 0.55 pp per-path spread. It compounds with the debt curve and feeds the term premium; the fitted slope over time is not distinguishable from zero. Corrected, 7 Dec 2026: **P(break) = 51% / 83% / 99%**, break month 10th percentile Jul 2029, median Dec 2030. The correction rests on one fiscal year of one forecast; the method, a check against the daily debt series, sensitivities and limits are in [outputs/v4_cache/report.md](outputs/v4_cache/report.md). On the original weekly identity (gross debt x average marketable rate) I/R passes 30% in FY2028 and 40% in FY2033, close to the September-November 2026 weekly reports; on net interest the same lines are reached in FY2032 and FY2036. The v4 report reconciles the old weekly reports, the template cases, v3 and v4, and backtests from FY2010, FY2015 and FY2019 (the FY2010 origin misses badly; documented).

## Sensitivity: v3 inflation and rollover model (superseded by v4 for the forecast)

About two-thirds of nominal receipts growth since FY2000 is CPI-U inflation (3.85% nominal, 2.58% CPI-U, 1.24% real per year), so the nominal trend flatters the picture, and interest costs lag because existing debt reprices only as it matures. The v3 model ([`hourglass/v3/`](hourglass/v3/), Monte Carlo, 4,000 paths, fixed seed) projects:

- receipts as real growth x CPI-U; mandatory outlays indexed to inflation; interest from a **rollover rate**: each year a share *s* of marketable debt reprices to a market rate (real 10-year rate + inflation). *s* = 33.4% per year, from the 71-month weighted average maturity and the 23% bills share (1/WAM alone would give 16.9%); the actual maturity ladder (MSPD Table 3) is reported next to it;
- the effective rate versus receipts growth (FY2026: 3.49% vs 3.19%);
- **P(break) by 2030 / 2035 / 2045** (7 Dec 2026: 4% / 28% / 28%; earliest 10% of paths Jun 2031) where a break needs, in every month from then on, (a) interest plus mandatory outlays above receipts, (b) effective rate above nominal receipts growth, (c) I/R rising with a positive first difference;
- the deficit-to-receipts path (36.9% in FY2026; median 46% in 2030, 51% in 2035, 70% in 2045) and interest's share of the deficit, for net and gross I/R.

It is a range, not a date. Backtests from FY2010, FY2015 and FY2019 are in [outputs/v3_cache/report.md](outputs/v3_cache/report.md); the model under-forecast the 2022-24 rise in interest. Assumptions that are not sourced (3-month average bill maturity, 60% COLA-indexed mandatory share, flat intragovernmental holdings) are listed there.

## Sensitivity and validation checks (not headline cases; FRED-edition legacy code)

These checks were built on the earlier FRED edition and still run on it (`hourglass/legacy/`); they are not part of the weekly Treasury/OMB pipeline. Their revenue series is FRED `FYFR`, which matches the OMB/Treasury receipts used in the weekly run.

`python -m hourglass.sensitivity --out outputs/sensitivity` (add `--refresh` to re-download the cached public inputs in `data/sensitivity/`).
Cases A, B and C, their equal weighting and the paradigm-shift test are not changed by these checks. Output:
[outputs/sensitivity/sensitivity_report.md](outputs/sensitivity/sensitivity_report.md).

- **Method note: the revenue series includes Fed remittances.** Receipts (FRED `FYFR`, and MTS total receipts for the newest year) are total
  federal receipts. Fed deposits of earnings are a line inside them (OMB Historical Table 2.5, Miscellaneous Receipts; MTS Table 4 line 805), so the
  FY2000-FY2026 receipts trend contains the high-remittance years (FY2010-FY2022) and the near-zero years since FY2023. In the main cases they stay
  inside `R` and grow with it (FY2026: $10.5 B, 0.19% of receipts).
- **Fed remittance resumption (sensitivity).** The remittance part of revenue follows a sourced path instead: CBO Feb 2026 baseline (Table 4-3), OMB FY2027 Budget
  (Table 2.5, to FY2031), and a stated upper-bound assumption. The difference `d` is added to revenue and subtracted from the primary deficit (outlays unchanged), then
  the same recurrence and paradigm-shift test run. The report shows the shift month, I/R levels and the 30/40% reference crossings against each main case,
  and a fragility table (Case C's shift margin is very small, so its month moves by several months under small revenue changes).
- **Effective-rate catch-up check (validation).** Compares each case's rate path with the rate implied by repricing marketable debt at the current Treasury par
  curve over the average maturity (Treasury Bulletin FD-5), converted to the model's total-debt basis, with a CUSIP-level maturity-ladder cross-check (MSPD Table III).

## Approximations and known differences

- **Newest fiscal year.** FY2026 is preliminary: receipts, outlays and net interest are the September 2026 MTS fiscal-year-to-date figures.
- **Debt.** Gross debt is Treasury's Historical Debt Outstanding at 30 September; D0 is the latest Debt to the Penny value. r0 uses net interest over the average of the two year-end gross debt values; the v3 effective rate uses debt held by the public (OMB Table 7.1).
- **Rate trend.** Fitted on the September average rate on total marketable debt (FY2001-FY2026).
- **CPI for FY2026** averages 11 published months (BLS did not publish October 2025).

## Model history

- Early Oct 2026: annual threshold model with locked "accelerators" at 25/30/40% I/R and a displacement test (I > R - M).
- 14 Oct 2026 onward: trend-line model above (no adders); 2000+ lookback with Treasury/OMB data.
- 27 Oct to 1 Dec 2026: an open FRED edition (FRED interest outlays, which include trust-fund interest).
- 7 Dec 2026: back to Treasury/OMB net interest as the headline, gross interest as a labelled secondary line, and the v3 inflation and rollover check added. Later the same day: the v4 model (real-rate anchor outside zero rates, bond-market feedback, correlated draws) became the forecast section; v3 stays as a sensitivity. Same evening: forecast-record archive, per-run scoring against actuals, and the acceleration correction (corrected v4 is the headline, uncorrected v4 shown beside it).

## License

MIT. See [LICENSE](LICENSE).
