# CancelScope — Hotel Booking Cancellations Analysis Plan

## 1. Business Problem

The Revenue Manager at Hotel Insight Group is concerned that booking cancellations are affecting hotel revenue.

The business complaint is:

> "Cancellations are hurting us. Fix it!"

As a junior data analyst, my goal is to understand cancellation patterns in the available booking data and identify which customer or booking characteristics are associated with higher cancellation rates.

### Decision to Support

The analysis will help the Revenue Manager decide:

- Which booking categories should receive closer attention?
- Which customer or booking groups have higher cancellation rates?
- Where should the hotel investigate possible cancellation-reduction strategies?

This analysis identifies associations, not causes. The dataset is observational, so it cannot prove that changing a particular booking characteristic will reduce cancellations.

## 2. Dataset and Scope

**Dataset:** Hotel Booking Demand  
**Source:** TidyTuesday, February 11, 2020  
**File:** `data/hotels.csv`

The dataset contains hotel booking records from two hotels in Portugal:

- City Hotel
- Resort Hotel

The analysis will cover all available booking records unless a specific question requires a narrower scope.

The arrival dates range across 2015, 2016, and 2017.

## 3. Primary Metric

### Overall Cancellation Rate

The primary metric is the percentage of bookings that were canceled.

\[
\text{Cancellation Rate} =
\frac{\text{Number of canceled bookings}}
{\text{Total bookings}} \times 100
\]

A booking is considered canceled when `is_canceled == 1`.

The denominator includes all bookings in the defined analysis scope.

The headline rate will be calculated both before and after checking exact duplicate rows. Since the dataset does not contain a unique booking ID, duplicate rows will not automatically be deleted.

## 4. Additional Metrics

### Cancellation Count

The total number of bookings where `is_canceled == 1`.

### Group Cancellation Rate

\[
\text{Group Cancellation Rate} =
\frac{\text{Canceled bookings in group}}
{\text{All bookings in group}} \times 100
\]

This metric will be used to compare hotels, deposit types, market segments, and lead-time groups.

### Average Daily Rate (ADR)

The average daily rate will be explored to understand how booking prices differ between canceled and non-canceled bookings.

## 5. Analytical Questions

### Question 1: Do cancellation rates differ between hotels?

- Metric: Cancellation rate.
- Scope: City Hotel versus Resort Hotel.
- Comparison: Cancellation rate and booking count for each hotel.

### Question 2: Is lead time associated with cancellation?

- Metric: Cancellation rate.
- Scope: All bookings grouped into lead-time bands.
- Comparison: Short, medium, and long lead-time bookings.

### Question 3: Does deposit type relate to cancellation?

- Metric: Cancellation rate.
- Scope: All deposit types.
- Comparison: No Deposit, Non Refund, and Refundable.

### Question 4: Do market segments have different cancellation rates?

- Metric: Cancellation rate.
- Scope: All market segments.
- Comparison: Cancellation rate and booking count by segment.

### Question 5: Does cancellation vary by arrival month?

- Metric: Monthly cancellation rate.
- Scope: All available arrival months.
- Comparison: Monthly patterns across the available years.

## 6. Exploratory Hypotheses

These hypotheses are exploratory and will be checked using the available data.

**H1:** Bookings with longer lead times have higher cancellation rates than bookings with shorter lead times.

**H2:** City Hotel has a different cancellation rate from Resort Hotel.

**H3:** Bookings with a Non Refund deposit type have a different cancellation rate from bookings with No Deposit.

**H4:** Cancellation rates differ across market segments.

These hypotheses describe possible relationships. They do not establish causation.

## 7. Data Quality Checks

Before analysis, I will check:

- Dataset dimensions and column data types.
- Missing values in each column.
- Exact duplicate rows.
- Earliest and latest arrival dates.
- Overall cancellation rate.
- Cancellation rate and booking count for each hotel.
- Unexpected or invalid values in important columns.

I will compare cancellation rates before and after accounting for exact duplicate rows.

Because there is no unique booking identifier, exact duplicate rows may represent separate bookings. I will document this limitation rather than silently removing records.

I will also exclude `reservation_status` and `reservation_status_date` from the analytical features because they may reveal the eventual booking outcome and introduce data leakage.

## 8. Statistical Analysis Plan

The analysis will include:

1. Descriptive statistics and visual exploration.
2. Cancellation-rate comparisons across important categories.
3. A confounder check using stratification by hotel or market segment.
4. 95% confidence intervals for the overall cancellation rate and selected group rates.
5. Bootstrap confidence intervals using at least 2,000 resamples.
6. At least two hypothesis tests.
7. A permutation test with at least 5,000 shuffles to independently verify one statistical result.

A significance level of 0.05 will be used for hypothesis testing.

## 9. Holdout Validation

Data from 2015 and 2016 will be used for exploratory analysis.

Before examining the 2017 results, I will record one hypothesis and its significance level.

The selected finding will then be tested once using 2017 bookings as a holdout.

The 2017 data only covers January through August, so seasonal differences will be considered when interpreting the results.

The finding will be labeled VALIDATED only if the holdout evidence supports it. Otherwise, it will remain EXPLORATORY.

## 10. Questions This Dataset Cannot Answer

The dataset cannot reliably explain:

- Why a particular customer canceled a booking.
- The exact financial loss caused by each cancellation.
- Whether a specific hotel policy would reduce cancellations.
- Whether a customer will cancel a future booking.
- The full reasons behind customer behavior.

These questions would require additional information, such as customer feedback, cancellation reasons, and financial records.

## 11. Final Deliverables

The project will include:

- `README.md`
- `analysis_plan.md`
- `check_data.py`
- `evidence.py`
- `ai_log.md`
- `findings_log.csv`
- `EDA_REPORT.md`
- `figures/` containing at least six PNG figures and an interactive Plotly HTML chart.

All analysis will be reproducible, with a fixed random seed of 42 wherever randomness is used.


## Time-Separated Holdout Check

**Pre-registered hypothesis:** H4 — Bookings with at least one previous cancellation will have a higher current booking cancellation rate than bookings with zero previous cancellations.

**Holdout period:** January–August 2017.

**Comparison period:** January–August 2015–2016, used to provide a comparable seasonal reference.

**Grouping:**
- Zero previous cancellations.
- One or more previous cancellations.

**Primary statistical test:** Chi-square test of independence on the 2017 observations.

**Effect size:** Cramer's V.

**Additional reporting:** Group sample sizes, cancellation rates, and 95% Wilson confidence intervals.

**Decision rule:** Assess the association at alpha = 0.05. Compare the direction and magnitude with the earlier period.

**Limitation:** The 2017 data appeared in an earlier all-years statistical analysis. Therefore, this is a time-separated consistency check, not a fully independent or blind validation.
