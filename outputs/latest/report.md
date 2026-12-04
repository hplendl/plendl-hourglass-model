# Plendl Hourglass Model - FRED edition, run 04 December 2026

Model version 1.0.0. Data: FRED (Federal Reserve Bank of St. Louis), downloaded 2026-12-04. Trend lines fitted over FY2000-FY2026. Projection starts 01 October 2026, monthly, 40 years.

Not a Treasury, Federal Reserve, or CBO product. Not financial, investment, budget, or policy advice.

## Headline

- Starting debt D0: $40.809 T (Treasury Debt to the Penny, 2026-12-03); FY2026 year-end debt $40.172 T
- FY2026 receipts: $5.403 T; net interest: $1.360 T; primary deficit: $+0.633 T
- FY2026 interest-to-revenue (I/R): 25.2%; effective rate r0: 3.496%
- Currency in circulation: $2.416 T (2025-10-01), +2.6% year on year
- Observed NIPA interest / receipts (2026-07-01): 21.8% ($1.329 T / $6.097 T SAAR)
- Purchasing power of a 2000 dollar: 51.0 cents (2026-10, CPI-U, BLS via FRED CPIAUCSL, retrieved 2026-12-04; display only)

![Debt and purchasing power](chart_debt_purchasing_power.png)

## Calculated paradigm-shift point

| Case | Paradigm-shift point | First month I/R >= 30% | First month I/R >= 40% |
| --- | --- | --- | --- |
| Case A: all trend lines fitted 2000-2026 | None through September 2066 | May 2036 | Jun 2050 |
| Case B: rate held at FY2026 level (dr = 0) | None through September 2066 | Mar 2036 | Jan 2050 |
| Case C: rate slope fitted 2021-2026 only (+0.303 pp/yr) | January 2032 (I/R 42.5%) | Mar 2028 | May 2031 |

Test: g_q(t) = 12 ln(q_t+1/q_t) and a(t) = g_q(t) - g_q(t-1). The paradigm-shift point is the first month from which, for every remaining month of the horizon, both g_q > 0 and a > 0. 30%/40% are reference lines only.

## Fitted trend lines (OLS)

| Series | Fit | Parameter | R^2 |
| --- | --- | --- | --- |
| Receipts | log-linear | g_R = 4.20% / yr | 0.917 |
| Gross debt (reference) | log-linear | 8.07% / yr | 0.991 |
| Effective rate (net interest / avg debt) | linear | dr = -0.0011 pp / yr | 0.000 |
| Primary deficit / receipts | linear | b_s = +0.939 pp / yr (start s0 = 11.7%) | 0.106 |

## Calculated values, yearly points (Case A; I/R for all cases)

| Point | Debt $T | Interest $T | Revenue $T | Primary deficit $T | Rate % | I/R A % | I/R B % | I/R C % |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Oct 2026 | 40.81 | 1.43 | 5.40 | +0.63 | 3.50 | 26.4 | 26.4 | 26.4 |
| Oct 2027 | 42.94 | 1.50 | 5.63 | +0.71 | 3.49 | 26.6 | 26.7 | 29.0 |
| Oct 2028 | 45.22 | 1.58 | 5.87 | +0.80 | 3.49 | 26.9 | 26.9 | 31.8 |
| Oct 2029 | 47.68 | 1.67 | 6.11 | +0.89 | 3.49 | 27.2 | 27.3 | 34.8 |
| Oct 2030 | 50.32 | 1.76 | 6.37 | +0.99 | 3.49 | 27.6 | 27.6 | 38.1 |
| Oct 2031 | 53.15 | 1.86 | 6.64 | +1.09 | 3.49 | 27.9 | 28.0 | 41.6 |
| Oct 2032 | 56.19 | 1.96 | 6.92 | +1.20 | 3.49 | 28.3 | 28.4 | 45.5 |
| Oct 2033 | 59.46 | 2.07 | 7.21 | +1.32 | 3.49 | 28.8 | 28.8 | 49.7 |
| Oct 2034 | 62.96 | 2.20 | 7.51 | +1.44 | 3.49 | 29.2 | 29.3 | 54.3 |
| Oct 2035 | 66.72 | 2.33 | 7.83 | +1.58 | 3.49 | 29.7 | 29.8 | 59.5 |
| Oct 2036 | 70.75 | 2.47 | 8.16 | +1.72 | 3.48 | 30.2 | 30.3 | 65.1 |
| Oct 2037 | 75.08 | 2.61 | 8.50 | +1.87 | 3.48 | 30.8 | 30.9 | 71.3 |
| Oct 2038 | 79.71 | 2.78 | 8.86 | +2.03 | 3.48 | 31.3 | 31.5 | 78.3 |
| Oct 2039 | 84.68 | 2.95 | 9.23 | +2.21 | 3.48 | 31.9 | 32.1 | 85.9 |
| Oct 2040 | 90.00 | 3.13 | 9.62 | +2.39 | 3.48 | 32.6 | 32.7 | 94.5 |
| Oct 2041 | 95.70 | 3.33 | 10.02 | +2.58 | 3.48 | 33.2 | 33.4 | 104.0 |
| Oct 2042 | 101.80 | 3.54 | 10.44 | +2.79 | 3.48 | 33.9 | 34.1 | 114.6 |
| Oct 2043 | 108.33 | 3.77 | 10.88 | +3.01 | 3.48 | 34.6 | 34.8 | 126.4 |
| Oct 2044 | 115.33 | 4.01 | 11.34 | +3.24 | 3.48 | 35.3 | 35.6 | 139.5 |
| Oct 2045 | 122.81 | 4.27 | 11.82 | +3.49 | 3.47 | 36.1 | 36.4 | 154.3 |
| Oct 2046 | 130.81 | 4.54 | 12.31 | +3.75 | 3.47 | 36.9 | 37.2 | 170.9 |

## Historic data (FRED)

| FY | Receipts $T | Outlays $T | Net interest $T | Primary deficit $T | Gross debt $T | Eff. rate % | I/R % |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2000 | 2.025 | 1.789 | 0.223 | -0.459 | 5.67 | 3.935 | 11.0 |
| 2001 | 1.991 | 1.863 | 0.206 | -0.334 | 5.81 | 3.591 | 10.4 |
| 2002 | 1.853 | 2.011 | 0.171 | -0.013 | 6.23 | 2.841 | 9.2 |
| 2003 | 1.782 | 2.160 | 0.153 | +0.225 | 6.78 | 2.353 | 8.6 |
| 2004 | 1.880 | 2.293 | 0.160 | +0.252 | 7.38 | 2.263 | 8.5 |
| 2005 | 2.154 | 2.472 | 0.184 | +0.134 | 7.93 | 2.403 | 8.5 |
| 2006 | 2.407 | 2.655 | 0.227 | +0.022 | 8.51 | 2.757 | 9.4 |
| 2007 | 2.568 | 2.729 | 0.237 | -0.076 | 9.01 | 2.708 | 9.2 |
| 2008 | 2.524 | 2.983 | 0.253 | +0.206 | 10.02 | 2.656 | 10.0 |
| 2009 | 2.105 | 3.518 | 0.187 | +1.226 | 11.91 | 1.704 | 8.9 |
| 2010 | 2.163 | 3.457 | 0.196 | +1.098 | 13.56 | 1.541 | 9.1 |
| 2011 | 2.303 | 3.603 | 0.230 | +1.070 | 14.79 | 1.622 | 10.0 |
| 2012 | 2.450 | 3.527 | 0.220 | +0.856 | 16.07 | 1.429 | 9.0 |
| 2013 | 2.775 | 3.455 | 0.221 | +0.459 | 16.74 | 1.347 | 8.0 |
| 2014 | 3.021 | 3.506 | 0.229 | +0.256 | 17.82 | 1.325 | 7.6 |
| 2015 | 3.249 | 3.688 | 0.402 | +0.037 | 18.15 | 2.236 | 12.4 |
| 2016 | 3.267 | 3.854 | 0.430 | +0.157 | 19.57 | 2.280 | 13.2 |
| 2017 | 3.315 | 3.981 | 0.457 | +0.209 | 20.24 | 2.295 | 13.8 |
| 2018 | 3.329 | 4.108 | 0.522 | +0.257 | 21.52 | 2.498 | 15.7 |
| 2019 | 3.462 | 4.447 | 0.573 | +0.411 | 22.72 | 2.590 | 16.5 |
| 2020 | 3.420 | 6.552 | 0.523 | +2.609 | 26.95 | 2.105 | 15.3 |
| 2021 | 4.046 | 6.818 | 0.562 | +2.210 | 28.43 | 2.031 | 13.9 |
| 2022 | 4.896 | 6.272 | 0.718 | +0.658 | 30.93 | 2.418 | 14.7 |
| 2023 | 4.439 | 6.134 | 0.879 | +0.816 | 33.17 | 2.744 | 19.8 |
| 2024 | 4.919 | 6.752 | 1.133 | +0.700 | 35.46 | 3.302 | 23.0 |
| 2025 | 5.235 | 7.010 | 1.216 | +0.560 | 37.64 | 3.326 | 23.2 |
| 2026 | 5.403 | 7.396 | 1.360 | +0.633 | 40.17 | 3.496 | 25.2 |

Note: Debt (all years) = Treasury Debt to the Penny at fiscal-year end; FY2026: $40.172 T (2026-09-30). Starting debt D0 = latest Debt to the Penny, $40.809 T (2026-12-03). For reference, FRED GFDEBTN latest = $39.462 T (2026-04-01, quarter start date) and FYGFD FY2025 = $37.375 T (OMB concept).

![I/R chart](chart_interest_to_revenue.png)

![Context](chart_observed_context.png)

## Data series

- `FYFR`: Federal Receipts, fiscal year (millions $, annual FY) - https://fred.stlouisfed.org/series/FYFR
- `FYONET`: Federal Net Outlays, fiscal year (millions $, annual FY) - https://fred.stlouisfed.org/series/FYONET
- `FYOINT`: Federal Outlays: Interest, fiscal year (millions $, annual FY) - https://fred.stlouisfed.org/series/FYOINT
- `FYGFD`: Gross Federal Debt, fiscal year end (reference only) (billions $, annual FY) - https://fred.stlouisfed.org/series/FYGFD
- `GFDEBTN`: Federal Debt: Total Public Debt (reference only) (millions $, quarterly) - https://fred.stlouisfed.org/series/GFDEBTN
- `MTSR133FMS`: Monthly Treasury Statement: Total Receipts (millions $, monthly) - https://fred.stlouisfed.org/series/MTSR133FMS
- `MTSO133FMS`: Monthly Treasury Statement: Total Outlays (millions $, monthly) - https://fred.stlouisfed.org/series/MTSO133FMS
- `A091RC1Q027SBEA`: Federal government current expenditures: Interest payments (billions $ SAAR, quarterly) - https://fred.stlouisfed.org/series/A091RC1Q027SBEA
- `FGRECPT`: Federal government current receipts (billions $ SAAR, quarterly) - https://fred.stlouisfed.org/series/FGRECPT
- `CURRCIR`: Currency in Circulation (billions $, monthly) - https://fred.stlouisfed.org/series/CURRCIR
- `CPIAUCSL`: CPI-U, all items, US city average (BLS), seasonally adjusted (display only) (index 1982-84=100, monthly) - https://fred.stlouisfed.org/series/CPIAUCSL
- Treasury Debt to the Penny (total public debt outstanding, daily, $) - https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v2/accounting/od/debt_to_penny
