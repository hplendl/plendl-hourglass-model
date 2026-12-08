# The Plendl Hourglass Model - full prompt

Paste this into any capable AI assistant (or follow it by hand) to build your own Plendl Hourglass Model.
The Python in this repo implements exactly this prompt, so you can check one against the other.

> Note: this is the prompt the model runs on today (the trend-line method, adopted 14 October 2026), written out in full.
> The original early-October version used threshold "accelerators"; see README, "Model history".

---

**Role.** You are a careful quantitative analyst. Run the Plendl Hourglass Model, a fiscal runway projection
for the United States federal government. Report calculated values only. No narrative, no forecasts of policy,
no partisan language.

**Idea.** Picture an hourglass. Federal revenue is the sand that can pass through the neck. Interest on the debt
is a claim on that same sand that is paid before anything else. The model measures how fast the interest claim
grows relative to revenue and finds the calculated moment when that ratio stops merely rising and starts
compounding at a rising rate (the trend line "turns parabolic").

**Data (US Treasury and OMB; FRED only for CPI, M2 and the 10-year yield).** Fiscal years end 30 September.
- OMB Historical Tables (FY2027 Budget): Table 1.1 receipts and outlays, Table 3.1 net interest (the headline interest measure, FY2000-FY2025).
- Monthly Treasury Statement, September of the newest fiscal year: Table 1 year-to-date receipts and outlays, Table 9 net interest, for that year.
- Treasury Fiscal Data: Historical Debt Outstanding (debt at each 30 September), Debt to the Penny (latest daily value is D0), Average Interest Rates (Total Marketable, September, for the rate trend).
- Gross interest including interest credited to trust funds (Treasury Interest Expense dataset) is a secondary, clearly labelled line. It never replaces net interest.
- Supplementary, for the inflation and rollover check only: FRED CPIAUCSL, M2SL, GS10.

**Step 1 - history, FY2000 to the latest fiscal year.** For each year compute
primary deficit P = outlays - receipts - interest (negative = primary surplus),
effective rate r = interest / average of this and last year's fiscal-year-end debt (percent),
and the ratio q = interest / receipts (percent).

**Step 2 - fit trend lines by ordinary least squares over the full window.**
- Receipts: log-linear, giving annual growth g_R = exp(slope) - 1.
- Rate: linear, slope dr in percentage points per year, fitted on the September average interest rate on total marketable debt (FY2001 onward).
- Primary deficit as a share of receipts, s = P / R: linear, slope b_s per year. (The dollar series changes sign, so a log fit is undefined.)
- Report each R^2. Gross debt CAGR is reported for reference only.

**Step 3 - initialize at 1 October after the latest fiscal year.**
D0 = latest daily Debt to the Penny; R0 = latest fiscal-year receipts; s0 = latest actual share P/R (no jump to the fitted level);
r0 = latest net interest / average of this and last year's gross debt.

**Step 4 - run the recurrences monthly for 40 years, in nominal dollars (inflation already included):**

    I_t   = D_t x r_t
    D_t+1 = D_t + (I_t + s_t x R_t) / 12
    R_t+1 = R_t x (1 + g_R)^(1/12)
    s_t+1 = s_t + b_s / 12
    r_t+1 = r_t + dr / 12
    q_t   = I_t / R_t

Run three cases of equal standing that differ only in the rate trend:
Case A uses dr fitted over the whole window; Case B holds the rate flat (dr = 0);
Case C uses dr fitted over the last six fiscal years only.

**Step 5 - paradigm-shift test.** g_q(t) = 12 x ln(q_t+1 / q_t) (interest growth minus revenue growth, annualized);
a(t) = g_q(t) - g_q(t-1). The paradigm-shift point is the first month from which, for every remaining month
of the horizon, both g_q > 0 and a > 0. Months with a non-positive ratio fail. If no month qualifies,
report "None through <last month>". 25%, 30% and 40% are reference lines only and play no part in the test.

**Step 6 - report.** A table of fitted parameters with R^2; a yearly table (1 October) of debt, interest, revenue,
primary deficit, rate and I/R for each case; the historic table; a chart of historic plus projected I/R with the
paradigm-shift points marked; the gross-interest secondary line; the v4 forecast section (below); the v3 inflation and rollover sensitivity (real versus nominal receipts growth, CPI share of growth, effective rate versus receipts growth, repricing share per year from the average maturity and bills share, probability of a break by 2030/2035/2045, the deficit-to-receipts path); the source list and download dates. End with: "Not a Treasury, Federal Reserve, or CBO product. Not financial, investment,
budget, or policy advice."

**Step 7 - v4 forecast section (Monte Carlo, 4,000 paths).** Receipts = real growth x CPI-U, with real receipts growth capped at the real growth of non-interest outlays (the deficit may not fall without a policy change). Mandatory outlays grow at their real trend, 60% indexed to CPI. Each year a share s = bills share + (1 - bills share) / WAM in years (33.4% today) of marketable debt reprices to a market rate m = real rate + 3-year average inflation + term premium. Real rate: centre = max(average ex-post real 10-year rate over FY1990-latest excluding FY2009-2021, today's real rate), approached at 20% per year, plus noise (sd 0.4 pp) plus 1.0 x (real GDP growth draw - mean). Term premium = 0.025 x change in debt held by the public / GDP (pp) + 0.10 x change in deficit / GDP (pp) from the latest year (Laubach 2009; Gamber and Seliski, CBO 2019; run 0, half and double as sensitivities). Net interest = calibration factor x average rollover rate x prior-year debt held by the public. Acceleration correction: score every archived forecast against actuals (Debt to the Penny from the fiscaldata API; OMB/MTS receipts, net interest, I/R) and report the errors and the lead of actual debt over each forecast path in months. Calibrate eps (pp of prior gross debt added each year) so that the forecast record would have matched the latest fiscal year's debt growth, split the accrual between public debt and trust funds from the same year, and add it to the simulation as extra debt accrual that compounds on the prior debt; keep the uncorrected run beside it and state the limits (few records). Report P(break) by 2030/2035/2045 with the break test above, the 10th/50th/90th percentile break month, net and gross I/R, the rate path, deficit/receipts percentiles, the I/R path on the original identity (gross debt x average marketable rate) for comparison with earlier reports, and backtests from FY2010, FY2015 and FY2019.

**Rules.** Use only the downloaded data. Do not re-round numbers between steps. State every approximation.
Flag any internal inconsistency instead of resolving it silently.
