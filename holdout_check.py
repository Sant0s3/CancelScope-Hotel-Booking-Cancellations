
import pandas as pd
import numpy as np

from scipy.stats import chi2_contingency
from statsmodels.stats.proportion import proportion_confint

DATA_PATH = "data/hotels.csv"
OUTPUT_PATH = "holdout_results.csv"

df = pd.read_csv(DATA_PATH)

# Convert month names into month numbers.
month_map = {
    "January": 1,
    "February": 2,
    "March": 3,
    "April": 4,
    "May": 5,
    "June": 6,
    "July": 7,
    "August": 8,
    "September": 9,
    "October": 10,
    "November": 11,
    "December": 12
}

df["arrival_month_num"] = (
    df["arrival_date_month"].map(month_map)
)

# Keep January-August for comparable seasonal periods.
df = df[df["arrival_month_num"].between(1, 8)].copy()

# Define the two previous-cancellation groups.
df["previous_cancellation_group"] = np.where(
    df["previous_cancellations"] == 0,
    "Zero previous cancellations",
    "One or more previous cancellations"
)

# Split into reference and holdout periods.
reference = df[
    df["arrival_date_year"].isin([2015, 2016])
].copy()

holdout = df[
    df["arrival_date_year"] == 2017
].copy()


def calculate_summary(data, period_name):

    summary = data.groupby(
        "previous_cancellation_group"
    ).agg(
        bookings=("is_canceled", "size"),
        canceled=("is_canceled", "sum")
    )

    summary["cancellation_rate"] = (
        summary["canceled"] / summary["bookings"]
    )

    ci = summary.apply(
        lambda row: proportion_confint(
            count=int(row["canceled"]),
            nobs=int(row["bookings"]),
            alpha=0.05,
            method="wilson"
        ),
        axis=1
    )

    summary["ci_lower"] = [x[0] for x in ci]
    summary["ci_upper"] = [x[1] for x in ci]

    summary["period"] = period_name

    return summary.reset_index()


print("=" * 75)
print("CANCELSCOPE - 2017 TIME-SEPARATED HOLDOUT CHECK")
print("=" * 75)

print("\nReference period: January-August 2015-2016")
print("Holdout period: January-August 2017")

print(f"\nReference observations: {len(reference):,}")
print(f"Holdout observations: {len(holdout):,}")

# ============================================================
# REFERENCE PERIOD
# ============================================================

reference_summary = calculate_summary(
    reference,
    "January-August 2015-2016"
)

print("\n" + "-" * 75)
print("REFERENCE PERIOD RESULTS")
print("-" * 75)

print(reference_summary.to_string(index=False))

# ============================================================
# 2017 HOLDOUT PERIOD
# ============================================================

holdout_summary = calculate_summary(
    holdout,
    "January-August 2017"
)

print("\n" + "-" * 75)
print("2017 HOLDOUT RESULTS")
print("-" * 75)

print(holdout_summary.to_string(index=False))

# ============================================================
# CHI-SQUARE TEST ON 2017 ONLY
# ============================================================

print("\n" + "-" * 75)
print("2017 HOLDOUT HYPOTHESIS TEST")
print("-" * 75)

contingency_table = pd.crosstab(
    holdout["previous_cancellation_group"],
    holdout["is_canceled"]
)

chi2, p_value, dof, expected = chi2_contingency(
    contingency_table,
    correction=False
)

n = contingency_table.to_numpy().sum()

rows, columns = contingency_table.shape

cramers_v = np.sqrt(
    chi2 / (n * min(rows - 1, columns - 1))
)

print("\nContingency table:")
print(contingency_table)

print("\nExpected frequencies:")
print(
    pd.DataFrame(
        expected,
        index=contingency_table.index,
        columns=contingency_table.columns
    ).round(2)
)

print(f"\nChi-square statistic: {chi2:.4f}")
print(f"Degrees of freedom: {dof}")

if p_value == 0 or p_value < 0.001:
    print("P-value: < 0.001")
else:
    print(f"P-value: {p_value:.6f}")

print(f"Cramer's V: {cramers_v:.4f}")

print(
    "All expected frequencies >= 5:",
    bool((expected >= 5).all())
)

# ============================================================
# COMPARE DIRECTIONS
# ============================================================

reference_rates = reference_summary.set_index(
    "previous_cancellation_group"
)["cancellation_rate"]

holdout_rates = holdout_summary.set_index(
    "previous_cancellation_group"
)["cancellation_rate"]

group_zero = "Zero previous cancellations"
group_previous = "One or more previous cancellations"

reference_difference = (
    reference_rates[group_previous] -
    reference_rates[group_zero]
) * 100

holdout_difference = (
    holdout_rates[group_previous] -
    holdout_rates[group_zero]
) * 100

print("\n" + "-" * 75)
print("COMPARISON")
print("-" * 75)

print(
    f"2015-2016 rate difference: "
    f"{reference_difference:.2f} percentage points"
)

print(
    f"2017 rate difference: "
    f"{holdout_difference:.2f} percentage points"
)

direction_consistent = (
    reference_difference > 0 and holdout_difference > 0
)

print(
    "Direction consistent across periods:",
    direction_consistent
)

# ============================================================
# SAVE RESULTS
# ============================================================

combined = pd.concat(
    [reference_summary, holdout_summary],
    ignore_index=True
)

combined["holdout_chi_square"] = np.nan
combined["holdout_p_value"] = np.nan
combined["holdout_cramers_v"] = np.nan

combined.loc[
    combined["period"] == "January-August 2017",
    "holdout_chi_square"
] = chi2

combined.loc[
    combined["period"] == "January-August 2017",
    "holdout_p_value"
] = p_value

combined.loc[
    combined["period"] == "January-August 2017",
    "holdout_cramers_v"
] = cramers_v

combined.to_csv(OUTPUT_PATH, index=False)

print("\n" + "=" * 75)
print("HOLDOUT CHECK COMPLETED")
print("=" * 75)

print(f"Saved results to: {OUTPUT_PATH}")
print("The 2017 test was performed separately from the reference period.")
print("Remember: this is not a fully blind validation.")
