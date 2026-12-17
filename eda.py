
import os

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

# ============================================================
# CONFIGURATION
# ============================================================

SEED = 42
DATA_PATH = "data/hotels.csv"
FIGURES_DIR = "figures"

os.makedirs(FIGURES_DIR, exist_ok=True)

sns.set_theme(style="whitegrid")
plt.rcParams["figure.figsize"] = (10, 6)

df = pd.read_csv(DATA_PATH)

# Create arrival date
df["arrival_date"] = pd.to_datetime(
    df["arrival_date_year"].astype(str) + "-" +
    df["arrival_date_month"] + "-" +
    df["arrival_date_day_of_month"].astype(str),
    format="%Y-%B-%d",
    errors="coerce"
)

# Use 2015-2016 for exploratory analysis.
# 2017 is kept separate for the holdout stage.
eda = df[df["arrival_date_year"].isin([2015, 2016])].copy()

print("=" * 70)
print("CANCELSCOPE - EXPLORATORY DATA ANALYSIS")
print("=" * 70)

print(f"\nFull dataset rows: {len(df):,}")
print(f"Exploration rows (2015-2016): {len(eda):,}")
print("2017 rows are reserved for holdout validation.")

# ============================================================
# 1. GENERAL DATA SUMMARY
# ============================================================

print("\n1. DATA SUMMARY")

print("\nDataset shape:", eda.shape)

print("\nNumeric summary:")
print(
    eda[
        ["lead_time", "adr", "stays_in_week_nights"]
    ].describe().round(2)
)

print("\nCancellation rate:")
print(f"{eda['is_canceled'].mean() * 100:.2f}%")

# ============================================================
# 2. NUMERIC VARIABLE ANALYSIS
# ============================================================

print("\n2. NUMERIC VARIABLE ANALYSIS")

for column in ["lead_time", "adr"]:

    values = eda[column].dropna()

    q1 = values.quantile(0.25)
    q3 = values.quantile(0.75)
    iqr = q3 - q1

    lower_fence = q1 - 1.5 * iqr
    upper_fence = q3 + 1.5 * iqr

    outliers = values[
        (values < lower_fence) |
        (values > upper_fence)
    ]

    print(f"\n{column}")
    print(f"Median: {values.median():.2f}")
    print(f"Mean: {values.mean():.2f}")
    print(f"Skewness: {values.skew():.2f}")
    print(f"Q1: {q1:.2f}")
    print(f"Q3: {q3:.2f}")
    print(f"IQR: {iqr:.2f}")
    print(f"Lower fence: {lower_fence:.2f}")
    print(f"Upper fence: {upper_fence:.2f}")
    print(f"Potential outliers: {len(outliers):,}")

# ------------------------------------------------------------
# Lead time histogram - 30 bins
# ------------------------------------------------------------

plt.figure(figsize=(10, 6))

sns.histplot(
    data=eda,
    x="lead_time",
    bins=30,
    kde=True
)

plt.title("Lead Time Distribution - 30 Bins (2015-2016)")
plt.xlabel("Lead Time (Days)")
plt.ylabel("Number of Bookings")
plt.tight_layout()

plt.savefig(
    f"{FIGURES_DIR}/01_lead_time_histogram.png",
    dpi=150,
    bbox_inches="tight"
)
plt.close()

# ------------------------------------------------------------
# Lead time histogram - 15 bins
# ------------------------------------------------------------

plt.figure(figsize=(10, 6))

sns.histplot(
    data=eda,
    x="lead_time",
    bins=15
)

plt.title("Lead Time Distribution - 15 Bins (2015-2016)")
plt.xlabel("Lead Time (Days)")
plt.ylabel("Number of Bookings")
plt.tight_layout()

plt.savefig(
    f"{FIGURES_DIR}/08_lead_time_histogram_15_bins.png",
    dpi=150,
    bbox_inches="tight"
)
plt.close()

# ------------------------------------------------------------
# Lead time boxplot
# ------------------------------------------------------------

plt.figure(figsize=(10, 5))

sns.boxplot(
    data=eda,
    x="lead_time"
)

plt.title("Lead Time Boxplot (2015-2016)")
plt.xlabel("Lead Time (Days)")
plt.tight_layout()

plt.savefig(
    f"{FIGURES_DIR}/02_lead_time_boxplot.png",
    dpi=150,
    bbox_inches="tight"
)
plt.close()

# ------------------------------------------------------------
# ADR histogram
# ------------------------------------------------------------

plt.figure(figsize=(10, 6))

sns.histplot(
    data=eda,
    x="adr",
    bins=40,
    kde=True
)

plt.title("Average Daily Rate Distribution (2015-2016)")
plt.xlabel("Average Daily Rate")
plt.ylabel("Number of Bookings")
plt.tight_layout()

plt.savefig(
    f"{FIGURES_DIR}/03_adr_histogram.png",
    dpi=150,
    bbox_inches="tight"
)
plt.close()

# ============================================================
# 3. CATEGORICAL VARIABLE ANALYSIS
# ============================================================

print("\n3. CATEGORICAL VARIABLE ANALYSIS")

categorical_columns = [
    "hotel",
    "deposit_type",
    "market_segment",
    "customer_type"
]

for column in categorical_columns:

    print(f"\n{column.upper()}")

    counts = eda[column].value_counts(dropna=False)

    proportions = (
        eda[column].value_counts(
            normalize=True,
            dropna=False
        ) * 100
    )

    summary = pd.DataFrame({
        "Count": counts,
        "Percentage": proportions.round(2)
    })

    print(summary)

# ============================================================
# 4. CANCELLATION RATE BY HOTEL
# ============================================================

print("\n4. CANCELLATION RATE BY HOTEL")

hotel_summary = eda.groupby("hotel").agg(
    bookings=("is_canceled", "size"),
    canceled=("is_canceled", "sum"),
    cancellation_rate=("is_canceled", "mean")
)

hotel_summary["cancellation_rate"] *= 100

print(hotel_summary.round(2))

# ============================================================
# 5. CANCELLATION RATE BY LEAD-TIME BAND
# ============================================================

print("\n5. CANCELLATION RATE BY LEAD-TIME BAND")

bins = [-1, 7, 30, 90, 180, 365, np.inf]

labels = [
    "0-7 days",
    "8-30 days",
    "31-90 days",
    "91-180 days",
    "181-365 days",
    "365+ days"
]

eda["lead_time_band"] = pd.cut(
    eda["lead_time"],
    bins=bins,
    labels=labels
)

lead_summary = eda.groupby(
    "lead_time_band",
    observed=False
).agg(
    bookings=("is_canceled", "size"),
    canceled=("is_canceled", "sum"),
    cancellation_rate=("is_canceled", "mean")
)

lead_summary["cancellation_rate"] *= 100

print(lead_summary.round(2))

# ============================================================
# 6. CANCELLATION RATE BY DEPOSIT TYPE
# ============================================================

print("\n6. CANCELLATION RATE BY DEPOSIT TYPE")

deposit_summary = eda.groupby("deposit_type").agg(
    bookings=("is_canceled", "size"),
    canceled=("is_canceled", "sum"),
    cancellation_rate=("is_canceled", "mean")
)

deposit_summary["cancellation_rate"] *= 100

print(deposit_summary.round(2))

# ============================================================
# 7. CANCELLATION RATE BY MARKET SEGMENT
# ============================================================

print("\n7. CANCELLATION RATE BY MARKET SEGMENT")

market_summary = eda.groupby("market_segment").agg(
    bookings=("is_canceled", "size"),
    canceled=("is_canceled", "sum"),
    cancellation_rate=("is_canceled", "mean")
)

market_summary["cancellation_rate"] *= 100

print(market_summary.round(2))

# Flag groups with fewer than 100 bookings
print("\nGroups with fewer than 100 bookings:")

print(
    market_summary[
        market_summary["bookings"] < 100
    ]
)

# ============================================================
# 8. CONDITIONAL PROBABILITY COMPARISON
# ============================================================

print("\n8. CONDITIONAL PROBABILITIES: DEPOSIT TYPE")

# P(Canceled | Deposit Type)
p_cancel_given_deposit = (
    eda.groupby("deposit_type")["is_canceled"].mean() * 100
)

# P(Deposit Type | Canceled)
canceled_rows = eda[eda["is_canceled"] == 1]

p_deposit_given_cancel = (
    canceled_rows["deposit_type"].value_counts(
        normalize=True
    ) * 100
)

print("\nP(Canceled | Deposit Type):")
print(p_cancel_given_deposit.round(2))

print("\nP(Deposit Type | Canceled):")
print(p_deposit_given_cancel.round(2))

# ============================================================
# 9. CONFOUNDER CHECK
# ============================================================

print("\n9. CONFOUNDER CHECK")

print(
    "Comparing hotel cancellation rates within market segments."
)

stratified = eda.groupby(
    ["market_segment", "hotel"]
).agg(
    bookings=("is_canceled", "size"),
    canceled=("is_canceled", "sum"),
    cancellation_rate=("is_canceled", "mean")
).reset_index()

stratified["cancellation_rate"] *= 100

stratified["group_status"] = np.where(
    stratified["bookings"] < 100,
    "Small group (<100)",
    "Sufficient group size"
)

print(stratified.round(2).to_string(index=False))

print("\nInterpretation:")
print(
    "Compare City Hotel and Resort Hotel cancellation rates "
    "within each market segment."
)

print(
    "If the difference remains within most sufficiently large "
    "segments, market segment alone does not explain the "
    "overall hotel difference."
)

print(
    "Small groups should not be interpreted as reliable evidence."
)

# ------------------------------------------------------------
# Confounder chart
# ------------------------------------------------------------

chart_data = stratified[
    stratified["bookings"] >= 100
].copy()

plt.figure(figsize=(12, 7))

sns.barplot(
    data=chart_data,
    x="market_segment",
    y="cancellation_rate",
    hue="hotel"
)

plt.title(
    "Cancellation Rates by Hotel Within Market Segment\n"
    "(2015-2016, Groups with n >= 100)"
)

plt.xlabel("Market Segment")
plt.ylabel("Cancellation Rate (%)")
plt.xticks(rotation=30, ha="right")
plt.ylim(0, 100)
plt.tight_layout()

plt.savefig(
    f"{FIGURES_DIR}/04_confounder_market_segment.png",
    dpi=150,
    bbox_inches="tight"
)
plt.close()

# ============================================================
# 10. MONTHLY CANCELLATION TREND
# ============================================================

print("\n10. MONTHLY CANCELLATION TREND")

monthly = eda.groupby(
    pd.Grouper(key="arrival_date", freq="MS")
).agg(
    bookings=("is_canceled", "size"),
    canceled=("is_canceled", "sum"),
    cancellation_rate=("is_canceled", "mean")
).reset_index()

monthly["cancellation_rate"] *= 100

print(monthly.round(2).to_string(index=False))

plt.figure(figsize=(14, 6))

sns.lineplot(
    data=monthly,
    x="arrival_date",
    y="cancellation_rate",
    marker="o"
)

plt.title("Monthly Cancellation Rate (2015-2016)")
plt.xlabel("Arrival Month")
plt.ylabel("Cancellation Rate (%)")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(
    f"{FIGURES_DIR}/05_monthly_cancellation_trend.png",
    dpi=150,
    bbox_inches="tight"
)
plt.close()

# ============================================================
# 11. SORTED ZERO-BASELINE CATEGORY BAR CHART
# ============================================================

market_sorted = market_summary.sort_values(
    "cancellation_rate",
    ascending=False
).reset_index()

plt.figure(figsize=(11, 6))

ax = sns.barplot(
    data=market_sorted,
    x="market_segment",
    y="cancellation_rate"
)

for i, row in market_sorted.iterrows():

    ax.text(
        i,
        row["cancellation_rate"] + 1,
        f'n={row["bookings"]:,}',
        ha="center",
        fontsize=8
    )

plt.axhline(
    0,
    color="black",
    linewidth=1
)

plt.title(
    "Cancellation Rate by Market Segment (2015-2016)"
)

plt.xlabel("Market Segment")
plt.ylabel("Cancellation Rate (%)")
plt.xticks(rotation=30, ha="right")
plt.ylim(0, 110)
plt.tight_layout()

plt.savefig(
    f"{FIGURES_DIR}/06_market_segment_cancellation.png",
    dpi=150,
    bbox_inches="tight"
)
plt.close()

# ============================================================
# 12. DEPOSIT TYPE CHART
# ============================================================

deposit_plot = deposit_summary.reset_index().sort_values(
    "cancellation_rate",
    ascending=False
)

plt.figure(figsize=(9, 6))

sns.barplot(
    data=deposit_plot,
    x="deposit_type",
    y="cancellation_rate"
)

plt.title("Cancellation Rate by Deposit Type (2015-2016)")
plt.xlabel("Deposit Type")
plt.ylabel("Cancellation Rate (%)")
plt.ylim(0, 100)
plt.tight_layout()

plt.savefig(
    f"{FIGURES_DIR}/07_deposit_cancellation.png",
    dpi=150,
    bbox_inches="tight"
)
plt.close()

# ============================================================
# 13. INTERACTIVE PLOTLY CHART
# ============================================================

interactive = market_summary.reset_index()

fig = px.bar(
    interactive,
    x="market_segment",
    y="cancellation_rate",
    hover_data=[
        "bookings",
        "canceled"
    ],
    title=(
        "Exploratory: Cancellation Rate by Market Segment "
        "(2015-2016)"
    ),
    labels={
        "market_segment": "Market Segment",
        "cancellation_rate": "Cancellation Rate (%)",
        "bookings": "Total Bookings",
        "canceled": "Canceled Bookings"
    }
)

fig.update_layout(
    yaxis_range=[0, 100],
    xaxis_tickangle=-30
)

fig.write_html(
    f"{FIGURES_DIR}/interactive_cancellation.html"
)

# ============================================================
# 14. FINAL OUTPUT
# ============================================================

print("\n" + "=" * 70)
print("EDA COMPLETED")
print("=" * 70)

print("\nGenerated figures:")

for filename in sorted(os.listdir(FIGURES_DIR)):
    print(filename)

print("\nExploratory analysis used 2015 and 2016 only.")
print("2017 remains reserved for holdout validation.")

print("\nRandom seed:", SEED)

print("\n" + "=" * 70)
