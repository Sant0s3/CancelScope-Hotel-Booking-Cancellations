Five Testable Hypotheses – Hotel Booking Cancellations
Based strictly on the provided dataset schema and descriptive statistical summary, the following five hypotheses are proposed for further investigation.

The target variable is is_canceled:
- 0 = Booking not canceled.
- 1 = Booking canceled.
The overall mean of is_canceled is approximately 0.3704, indicating that the dataset contains both canceled and non-canceled bookings. This makes it suitable for investigating potential differences between the two groups.

These are research hypotheses, not established findings. The descriptive summary does not establish any of the proposed relationships.
Hypothesis 1: Lead Time and Booking Cancellations
Research question: Do bookings made further in advance have a different cancellation rate than bookings made closer to the arrival date?
- Independent variable: lead_time
- Dependent variable: is_canceled
Null hypothesis (H₀): There is no statistically significant difference in lead time between canceled and non-canceled bookings.

Alternative hypothesis (H₁): There is a statistically significant difference in lead time between canceled and non-canceled bookings.

Why investigate this?

Lead time measures how far in advance a booking was made. Investigating its relationship with cancellations could help identify whether booking timing is associated with cancellation behavior.

Suggested statistical tests:
- Mann–Whitney U test (recommended because lead time may not follow a normal distribution).
- Independent samples t-test as an alternative if its assumptions are reasonably satisfied.
Suggested pandas analysis:
- Group bookings by is_canceled.
- Compare mean and median lead_time.
- Visualize the distributions using boxplots.
Hypothesis 2: Hotel Type and Booking Cancellations
Research question: Does the cancellation rate differ between City Hotels and Resort Hotels?
- Independent variable: hotel
- Dependent variable: is_canceled
Null hypothesis (H₀): Hotel type and booking cancellation status are independent.

Alternative hypothesis (H₁): Hotel type and booking cancellation status are associated.

Why investigate this?

The dataset contains two hotel categories: City Hotel and Resort Hotel. Comparing their cancellation rates could help identify whether cancellation behavior differs between hotel types.

Suggested statistical tests:
- Chi-square test of independence.
- Cramér's V to measure the strength of the association.
Suggested pandas analysis:
- Create a contingency table using pd.crosstab().
- Calculate cancellation percentages for each hotel type.
- Visualize cancellation rates using a bar chart.
Hypothesis 3: Deposit Type and Booking Cancellations
Research question: Is booking cancellation status associated with the deposit type selected by customers?
- Independent variable: deposit_type
- Dependent variable: is_canceled
Null hypothesis (H₀): Deposit type and booking cancellation status are independent.

Alternative hypothesis (H₁): Deposit type and booking cancellation status are associated.

Why investigate this?

The dataset contains three deposit categories:
- No Deposit
- Non Refund
- Refundable
Deposit policies may influence customers' booking commitment and cancellation decisions. Investigating this relationship could provide useful information for hotel booking policies.

Suggested statistical tests:
- Chi-square test of independence.
- Cramér's V to measure association strength.
Suggested pandas analysis:
- Calculate cancellation rates for each deposit category.
- Create a contingency table.
- Visualize the results using a grouped or stacked bar chart.
Hypothesis 4: Previous Cancellations and Future Booking Cancellations
Research question: Are customers with a history of previous cancellations more likely to cancel their current bookings?
- Independent variable: previous_cancellations
- Dependent variable: is_canceled
Null hypothesis (H₀): There is no statistically significant difference in current booking cancellation rates across different previous cancellation counts.

Alternative hypothesis (H₁): Current booking cancellation rates differ across previous cancellation counts.

Why investigate this?

The dataset includes customers' previous cancellation histories. This provides an opportunity to investigate whether historical booking behavior is associated with their current cancellation decisions.

Suggested statistical tests:
- Chi-square test of independence after grouping previous cancellation counts into meaningful categories.
- Mann–Whitney U test comparing previous cancellation counts between canceled and non-canceled bookings.
Suggested pandas analysis:
- Compare previous_cancellations between the two cancellation groups.
- Examine the proportion of canceled bookings among customers with zero versus one or more previous cancellations.
- Visualize the relationship using a bar chart.
Hypothesis 5: Special Requests and Booking Cancellations
Research question: Is the number of special requests associated with the probability of a booking being canceled?
- Independent variable: total_of_special_requests
- Dependent variable: is_canceled
Null hypothesis (H₀): There is no statistically significant association between the number of special requests and booking cancellation status.

Alternative hypothesis (H₁): There is a statistically significant association between the number of special requests and booking cancellation status.

Why investigate this?

The number of special requests may provide an indication of customer engagement with their reservation. Investigating this variable could help determine whether customer interaction with the hotel is associated with cancellation behavior.

Suggested statistical tests:
- Mann–Whitney U test comparing the number of special requests between canceled and non-canceled bookings.
- Chi-square test of independence if the number of requests is treated as a categorical variable.
Suggested pandas analysis:
- Compare the median number of special requests between cancellation groups.
- Calculate cancellation rates for each request count.
- Visualize the relationship using a boxplot or bar chart.
Summary of the Five Hypotheses
#	Hypothesis	Independent variable	Dependent variable	Recommended test
1	Lead time affects cancellation behavior	lead_time	is_canceled	Mann–Whitney U
2	Hotel type is associated with cancellations	hotel	is_canceled	Chi-square
3	Deposit type is associated with cancellations	deposit_type	is_canceled	Chi-square
4	Previous cancellations are associated with current cancellations	previous_cancellations	is_canceled	Mann–Whitney U
5	Special requests are associated with cancellations	total_of_special_requests	is_canceled	Mann–Whitney U
Important Statistical Considerations
Before conducting these tests:
1. Significance level: Use \(\alpha = 0.05\).
2. Missing values: Check missing values in the variables used in each hypothesis before testing.
3. Multiple testing: Consider applying the Holm correction because five hypotheses are being tested.
4. Effect sizes: Report effect sizes alongside p-values. Statistical significance alone does not establish practical importance.
5. Interpretation: These tests investigate associations and group differences, not necessarily causal relationships.
Important distinction: The descriptive statistics show the available variables, their distributions, and summary characteristics. They do not establish that any of these five relationships actually exists.

My recommendation is to investigate these five hypotheses first, then use the results to decide which relationships deserve deeper analysis.



## Independent Verification of AI-Generated Hypotheses

**Verification date:** 2026-12-17

**Dataset scope:** 78,703 bookings from 2015–2016.

**Methodology:**
- H1: Mann-Whitney U test; rank-biserial correlation.
- H2: Chi-square test of independence; Cramer's V.
- H3: Chi-square test of independence; Cramer's V.
- H4: Chi-square test of independence after grouping previous cancellations into zero versus one or more; Cramer's V.
- H5: Mann-Whitney U test; rank-biserial correlation.
- Significance level: 0.05.
- Multiple testing: Holm correction across five hypotheses.

### Verification Results

| Hypothesis | Effect size | Result | Independent assessment |
|---|---:|---|---|
| H1: Lead time | 0.4106 | Significant | Supported as an association. Canceled bookings had a higher median lead time. |
| H2: Hotel type | 0.1483 | Significant | Downgraded: statistically significant, but the association is relatively small. |
| H3: Deposit type | 0.5136 | Significant | Supported as a strong association. Causality is not established. |
| H4: Previous cancellations | 0.3579 | Significant | Supported as an association. Customers with previous cancellations had a much higher observed cancellation rate. |
| H5: Special requests | -0.2852 | Significant | Reworded: cancellation status is associated with differences in the distribution of special-request counts. |

All five tests remained statistically significant after Holm correction. The displayed p-values were zero because of floating-point underflow; they should be reported as p < 0.001, not p = 0.

### Limitations and Independent Assessment

- Statistical significance does not establish causation.
- H2 has a smaller effect size than the other major associations.
- H5 has sparse observations in the four- and five-request categories.
- H5's two groups both have a median of zero; therefore, the distributions and effect size provide more information than the medians alone.
- H4 uses booking-level observations, not identified individual customers.
- These findings are exploratory and use only 2015–2016 observations.

**AI verification conclusion:** The five suggestions were useful starting points, but their practical importance and interpretation differ. H2 was downgraded and H5 was reworded based on the independent analysis.



## 2017 Time-Separated Holdout Check

**Hypothesis tested:** H4 — Bookings associated with customers who have previous cancellations have a higher current cancellation rate.

**Holdout period:** January-August 2017.

**Reference period:** January-August 2015-2016.

### Results

| Previous cancellation history | Reference cancellation rate | 2017 cancellation rate |
|---|---:|---:|
| Zero previous cancellations | 31.52% | 38.85% |
| One or more previous cancellations | 94.44% | 17.27% |

2017 statistical results:
- Sample size: 40,687 bookings.
- Chi-square statistic: 54.1966.
- Degrees of freedom: 1.
- P-value: < 0.001.
- Cramer's V: 0.0365.
- All expected cell frequencies were at least 5.

### Independent Assessment

**Verdict: Not validated in the 2017 time-separated check.**

The direction of the relationship reversed. In 2015-2016, bookings with previous cancellations had a substantially higher cancellation rate. In 2017, their cancellation rate was lower than that of bookings with zero previous cancellations.

The 2017 association was statistically significant but had a very small effect size.

The group with one or more previous cancellations also became much smaller, containing 278 bookings in 2017 compared with 3,059 in the reference period.

This finding demonstrates that an association observed in one period may not remain stable in another.

**Limitation:** The 2017 data had previously been included in an all-years statistical analysis. This is a time-separated consistency check, not a completely independent blind validation.

**Further investigation:** Examine the distribution of previous_cancellations by year and investigate possible changes in booking composition or data collection.

## Investigation of H4 Temporal Instability

The previous-cancellations investigation identified substantial changes in the distribution of this variable over time.

### Distribution by Year

| Year | Total bookings | Bookings with previous cancellations | Percentage |
|---|---:|---:|---:|
| 2015 | 21,996 | 4,435 | 20.16% |
| 2016 | 56,707 | 1,771 | 3.12% |
| 2017 | 40,687 | 278 | 0.68% |

### Cancellation Rates

| Year | Previous cancellations | Zero previous cancellations |
|---|---:|---:|
| 2015 | 98.96% | 21.37% |
| 2016 | 84.98% | 34.28% |
| 2017 | 17.27% | 38.85% |

### Hotel Stratification

The reversal was observed in both hotel types.

- City Hotel: the previous-cancellation group had a 14.06% cancellation rate in 2017, compared with 42.70% for the zero-history group.
- Resort Hotel: the previous-cancellation group had a 24.42% cancellation rate in 2017, compared with 30.80% for the zero-history group.

Therefore, hotel type alone does not explain the reversal.

### Data Quality Observations

- No missing values were found in previous_cancellations.
- No negative values were found.
- The maximum value was 26 in 2015, 13 in 2016, and 6 in 2017.
- Some exact-count categories have very small sample sizes and should not be interpreted independently.

### Conclusion

H4 is retained as an exploratory association for 2015-2016 but is not validated in 2017.

The sharp temporal change suggests possible population, booking-composition, or data-collection differences. The available data does not establish the reason.

Further investigation would be required before using previous_cancellations as a reliable operational risk indicator.

## H4 Temporal Validation and Final Verdict

The AI-generated hypothesis suggested that bookings with previous cancellations would be more likely to be canceled again.

### Initial exploratory result (2015–2016)

- Previous cancellations = 1+: cancellation rate 94.97% (n=6,206).
- Previous cancellations = 0: cancellation rate 31.15% (n=72,497).
- Chi-square test was statistically significant (p < 0.001).
- Cramer's V = 0.358, indicating a moderate association.

### 2017 time-separated validation

The relationship did not generalize to 2017:

- Previous cancellations = 1+: cancellation rate 17.27% (n=278).
- Previous cancellations = 0: cancellation rate 38.85% (n=40,409).
- Chi-square = 54.1966.
- Cramer's V = 0.0365.
- p < 0.001.

The direction reversed, and the effect size became very small.

### Additional investigation

The proportion of bookings with previous cancellations changed substantially:

| Year | Bookings with previous cancellations |
|---|---:|
| 2015 | 20.16% |
| 2016 | 3.12% |
| 2017 | 0.68% |

The reversal also appeared within both hotel types.

### Final verdict

H4 is retained as an exploratory association in 2015–2016 but is not validated as a stable relationship. The dataset does not contain a customer ID, and the reason for the temporal change cannot be established from these observations.

The 2017 comparison is not a fully blind validation because 2017 was previously included in an all-years statistical analysis. The reference period also has incomplete 2015 month coverage.
