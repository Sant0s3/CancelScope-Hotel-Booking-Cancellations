
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

DATA_PATH = "data/hotels.csv"
OUTPUT_PATH = "figures/09_previous_cancellations_temporal_shift.png"

# ============================================================
# 1. LOAD AND PREPARE DATA
# ============================================================

df = pd.read_csv(DATA_PATH)

df["previous_cancellation_group"] = np.where(
    df["previous_cancellations"] == 0,
    "Zero previous cancellations",
    "One or more previous cancellations"
)

years = [2015, 2016, 2017]

df = df[df["arrival_date_year"].isin(years)].copy()

# ============================================================
# 2. CALCULATE GROUP DISTRIBUTION
# ============================================================

group_distribution = df.groupby(
    "arrival_date_year"
).agg(
    total_bookings=("is_canceled", "size"),
    previous_history_bookings=(
        "previous_cancellations",
        lambda x: (x > 0).sum()
    )
)

group_distribution["previous_history_percentage"] = (
    group_distribution["previous_history_bookings"]
    / group_distribution["total_bookings"]
    * 100
)

# ============================================================
# 3. CALCULATE CANCELLATION RATES
# ============================================================

cancellation_rates = df.groupby(
    ["arrival_date_year", "previous_cancellation_group"]
).agg(
    bookings=("is_canceled", "size"),
    canceled=("is_canceled", "sum"),
    cancellation_rate=("is_canceled", "mean")
).reset_index()

cancellation_rates["cancellation_rate"] *= 100

# ============================================================
# 4. CREATE FIGURE
# ============================================================

fig, axes = plt.subplots(
    1,
    2,
    figsize=(15, 6)
)

fig.suptitle(
    "Exploratory Analysis: Previous Cancellations and Temporal Shift",
    fontsize=15,
    fontweight="bold"
)

# ------------------------------------------------------------
# LEFT: PREVIOUS-CANCELLATION GROUP SHARE
# ------------------------------------------------------------

ax = axes[0]

values = group_distribution[
    "previous_history_percentage"
]

bars = ax.bar(
    group_distribution.index.astype(str),
    values
)

ax.set_title(
    "Bookings with Previous Cancellations"
)

ax.set_xlabel("Arrival Year")
ax.set_ylabel("Percentage of All Bookings (%)")

ax.set_ylim(0, max(values) * 1.25)

for bar, (_, row) in zip(
    bars,
    group_distribution.iterrows()
):
    ax.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 0.5,
        (
            f"{row['previous_history_percentage']:.2f}%\n"
            f"n={int(row['previous_history_bookings']):,}"
        ),
        ha="center",
        fontsize=9
    )

# ------------------------------------------------------------
# RIGHT: CANCELLATION RATE BY HISTORY GROUP
# ------------------------------------------------------------

ax = axes[1]

groups = [
    "Zero previous cancellations",
    "One or more previous cancellations"
]

markers = ["o", "s"]

for group, marker in zip(groups, markers):

    subset = cancellation_rates[
        cancellation_rates[
            "previous_cancellation_group"
        ] == group
    ].sort_values("arrival_date_year")

    ax.plot(
        subset["arrival_date_year"],
        subset["cancellation_rate"],
        marker=marker,
        linewidth=2,
        markersize=7,
        label=group
    )

    # Display group sample sizes beside each point.
    for _, row in subset.iterrows():

        ax.annotate(
            f"n={int(row['bookings']):,}",
            (
                row["arrival_date_year"],
                row["cancellation_rate"]
            ),
            xytext=(0, 9),
            textcoords="offset points",
            ha="center",
            fontsize=8
        )

ax.set_title(
    "Cancellation Rate by Previous-Cancellation History"
)

ax.set_xlabel("Arrival Year")
ax.set_ylabel("Cancellation Rate (%)")

ax.set_xticks(years)
ax.set_ylim(0, 110)

ax.legend(fontsize=8)
ax.grid(axis="y", alpha=0.3)

# ------------------------------------------------------------
# FINAL FORMATTING AND SAVE
# ------------------------------------------------------------

fig.text(
    0.5,
    0.01,
    (
        "Note: 2015 contains July-December arrivals only. "
        "All observations are booking-level records."
    ),
    ha="center",
    fontsize=9
)

plt.tight_layout(rect=[0, 0.05, 1, 0.92])

plt.savefig(
    OUTPUT_PATH,
    dpi=150,
    bbox_inches="tight"
)

print("=" * 65)
print("TEMPORAL SHIFT VISUALIZATION")
print("=" * 65)

print("\nGroup distribution:")
print(group_distribution.round(2).to_string())

print("\nCancellation rates:")
print(
    cancellation_rates[
        [
            "arrival_date_year",
            "previous_cancellation_group",
            "bookings",
            "cancellation_rate"
        ]
    ].round(2).to_string(index=False)
)

print(f"\nSaved figure: {OUTPUT_PATH}")

plt.show()
plt.close()
