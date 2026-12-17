
import numpy as np
import pandas as pd

from scipy import stats
from statsmodels.stats.proportion import (
    proportion_confint,
    proportions_ztest
)

# ============================================================
# CONFIGURATION
# ============================================================

SEED = 42
rng = np.random.default_rng(SEED)

DATA_PATH = "data/hotels.csv"
BOOTSTRAP_ITERATIONS = 5000
PERMUTATION_ITERATIONS = 5000
ALPHA = 0.05

df = pd.read_csv(DATA_PATH)

print("=" * 70)
print("CANCELSCOPE - STATISTICAL EVIDENCE")
print("=" * 70)


# ============================================================
# 1. OVERALL CANCELLATION RATE + 95% CI
# ============================================================

print("\n1. OVERALL CANCELLATION RATE")

total = len(df)
canceled = int(df["is_canceled"].sum())
rate = canceled / total

ci_low, ci_high = proportion_confint(
    count=canceled,
    nobs=total,
    alpha=ALPHA,
    method="wilson"
)

print(f"Total bookings: {total:,}")
print(f"Canceled bookings: {canceled:,}")
print(f"Cancellation rate: {rate * 100:.2f}%")
print(
    f"95% CI: [{ci_low * 100:.2f}%, "
    f"{ci_high * 100:.2f}%]"
)


# ============================================================
# 2. CANCELLATION RATE BY HOTEL + 95% CI
# ============================================================

print("\n2. CANCELLATION RATE BY HOTEL")

hotel_results = {}

for hotel, group in df.groupby("hotel"):

    n = len(group)
    events = int(group["is_canceled"].sum())
    group_rate = events / n

    low, high = proportion_confint(
        count=events,
        nobs=n,
        alpha=ALPHA,
        method="wilson"
    )

    hotel_results[hotel] = {
        "n": n,
        "canceled": events,
        "rate": group_rate
    }

    print(f"\n{hotel}")
    print(f"Bookings: {n:,}")
    print(f"Canceled: {events:,}")
    print(f"Rate: {group_rate * 100:.2f}%")
    print(
        f"95% CI: [{low * 100:.2f}%, "
        f"{high * 100:.2f}%]"
    )


# ============================================================
# 3. BOOTSTRAP MEDIAN LEAD TIME
# ============================================================

print("\n3. BOOTSTRAP MEDIAN LEAD TIME")

for canceled_value, label in [
    (1, "Canceled"),
    (0, "Not Canceled")
]:

    values = df.loc[
        df["is_canceled"] == canceled_value,
        "lead_time"
    ].dropna().to_numpy()

    observed_median = np.median(values)

    bootstrap_medians = np.empty(BOOTSTRAP_ITERATIONS)

    for i in range(BOOTSTRAP_ITERATIONS):

        sample = rng.choice(
            values,
            size=len(values),
            replace=True
        )

        bootstrap_medians[i] = np.median(sample)

    low, high = np.percentile(
        bootstrap_medians,
        [2.5, 97.5]
    )

    print(f"\n{label}")
    print(f"Sample size: {len(values):,}")
    print(f"Median lead time: {observed_median:.2f} days")
    print(
        f"Bootstrap 95% CI: [{low:.2f}, "
        f"{high:.2f}]"
    )


# ============================================================
# 4. TWO-PROPORTION Z-TEST: CITY VS RESORT
# ============================================================

print("\n4. TWO-PROPORTION Z-TEST")
print("Comparison: City Hotel vs Resort Hotel")

city = df[df["hotel"] == "City Hotel"]
resort = df[df["hotel"] == "Resort Hotel"]

city_n = len(city)
resort_n = len(resort)

city_canceled = int(city["is_canceled"].sum())
resort_canceled = int(resort["is_canceled"].sum())

city_rate = city_canceled / city_n
resort_rate = resort_canceled / resort_n

counts = np.array([city_canceled, resort_canceled])
samples = np.array([city_n, resort_n])

# H0: City and Resort cancellation rates are equal.
# H1: City and Resort cancellation rates are different.

z_stat, p_value = proportions_ztest(
    count=counts,
    nobs=samples,
    alternative="two-sided"
)

difference = city_rate - resort_rate
difference_pp = difference * 100

# 95% CI using the unpooled standard error
se_difference = np.sqrt(
    city_rate * (1 - city_rate) / city_n
    + resort_rate * (1 - resort_rate) / resort_n
)

ci_difference_low = (
    difference - 1.96 * se_difference
) * 100

ci_difference_high = (
    difference + 1.96 * se_difference
) * 100

print(f"City cancellation rate: {city_rate * 100:.2f}%")
print(f"Resort cancellation rate: {resort_rate * 100:.2f}%")

print(f"Difference: {difference_pp:.2f} percentage points")

print(
    f"95% CI for difference: "
    f"[{ci_difference_low:.2f}, "
    f"{ci_difference_high:.2f}] percentage points"
)

print(f"Z statistic: {z_stat:.4f}")
print(f"P-value: {p_value:.12g}")

if p_value < ALPHA:
    print("Decision: Reject H0")
else:
    print("Decision: Fail to reject H0")


# ============================================================
# 5. CHI-SQUARE CROSS-CHECK: HOTEL
# ============================================================

print("\n5. CHI-SQUARE CROSS-CHECK: HOTEL")

contingency = np.array([
    [city_canceled, city_n - city_canceled],
    [resort_canceled, resort_n - resort_canceled]
])

chi2, chi_p, dof, expected = stats.chi2_contingency(
    contingency,
    correction=False
)

print(f"Chi-square statistic: {chi2:.4f}")
print(f"Chi-square p-value: {chi_p:.12g}")
print(f"Z squared: {z_stat ** 2:.4f}")

print(
    "Expected frequencies:\n",
    pd.DataFrame(
        expected,
        index=["City Hotel", "Resort Hotel"],
        columns=["Not Canceled", "Canceled"]
    ).round(2)
)

print(
    "Z-test and chi-square p-values agree:",
    np.isclose(p_value, chi_p, rtol=1e-6)
)


# ============================================================
# 6. CHI-SQUARE TEST: DEPOSIT TYPE
# ============================================================

print("\n6. CHI-SQUARE TEST: DEPOSIT TYPE")

# H0: Deposit type and cancellation status are independent.
# H1: They are associated.

deposit_table = pd.crosstab(
    df["deposit_type"],
    df["is_canceled"]
)

chi2_deposit, p_deposit, dof_deposit, expected_deposit = (
    stats.chi2_contingency(
        deposit_table,
        correction=False
    )
)

print("\nContingency table:")
print(deposit_table)

print(f"\nChi-square statistic: {chi2_deposit:.4f}")
print(f"Degrees of freedom: {dof_deposit}")
print(f"P-value: {p_deposit:.12g}")

print("\nExpected frequencies:")
print(
    pd.DataFrame(
        expected_deposit,
        index=deposit_table.index,
        columns=deposit_table.columns
    ).round(2)
)

if (expected_deposit < 5).any():
    print("Warning: Some expected frequencies are below 5.")
else:
    print("All expected frequencies are at least 5.")

if p_deposit < ALPHA:
    print("Decision: Reject H0")
else:
    print("Decision: Fail to reject H0")


# ============================================================
# 7. PERMUTATION TEST: CITY VS RESORT
# ============================================================

print("\n7. PERMUTATION TEST")
print("Verifying City Hotel vs Resort Hotel difference")

# Shuffle hotel labels while preserving the number
# of City Hotel and Resort Hotel observations.

hotel_labels = df["hotel"].to_numpy()
cancel_values = df["is_canceled"].to_numpy()

observed_difference = city_rate - resort_rate

extreme_count = 0

for _ in range(PERMUTATION_ITERATIONS):

    shuffled_labels = rng.permutation(hotel_labels)

    perm_city = cancel_values[
        shuffled_labels == "City Hotel"
    ]

    perm_resort = cancel_values[
        shuffled_labels == "Resort Hotel"
    ]

    perm_difference = (
        perm_city.mean() - perm_resort.mean()
    )

    if abs(perm_difference) >= abs(observed_difference):
        extreme_count += 1

permutation_p = (
    extreme_count + 1
) / (
    PERMUTATION_ITERATIONS + 1
)

print(f"Observed difference: {observed_difference * 100:.2f} percentage points")
print(f"Permutations: {PERMUTATION_ITERATIONS:,}")
print(f"Extreme permutations: {extreme_count:,}")
print(f"Permutation p-value: {permutation_p:.6f}")

if permutation_p < ALPHA:
    print("Decision: Reject H0")
else:
    print("Decision: Fail to reject H0")


# ============================================================
# 8. FINAL SUMMARY
# ============================================================

print("\n" + "=" * 70)
print("STATISTICAL ANALYSIS SUMMARY")
print("=" * 70)

print(f"Overall cancellation rate: {rate * 100:.2f}%")

print(
    f"City Hotel: {city_rate * 100:.2f}% "
    f"(n={city_n:,})"
)

print(
    f"Resort Hotel: {resort_rate * 100:.2f}% "
    f"(n={resort_n:,})"
)

print(f"Difference: {difference_pp:.2f} percentage points")

print(f"Difference 95% CI: [{ci_difference_low:.2f}, {ci_difference_high:.2f}]")

print(f"Hotel Z-test p-value: {p_value:.12g}")
print(f"Deposit chi-square p-value: {p_deposit:.12g}")
print(f"Permutation p-value: {permutation_p:.6f}")

print("\nAll results use the original dataset.")
print("Random seed:", SEED)

print("\n" + "=" * 70)
print("STATISTICAL ANALYSIS COMPLETED")
print("=" * 70)
