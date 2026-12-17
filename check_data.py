
import pandas as pd

DATA_PATH = "data/hotels.csv"

df = pd.read_csv(DATA_PATH)

print("=" * 65)
print("CANCELSCOPE - DATA QUALITY AUDIT")
print("=" * 65)

# 1. Dataset dimensions
print("\n1. DATASET SHAPE")
print(f"Rows: {df.shape[0]:,}")
print(f"Columns: {df.shape[1]}")

# 2. Data types
print("\n2. DATA TYPES")
print(df.dtypes.to_string())

# 3. Missing values
print("\n3. MISSING VALUES")
missing = df.isnull().sum()
missing_report = pd.DataFrame({
    "Missing Count": missing,
    "Missing Percentage": (missing / len(df) * 100).round(2)
})
print(missing_report[missing_report["Missing Count"] > 0])

# 4. Exact duplicates
print("\n4. DUPLICATE ROWS")
duplicates = df.duplicated().sum()
print(f"Exact duplicate rows: {duplicates:,}")

# 5. Arrival dates
print("\n5. ARRIVAL DATE RANGE")

arrival_dates = pd.to_datetime(
    df["arrival_date_year"].astype(str) + "-" +
    df["arrival_date_month"] + "-01",
    format="%Y-%B-%d",
    errors="coerce"
)

print("Earliest arrival:", arrival_dates.min())
print("Latest arrival:", arrival_dates.max())

# 6. Overall cancellation rate
print("\n6. OVERALL CANCELLATION RATE")

cancellation_rate = df["is_canceled"].mean() * 100

print(f"Bookings: {len(df):,}")
print(f"Canceled: {df['is_canceled'].sum():,}")
print(f"Cancellation rate: {cancellation_rate:.2f}%")

# Compare with exact duplicates removed
df_no_duplicates = df.drop_duplicates()

rate_no_duplicates = df_no_duplicates["is_canceled"].mean() * 100

print("\nAfter removing exact duplicate rows (comparison only):")
print(f"Bookings: {len(df_no_duplicates):,}")
print(f"Cancellation rate: {rate_no_duplicates:.2f}%")

# 7. Cancellation rate by hotel
print("\n7. CANCELLATION RATE BY HOTEL")

hotel_report = df.groupby("hotel").agg(
    bookings=("is_canceled", "size"),
    canceled=("is_canceled", "sum"),
    cancellation_rate=("is_canceled", "mean")
)

hotel_report["cancellation_rate"] *= 100

print(hotel_report.round(2))

# 8. Important column checks
print("\n8. IMPORTANT COLUMN CHECKS")

for column in ["is_canceled", "hotel", "lead_time",
               "deposit_type", "market_segment"]:
    print(f"\n{column}:")
    print(df[column].value_counts(dropna=False).head(10))

print("\n" + "=" * 65)
print("AUDIT COMPLETED")
print("=" * 65)
