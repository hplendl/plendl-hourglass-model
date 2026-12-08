# Predictive Hourglass Model - Trend-Line Run, 2000+ Lookback

Run date: 7 December 2026. Trend lines fitted over FY2000-FY2026. Projection starts 1 October 2026.

## Headline

- Net interest (Treasury/OMB, headline): FY2026 $1.052 T = **19.5%** of receipts $5.403 T (preliminary).
- Gross interest including interest credited to trust funds (secondary line, not the headline): $1.360 T = 25.2% of receipts. Net interest excludes the trust-fund interest; as the funds draw down, the bonds they redeem are paid from general revenue.
- Debt to the Penny $40.808 T (04 Dec 2026). Purchasing power of a year-2000 dollar: 51.0 cents (CPI-U).

## Methodology

This exercise calculates values from measured historic trend lines and extends them into new projected trends under pure status-quo inertia. Using the fixed recurrence relations, future values of every variable are obtained at successive points and moments in time. The moment the mathematics reveals a paradigm shift is the moment the calculated trend lines become parabolic - the location at which interest growth outruns revenue growth, even in nominal terms that already include inflation. Threshold markers are reference lines only; the shift is defined solely by the calculated trajectory.

The model runs the values: historic trend lines are measured, extended by calculation into future projected trends, and the resulting figures at each point and moment in time are reported without narrative.

### Historic data, FY2000-FY2026

| FY | Receipts $T | Outlays $T | Net interest $T | Primary deficit $T | Gross debt $T | Avg marketable rate % (Sep) | I/R % |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2000 | 2.025 | 1.789 | 0.223 | -0.459 | 5.67 | n/a | 11.0 |
| 2001 | 1.991 | 1.863 | 0.206 | -0.334 | 5.81 | 5.820 | 10.4 |
| 2002 | 1.853 | 2.011 | 0.171 | -0.013 | 6.23 | 4.629 | 9.2 |
| 2003 | 1.782 | 2.160 | 0.153 | +0.225 | 6.78 | 3.822 | 8.6 |
| 2004 | 1.880 | 2.293 | 0.160 | +0.252 | 7.38 | 3.710 | 8.5 |
| 2005 | 2.154 | 2.472 | 0.184 | +0.134 | 7.93 | 4.239 | 8.5 |
| 2006 | 2.407 | 2.655 | 0.227 | +0.022 | 8.51 | 4.868 | 9.4 |
| 2007 | 2.568 | 2.729 | 0.237 | -0.076 | 9.01 | 4.904 | 9.2 |
| 2008 | 2.524 | 2.983 | 0.253 | +0.206 | 10.02 | 3.665 | 10.0 |
| 2009 | 2.105 | 3.518 | 0.187 | +1.226 | 11.91 | 2.584 | 8.9 |
| 2010 | 2.163 | 3.457 | 0.196 | +1.098 | 13.56 | 2.401 | 9.1 |
| 2011 | 2.303 | 3.603 | 0.230 | +1.070 | 14.79 | 2.326 | 10.0 |
| 2012 | 2.450 | 3.527 | 0.220 | +0.856 | 16.07 | 2.103 | 9.0 |
| 2013 | 2.775 | 3.455 | 0.221 | +0.459 | 16.74 | 1.981 | 8.0 |
| 2014 | 3.021 | 3.506 | 0.229 | +0.256 | 17.82 | 2.037 | 7.6 |
| 2015 | 3.250 | 3.692 | 0.223 | +0.219 | 18.15 | 2.043 | 6.9 |
| 2016 | 3.268 | 3.853 | 0.240 | +0.345 | 19.57 | 1.996 | 7.3 |
| 2017 | 3.316 | 3.982 | 0.263 | +0.403 | 20.24 | 2.094 | 7.9 |
| 2018 | 3.330 | 4.109 | 0.325 | +0.454 | 21.52 | 2.365 | 9.8 |
| 2019 | 3.463 | 4.447 | 0.375 | +0.608 | 22.72 | 2.436 | 10.8 |
| 2020 | 3.421 | 6.517 | 0.345 | +2.750 | 26.95 | 1.635 | 10.1 |
| 2021 | 4.047 | 6.821 | 0.352 | +2.421 | 28.43 | 1.470 | 8.7 |
| 2022 | 4.897 | 6.272 | 0.476 | +0.898 | 30.93 | 1.994 | 9.7 |
| 2023 | 4.441 | 6.128 | 0.658 | +1.029 | 33.17 | 3.016 | 14.8 |
| 2024 | 4.920 | 6.735 | 0.880 | +0.935 | 35.46 | 3.392 | 17.9 |
| 2025 | 5.236 | 7.011 | 0.970 | +0.805 | 37.64 | 3.406 | 18.5 |
| 2026 (prelim.) | 5.403 | 7.396 | 1.052 | +0.941 | 40.17 | 3.518 | 19.5 |

Primary deficit = outlays - receipts - net interest (negative = primary surplus). I/R = net interest / receipts. FY2026 is marked preliminary pending final audited figures: receipts $5.403 T, outlays $7.396 T and deficit $1.992 T from the Monthly Treasury Statement Table 1 Year-to-Date through September 2026 (CBO Monthly Budget Review for September 2026 reported about $5.4 T receipts and a $2.0 T deficit); net interest $1.052 T from MTS Table 9 FYTD through September 2026. The Average Interest Rates dataset begins in FY2001, so the rate fit uses FY2001-FY2026.

### Fitted trend lines (OLS over FY2000-FY2026)

| Series | Fit | Fitted parameter | R^2 |
| --- | --- | --- | --- |
| Receipts | log-linear (CAGR) | 4.21% per year | 0.917 |
| Gross debt | log-linear (CAGR), reference only | 8.07% per year | 0.991 |
| Net interest | log-linear (CAGR), reference only | 5.99% per year | 0.721 |
| Average rate, total marketable (Sep) | linear OLS, FY2001-FY2026 | -0.0885 pp per year | 0.338 |
| Primary deficit as share of receipts | linear OLS | +1.220 pp of receipts per year (fitted FY2026 level 34.7%, actual 17.4%) | 0.174 |

Primary deficit handling: the dollar series changes sign (4 primary-surplus years, range -0.459 to +2.750 $T, standard deviation 0.710 $T), so a log-linear or CAGR fit is undefined. It is fitted as a share of receipts with linear OLS, which accepts negative values and scales with the revenue trend. The projection starts from the FY2026 actual share (17.4%) and moves along the fitted slope, so there is no jump to the fitted level at the start. Projected primary deficit = share x projected receipts.

Rate handling: the marketable average rate falls from 5.82% (FY2001) to 1.47% (FY2021) and rises to 3.52% (FY2026). A straight line over the full window has a negative slope and a low R^2. The three cases are reported with equal standing and differ only in the rate trend line: Case A uses the full-window slope as fitted, Case B holds the rate at its FY2026 level, Case C uses the slope fitted over FY2021-FY2026. The debt, interest, revenue and primary-deficit columns in the table are Case A.

### Recurrence relations (monthly steps, nominal, net-interest basis)

- I_t = D_t x r_t, where r_0 = FY2026 net interest / average gross debt FY2025-FY2026 = 2.703% (matches the historic I/R basis)
- D_t+1 = D_t + (I_t + s_t x R_t) / 12, with D_0 = $40.808 T (Debt to the Penny, 04 Dec 2026)
- R_t+1 = R_t x (1 + g_R)^(1/12), with R_0 = $5.403 T
- s_t+1 = s_t + b_s / 12
- r_t+1 = r_t + dr / 12
- q_t = I_t / R_t

## Calculated values (yearly points, 1 October)

| Point in time | Debt $T | Interest $T | Revenue $T | Primary deficit $T | Rate % | I/R % Case A | I/R % Case B | I/R % Case C |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Oct 2026 | 40.81 | 1.10 | 5.40 | +0.94 | 2.70 | 20.4 | 20.4 | 20.4 |
| Oct 2027 | 42.91 | 1.12 | 5.63 | +1.05 | 2.61 | 19.9 | 20.6 | 23.9 |
| Oct 2028 | 45.14 | 1.14 | 5.87 | +1.16 | 2.53 | 19.4 | 20.8 | 27.6 |
| Oct 2029 | 47.51 | 1.16 | 6.11 | +1.29 | 2.44 | 18.9 | 21.1 | 31.6 |
| Oct 2030 | 50.02 | 1.18 | 6.37 | +1.42 | 2.35 | 18.4 | 21.4 | 35.9 |
| Oct 2031 | 52.69 | 1.19 | 6.64 | +1.56 | 2.26 | 17.9 | 21.7 | 40.7 |
| Oct 2032 | 55.52 | 1.21 | 6.92 | +1.71 | 2.17 | 17.4 | 22.0 | 45.9 |
| Oct 2033 | 58.51 | 1.22 | 7.21 | +1.87 | 2.08 | 16.9 | 22.4 | 51.7 |
| Oct 2034 | 61.69 | 1.23 | 7.51 | +2.04 | 2.00 | 16.4 | 22.8 | 58.2 |
| Oct 2035 | 65.05 | 1.24 | 7.83 | +2.22 | 1.91 | 15.8 | 23.2 | 65.4 |
| Oct 2036 | 68.60 | 1.25 | 8.16 | +2.42 | 1.82 | 15.3 | 23.6 | 73.5 |
| Oct 2037 | 72.36 | 1.25 | 8.50 | +2.62 | 1.73 | 14.7 | 24.1 | 82.6 |
| Oct 2038 | 76.33 | 1.25 | 8.86 | +2.84 | 1.64 | 14.1 | 24.6 | 92.9 |
| Oct 2039 | 80.53 | 1.25 | 9.23 | +3.07 | 1.55 | 13.5 | 25.1 | 104.5 |
| Oct 2040 | 84.96 | 1.24 | 9.62 | +3.32 | 1.46 | 12.9 | 25.7 | 117.6 |
| Oct 2041 | 89.64 | 1.23 | 10.02 | +3.58 | 1.38 | 12.3 | 26.3 | 132.6 |
| Oct 2042 | 94.57 | 1.22 | 10.45 | +3.86 | 1.29 | 11.7 | 26.9 | 149.6 |
| Oct 2043 | 99.77 | 1.20 | 10.89 | +4.15 | 1.20 | 11.0 | 27.5 | 168.9 |
| Oct 2044 | 105.25 | 1.17 | 11.34 | +4.47 | 1.11 | 10.3 | 28.1 | 191.1 |
| Oct 2045 | 111.02 | 1.13 | 11.82 | +4.80 | 1.02 | 9.6 | 28.8 | 216.4 |
| Oct 2046 | 117.09 | 1.09 | 12.32 | +5.15 | 0.93 | 8.9 | 29.5 | 245.5 |
| Oct 2047 | 123.48 | 1.04 | 12.84 | +5.52 | 0.84 | 8.1 | 30.2 | 278.9 |
| Oct 2048 | 130.20 | 0.98 | 13.38 | +5.92 | 0.76 | 7.4 | 31.0 | 317.4 |
| Oct 2049 | 137.27 | 0.92 | 13.94 | +6.34 | 0.67 | 6.6 | 31.7 | 362.0 |
| Oct 2050 | 144.69 | 0.84 | 14.53 | +6.78 | 0.58 | 5.8 | 32.5 | 413.5 |
| Oct 2051 | 152.48 | 0.75 | 15.14 | +7.25 | 0.49 | 4.9 | 33.3 | 473.4 |
| Oct 2052 | 160.66 | 0.65 | 15.77 | +7.75 | 0.40 | 4.1 | 34.2 | 543.1 |
| Oct 2053 | 169.25 | 0.53 | 16.44 | +8.28 | 0.31 | 3.2 | 35.0 | 624.4 |
| Oct 2054 | 178.25 | 0.40 | 17.13 | +8.83 | 0.22 | 2.3 | 35.9 | 719.6 |
| Oct 2055 | 187.68 | 0.26 | 17.85 | +9.42 | 0.14 | 1.4 | 36.8 | 831.2 |

In Case A the calculated ratio reaches zero in May 2057, because the fitted rate line reaches zero.

## Chart

![Interest-to-revenue ratio](Predictive_Hourglass_2026-12-07_chart.png)

*Values are calculated from historic trend lines extended into projected trends. The paradigm-shift point is the calculated moment at which the trend lines become parabolic.* The 25%, 30% and 40% lines are reference lines only.

## Forecast (v4 model)

The forecast uses the v4 model (code in `hourglass/v4/`; full report `outputs/v4_cache/report.md` and `Predictive_Hourglass_v4_report.pdf`). Monte Carlo, 4,000 paths, seed 20261207. Receipts are real growth x CPI-U. Interest follows a rollover rate: 33.4% of marketable debt reprices each year to a market rate = real 10-year rate + inflation + term premium. The real-rate centre is 2.05 pp (FY1990-2026 average excluding FY2009-2021, floored at today's 1.63 pp). Term premium: 2.5 bp per pp of public debt/GDP plus 10 bp per pp of deficit/GDP above FY2026 levels (ranges from Laubach 2009 and Gamber and Seliski, CBO 2019; quoted from memory, with sensitivities). The real rate moves with real GDP growth; real receipts growth is capped at the real growth of non-interest outlays (no policy change assumed). Net interest is the headline; gross interest is the secondary line.

- **P(break) by 2030 / 2035 / 2045: 44% / 77% / 99%.** Break month: 10th percentile Dec 2029, median Mar 2031, 90th percentile Aug 2039.
- Test (all three, every later month through Sep 2050): interest plus mandatory outlays above receipts; effective rate above nominal receipts growth; I/R first and second differences positive.
- Net I/R reaches 30% in FY2032 and 40% in FY2036 (median). On the original weekly identity (gross debt x average marketable rate), 30% in FY2028 and 40% in FY2033; gross debt passes $60 T in FY2033.

| FY | Net I/R % median (10th-90th) | Gross I/R % (secondary) | Old-identity I/R % | Avg marketable rate % | Deficit / receipts % median (10th-90th) |
| --- | --- | --- | --- | --- | --- |
| 2030 | 28.2 (25.6-32.5) | 33.2 | 36.1 | 4.52 | 50 (44-66) |
| 2035 | 38.9 (29.7-58.5) | 43.3 | 47.7 | 5.15 | 67 (49-114) |
| 2045 | 99.7 (51.6-318.0) | 103.8 | 118.6 | 8.09 | 143 (72-434) |

Sensitivities (no feedback, low and high feedback, other real-rate anchors, no correlation, uncapped receipts) and backtests from FY2010, FY2015 and FY2019 are in `outputs/v4_cache/report.md`, with a reconciliation against the September-November 2026 weekly reports, the FRED edition and the template cases.

![v4 fan chart](Predictive_Hourglass_2026-12-07_v4_fan.png)

*Median and percentile bands of net I/R across 4,000 paths (v4); grey dashed line = v3 median.*


## Sensitivity: v3 inflation and rollover model (superseded by v4 for the forecast)

This section separates inflation from real growth and lets the interest rate catch up as debt is refinanced. It uses the v3 model (Monte Carlo, 4,000 paths, seed 20261207; code in `hourglass/v3/`). Net interest is the headline; gross interest (including interest credited to trust funds) is the secondary line.

### Receipts: real versus nominal growth, FY2000-FY2026

- Nominal receipts growth: 3.85% per year (endpoint-to-endpoint, $2.025 T to $5.403 T). The template's fitted receipts trend is 4.21% per year nominal.
- CPI-U inflation over the same fiscal years: 2.58% per year.
- Real receipts growth: 1.24% per year.
- **CPI share of nominal receipts growth: 67%** (ratio of log growth rates). Inflation therefore supplies about two-thirds of the nominal growth that the three cases extend.
- Purchasing power of a year-2000 dollar: 51.0 cents (CPI-U, 2026-10, BLS via FRED CPIAUCSL; display only).

### Effective rate versus receipts growth, FY2026

- Net interest / debt held by the public, prior year-end (effective rate r): **3.49%**. Receipts growth in FY2026: **3.19%**. Average marketable rate (Sep): 3.518%.
- Net interest $1.052 T = 19.5% of receipts (headline). Gross interest including trust-fund interest $1.360 T = 25.2% (secondary).
- Receipts growth in a single year ranges widely, so the r versus g comparison is one reading, not a trend.

### Repricing of the debt (why interest lags inflation)

- Treasury weighted average maturity of marketable debt: **71 months**; bills are 23% of marketable debt.
- Share of the stock that reprices per year: **33.4%** (1/WAM alone would give 16.9%).
- About 90% of the September 2026 debt has repriced after 5.7 years in the model (about FY2032). The actual maturity ladder (MSPD, 30 Nov 2026): 35% matures within 1 year, 69% within 5 years.

### Probability of a break and the deficit path

- Break test (all three required): interest plus mandatory outlays above receipts; effective rate above nominal receipts growth; I/R rising with a positive first difference, in every month from the break onward.
- **P(break) by 2030 / 2035 / 2045: 4% / 28% / 28%.** Earliest 10% of paths: Jun 2031. No break through Sep 2050: 72% of paths.
- Sensitivity: with the real rate held at today's level, P(break) by 2035 is 42%.

| FY | Net I/R % median (10th-90th) | Gross I/R % median (secondary) | Deficit / receipts % median (10th-90th) | Interest share of deficit % median |
| --- | --- | --- | --- | --- |
| 2026 actual | 19.5 | 25.2 | 36.9 | 52.8 |
| 2030 | 23.8 (20.5-29.6) | 28.4 | 46.0 (33.6-62.9) | 51.9 |
| 2035 | 22.5 (14.6-40.3) | 25.9 | 50.9 (22.5-96.6) | 44.8 |
| 2045 | 26.6 (9.3-81.5) | 28.6 | 69.5 (7.7-198.8) | 40.9 |

Paths follow smooth trends with no recession shocks. Backtests from FY2010, FY2015 and FY2019 are in `outputs/v3_cache/report.md`; the model has under-forecast the 2022-24 rise in interest, so treat the figures as ranges.

![v3 fan chart](Predictive_Hourglass_2026-12-07_v3_fan.png)

*Median and percentile bands of net I/R across paths (v3). Source files: `outputs/v3_cache/results.json`, `outputs/v3_cache/report.md`.*

## Social Security trustees note

The 2026 Social Security Trustees Report (released 9 June 2026, intermediate assumptions) projects these trust fund depletion dates:

| Trust fund | Projected depletion | Payable after depletion |
| --- | --- | --- |
| Social Security retirement (OASI) | Q4 2032 | 78% of scheduled benefits |
| Medicare Hospital Insurance (HI) | Q2 2033 | Less than full scheduled benefits |
| Social Security combined (OASDI) | Q3 2034 | 83% of scheduled benefits |

The trust funds hold special-issue Treasury securities ($2.56 T combined at the end of 2025). Redeeming them requires cash from general revenue or new public borrowing, so interest credited to the funds becomes a cash cost as they draw down. That is why the gross-interest line is shown next to the net headline. Sources: [2026 Trustees Report highlights](https://www.ssa.gov/oact/tr/2026/II_A_highlights.html); [SSA press release, 9 June 2026](https://www.ssa.gov/news/en/press/releases/2026-06-09.html).

## Sources

- OMB Historical Tables, FY2027 Budget, Table 1.1 (receipts, outlays, FY2000-FY2025) and Table 3.1 (net interest): https://www.govinfo.gov/app/collection/budget/2027/BUDGET-2027-TAB
- Treasury Fiscal Data, Historical Debt Outstanding (gross debt at 30 September, FY2000-FY2026): https://fiscaldata.treasury.gov/datasets/historical-debt-outstanding/
- Treasury Fiscal Data, Average Interest Rates on U.S. Treasury Securities (Total Marketable, September, FY2001-FY2026): https://fiscaldata.treasury.gov/datasets/average-interest-rates-treasury-securities/
- Treasury Fiscal Data, Debt to the Penny (04 December 2026): https://fiscaldata.treasury.gov/datasets/debt-to-the-penny/
- Treasury Fiscal Data, Monthly Treasury Statement Table 1 and Table 9 (FY2026 through September 2026): https://fiscaldata.treasury.gov/datasets/monthly-treasury-statement/
- CBO, Monthly Budget Review: September 2026 (FY2026 receipts and deficit, preliminary cross-check): https://www.cbo.gov/publication/61985

## Status of the work

Published series at stated vintages. Recurrences are accounting identities extended along fitted trend lines; no policy change, feedback adder or overlay is applied. Values are nominal and include inflation. Not a Treasury, Federal Reserve, or CBO product. Not investment, budget, or policy advice.

## Calculated paradigm-shift point

| Case | Calculated paradigm-shift point |
| --- | --- |
| Case A: all trend lines fitted 2000-2026 | None through September 2066 |
| Case B: rate held at FY2026 level (dr = 0) | None through September 2066 |
| Case C: rate slope fitted 2021-2026 only (+0.424 pp/yr) | July 2036 (I/R 71.4%) |

Run date: 7 December 2026. Data: Debt to the Penny 04 Dec 2026; Average Interest Rates through September 2026; MTS through September 2026.

Test used: g_q(t) = 12 x ln(q_t+1 / q_t), the annualized growth of interest minus the growth of revenue, and a(t) = g_q(t) - g_q(t-1), the second derivative of ln q. The paradigm-shift point is the first month from which, for every remaining month of the 40-year computation horizon (October 2026 to September 2066), both g_q(t) > 0 and a(t) > 0. Months with a non-positive ratio fail the test.
