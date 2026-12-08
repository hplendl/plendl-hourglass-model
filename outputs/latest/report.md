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

## Forecast (v4 model, acceleration-corrected)

The forecast uses the v4 model (code in `hourglass/v4/`; full report `outputs/v4_cache/report.md` and `Predictive_Hourglass_v4_report.pdf`). Monte Carlo, 4,000 paths, seed 20261207. Receipts are real growth x CPI-U. Interest follows a rollover rate: 33.4% of marketable debt reprices each year to a market rate = real 10-year rate + inflation + term premium. The real-rate centre is 2.05 pp (FY1990-2026 average excluding FY2009-2021, floored at today's 1.63 pp). Term premium: 2.5 bp per pp of public debt/GDP plus 10 bp per pp of deficit/GDP above FY2026 levels (ranges from Laubach 2009 and Gamber and Seliski, CBO 2019; quoted from memory, with sensitivities). The real rate moves with real GDP growth; real receipts growth is capped at the real growth of non-interest outlays (no policy change assumed). Net interest is the headline; gross interest is the secondary line.

**Acceleration correction.** The forecast record shows actual debt growing faster than forecast: the 12 May 2026 table had FY2026 debt growth of 5.00% against an actual 6.73%, with actual debt 3.7 months ahead of the table's path at FYE2026 and 5.1 months ahead on 2026-12-04. The correction adds 1.74 pp of debt accrual a year on prior gross debt (calibrated so the May table would have matched FY2026), compounding with the debt curve; method, checks and limits are below. The uncorrected v4 is shown for comparison.

- **P(break) by 2030 / 2035 / 2045 (corrected): 51% / 83% / 99%** (uncorrected 44% / 77% / 99%).
- Break month, corrected: 10th percentile Jul 2029, median Dec 2030, 90th percentile Jul 2037 (uncorrected Dec 2029, Mar 2031, Aug 2039).
- Test (all three, every later month through Sep 2050): interest plus mandatory outlays above receipts; effective rate above nominal receipts growth; I/R first and second differences positive.
- Net I/R reaches 30% in FY2031 and 40% in FY2035 (median; uncorrected FY2032 and FY2036). Gross debt passes $60 T in FY2032 (uncorrected FY2033).

| FY | Net I/R % corrected, median (10th-90th) | Net I/R % uncorrected | Gross I/R % corrected (secondary) | Gross debt $T corrected | Gross debt $T uncorrected | Avg marketable rate % corrected | Deficit / receipts % corrected |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2030 | 29.3 (26.6-33.7) | 28.2 | 35.3 | 54.6 | 51.3 | 4.57 | 51 (45-67) |
| 2035 | 43.4 (33.3-65.1) | 38.9 | 50.5 | 83.8 | 73.5 | 5.39 | 72 (53-121) |
| 2045 | 135.6 (71.2-417.6) | 99.7 | 149.3 | 231.4 | 179.7 | 9.32 | 178 (92-538) |

![v4 corrected and uncorrected paths](Predictive_Hourglass_2026-12-07_v4_corrected_fan.png)

*Median and 10th-90th percentile bands of net I/R and gross debt, v4 uncorrected (blue) and acceleration-corrected (green).*

## Forecast record vs actual

Actuals through 2026-12-04: Debt to the Penny $40.8077 T (first above $40 T on 2026-08-18); FY2026 receipts, net interest and I/R from OMB and the Monthly Treasury Statement (FY2026 preliminary). Error = actual minus forecast. Lead = months by which the actual debt is ahead of the forecast path (the forecast path reaches the actual value that many months later).

**Harry's 12 May 2026 table vs actuals** ($ T; I/R in %)

| FY | Revenue fc / act / err | Net interest fc / act / err | I/R fc / act / err (pp) | Gross debt fc / act / err | Debt as of |
|---|---|---|---|---|---|
| 2010 | 2.16 / 2.16 / +0.00 | 0.41 / 0.20 / -0.21 | 19.0 / 9.1 / -9.9 | 13.56 / 13.56 / +0.00 | 2010-09-30 |
| 2020 | 3.42 / 3.42 / +0.00 | 0.35 / 0.35 / -0.00 | 10.0 / 10.1 / +0.1 | 27.75 / 27.75 / -0.00 | 2020-12-31 (calendar year end (matches 31 Dec)) |
| 2025 | 5.24 / 5.24 / -0.00 | 0.97 / 0.97 / +0.00 | 19.0 / 18.5 / -0.5 | 37.62 / 37.64 / +0.02 | 2025-09-30 |
| 2026 | 5.40 / 5.40 / +0.00 | 1.10 / 1.05 / -0.05 | 20.0 / 19.5 / -0.5 | 39.50 / 40.17 / +0.67 | 2026-09-30 |

The 2010 interest value (0.41) is gross interest on the debt (net interest was 0.196); the 2020 debt value (27.75) is the 31 December 2020 level (FYE2020 was 26.945). Values are shown as transcribed.

**Debt path check: each record's forecast path vs actual debt**

| Record | Date | Actual at FYE2026 vs path: err / lead (months) | At first $40 T day (2026-08-18): path / err / lead | At latest (2026-12-04): path / actual / err / lead |
|---|---|---|---|---|
| Harry's 12 May 2026 table | 2026-05-12 | +0.67 / +3.7 | 39.27 / +0.77 / +4.5 | 39.88 / 40.81 / +0.92 / +5.1 |
| v4 median, uncorrected (2026-12-07) | 2026-12-07 | +0.00 / +0.0 | - | 40.57 / 40.81 / +0.24 / +1.3 |
| v4 median, acceleration-corrected (2026-12-07) | 2026-12-07 | +0.00 / +0.0 | - | 40.69 / 40.81 / +0.12 / +0.5 |
| report 15 Sep 2026 | 2026-09-15 | - | - | 40.51 / 40.81 / +0.30 / +1.7 |
| report 4 Oct 2026 | 2026-10-04 | - | - | 40.64 / 40.81 / +0.17 / +0.9 |
| report 4 Nov 2026 | 2026-11-04 | - | - | 40.74 / 40.81 / +0.07 / +0.3 |
| report 16 Nov 2026 | 2026-11-16 | - | - | 40.75 / 40.81 / +0.06 / +0.3 |
| report 23 Nov 2026 | 2026-11-23 | - | - | 40.80 / 40.81 / +0.01 / +0.1 |

The weekly reports are scored on the path they printed, starting from their own initialization debt, so their error is the shortfall in growth since that date. October to December carries seasonal deficits, so the short-window lead overstates the annual pace; the FYE2026 comparison (one full fiscal year) is the cleaner measure.

**Weekly reports: FY2026 interest and I/R as printed vs actual** (printed on gross debt x rate; actual net interest is the headline, gross interest the secondary line)

| Report | Printed interest | Actual net (error) | Actual gross | Printed I/R | Actual net I/R (error pp) |
|---|---|---|---|---|---|
| report 15 Sep 2026 | 1.39 | 1.052 (-0.34) | 1.360 | 25.2 | 19.5 (-5.7) |
| report 4 Nov 2026 | 1.43 | 1.052 (-0.38) | 1.360 | 26.4 | 19.5 (-6.9) |
| report 16 Nov 2026 | 1.45 | 1.052 (-0.40) | 1.360 | 26.4 | 19.5 (-6.9) |
| report 23 Nov 2026 | 1.45 | 1.052 (-0.40) | 1.360 | 26.9 | 19.5 (-7.4) |

![Forecast record vs actual](Predictive_Hourglass_2026-12-07_forecast_record.png)

*Gross debt: actual (black), the 12 May 2026 table (red), the weekly reports (grey) and the v4 medians of this run.*

## Acceleration correction: method, check and limits

**Acceleration correction (method).** The May 2026 table forecast FY2026 debt growth of 5.00%; actual gross debt grew 6.73% (FYE2025 37.638 to FYE2026 40.172).
The gap is 1.74 pp of debt growth, a debt lead of 3.7 months at FYE2026 (0.1 months at FYE2025, so the lead grew 3.6 months in one year, a time-warp factor of 1.30). Revenue and net interest in that table were close (see the table above); the miss is in debt.
Where it comes from (FY2026, $ T): gross debt rose 2.53; the budget deficit was 1.99; other financing of public debt 0.27; trust-fund (intragovernmental) growth 0.28. A deficit-only path, as in v4 before this correction, misses the last two (1.44 pp of prior debt in FY2026; mean 1.46 pp FY2010-26, 1.95 pp last five years; spread of 5-year means 0.55 pp).

**Correction term:** extra debt accrual each year = eps x prior-year gross debt, eps = 1.74 pp (calibrated on the May record) with a per-path normal spread of 0.55 pp, and a curvature term eps1 = 0.000 pp per year (the fitted slope of the accrual rate over FY2010-26 is -0.001 pp per year, t = -0.0, so it is not distinguishable from zero and is set to 0). 49% of the accrual goes to debt held by the public (bears interest and raises the term premium through debt/GDP), the rest to trust-fund holdings (FY2026 split). Because eps multiplies the prior debt, the added dollars compound and grow with the debt curve; they also feed back through interest and the term premium.

**Does it make the past forecast match?** Applied to the May table's own growth path (printed growth + 1.74 pp a year): FYE2026 debt error +0.67 T before, +0.02 T after. Over the 143 days from 12 May 2026 to the latest value: mean absolute error 0.61 T before, 0.12 T after; at the latest date, error +0.92 T before, +0.15 T after (lead +5.1 months before, +0.6 after). The FYE2026 match is by construction; the later dates are a check, with October-December seasonal deficits in them.

**v4 corrected vs uncorrected** (4,000 paths, same random draws; median, 10th-90th percentile)

| Measure | v4 uncorrected | v4 corrected |
|---|---|---|
| P(break) by 2030 / 2035 / 2045 | 44% / 77% / 99% | **51% / 83% / 99%** |
| Break month: 10th pct / median / 90th pct | Dec 2029 / Mar 2031 / Aug 2039 | **Jul 2029 / Dec 2030 / Jul 2037** |
| Net I/R 30% / 40% / I > R (median year) | FY2032 / FY2036 / FY2046 | FY2031 / FY2035 / FY2043 |
| Gross debt $60 T (median year) | FY2033 | FY2032 |

| FY | Net I/R % uncorrected | Net I/R % corrected | Gross debt $T uncorrected | Gross debt $T corrected | Avg marketable rate % (U / C) | Corrected debt vs uncorrected path (months ahead) |
|---|---|---|---|---|---|---|
| 2027 | 21.5 (21.3-22.0) | 21.5 (21.3-22.0) | 42.44 (42.4-42.6) | 43.16 (42.9-43.5) | 3.94 / 3.94 | +3.4 |
| 2028 | 24.3 (23.5-25.6) | 24.5 (23.7-25.8) | 45.05 (44.9-45.5) | 46.57 (45.9-47.2) | 4.26 / 4.27 | +6.3 |
| 2030 | 28.2 (25.6-32.5) | 29.3 (26.6-33.7) | 51.28 (50.5-52.8) | 54.65 (53.0-56.6) | 4.52 / 4.57 | +11.2 |
| 2033 | 33.7 (27.6-45.5) | 36.7 (30.0-49.3) | 63.26 (60.4-68.4) | 70.30 (66.0-76.2) | 4.85 / 4.99 | +16.9 |
| 2035 | 38.9 (29.7-58.5) | 43.4 (33.3-65.1) | 73.50 (68.3-82.9) | 83.82 (76.6-94.5) | 5.15 / 5.39 | +21.0 |
| 2045 | 99.7 (51.6-318.0) | 135.6 (71.2-417.6) | 179.72 (134.3-274.8) | 231.36 (173.4-350.0) | 8.09 / 9.32 | - |

**Sensitivity of the correction** (4,000 paths each, same draws; median I/R and gross debt)

| Variant | P(break) 2030 / 2035 / 2045 | Median break month | I/R 2030 / 2035 / 2045 | Gross debt 2030 / 2035 $T |
|---|---|---|---|---|
| none (uncorrected v4) | 44% / 77% / 99% | Mar 2031 | 28.2 / 38.9 / 99.7 | 51.3 / 73.5 |
| half correction | 48% / 80% / 99% | Feb 2031 | 28.8 / 41.0 / 115.8 | 53.0 / 78.6 |
| mechanical FY2026 only (non-deficit accrual) | 50% / 82% / 98% | Dec 2030 | 29.1 / 42.5 / 128.2 | 54.1 / 82.0 |
| last-5-year mean accrual | 52% / 84% / 98% | Nov 2030 | 29.4 / 44.0 / 141.5 | 55.1 / 85.2 |
| all extra accrual added to public debt (interest-bearing) | 56% / 88% / 97% | Sep 2030 | 30.5 / 48.8 / 186.7 | 54.8 / 85.3 |
| all extra accrual in trust funds (no net interest) | 44% / 77% / 99% | Mar 2031 | 28.2 / 38.9 / 99.7 | 54.5 / 82.4 |
| no per-path spread | 51% / 83% / 98% | Dec 2030 | 29.3 / 43.5 / 135.8 | 54.5 / 83.5 |
| fitted slope of the accrual rate included | 51% / 83% / 99% | Dec 2030 | 29.3 / 43.3 / 135.4 | 54.6 / 83.8 |

**Limits.** (1) The calibration rests on one fiscal year of a single forecast (FY2026 of the May table); FY2027 and later values in the table cannot be scored yet. Each weekly run archives its own v4 record and scores it as actuals arrive, so the calibration can be re-estimated. (2) The mechanical decomposition (history of debt growth minus deficit) supports a standing accrual of about 1.4 to 2.0 pp of prior debt a year, but the series is noisy (FY2020 and FY2021 offset) and shows no trend, so the model compounds a constant rate rather than a rising one; any further acceleration comes from the deficit and rate feedback already in v4. (3) The record gap (1.74 pp) includes 0.30 pp of deficit shortfall in the May table that v4, which starts from the actual FY2026 deficit, does not repeat; half-size and mechanical-only variants are shown above. (4) v4's own backtests over-predicted interest from the FY2015 and FY2019 origins, the opposite sign to the debt miss; the correction touches debt accrual, not the rate path. (5) The Oct-Dec weekly-report comparisons are short and seasonal. (6) No policy change, recession or change in Treasury financing is modelled.

![v4 fan chart (uncorrected)](Predictive_Hourglass_2026-12-07_v4_fan.png)

*Median and percentile bands of net I/R across 4,000 paths, uncorrected v4; grey dashed line = v3 median.*

Sensitivities of the uncorrected model (no feedback, low and high feedback, other real-rate anchors, no correlation, uncapped receipts) and backtests from FY2010, FY2015 and FY2019 are in `outputs/v4_cache/report.md`, with a reconciliation against the September-November 2026 weekly reports, the FRED edition and the template cases.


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
