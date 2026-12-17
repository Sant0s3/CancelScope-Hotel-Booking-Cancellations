
import pandas as pd
import numpy as np

DATA_PATH = "data/hotels.csv"

df = pd.read_csv(DATA_PATH)

# ============================================================
# 1. PREPARE DATA
# ============================================================

df["previous_cancellation_group"] = np.where(
    df["previous_cancellations"] == 0,
    "Zero previous cancellations",
    "One or more previous cancellations"
)

print("=" * 80)
print("CANCELSCOPE - PREVIOUS CANCELLATIONS INVESTIGATION")
print("=" * 80)

print(f"\nFull dataset: {len(df):,} bookings")

# ============================================================
# 2. PREVIOUS CANCELLATION DISTRIBUTION BY YEAR
# ============================================================

print("\n" + "-" * 80)
print("1. PREVIOUS CANCELLATION COUNTS BY YEAR")
print("-" * 80)

year_distribution = df.groupby(
    "arrival_date_year"
).agg(
    total_bookings=("is_canceled", "size"),
    zero_previous=(
        "previous_cancellations",
        lambda x: (x == 0).sum()
    ),
    one_or_more_previous=(
        "previous_cancellations",
        lambda x: (x > 0).sum()
    ),
    maximum_previous_cancellations=(
        "previous_cancellations",
        "max"
    ),
    mean_previous_cancellations=(
        "previous_cancellations",
        "mean"
    )
)

year_distribution["previous_cancellation_group_pct"] = (
    year_distribution["one_or_more_previous"]
    / year_distribution["total_bookings"]
    * 100
)

print(year_distribution.round(3).to_string())

# ============================================================
# 3. CANCELLATION RATE BY YEAR AND HISTORY GROUP
# ============================================================

print("\n" + "-" * 80)
print("2. CANCELLATION RATES BY YEAR AND HISTORY GROUP")
print("-" * 80)

history_by_year = df.groupby(
    ["arrival_date_year", "previous_cancellation_group"]
).agg(
    bookings=("is_canceled", "size"),
    canceled=("is_canceled", "sum"),
    cancellation_rate=("is_canceled", "mean")
)

history_by_year["cancellation_rate"] *= 100

print(history_by_year.round(2).to_string())

# ============================================================
# 4. CANCELLATION RATE BY EXACT PREVIOUS COUNT
# ============================================================

print("\n" + "-" * 80)
print("3. CANCELLATION RATE BY EXACT PREVIOUS CANCELLATION COUNT")
print("-" * 80)

exact_count_summary = df.groupby(
    ["arrival_date_year", "previous_cancellations"]
).agg(
    bookings=("is_canceled", "size"),
    canceled=("is_canceled", "sum"),
    cancellation_rate=("is_canceled", "mean")
).reset_index()

exact_count_summary["cancellation_rate"] *= 100

print(exact_count_summary.to_string(index=False))

exact_count_summary.to_csv(
    "previous_cancellations_by_exact_count.csv",
    index=False
)

# ============================================================
# 5. HOTEL TYPE STRATIFICATION
# ============================================================

print("\n" + "-" * 80)
print("4. CANCELLATION RATE BY YEAR, HOTEL, AND HISTORY")
print("-" * 80)

hotel_history = df.groupby(
    [
        "arrival_date_year",
        "hotel",
        "previous_cancellation_group"
    ]
).agg(
    bookings=("is_canceled", "size"),
    canceled=("is_canceled", "sum"),
    cancellation_rate=("is_canceled", "mean")
).reset_index()

hotel_history["cancellation_rate"] *= 100

print(hotel_history.to_string(index=False))

hotel_history.to_csv(
    "previous_cancellations_by_hotel.csv",
    index=False
)

# ============================================================
# 6. FOCUS ON BOOKINGS WITH PREVIOUS CANCELLATIONS
# ============================================================

print("\n" + "-" * 80)
print("5. BOOKINGS WITH AT LEAST ONE PREVIOUS CANCELLATION")
print("-" * 80)

previous_only = df[
    df["previous_cancellations"] > 0
].copy()

previous_only_summary = previous_only.groupby(
    "arrival_date_year"
).agg(
    bookings=("is_canceled", "size"),
    canceled=("is_canceled", "sum"),
    cancellation_rate=("is_canceled", "mean"),
    mean_previous_cancellations=(
        "previous_cancellations",
        "mean"
    ),
    median_previous_cancellations=(
        "previous_cancellations",
        "median"
    ),
    maximum_previous_cancellations=(
        "previous_cancellations",
        "max"
    )
)

previous_only_summary["cancellation_rate"] *= 100

print(previous_only_summary.round(3).to_string())

# ============================================================
# 7. CHECK MISSING VALUES AND DATA QUALITY
# ============================================================

print("\n" + "-" * 80)
print("6. DATA QUALITY CHECK")
print("-" * 80)

print(
    "Missing previous_cancellations:",
    df["previous_cancellations"].isna().sum()
)

print(
    "Negative previous_cancellations:",
    (df["previous_cancellations"] < 0).sum()
)

print("\nValue counts:")
print(
    df["previous_cancellations"]
    .value_counts(dropna=False)
    .sort_index()
    .to_string()
)

# ============================================================
# 8. SUMMARY
# ============================================================

print("\n" + "=" * 80)
print("INVESTIGATION COMPLETED")
print("=" * 80)

print("Generated:")
print("- previous_cancellations_by_exact_count.csv")
print("- previous_cancellations_by_hotel.csv")

print(
    "\nImportant: These are booking-level records. "
    "Without a customer identifier, we cannot confirm "
    "that separate bookings belong to the same individual."
)
