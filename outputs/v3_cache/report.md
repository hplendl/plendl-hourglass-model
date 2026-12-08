# Predictive Hourglass Model v3: inflation-aware rollover model

Calibrated on FY2026 data as of 7 Dec 2026. Last actual fiscal year: FY2026 (preliminary; Monthly Treasury Statement, Sep 2026). Monte Carlo: 4,000 paths, seed 20261207. Projection to FY2060; break test evaluated through Sep 2050 (Sep 2059 shown as a check). Not financial or policy advice.

## 1. Model structure

Receipts = real growth x CPI-U inflation; effective rate = rollover of marketable debt (share *s* reprices each year to market rate = real rate + inflation); mandatory outlays COLA-indexed; interest base = debt held by the public (OMB Table 7.1); uncertainty = joint random 8-, 10- or 12-year historical windows for inflation, real receipts growth and the real rate, plus jitter.

## 2. Break-point definition

First month *t* such that in every month from *t* through the horizon: **(a)** net interest + mandatory outlays > receipts; **(b)** effective net-interest rate on debt held by the public (NI / prior-FY public debt) > nominal receipts growth; **(c)** I/R has a positive first difference and a positive second difference (12-month spans). Annual FY values are PCHIP-interpolated to months; a Brent root-finder locates the crossing of the binding condition inside the last failing month. Paths that never satisfy all three are recorded as **no break**.

## 3. Results (net interest = headline)

- **Break month (all 4,000 paths):** 10th percentile **Jun 2031**; median **none through Sep 2050**; 90th percentile **none through Sep 2050**.
- **P(break) by Dec 2030 / Dec 2035 / Dec 2045:** **4% / 28% / 28%**. No break through Sep 2050: **72%** (through Sep 2059: 72%).
- **Central path** (all parameters at FY2001-FY2026 means): break none through Sep 2050. I/R reaches 25% / 30% / 40% in Oct 2029 / Jul 2038 / Jan 2046; template-style paradigm-shift point: none through the horizon.
- Condition (a) holds in every month through Sep 2050 on 80% of paths. Condition (b) (rate above nominal receipts growth) holds in at least one month on 100% of paths. FY2026 actual: r = 3.49%, nominal receipts growth = 3.19%.

### I/R and related ratios (percentiles 10 / 25 / 50 / 75 / 90 across paths)

| FY | Net I/R % | Gross I/R % (secondary) | Deficit / receipts % | Primary deficit / receipts % | Interest share of deficit % (10 / 50 / 90) | Effective rate r % (10 / 50 / 90) | Nominal receipts growth % (10 / 50 / 90) |
|---|---|---|---|---|---|---|---|
| 2030 | 20.5 / 21.9 / 23.8 / 25.9 / 29.6 | 24.7 / 26.2 / 28.4 / 30.8 / 34.8 | 33.6 / 39.2 / 46.0 / 53.6 / 62.9 | 12.8 / 17.0 / 22.1 / 27.9 / 33.8 | 45.5 / 51.9 / 62.0 | 3.6 / 3.8 / 4.3 | 2.1 / 4.5 / 6.4 |
| 2035 | 14.6 / 17.6 / 22.5 / 28.4 / 40.3 | 17.3 / 20.6 / 25.9 / 32.3 / 45.0 | 22.5 / 35.0 / 50.9 / 70.3 / 96.6 | 7.4 / 16.5 / 28.3 / 42.5 / 57.6 | 37.2 / 44.8 / 67.5 | 2.6 / 3.1 / 4.1 | 1.9 / 4.3 / 6.3 |
| 2045 | 9.3 / 15.4 / 26.6 / 43.4 / 81.5 | 10.5 / 16.9 / 28.6 / 46.0 / 85.4 | 7.7 / 32.5 / 69.5 / 121.0 / 198.8 | -2.2 / 16.5 / 42.5 / 77.7 / 120.5 | 31.7 / 40.9 / 68.2 | 2.2 / 2.8 / 4.0 | 1.9 / 4.3 / 6.3 |
| 2026 actual | 19.5 | 25.2 | 36.9 | 17.4 | 52.8 | 3.49 | 3.2 |

Deficit / receipts and interest's share of the deficit are shown without recession shocks: every path follows a smooth trend (window-mean growth), so these are non-recession ratios. Total deficit = net interest + mandatory + discretionary - receipts. Deficit-to-receipts ratios above 100% reflect compounding of the primary deficit in the upper tail.

### Marketable-debt repricing

- Treasury weighted average maturity of marketable debt: **71 months** (Jun 2026; Treasury Quarterly Release Data, 2026 Q3, press release 16 Jul 2026). GAO-26-107529 cites 71 months for Sep 2025 from the same Treasury series.
- Bills: 23% of marketable debt (MSPD Table 3, 30 Nov 2026: $7.609T of $32.494T). Bills reprice within the year. Non-bill maturity = (5.92 yr - 0.234x0.25 yr) / (1 - 0.234) = 7.65 yr (bill average maturity of 3 months is an assumption).
- Annual repricing share *s* = 0.234 + (1 - 0.234) / 7.65 = **33.4%** of the stock per year. Plain 1/WAM would give 16.9%.
- **Year by which ~90% of the Sep 2026 debt has repriced (model, constant share):** 5.7 years, i.e. **FY2032** (unrepriced share after 6 years = 9%).
- Actual maturity ladder (MSPD Table 3, 30 Nov 2026; FRNs counted within a year): 35% matures within 1 year, 46% within 2, 69% within 5, 82% within 10, and 90% within **19 years (about 2045)**. The constant-share rule is faster than the ladder beyond about year 5. GAO-26-107529 Figure 5 shows 33% of marketable debt due within one year at Sep 2025.
- Median average marketable rate path (%, FY2026-FY2035): 2026: 3.52, 2027: 3.84, 2028: 3.96, 2029: 3.89, 2030: 3.73, 2031: 3.57, 2032: 3.41, 2033: 3.27, 2034: 3.16, 2035: 3.07.

## 3. Assumptions and calibration

| Input | Value | Source / basis |
|---|---|---|
| Real receipts growth | 1.24%/yr (mean log growth FY2001-26); paths: window means | FRED CPIAUCSL; OMB/MTS receipts |
| CPI-U inflation | mean 2.59%/yr FY2001-26; FY2026 3.34% (11 published months); paths: window means, decaying from FY2026 level with 0.6/yr persistence | FRED CPIAUCSL, FY averages |
| Real 10-yr rate | mean 0.69 pp (FY-average GS10 minus FY CPI-U growth, FY2001-26); FY2026 start 1.63 pp (GS10 4.97%, Nov 2026, minus 3.34%); mean-reverting at 0.8/yr | FRED GS10 |
| Market rate for repricing/new debt | real rate + 3-yr average inflation | model assumption |
| Repricing share | 33.4%/yr | Treasury WAM 71 months; MSPD bills share |
| Rate-to-interest scale (kappa) | 1.007 = FY2026 net interest / (avg marketable rate x FY2025 public debt) | MTS Table 9; Avg Interest Rates (Sep FY2025 3.406%, Sep FY2026 3.518%); OMB Table 7.1 |
| Mandatory outlays | real trend 3.55%/yr (FY2000-26 log trend, FY2020-21 pandemic spike replaced by interpolation for fitting), sd 0.5 pp across paths; 60% COLA-indexed to current inflation (assumption), remainder to 3-yr average inflation | OMB Table 8.1 (mandatory); FY2026 mandatory = MTS outlays - net interest - OMB FY2026 discretionary estimate |
| Discretionary outlays | real trend 1.28%/yr, plus current inflation | OMB Table 8.1 |
| Intragovernmental debt | $7.747T held flat in nominal terms; all deficits financed by debt held by the public | Debt to the Penny / dtp_ref, 30 Sep 2026 (assumption: flat) |
| Trust-fund (gross) interest | intragov. holdings x rate; FY2026 $0.292T (3.77%); rate moves 10%/yr toward market rate | Fiscal Data Interest Expense (GAS); share 10% is an assumption |

## 4. What drives the result (Monte Carlo, base case)

Break probability through Sep 2050 by tercile of each drawn parameter (4,000 paths); median net I/R in FY2035 and FY2045 in each group:

| Parameter | Tercile | Median value | P(break by 2050) | Median I/R 2035 % | Median I/R 2045 % |
|---|---|---|---|---|---|
| Inflation, %/yr | low third | 1.71 | 21% | 20.1 | 22.2 |
| Inflation, %/yr | middle third | 2.31 | 41% | 26.9 | 37.6 |
| Inflation, %/yr | high third | 2.77 | 23% | 21.3 | 23.0 |
| Real receipts growth, %/yr | low third | 0.33 | 83% | 32.9 | 56.5 |
| Real receipts growth, %/yr | middle third | 1.93 | 2% | 22.4 | 26.6 |
| Real receipts growth, %/yr | high third | 3.44 | 0% | 16.1 | 12.1 |
| Long-run real rate, pp | low third | -0.33 | 0% | 18.5 | 16.3 |
| Long-run real rate, pp | middle third | 0.83 | 21% | 21.8 | 25.7 |
| Long-run real rate, pp | high third | 1.32 | 64% | 32.5 | 54.3 |
| Mandatory real growth, %/yr | low third | 3.06 | 27% | 21.7 | 23.4 |
| Mandatory real growth, %/yr | middle third | 3.54 | 29% | 22.8 | 27.9 |
| Mandatory real growth, %/yr | high third | 4.02 | 29% | 23.0 | 28.6 |

### Sensitivities (4,000 paths each)

| Case | 10th pct break | Median break | P by 2030 / 2035 / 2045 | No break through 2050 | Median net I/R 2030 / 2035 / 2045 |
|---|---|---|---|---|---|
| Base | Jun 2031 | none through Sep 2050 | 4% / 28% / 28% | 72% | 23.8 / 22.5 / 26.6 |
| S1 mandatory real growth = receipts real growth | Dec 2031 | none through Sep 2050 | 1% / 27% / 27% | 73% | 23.5 / 20.7 / 17.8 |
| S2 repricing share 1/WAM only (16.9%/yr, bills not repriced faster) | Dec 2030 | none through Sep 2050 | 10% / 28% / 28% | 72% | 23.4 / 23.8 / 27.1 |
| S3 repricing share = observed 12-month maturing share (35.5%) | Jun 2031 | none through Sep 2050 | 4% / 28% / 28% | 72% | 23.9 / 22.6 / 26.6 |
| S4 real rate fixed at today's level (1.6%) | Jan 2031 | none through Sep 2050 | 10% / 42% / 42% | 57% | 26.0 / 28.5 / 38.0 |

## 5. Backtest (pseudo-out-of-sample)

Calibration (inflation, real growth and real-rate windows, outlay trends, repricing share from Treasury WAM at the origin, kappa) uses data through the origin FY only. 1,000 paths; median net I/R is compared with actual for each later FY through FY2026. The origin-year repricing share uses the Sep WAM (59 / 70 / 70 months) with the FY2026 bills share, because bills shares for earlier years were not fetched.

| Origin FY | Years scored | MAE, pp | Bias, pp | Share of actuals inside 10-90% | Predicted FY2026 I/R | Actual FY2026 | MAE with outlays growing at the receipts real trend |
|---|---|---|---|---|---|---|---|
| 2010 | 16 | 52.1 | +52.1 | 0% | 150.5 | 19.5 | 25.9 |
| 2015 | 11 | 1.5 | +0.2 | 82% | 17.9 | 19.5 | 2.4 |
| 2019 | 7 | 3.0 | -1.6 | 57% | 15.2 | 19.5 | 3.4 |

Mean MAE over the three origins: 18.9 pp. The FY2010 origin extrapolates FY2000-2010 trends (real receipts growth below zero, mandatory growth rising); its forecast diverges and dominates the mean. MAE for the FY2015 and FY2019 origins is 1.5 and 3.0 pp. Three origins is a small sample.

## 6. Data gaps and limitations

- FY2026 values are preliminary (Sep 2026 MTS); mandatory FY2026 is a residual.
- CPI-U FY2026 average uses 11 months (no October 2025 CPI was published).
- The 1/WAM-style constant repricing share is faster than the actual maturity ladder beyond about 5 years (section 3). The ladder is used for reporting only; sensitivities S2 and S3 bracket the share.
- Intragovernmental holdings are held flat in nominal terms; trust-fund drawdown or growth is not modelled. Gross-interest I/R depends on this and on the 10%/yr GAS repricing assumption.
- Paths are smooth (window-mean parameters); recessions, wars, term-premium shocks and policy changes are not simulated, so the strict test (c) is applied to trend-like paths.
- Mandatory real growth is the FY2000-26 trend and is a large driver of the deficit; S1 shows the case where it equals real receipts growth.
- The market rate uses one rate for bills and coupons (no term spread). Average bill maturity (3 months) and the 60% COLA-indexed share are assumptions, not sourced figures.
- CBO baseline projections were not used. Backtest bills share for FY2010-2019 not fetched; monthly MTS history before FY2026 not used (monthly resolution from PCHIP of annual values).
- The Treasury Quarterly Release table was read from a republished copy of the 16 Jul 2026 Treasury press release (ebs.publicnow.com); the original treasury.gov page was not retrieved. Data through Jun 2026 only.

## 7. Sources

- OMB, Budget FY2027 Historical Tables 1.1, 3.1, 7.1, 8.1 (files dated 2026-04), https://www.whitehouse.gov/omb/information-resources/budget/historical-tables/
- U.S. Treasury, Monthly Treasury Statement Tables 1 and 9, Sep 2026; Historical Debt Outstanding; Average Interest Rates; Interest Expense on the Debt Outstanding; Debt to the Penny (Fiscal Data API, retrieved 3-7 Dec 2026).
- U.S. Treasury, Monthly Statement of the Public Debt, Table 3 (Marketable), record date 30 Nov 2026 (Fiscal Data API v1 debt/mspd/mspd_table_3_market, retrieved 7 Dec 2026).
- U.S. Treasury, Quarterly Release Data 2026 - 3rd Quarter, average maturity of marketable securities (press release 16 Jul 2026; republished at ebs.publicnow.com).
- GAO-26-107529, Federal Debt Management (maturity distribution Sep 2025; WAM 71 months), https://www.gao.gov/assets/890/885502.pdf
- FRED (St. Louis Fed): CPIAUCSL, GS10 (GS10 through Nov 2026), M2SL (supplementary); receipts, interest and debt are from OMB and Treasury, not FRED.

Code: hourglass/v3/ (data_v2.py, ladder.py, model_v3.py, report_v3.py). Run: `python -m hourglass.v3.model_v3 && python -m hourglass.v3.report_v3`.
