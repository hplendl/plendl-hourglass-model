# Predictive Hourglass Model v4

Run date: 7 Dec 2026. Last actual fiscal year: FY2026 (preliminary; Monthly Treasury Statement, Sep 2026). Monte Carlo: 4,000 paths, seed 20261207. Projection to FY2060; break test through Sep 2050. Net interest (Treasury/OMB) is the headline; gross interest is the secondary line. Not a Treasury, Federal Reserve or CBO product; not financial, investment, budget or policy advice.

**Acceleration-corrected v4 (sections 10-11): P(break) by 2030 / 2035 / 2045 = 51% / 83% / 99%; break month 10th percentile Jul 2029, median Dec 2030. Uncorrected v4 (this report, sections 1-9): 44% / 77% / 99%; Dec 2029, Mar 2031.** Correction: +1.74 pp a year of debt accrual on prior gross debt, calibrated on the May 2026 table (debt 3.7 months ahead of its path at FYE2026).

## 1. Changes from v3

| Item | v3 | v4 |
|---|---|---|
| Real 10-yr rate anchor | FY2001-26 mean incl. FY2009-21 (0.69 pp) | ex-ZIRP mean FY1990-2026 excluding FY2009-21 (2.05 pp, 24 years); central = max(anchor, today 1.63 pp) = **2.05 pp** |
| Bond-market feedback | none | term premium = 2.5 bp per pp of debt held by the public / GDP above FY2026 (100.6%) + 10 bp per pp of total deficit / GDP above FY2026 (6.2%) |
| Draw correlation | inflation, real receipts growth, real rate drawn from windows independently of each other's economics | same windows; real rate = centre + 1 x (real GDP growth - FY2001-26 mean) + N(0, 0.4 pp); high growth cannot pair with falling rates |
| Receipts | real x CPI | real x CPI; real receipts growth capped at each path's real growth of non-interest outlays (no deficit decline without a stated policy change) |
| Mandatory outlays | 3.55% real trend, 60% COLA-indexed | unchanged |
| GDP | not modelled | FY2026 nominal GDP (FRED GDP, FY average) x (1 + CPI) x (1 + real GDP growth from the same window, FRED GDPC1) |

**Coefficient sources (stated from memory; exact figures not re-checked in this run):** Laubach, T. (2009), "New Evidence on the Interest Rate Effects of Budget Deficits and Debt", *Journal of the European Economic Association* 7(4): roughly 3-4 bp per 1 pp of projected debt/GDP, or 20-30 bp per 1 pp of projected deficit/GDP (alternative specifications). Gamber, E. and Seliski, J. (2019), "The Effect of Government Debt on Interest Rates", CBO Working Paper 2019-01: about 2-3 bp per 1 pp of debt/GDP; CBO's long-term projections use about 2 bp. The central 2.5 bp debt term is inside both ranges. The 10 bp deficit term is half of Laubach's low end, to limit double counting with the debt term. S1-S3 run 0, low (1 bp, 0) and high (4 bp, 25 bp). A 10 pp guard on the term premium is numeric only; it binds in the upper tail of S3.

## 2. Break definition (unchanged)

First month *t* such that in every month from *t* through Sep 2050: (a) net interest + mandatory outlays > receipts; (b) net interest / prior-FY debt held by the public > nominal receipts growth; (c) I/R first and second differences (12-month spans) > 0. PCHIP monthly interpolation; Brent root-finder on the binding condition.

## 3. Results

- **Break month:** 10th percentile **Dec 2029**, median **Mar 2031**, 90th percentile **Aug 2039**. No break through Sep 2050: 0%.
- **P(break) by Dec 2030 / Dec 2035 / Dec 2045: 44% / 77% / 99%.**
- Central path (all draws at their means): break Aug 2030 (binding: (c) d2I/R). I/R reaches 25% / 30% / 40% in Oct 2028 / Sep 2030 / Mar 2034.
- Paths on which the deficit/receipts ratio in FY2045 is below FY2026: 0%.

Percentiles 10 / 25 / 50 / 75 / 90 across paths:

| FY | Net I/R % (headline) | Gross I/R % (secondary) | Old-identity I/R % (gross debt x avg marketable rate) | Deficit / receipts % | Debt held by public / GDP % |
|---|---|---|---|---|---|
| 2030 | 25.6 / 26.7 / 28.2 / 30.4 / 32.5 | 30.3 / 31.5 / 33.2 / 35.4 / 37.9 | 32.2 / 33.7 / 36.1 / 39.4 / 42.4 | 44.0 / 45.6 / 50.3 / 57.4 / 65.6 | 108.3 / 109.8 / 112.2 / 115.7 / 117.6 |
| 2035 | 29.7 / 33.3 / 38.9 / 47.0 / 58.5 | 33.6 / 37.3 / 43.3 / 52.0 / 64.0 | 36.0 / 40.5 / 47.7 / 58.3 / 73.2 | 48.9 / 53.4 / 67.0 / 88.1 / 114.4 | 124.4 / 128.1 / 136.1 / 149.0 / 158.0 |
| 2045 | 51.6 / 63.1 / 99.7 / 181.3 / 318.0 | 54.6 / 66.4 / 103.8 / 186.7 / 325.6 | 59.9 / 73.5 / 118.6 / 220.6 / 394.6 | 72.0 / 84.9 / 142.5 / 259.7 / 434.2 | 171.7 / 185.5 / 230.1 / 301.9 / 367.2 |
| 2050 | 74.1 / 95.3 / 198.6 / 437.7 / 762.2 | 76.7 / 98.2 / 202.8 / 444.4 / 771.0 | 85.3 / 110.6 / 239.0 / 522.5 / 901.7 | 95.5 / 118.4 / 248.9 / 537.9 / 914.1 | 210.6 / 238.0 / 335.0 / 508.2 / 654.6 |
| 2026 actual | 19.5 | 25.2 | 26.2 | 36.9 | 100.6 |

Rate path, median (10th-90th), %:

| FY | Avg marketable rate | Effective rate (NI / prior public debt) | Market rate on new/repriced debt | Term premium (pp) |
|---|---|---|---|---|
| 2026 | 3.52 (3.52-3.52) | 3.49 (3.49-3.49) | - | 0.00 (0.00-0.00) |
| 2030 | 4.52 (4.08-5.09) | 4.50 (4.12-4.99) | 4.69 (4.02-5.54) | 0.37 (0.26-0.57) |
| 2035 | 5.15 (4.23-6.31) | 5.10 (4.21-6.21) | 5.41 (4.36-6.71) | 1.17 (0.76-2.00) |
| 2045 | 8.09 (5.88-12.00) | 7.93 (5.82-11.58) | 8.74 (6.20-13.43) | 4.39 (2.29-9.37) |
| 2050 | 11.20 (7.17-14.22) | 10.89 (7.08-14.20) | 12.36 (7.64-14.58) | 8.11 (3.61-10.00) |

Interest share of the deficit, median: FY2030 56%, FY2035 57%, FY2045 72% (FY2026 53%). Repricing: 33.4% of marketable debt per year (Treasury WAM 71 months, Jun 2026; bills 23.4%, MSPD 30 Nov 2026); about 90% of the Sep 2026 stock repriced by FY2032 on this rule (actual MSPD ladder: 90% within 19 years).

## 4. Reconciliation with the original weekly model, the template, v3 and v4

| Run (source) | Interest measure; FY2026 I/R | 30% I/R | 40% I/R | Gross debt > $60T | Interest > receipts | Shift / break date |
|---|---|---|---|---|---|---|
| 15 Sep 2026 weekly PDF | gross debt x avg rate; 25.2% | 2028 | - | 2033 | 2040 | - (accelerator model) |
| 4 Oct 2026 weekly PDF | gross debt x avg rate; 25.3% (FY2027 opening) | FY2029 | FY2032 | opening FY2034 | - | - |
| 4 Nov 2026 weekly PDF | gross debt x avg rate; 26.4% | 2030 | 2035 | 2033 | - | - |
| 16 Nov 2026 weekly PDF | gross debt x avg rate; 26.4% | 2028 | 2030 | 2032 | - | - |
| 23 Nov 2026 weekly PDF | gross debt x avg rate; 26.9% (I = $1.45T) | 2028 | 2031 | 2033 | - | - |
| FRED edition, 27 Oct 2026 (repo outputs/runs) | FRED gross-type interest; Case C | May 2030 | Mar 2033 | - | - | Case C Jun 2036 (I/R 55.4%); A, B none |
| FRED edition, 3 Nov-1 Dec 2026 (repo outputs/runs) | same; Case C | Mar-Apr 2028 | May-Jun 2031 | - | - | Case C Jan 2032 (I/R 42.3-42.5%); A, B none |
| Template 7 Dec 2026 | net interest; 19.5% | Case C: I/R 35.9% in 2030 (A 18.4%, B 21.4%) | - | - | - | Case C Jul 2036 (I/R 71.4%); A, B none |
| v3 (7 Dec 2026) | net; 19.5% | median path not reached by 2045 (I/R 26.6%) | - | - | - | median none through 2050; 10th pct Jun 2031; P 2030/35/45 4%/28%/28% |
| **v4, net (headline)** | net; 19.5% | FY2032 (FY2030-FY2036) | FY2036 (FY2032-FY2041) | FY2033 | FY2046 | median Mar 2031; 10th pct Dec 2029 |
| **v4 on the old identity** (gross debt x avg marketable rate) | old basis; 26.2% | FY2028 (FY2027-FY2028) | FY2033 (FY2030-FY2038) | FY2033 | FY2044 | same paths |

Old-report figures are as printed in the PDFs (calendar or fiscal year as each report stated). "-" = not stated in that report.

**Mechanical sources of the gaps:**

1. **Interest measure.** The weekly PDFs used I = gross debt x average rate: $40.71T x 3.57% = $1.45T (23 Nov), 26.9% of receipts. Treasury net interest for FY2026 is $1.052T (19.5%). The ratio is 1.38. A 30% / 40% line on the old basis corresponds to 21.7% / 28.9% on the net basis. v4 reaches those net levels in FY2028 / FY2031 (median). The gap comes from intragovernmental debt (about $7.7T earning interest paid to trust funds, which nets out of net interest) and other interest income.
2. **Rate path.** The 23 Nov weekly run raised the effective rate by about +0.3 pp per year plus accelerators (3.57% in 2026, 4.79% in 2030, 12.19% in 2045 in its table). The template's Case C used +0.424 pp per year. v3 let the real rate revert to 0.69 pp, so the average marketable rate fell to about 3.1% by 2035. v4's median average marketable rate is 3.52% in 2026, 4.52% in 2030, 5.15% in 2035, 8.09% in 2045: slower than the weekly accelerator path to 2035 and of similar size by 2045.
3. **Deficit path.** The weekly runs grew the primary deficit at 5.5% a year, mandatory at 6.1% and revenue at 4.5% nominal, plus accelerators. v4 grows mandatory at 3.55% real plus CPI and caps real receipts growth at the outlay trend, giving median deficit/receipts of 50% in FY2030, 67% in FY2035, 143% in FY2045 (36.9% in FY2026). v3's lower tail fell to 22% by 2035; v4's 10th percentile is 49% in 2035.
4. **Where v4 lands.** On the old identity, v4 reaches 30% in FY2028 and 40% in FY2033 (10th-90th percentile FY2030-FY2038), and gross debt passes $60T in FY2033. The weekly PDFs placed these at 2028-2030, 2030-2035 and 2032-2034. Interest exceeding receipts arrives in FY2044 on the old identity against 2040 in the 15 Sep run. On the net basis the 30% and 40% lines arrive later (FY2032, FY2036) because net interest is 1.38x smaller in FY2026. v4's median break month (Mar 2031) is earlier than the template Case C shift (Jul 2036) and later than the FRED-edition Case C (Jan 2032) by the amounts shown; Case C extrapolates the 2021-26 rate slope, while v4 derives the rate from repricing, the real-rate anchor and the term premium.

## 5. Sensitivities (4,000 paths each)

| Case | Real-rate centre (pp) | 10th pct | Median break | P by 2030 / 2035 / 2045 | Median net I/R 2030 / 2035 / 2045 | Avg marketable rate 2045 |
|---|---|---|---|---|---|---|
| Base | 2.05 | Dec 2029 | Mar 2031 | 44% / 77% / 99% | 28.2 / 38.9 / 99.7 | 8.09 |
| S1 no bond-market feedback (beta_debt=0, beta_deficit=0) | 2.05 | Apr 2031 | Sep 2039 | 5% / 48% / 53% | 27.2 / 31.7 / 45.3 | 4.12 |
| S2 low feedback (1 bp per pp debt/GDP, no deficit term) | 2.05 | Nov 2030 | Oct 2032 | 13% / 58% / 74% | 27.5 / 33.4 / 55.9 | 5.03 |
| S3 high feedback (4 bp per pp debt/GDP, 25 bp per pp deficit/GDP) | 2.05 | Sep 2026 | Jul 2034 | 45% / 50% / 62% | 29.4 / 47.4 / 218.1 | 13.15 |
| S4 real rate centred on today's level (1.63 pp) | 1.63 | Feb 2030 | Nov 2031 | 38% / 64% / 94% | 27.3 / 35.5 / 85.0 | 7.32 |
| S5 anchor FY1963-2026 ex-ZIRP | 2.33 | Sep 2029 | Feb 2031 | 48% / 85% / 99% | 28.9 / 41.0 / 109.5 | 8.66 |
| S6 v3 anchor (FY2001-26 mean incl. ZIRP), feedback on | 0.69 | Jul 2030 | Jan 2040 | 24% / 41% / 66% | 25.0 / 28.5 / 58.4 | 5.61 |
| S7 no correlation of real rate with growth (lambda=0) | 2.05 | Nov 2029 | Feb 2031 | 47% / 76% / 98% | 28.6 / 39.9 / 102.8 | 8.33 |
| S8 receipts real growth uncapped (v3 behaviour) | 2.05 | Dec 2029 | Apr 2031 | 44% / 67% / 82% | 28.0 / 38.3 / 99.5 | 8.05 |

Break timing is not monotone in the feedback strength: the break test needs I/R to accelerate in every later month, and paths whose term premium reaches the 10 pp guard stop accelerating, which defers the qualifying month (S3).

## 6. Drivers (base case, terciles of each drawn parameter)

| Parameter | Low third: median / P(break) / I/R 2045 | Middle third | High third |
|---|---|---|---|
| pi_star | 1.71 / 99% / 75 | 2.31 / 100% / 113 | 2.77 / 100% / 110 |
| g_real | 0.33 / 100% / 236 | 1.92 / 99% / 99 | 2.81 / 100% / 59 |
| g_gdp | 1.63 / 99% / 149 | 2.00 / 100% / 88 | 2.46 / 100% / 74 |
| rho_star | 1.38 / 99% / 126 | 1.93 / 100% / 98 | 2.47 / 100% / 82 |
| gM | 3.07 / 100% / 83 | 3.56 / 100% / 99 | 4.05 / 99% / 120 |

## 7. Backtest (calibration through the origin FY only; 1,000 paths)

| Origin | Years | MAE pp | Bias pp | Actuals inside 10-90% | Predicted FY2026 I/R | Actual | Real-rate centre (anchor span) |
|---|---|---|---|---|---|---|---|
| FY2010 | 16 | 207.9 | +207.9 | 0% | 803.1 | 19.5 | 2.75 (1990-2008) |
| FY2015 | 11 | 5.6 | +5.6 | 45% | 31.9 | 19.5 | 2.75 (1990-2008) |
| FY2019 | 7 | 2.2 | +2.2 | 57% | 23.6 | 19.5 | 2.75 (1990-2008) |

v3 backtest MAE for the same origins: 52.1 / 1.5 / 3.0 pp. The FY2010 origin extrapolates FY2000-10 trends (falling real receipts, rising mandatory growth) with a pre-2008 real rate and diverges; it is not informative about the 2010s. The FY2015 and FY2019 origins over-forecast FY2026 I/R (31.9% and 23.6% vs 19.5%) because the 2015-2021 real rates stayed below the ex-ZIRP anchor.

## 8. Assumptions not taken from a source

- Term-premium coefficients: literature ranges quoted from memory (section 1); sensitivities S1-S3.
- Real rate tied one-for-one to real GDP growth deviations (lambda = 1); S7 sets lambda = 0.
- Real receipts growth cap at the outlay real trend (no policy change); S8 removes it.
- CPI-U used for GDP inflation (the GDP deflator typically runs slightly lower).
- From v3: 60% COLA-indexed mandatory share; 3-month average bill maturity; intragovernmental holdings flat at $7.747T; trust-fund rate moves 10% a year toward the market rate; FY2026 values preliminary; mandatory FY2026 a residual.
- Paths are smooth (window means); recessions and policy changes are not simulated.

## 9. Sources

- OMB Budget FY2027 Historical Tables 1.1, 3.1, 7.1, 8.1 (April 2026).
- U.S. Treasury Fiscal Data: Monthly Treasury Statement Tables 1 and 9 (Sep 2026); MSPD Table 3 (30 Nov 2026); Interest Expense on the Debt Outstanding; Average Interest Rates; Historical Debt Outstanding; Debt to the Penny.
- U.S. Treasury Quarterly Release Data 2026 Q3 (average maturity of marketable debt, 71 months, Jun 2026); GAO-26-107529.
- FRED: CPIAUCSL, GS10 (1953-Nov 2026), GDP and GDPC1 (through 2026Q3), retrieved 7 Dec 2026.
- Laubach (2009), JEEA 7(4); Gamber and Seliski (2019), CBO Working Paper 2019-01 (coefficients from memory).
- Earlier Hourglass reports: weekly PDFs of 15 Sep, 4 Oct, 4 Nov, 16 Nov and 23 Nov 2026; FRED-edition runs 27 Oct-1 Dec 2026 (plendl-hourglass-model outputs/runs); template run 7 Dec 2026.

## 10. Forecast record vs actual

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


![Forecast record vs actual](forecast_record_vs_actual.png)


## 11. Acceleration correction and corrected v4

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

![Corrected v4](hourglass_v4_corrected_fan.png)


![v4 fan chart](hourglass_v4_fan.png)
