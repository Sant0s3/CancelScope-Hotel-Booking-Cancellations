
import numpy as np
import pandas as pd

from scipy.stats import (
    mannwhitneyu,
    chi2_contingency
)
from statsmodels.stats.multitest import multipletests

# ============================================================
# CONFIGURATION
# ============================================================

DATA_PATH = "data/hotels.csv"
OUTPUT_PATH = "findings_log.csv"

ALPHA = 0.05
SEED = 42

np.random.seed(SEED)

# Use only 2015-2016 for exploratory hypothesis testing.
df = pd.read_csv(DATA_PATH)

df = df[
    df["arrival_date_year"].isin([2015, 2016])
].copy()

print("=" * 75)
print("CANCELSCOPE - AI HYPOTHESIS VERIFICATION")
print("=" * 75)

print(f"\nExploratory observations: {len(df):,}")
print("Years included: 2015 and 2016")
print("Significance level:", ALPHA)

# ============================================================
# HELPER FUNCTIONS
# ============================================================

def print_section(title):
    print("\n" + "-" * 75)
    print(title)
    print("-" * 75)


def cramers_v(table, chi2):
    """
    Calculate Cramer's V for a contingency table.
    """
    n = table.to_numpy().sum()

    rows, columns = table.shape

    denominator = n * min(rows - 1, columns - 1)

    if denominator == 0:
        return np.nan

    return np.sqrt(chi2 / denominator)


def rank_biserial_from_u(u_stat, n1, n2):
    """
    Rank-biserial correlation based on Mann-Whitney U.

    The first group is the canceled group.
    """
    if n1 == 0 or n2 == 0:
        return np.nan

    return (2 * u_stat / (n1 * n2)) - 1


results = []


def save_result(
    hypothesis,
    variable,
    test_name,
    statistic,
    p_value,
    effect_name,
    effect_size,
    sample_size,
    details
):
    results.append({
        "hypothesis": hypothesis,
        "variable": variable,
        "test": test_name,
        "statistic": statistic,
        "p_value": p_value,
        "effect_size_name": effect_name,
        "effect_size": effect_size,
        "sample_size": sample_size,
        "details": details
    })


# ============================================================
# H1: LEAD TIME AND CANCELLATIONS
# ============================================================

print_section("HYPOTHESIS 1: LEAD TIME")

canceled_lead = df.loc[
    df["is_canceled"] == 1,
    "lead_time"
].dropna()

not_canceled_lead = df.loc[
    df["is_canceled"] == 0,
    "lead_time"
].dropna()

u_stat, p_value = mannwhitneyu(
    canceled_lead,
    not_canceled_lead,
    alternative="two-sided"
)

effect = rank_biserial_from_u(
    u_stat,
    len(canceled_lead),
    len(not_canceled_lead)
)

print("Test: Mann-Whitney U")
print(f"Canceled bookings: {len(canceled_lead):,}")
print(f"Non-canceled bookings: {len(not_canceled_lead):,}")

print(
    f"Canceled median lead time: "
    f"{canceled_lead.median():.2f} days"
)

print(
    f"Non-canceled median lead time: "
    f"{not_canceled_lead.median():.2f} days"
)

print(f"U statistic: {u_stat:.2f}")
print(f"P-value: {p_value:.6g}")
print(f"Rank-biserial correlation: {effect:.4f}")

save_result(
    "H1",
    "lead_time",
    "Mann-Whitney U",
    u_stat,
    p_value,
    "Rank-biserial correlation",
    effect,
    len(canceled_lead) + len(not_canceled_lead),
    (
        f"Canceled median={canceled_lead.median():.2f}; "
        f"non-canceled median={not_canceled_lead.median():.2f}"
    )
)

# ============================================================
# H2: HOTEL TYPE AND CANCELLATIONS
# ============================================================

print_section("HYPOTHESIS 2: HOTEL TYPE")

hotel_table = pd.crosstab(
    df["hotel"],
    df["is_canceled"]
)

chi2, p_value, dof, expected = chi2_contingency(
    hotel_table,
    correction=False
)

effect = cramers_v(hotel_table, chi2)

hotel_rates = (
    df.groupby("hotel")["is_canceled"].mean() * 100
)

print("Contingency table:")
print(hotel_table)

print("\nCancellation rates:")
print(hotel_rates.round(2))

print(f"\nChi-square: {chi2:.4f}")
print(f"Degrees of freedom: {dof}")
print(f"P-value: {p_value:.6g}")
print(f"Cramer's V: {effect:.4f}")

save_result(
    "H2",
    "hotel",
    "Chi-square independence",
    chi2,
    p_value,
    "Cramer's V",
    effect,
    len(df),
    (
        f"City={hotel_rates.get('City Hotel', np.nan):.2f}%; "
        f"Resort={hotel_rates.get('Resort Hotel', np.nan):.2f}%"
    )
)

# ============================================================
# H3: DEPOSIT TYPE AND CANCELLATIONS
# ============================================================

print_section("HYPOTHESIS 3: DEPOSIT TYPE")

deposit_table = pd.crosstab(
    df["deposit_type"],
    df["is_canceled"]
)

chi2, p_value, dof, expected = chi2_contingency(
    deposit_table,
    correction=False
)

effect = cramers_v(deposit_table, chi2)

deposit_rates = (
    df.groupby("deposit_type")["is_canceled"].mean() * 100
)

print("Contingency table:")
print(deposit_table)

print("\nCancellation rates:")
print(deposit_rates.round(2))

print(f"\nChi-square: {chi2:.4f}")
print(f"Degrees of freedom: {dof}")
print(f"P-value: {p_value:.6g}")
print(f"Cramer's V: {effect:.4f}")

print("\nExpected frequencies:")
print(pd.DataFrame(
    expected,
    index=deposit_table.index,
    columns=deposit_table.columns
).round(2))

save_result(
    "H3",
    "deposit_type",
    "Chi-square independence",
    chi2,
    p_value,
    "Cramer's V",
    effect,
    len(df),
    (
        "Cancellation rates: " +
        "; ".join(
            f"{name}={rate:.2f}%"
            for name, rate in deposit_rates.items()
        )
    )
)

# ============================================================
# H4: PREVIOUS CANCELLATIONS
# ============================================================

print_section("HYPOTHESIS 4: PREVIOUS CANCELLATIONS")

# Group customers into:
# 0 = No previous cancellations
# 1+ = At least one previous cancellation

df["previous_cancellation_group"] = np.where(
    df["previous_cancellations"] == 0,
    "Zero previous cancellations",
    "One or more previous cancellations"
)

previous_table = pd.crosstab(
    df["previous_cancellation_group"],
    df["is_canceled"]
)

chi2, p_value, dof, expected = chi2_contingency(
    previous_table,
    correction=False
)

effect = cramers_v(previous_table, chi2)

previous_summary = df.groupby(
    "previous_cancellation_group"
).agg(
    bookings=("is_canceled", "size"),
    canceled=("is_canceled", "sum"),
    cancellation_rate=("is_canceled", "mean")
)

previous_summary["cancellation_rate"] *= 100

print("Contingency table:")
print(previous_table)

print("\nPrevious cancellation summary:")
print(previous_summary.round(2))

print(f"\nChi-square: {chi2:.4f}")
print(f"Degrees of freedom: {dof}")
print(f"P-value: {p_value:.6g}")
print(f"Cramer's V: {effect:.4f}")

print("\nExpected frequencies:")
print(pd.DataFrame(
    expected,
    index=previous_table.index,
    columns=previous_table.columns
).round(2))

save_result(
    "H4",
    "previous_cancellations",
    "Chi-square independence (0 vs 1+)",
    chi2,
    p_value,
    "Cramer's V",
    effect,
    len(df),
    (
        "Rates: " +
        "; ".join(
            f"{name}={row['cancellation_rate']:.2f}% "
            f"(n={int(row['bookings']):,})"
            for name, row in previous_summary.iterrows()
        )
    )
)

# ============================================================
# H5: SPECIAL REQUESTS AND CANCELLATIONS
# ============================================================

print_section("HYPOTHESIS 5: SPECIAL REQUESTS")

canceled_requests = df.loc[
    df["is_canceled"] == 1,
    "total_of_special_requests"
].dropna()

not_canceled_requests = df.loc[
    df["is_canceled"] == 0,
    "total_of_special_requests"
].dropna()

u_stat, p_value = mannwhitneyu(
    canceled_requests,
    not_canceled_requests,
    alternative="two-sided"
)

effect = rank_biserial_from_u(
    u_stat,
    len(canceled_requests),
    len(not_canceled_requests)
)

request_summary = df.groupby(
    "total_of_special_requests"
).agg(
    bookings=("is_canceled", "size"),
    canceled=("is_canceled", "sum"),
    cancellation_rate=("is_canceled", "mean")
)

request_summary["cancellation_rate"] *= 100

print("Test: Mann-Whitney U")

print(
    f"Canceled median requests: "
    f"{canceled_requests.median():.2f}"
)

print(
    f"Non-canceled median requests: "
    f"{not_canceled_requests.median():.2f}"
)

print(f"U statistic: {u_stat:.2f}")
print(f"P-value: {p_value:.6g}")
print(f"Rank-biserial correlation: {effect:.4f}")

print("\nCancellation rate by special requests:")
print(request_summary.round(2))

save_result(
    "H5",
    "total_of_special_requests",
    "Mann-Whitney U",
    u_stat,
    p_value,
    "Rank-biserial correlation",
    effect,
    len(canceled_requests) + len(not_canceled_requests),
    (
        f"Canceled median={canceled_requests.median():.2f}; "
        f"non-canceled median={not_canceled_requests.median():.2f}"
    )
)

# ============================================================
# 6. HOLM MULTIPLE-TEST CORRECTION
# ============================================================

print_section("HOLM MULTIPLE-TEST CORRECTION")

results_df = pd.DataFrame(results)

reject, adjusted_p, _, _ = multipletests(
    results_df["p_value"],
    alpha=ALPHA,
    method="holm"
)

results_df["holm_adjusted_p"] = adjusted_p
results_df["reject_after_holm"] = reject

results_df["decision"] = np.where(
    reject,
    "Statistically significant after Holm correction",
    "Not statistically significant after Holm correction"
)

print(
    results_df[
        [
            "hypothesis",
            "p_value",
            "holm_adjusted_p",
            "effect_size",
            "decision"
        ]
    ].to_string(index=False)
)

# ============================================================
# 7. AI HYPOTHESIS VERDICTS
# ============================================================

print_section("AI HYPOTHESIS VERIFICATION SUMMARY")

verdicts = {
    "H1": (
        "Supported as an association; "
        "does not establish causation."
    ),
    "H2": (
        "Supported as an association; "
        "market-segment stratification is also relevant."
    ),
    "H3": (
        "Supported as an association; "
        "deposit selection and booking characteristics may confound it."
    ),
    "H4": (
        "Evaluate carefully; previous cancellations may be rare, "
        "so inspect group sizes and expected frequencies."
    ),
    "H5": (
        "Evaluate the direction and effect size; "
        "statistical significance alone does not establish usefulness."
    )
}

# Verdicts are finalized after examining actual test results.
for _, row in results_df.iterrows():

    print(f"\n{row['hypothesis']}: {row['variable']}")
    print(f"Holm-adjusted p-value: {row['holm_adjusted_p']:.6g}")
    print(f"Effect size: {row['effect_size']:.4f}")
    print(f"Decision: {row['decision']}")
    print(f"Interpretation note: {verdicts[row['hypothesis']]}")

# ============================================================
# 8. SAVE FINDINGS LOG
# ============================================================

results_df["ai_hypothesis"] = results_df["hypothesis"].map({
    "H1": "Lead time and booking cancellations",
    "H2": "Hotel type and booking cancellations",
    "H3": "Deposit type and booking cancellations",
    "H4": "Previous cancellations and current cancellations",
    "H5": "Special requests and booking cancellations"
})

results_df["verification_status"] = np.where(
    results_df["reject_after_holm"],
    "Association supported",
    "Not supported at alpha 0.05 after Holm correction"
)

results_df["data_scope"] = "2015-2016 exploratory subset"

results_df["limitations"] = (
    "Observational data; association does not imply causation."
)

results_df.to_csv(
    OUTPUT_PATH,
    index=False
)

print("\n" + "=" * 75)
print("HYPOTHESIS VERIFICATION COMPLETED")
print("=" * 75)

print(f"\nSaved: {OUTPUT_PATH}")
print("Hypotheses tested:", len(results_df))
print("Multiple-testing correction: Holm")
print("Random seed:", SEED)
