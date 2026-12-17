
# CancelScope: Hotel Booking Cancellations — EDA Report

## 1 Business Question

### Business context

Hotel cancellations create uncertainty for revenue planning, room allocation, staffing, and pricing decisions. The Revenue Manager's request, "Cancellations are hurting us. Fix it!", is too broad to act on directly. This analysis investigates which booking characteristics are associated with cancellations and whether those patterns are sufficiently consistent to inform further business investigation.

### Decision to support

The analysis aims to identify booking characteristics that are associated with higher cancellation rates. These findings can help the hotel identify areas for further investigation and design future operational tests. This is an exploratory analysis, not a cancellation prediction system or proof that changing any individual booking characteristic will prevent cancellations.

### Primary metric

The cancellation rate is defined as:

**Cancellation rate = canceled bookings / total bookings × 100**

A booking is considered canceled when `is_canceled = 1`. The denominator includes all bookings in the relevant analysis population.

The analysis also compares cancellation rates across hotel types, lead-time groups, deposit types, market segments, and previous-cancellation history.

## 2 Data

### Source and scope

The analysis uses the Hotel Booking Demand dataset published through TidyTuesday on February 11, 2020:

https://github.com/rfordatascience/tidytuesday/tree/main/data/2020/2020-02-11

The dataset contains 119,390 booking records and 32 original columns. It covers City Hotel and Resort Hotel bookings, with arrival dates from July 2015 through August 2017.

The main exploratory analysis uses 2015–2016 observations (78,703 bookings). The January–August 2017 observations (40,687 bookings) were reserved for a time-separated validation check.

### Data quality

The original dataset contains 31,994 exact duplicate rows. There is no unique booking identifier available to establish whether these records are accidental duplicates or repeated legitimate booking records.

For that reason, the primary analysis retains the original records rather than silently deleting duplicates. The cancellation rate using all records is 37.04% (44,224 canceled bookings out of 119,390). After removing exact duplicate rows as a sensitivity check, the rate becomes 27.49% across 87,396 rows. This substantial difference is an important data-quality limitation.

Missing values include:

- `company`: 112,593 missing values (94.31%).
- `agent`: 16,340 missing values (13.69%).
- `country`: 488 missing values (0.41%).
- `children`: 4 missing values.

The analysis does not use `company` as a main explanatory variable because of its high missingness. Small categories, including `Undefined` market segment (n=2), are not interpreted as reliable group-level evidence.

The columns `reservation_status` and `reservation_status_date` are excluded from explanatory analysis because they directly describe the booking's eventual outcome and could introduce information leakage.

## 3 Findings

### Finding 1: Cancellation rates differ between hotel types

**EXPLORATORY — statistically supported association**

In the full dataset, City Hotel recorded a cancellation rate of 41.73% (33,102 cancellations among 79,330 bookings), compared with 27.76% for Resort Hotel (11,122 among 40,060).

The difference is 13.96 percentage points, with a 95% confidence interval of 13.41 to 14.52 percentage points.

The two-proportion z-test produced a statistic of 47.1755. The corresponding chi-square cross-check agreed with the z-test. The p-value is reported as p < 0.001 because the numerical output underflowed when displayed.

A permutation test using 5,000 permutations found no shuffled difference as extreme as the observed difference. Its plus-one p-value was 0.000200.

The 2015–2016 exploratory subset showed a similar pattern: City Hotel had a 41.32% cancellation rate, compared with 26.29% for Resort Hotel.

**Interpretation:** Hotel type is associated with cancellation differences in this dataset. The analysis does not establish why the difference exists or prove that hotel type causes cancellations.

Figures: `06_market_segment_cancellation.png` and `05_monthly_cancellation_trend.png` provide supporting context; hotel-specific rates are also reported by `evidence.py`.

### Finding 2: Longer lead times are associated with higher cancellation rates

**EXPLORATORY — distributional association**

In the 2015–2016 exploratory subset, cancellation rates increased across lead-time bands:

- 0–7 days: 9.99% (n=13,925).
- 8–30 days: 26.52% (n=12,602).
- 31–90 days: 35.55% (n=20,140).
- 91–180 days: 43.42% (n=15,748).
- 181–365 days: 57.67% (n=14,504).
- More than 365 days: 77.63% (n=1,784).

The median lead time was 113 days for canceled bookings and 41 days for non-canceled bookings in this subset. The Mann–Whitney U test indicated a statistically significant distributional difference (p < 0.001), with a rank-biserial correlation of 0.411.

**Interpretation:** Longer lead times are associated with higher cancellation rates. This pattern may be useful for further investigation into booking policies and advance-booking communication. It does not show that reducing lead time will necessarily reduce cancellations.

Figures: `01_lead_time_histogram.png`, `02_lead_time_boxplot.png`, and `08_lead_time_histogram_15_bins.png`.

### Finding 3: Deposit type has a strong association with cancellation

**EXPLORATORY — strong association**

In the 2015–2016 subset, cancellation rates differed substantially by deposit type:

- No Deposit: 26.57% (n=68,107).
- Non Refund: 99.19% (n=10,461).
- Refundable: 7.41% (n=135).

The chi-square test of independence was statistically significant (p < 0.001), with Cramer's V of 0.514. Expected cell frequencies were all above five.

**Interpretation:** Deposit type is strongly associated with cancellation status in this dataset. However, deposit policies may be related to other booking characteristics and customer selection. These results do not establish that changing deposit policy would produce the same differences.

Figure: `07_deposit_cancellation.png`.

### Finding 4: Market segment and hotel type show additional differences

**EXPLORATORY — descriptive comparison**

In the 2015–2016 subset, the Groups market segment had a cancellation rate of 62.30% (n=13,957). Online TA had 33.94% (n=33,826), while Offline TA/TO had 34.48% (n=18,552). Direct bookings had a rate of 15.27% (n=7,977).

A stratified comparison by hotel and market segment showed that City Hotel cancellation rates remained higher than Resort Hotel rates in every market segment with both hotel types represented and at least 100 observations in each comparison cell.

**Interpretation:** Market segment contributes useful descriptive context, but it does not by itself explain the overall hotel-type difference. Other confounding variables may still be present.

Figure: `04_confounder_market_segment.png` and `06_market_segment_cancellation.png`.

### Finding 5: Previous-cancellation history was not stable over time

**EXPLORATORY — not validated in 2017**

In the 2015–2016 subset, bookings with one or more previous cancellations had a cancellation rate of 94.97% (n=6,206), compared with 31.15% for bookings with zero previous cancellations. The initial chi-square test was statistically significant (p < 0.001), with Cramer's V of 0.358.

However, the association did not generalize to 2017. In the 2017 observations, the cancellation rate was 17.27% for bookings with one or more previous cancellations (n=278), compared with 38.85% for bookings with zero previous cancellations (n=40,409). The direction reversed, and the 2017 association was very small (Cramer's V = 0.0365).

The proportion of bookings with one or more previous cancellations also changed substantially: 20.16% in 2015, 3.12% in 2016, and 0.68% in 2017.

**Interpretation:** The original association should not be treated as a stable cancellation-risk indicator. The reason for this temporal change cannot be established from the available data.

Figure: `09_previous_cancellations_temporal_shift.png`.

### Additional descriptive findings

The full dataset has an overall cancellation rate of 37.04%, with a 95% Wilson confidence interval of 36.77% to 37.32%.

The full-dataset median lead time was 113 days for canceled bookings and 45 days for non-canceled bookings. Bootstrap 95% confidence intervals were 112–115 days and 45–46 days, respectively.

ADR (average daily rate) was strongly right-skewed in the exploratory subset (skewness 17.59), with a maximum of 5,400. These extreme values require investigation before ADR is used in a predictive or financial model.

## 4 Limitations

1. **Duplicate records:** There are 31,994 exact duplicate rows, and no unique booking ID is available to determine their meaning. The large change in cancellation rate after deduplication makes this a major limitation.
2. **Observational data:** Associations and statistically significant tests do not establish causation.
3. **Missing data:** The `company` column is mostly missing, limiting its usefulness.
4. **Confounding:** Stratification by hotel and market segment checks only selected potential confounders. Other variables may explain some observed differences.
5. **Temporal instability:** The previous-cancellation relationship reversed in 2017. The 2017 group with previous cancellations is relatively small (n=278).
6. **Holdout limitations:** The reference period used for the 2017 comparison combines July–August 2015 with January–August 2016 because the dataset starts in July 2015. The comparison is therefore not balanced across all reference months. Also, 2017 was previously included in an all-years statistical analysis, so this was not a fully blind validation.
7. **No customer identifier:** The dataset does not provide a customer ID that would allow reliable longitudinal customer-level verification of previous cancellations.
8. **Scope:** The dataset covers two hotels and a historical period. Results may not generalize to other properties or current booking conditions.

## 5 Next Steps

1. Ask the data owner to clarify the meaning and origin of the exact duplicate records and whether a booking identifier exists.
2. Investigate the sharp change in the distribution of `previous_cancellations` across years before using it in operational decisions.
3. Explore lead-time and booking-channel patterns with additional stratification and carefully controlled predictive analysis.
4. Investigate extreme ADR observations and verify whether they represent valid rates, unusual stays, or data-quality problems.
5. Conduct a prospective test of any proposed deposit or booking-policy changes before claiming that they reduce cancellations.
6. If the analysis is developed into a predictive model, use a properly time-separated evaluation, leakage checks, calibration, and business-relevant evaluation metrics.

## 6 How to Reproduce

Run the following commands from the project root after installing the required Python packages:

```bash
pip install pandas numpy scipy matplotlib seaborn plotly statsmodels
python check_data.py
python eda.py
python evidence.py
python verify_hypotheses.py
python update_findings_log.py
python holdout_check.py
python investigate_previous_cancellations.py
python plot_previous_cancellation_shift.py
python update_h4_assessment.py
```

The scripts read the source file from `data/hotels.csv`. The EDA and plotting scripts save figures to `figures/`. Statistical and validation scripts print their results and may generate supporting CSV files. Randomized procedures use fixed seeds for reproducibility.

The analysis uses the original dataset unless a specific subset or validation period is stated. The report distinguishes full-dataset statistical results from 2015–2016 exploratory results and the 2017 time-separated comparison.

## Summary

The analysis identifies meaningful associations between cancellations and hotel type, lead time, deposit type, and market segment, while also revealing substantial duplicate-record uncertainty. The previous-cancellation hypothesis failed its 2017 validation, demonstrating why temporal checks and careful interpretation are necessary. These findings support further investigation and prospective testing, not immediate causal policy changes.
