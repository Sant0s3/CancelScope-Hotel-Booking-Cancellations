
# CancelScope — Hotel Booking Cancellation Analysis

## Project Overview

CancelScope is an exploratory data analysis project investigating hotel booking cancellations using the Hotel Booking Demand dataset.

The project examines booking characteristics associated with cancellation behavior and evaluates whether observed patterns remain consistent over time.

The goal is to provide evidence that can help a hotel revenue manager decide which areas deserve further investigation.

## Business Question

Which booking characteristics are associated with hotel cancellations, and how reliable are these relationships across different time periods?

The primary metric is:

Cancellation Rate = (Canceled Bookings / Total Bookings) × 100

A booking is classified as canceled when `is_canceled = 1`.

## Dataset

**Source:** TidyTuesday — Hotel Booking Demand, February 11, 2020.

Dataset page:
https://github.com/rfordatascience/tidytuesday/tree/main/data/2020/2020-02-11

Direct CSV:
https://raw.githubusercontent.com/rfordatascience/tidytuesday/main/data/2020/2020-02-11/hotels.csv

Dataset characteristics:

- 119,390 booking records.
- 32 original columns.
- City Hotel and Resort Hotel.
- Arrival dates from July 2015 through August 2017.

The primary exploratory analysis uses 2015–2016 observations. January–August 2017 is used for a time-separated validation check.

## Project Structure

```text
hotel_cancellations/
│
├── data/
│   └── hotels.csv
│
├── figures/
│   ├── 01_lead_time_histogram.png
│   ├── 02_lead_time_boxplot.png
│   ├── 03_adr_histogram.png
│   ├── 04_confounder_market_segment.png
│   ├── 05_monthly_cancellation_trend.png
│   ├── 06_market_segment_cancellation.png
│   ├── 07_deposit_cancellation.png
│   ├── 08_lead_time_histogram_15_bins.png
│   ├── 09_previous_cancellations_temporal_shift.png
│   └── interactive_cancellation.html
│
├── analysis_plan.md
├── ai_log.md
├── findings_log.csv
├── EDA_REPORT.md
├── README.md
│
├── check_data.py
├── eda.py
├── evidence.py
├── verify_hypotheses.py
├── update_findings_log.py
├── holdout_check.py
├── investigate_previous_cancellations.py
├── plot_previous_cancellation_shift.py
└── update_h4_assessment.py
```

## Installation

Python 3.10 or later is recommended.

Install the required libraries:

```bash
pip install pandas numpy scipy matplotlib seaborn plotly statsmodels
```

## Download the Dataset

Create the data directory if it does not exist:

```bash
mkdir data
```

Download the CSV:

```bash
curl -L "https://raw.githubusercontent.com/rfordatascience/tidytuesday/main/data/2020/2020-02-11/hotels.csv" -o "data/hotels.csv"
```


## Reproducing the Analysis

From the project root, install the dependencies:

```bash
pip install pandas numpy scipy matplotlib seaborn plotly statsmodels
```

Make sure `data/hotels.csv` exists, then run the complete analysis pipeline:

```bash
python run_analysis.py
```

The pipeline executes all nine analysis scripts sequentially and stops if any script fails.

It regenerates the data audit, exploratory figures, statistical evidence, hypothesis verification, 2017 holdout results, temporal investigation, and findings log.

The final written report (`EDA_REPORT.md`) and project documentation are maintained separately.


## Analysis Methods

The project includes:

- Data shape, data types, missing-value, and duplicate analysis.
- Numerical and categorical exploratory analysis.
- Cancellation rates across booking characteristics.
- Confidence intervals using the Wilson method.
- Bootstrap confidence intervals for median lead time.
- Two-proportion z-test.
- Chi-square tests of independence.
- Permutation testing with 5,000 permutations.
- Holm correction for multiple hypothesis testing.
- Time-separated comparison using 2017 observations.
- AI-generated hypothesis verification.

## Main Findings

1. City Hotel had a higher full-dataset cancellation rate (41.73%) than Resort Hotel (27.76%).
2. Longer lead times were associated with higher cancellation rates in the 2015–2016 exploratory subset.
3. Deposit type showed a strong association with cancellation status.
4. Market segment showed substantial differences in cancellation rates.
5. The previous-cancellation association observed in 2015–2016 reversed in 2017 and was not validated as a stable relationship.

These are observational findings and should not be interpreted as proof of causation.

## Important Limitations

- The dataset contains 31,994 exact duplicate rows, with no unique booking ID to establish their meaning.
- Removing exact duplicates changes the overall cancellation rate substantially.
- The `company` column has approximately 94% missing values.
- The dataset contains no customer identifier for reliable customer-level longitudinal analysis.
- The 2017 validation comparison is not fully blind.
- The reference period has incomplete 2015 month coverage.
- Findings from two hotels and a historical period may not generalize to other properties.

## Repository Contents

- `analysis_plan.md`: Initial business and analysis plan.
- `EDA_REPORT.md`: Final exploratory analysis report.
- `ai_log.md`: AI-generated hypotheses and verification notes.
- `findings_log.csv`: Hypothesis test results and assessments.
- `check_data.py`: Initial data quality audit.
- `eda.py`: Exploratory analysis and visualizations.
- `evidence.py`: Statistical evidence and confidence intervals.
- `verify_hypotheses.py`: AI hypothesis testing.
- `holdout_check.py`: 2017 time-separated validation.
- `investigate_previous_cancellations.py`: Temporal investigation of previous cancellations.

## Reproducibility Note

The analysis uses the original dataset and explicitly documents the duplicate-record sensitivity check. The report distinguishes full-dataset results from the 2015–2016 exploratory subset and the 2017 validation comparison.
