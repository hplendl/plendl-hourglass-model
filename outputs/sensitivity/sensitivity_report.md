# Hourglass sensitivity and validation checks, 04 December 2026

Sensitivity and validation only. Cases A, B, C, their equal weighting and the paradigm-shift test are unchanged; nothing below enters a headline case. Not a Treasury, Federal Reserve, or CBO product. Not financial, investment, budget, or policy advice.

## Method note: the revenue series includes Fed remittances

Receipts R (FRED FYFR, and MTS total receipts for the newest fiscal year) are total federal receipts. Fed deposits of earnings are a component: OMB Historical Table 2.5 lists them under Miscellaneous Receipts, and MTS Table 4 line 805 sits inside Total Receipts. Check on FY2026 (MTS Table 4): the seven receipt categories sum to $5.4033 T against Total Receipts $5.4033 T; the Fed line is $10.48 B, 0.19% of receipts. The FY2000-FY2026 receipts trend therefore contains the high-remittance years (FY2010-FY2022, $53-$116 B a year) and the near-zero years since FY2023. In the main cases the Fed line stays inside R and grows with R (about 10.5 B in FY2026).

## 1. Fed remittance resumption (sensitivity)

Recurrence (monthly, per case): R' = R + d, P' = P - d, D+1 = D + (I + P')/12, q' = I/R'. d = scenario remittances minus the share already carried inside R. Annualized (trailing-12-month) flow at month m after 1 Oct 2026; FY values are placed at fiscal-year ends (month 12k = FY2026+k) and interpolated linearly, then d is smoothed with 3 centered 13-month moving averages. Reason: the paradigm-shift test reads the second difference of ln q, and the slope kinks of a linear interpolation put one-month spikes in it; the unsmoothed result is shown in the last column. Outlays unchanged.

- **CBO** (CBO Feb 2026 baseline path): Fed remittances follow CBO Table 4-3 for FY2027-FY2036 ($9B, 9, 15, 38, 94, 130, 141, 153, 165, 176B); after FY2036 they grow at g_R. Timing and level are CBO's: net profitability returns in 2026, deferred asset is paid down through about 2031, then remittances return toward 0.3-0.4% of GDP.
- **OMB** (OMB FY2027 Budget path): Fed remittances follow OMB Table 2.5 estimates for FY2027-FY2031 ($20.2B, 26.2, 31.3, 36.5, 41.6B); after FY2031 they grow at g_R. A lower, slower resumption than CBO's.
- **UPPER** (Upper bound: back to FY2000-FY2022 mean share (2.13% of receipts) within 12 months): Stated assumption, not a projection: remittances return to the FY2000-FY2022 mean share of receipts (2.13%, OMB Table 2.5 / FRED FYFR) in a 12-month linear ramp and stay at that share.

### Paradigm-shift point (first month from which g_q > 0 and a > 0 through the 40-year horizon)

| Case | Main case | + CBO path | + OMB path | + Upper bound | + CBO, ratio only (no debt effect) | + CBO, unsmoothed linear path |
| --- | --- | --- | --- | --- | --- | --- |
| A | none through 2066 | none through 2066 | none through 2066 | none through 2066 | none through 2066 | none through 2066 |
| B | none through 2066 | none through 2066 | none through 2066 | none through 2066 | none through 2066 | none through 2066 |
| C | Jan 2032 (I/R 42.5%) | Jul 2031 (I/R 40.2%), -6 mo | Apr 2031 (I/R 39.6%), -9 mo | Sep 2031 (I/R 40.1%), -4 mo | May 2031 (I/R 39.7%), -8 mo | Nov 2033 (I/R 48.9%), +22 mo |

Fragility note. In Case C the test margin at the main-case shift (Jan 2032) is a(t) = 6.1e-07 per month (annualized g_q changes by that much each month; 12 months later a = 2.3e-05, g_q = 8.89%/yr). A small revenue change therefore moves the shift month by several months. CBO remittance increments by fiscal year ($B): FY2027 +1, FY2028 +0, FY2029 +6, FY2030 +23, FY2031 +56, FY2032 +36, FY2033 +11, FY2034 +12, FY2035 +12, FY2036 +11. Case C + CBO: shift Jul 2031 (I/R 40.2%); the 40% reference line is first crossed Jul 2031 versus May 2031 without it. Scaling the CBO remittance delta (negative = less revenue than the main trend, smoothed):

| Scale of CBO delta | Case A | Case B | Case C |
| --- | --- | --- | --- |
| -0.25 | none through 2066 | none through 2066 | Jun 2033 (I/R 48.5%) |
| -0.10 | none through 2066 | none through 2066 | Jan 2033 (I/R 46.6%) |
| +0.00 | none through 2066 | none through 2066 | Jan 2032 (I/R 42.5%) |
| +0.10 | none through 2066 | none through 2066 | Sep 2031 (I/R 41.2%) |
| +0.25 | none through 2066 | none through 2066 | Aug 2031 (I/R 40.9%) |
| +0.50 | none through 2066 | none through 2066 | Jul 2031 (I/R 40.5%) |
| +1.00 | none through 2066 | none through 2066 | Jul 2031 (I/R 40.2%) |
| +2.00 | none through 2066 | none through 2066 | Jul 2031 (I/R 39.8%) |

### Reference rows (I/R, %, and first month at the 30% / 40% reference lines)

| Case | Scenario | I/R Oct 2036 | I/R Oct 2046 | I/R Oct 2066 | First >= 30% | First >= 40% | Debt Oct 2036 $T |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A | base | 30.2 | 36.9 | 57.8 | May 2036 | Jun 2050 | 70.75 |
| A | CBO | 29.3 | 35.2 | 54.6 | Apr 2038 | Oct 2052 | 69.97 |
| A | OMB | 30.0 | 36.5 | 57.0 | Nov 2036 | Jan 2051 | 70.48 |
| A | UPPER | 29.0 | 35.0 | 54.4 | Oct 2038 | Jan 2053 | 69.32 |
| A | CBO-ratio-only | 29.6 | 36.2 | 56.7 | Jul 2037 | May 2051 | 70.75 |
| A | CBO-unsmoothed | 29.3 | 35.2 | 54.6 | Apr 2038 | Oct 2052 | 69.98 |
| B | base | 30.3 | 37.2 | 58.9 | Mar 2036 | Jan 2050 | 70.79 |
| B | CBO | 29.4 | 35.5 | 55.7 | Jan 2038 | Apr 2052 | 70.01 |
| B | OMB | 30.1 | 36.8 | 58.2 | Aug 2036 | Jul 2050 | 70.52 |
| B | UPPER | 29.2 | 35.3 | 55.5 | Jul 2038 | Jul 2052 | 69.35 |
| B | CBO-ratio-only | 29.8 | 36.5 | 57.8 | Apr 2037 | Nov 2050 | 70.79 |
| B | CBO-unsmoothed | 29.4 | 35.5 | 55.7 | Jan 2038 | Apr 2052 | 70.01 |
| C | base | 65.1 | 170.9 | 1804.8 | Mar 2028 | May 2031 | 81.38 |
| C | CBO | 63.2 | 163.9 | 1721.2 | Mar 2028 | Jul 2031 | 80.55 |
| C | OMB | 64.6 | 169.1 | 1784.4 | Mar 2028 | Jun 2031 | 81.08 |
| C | UPPER | 62.6 | 162.7 | 1711.3 | Jun 2028 | Sep 2031 | 79.80 |
| C | CBO-ratio-only | 63.9 | 167.6 | 1770.1 | Mar 2028 | Jul 2031 | 81.38 |
| C | CBO-unsmoothed | 63.2 | 163.9 | 1721.2 | Mar 2028 | Jul 2031 | 80.55 |

### Fed deposits of earnings, history ($B; OMB Table 2.5 to FY2014, MTS Table 4 line 805 from FY2015) and share of receipts

| FY | Fed deposits $B | Receipts $T | Share % |
| --- | --- | --- | --- |
| 2000 | 32.3 | 2.025 | 1.59 |
| 2001 | 26.1 | 1.991 | 1.31 |
| 2002 | 23.7 | 1.853 | 1.28 |
| 2003 | 21.9 | 1.782 | 1.23 |
| 2004 | 19.7 | 1.880 | 1.05 |
| 2005 | 19.3 | 2.154 | 0.90 |
| 2006 | 29.9 | 2.407 | 1.24 |
| 2007 | 32.0 | 2.568 | 1.25 |
| 2008 | 33.6 | 2.524 | 1.33 |
| 2009 | 34.3 | 2.105 | 1.63 |
| 2010 | 75.8 | 2.163 | 3.51 |
| 2011 | 82.5 | 2.303 | 3.58 |
| 2012 | 82.0 | 2.450 | 3.35 |
| 2013 | 75.8 | 2.775 | 2.73 |
| 2014 | 99.2 | 3.021 | 3.28 |
| 2015 | 96.5 | 3.249 | 2.97 |
| 2016 | 115.7 | 3.267 | 3.54 |
| 2017 | 81.3 | 3.315 | 2.45 |
| 2018 | 70.7 | 3.329 | 2.13 |
| 2019 | 52.8 | 3.462 | 1.52 |
| 2020 | 81.9 | 3.420 | 2.39 |
| 2021 | 100.1 | 4.046 | 2.47 |
| 2022 | 106.7 | 4.896 | 2.18 |
| 2023 | 0.6 | 4.439 | 0.01 |
| 2024 | 3.1 | 4.919 | 0.06 |
| 2025 | 5.5 | 5.235 | 0.10 |
| 2026 | 10.5 | 5.403 | 0.19 |

FY2015-FY2026 cross-check against MTS Table 4 line 805 ($B): 2015: 96.5, 2016: 115.7, 2017: 81.3, 2018: 70.7, 2019: 52.8, 2020: 81.9, 2021: 100.1, 2022: 106.7, 2023: 0.6, 2024: 3.1, 2025: 5.5, 2026: 10.5.

![Remittance sensitivity](chart_remittance_sensitivity.png)

## 2. Effective-rate catch-up check (validation)

Question: is the model's effective rate (interest / total public debt, 3.50% for FY2026) still below the rate that repricing the debt at today's yields implies, and by how much.

| Input | Value | Source |
| --- | --- | --- |
| Average length of marketable debt (privately held) | 65 months (5.42 y) | Treasury Bulletin Dec 2026, Table FD-5, Sep 2026 |
| Par yield at that maturity (interpolated 5Y/7Y) | 4.935% | Treasury daily par yield curve, 03 Dec 2026 |
| Avg rate on marketable debt, FY2026 mean of month-ends / latest (2026-11-30) | 3.401% / 3.625% | Fiscal Data, Average Interest Rates |
| Marketable debt outstanding 2026-11-30 / total public debt | $32.498 T / $40.906 T (share k = 0.794) | MSPD Table III; Debt to the Penny |
| Model effective rate r0, FY2026 | 3.496% | model (net interest / average of fiscal-year-end debt) |

Conversion to the model's basis (total debt): implied rate = r0 + k x (par yield at average maturity - FY mean marketable average rate). Only marketable debt reprices; intragovernmental and nonmarketable debt are held at their current rate.

- Rate implied by rolling the debt at current yields (model basis): **4.71%**, which is +1.22 pp versus r0 3.50%.
- Model-basis rate at the latest published average rate (2026-11-30): 3.67% (+0.18 pp versus r0 from stock turnover already under way); remaining gap to implied +1.04 pp.
- Cross-check, maturity ladder (MSPD Table III, 895 lines, nominal notes, bonds and bills repriced at the par yield for their original term; TIPS held, FRNs at 13-week yield + spread): marketable average 3.37% now -> 4.24% after 5.42 y and 4.68% after full turnover; model basis 4.36% at 5.42 y. Outstanding-weighted remaining maturity of all marketable debt from the same file: 69 months (includes Fed-held; FD-5's 65 is privately held only).

- Case C versus the ladder path: Case C is at or above it from 1.9 y after 1 Oct 2026; at 5.42 y, Case C minus ladder = +0.78 pp.

| Case | Slope pp/yr | Rate at average maturity | Versus implied | Years until it reaches implied | Date |
| --- | --- | --- | --- | --- | --- |
| A | -0.001 | 3.49% | -1.22 pp | never (slope <= 0) | none |
| B | +0.000 | 3.50% | -1.22 pp | never (slope <= 0) | none |
| C | +0.303 | 5.14% | +0.42 pp | 4.0 | Oct 2030 |

![Rate catch-up](chart_rate_catchup.png)

## Sources

- Fed deposits, history: OMB Historical Table 2.5 (FY2027 Budget) https://www.whitehouse.gov/omb/information-resources/budget/historical-tables/ (file data/sensitivity/omb_hist02z5_fy2027.xlsx); MTS Table 4 line 805 https://fiscaldata.treasury.gov/datasets/monthly-treasury-statement/receipts-of-the-u-s-government
- Fed deferred asset / remittances context: H.4.1 'Earnings Remittances Due to the U.S. Treasury' https://fred.stlouisfed.org/series/RESPPLLOPNWW
- CBO projection: The Budget and Economic Outlook: 2026 to 2036 (Feb 2026), Table 4-3 and text on remittances https://www.cbo.gov/publication/62105 (values transcribed to data/sensitivity/cbo_fed_remittances_2026-02.csv; cbo.gov refuses scripted downloads, so the figures were read from a text copy of Chapter 4 and should be re-checked against the CBO page)
- OMB projection: OMB Historical Table 2.5 estimates, FY2026-FY2031 (same file)
- Average length of marketable debt: Treasury Bulletin Table FD-5 https://fiscaldata.treasury.gov/static-data/published-reports/treasury_bulletin/Treasury_Bulletin_2026_12.pdf
- Par yield curve: https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve
- Average interest rates: https://fiscaldata.treasury.gov/datasets/average-interest-rates-treasury-securities/
- Maturity ladder: https://fiscaldata.treasury.gov/datasets/monthly-statement-public-debt/ (Table III, marketable)
- Debt to the Penny: https://fiscaldata.treasury.gov/datasets/debt-to-the-penny/
