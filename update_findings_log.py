
import pandas as pd
import numpy as np

INPUT_PATH = "findings_log.csv"
OUTPUT_PATH = "findings_log.csv"

df = pd.read_csv(INPUT_PATH)

# ------------------------------------------------------------
# 1. Format p-values correctly
# ------------------------------------------------------------

def format_p_value(value):
    if pd.isna(value):
        return "Not available"

    if value == 0:
        return "< 0.001 (below floating-point precision)"

    if value < 0.001:
        return f"{value:.2e}"

    return f"{value:.4f}"


df["p_value_report"] = df["p_value"].apply(format_p_value)

df["holm_adjusted_p_report"] = (
    df["holm_adjusted_p"].apply(format_p_value)
)

# ------------------------------------------------------------
# 2. Add effect-size interpretations
# ------------------------------------------------------------

def interpret_effect(row):

    effect = row["effect_size"]
    hypothesis = row["hypothesis"]

    if pd.isna(effect):
        return "Effect size unavailable"

    magnitude = abs(effect)

    if hypothesis in ["H2", "H3", "H4"]:
        # Cramer's V
        if magnitude < 0.10:
            return "Very weak association"
        elif magnitude < 0.20:
            return "Weak association"
        elif magnitude < 0.40:
            return "Moderate association"
        else:
            return "Strong association"

    else:
        # Rank-biserial correlation
        if magnitude < 0.10:
            strength = "Very small"
        elif magnitude < 0.30:
            strength = "Small"
        elif magnitude < 0.50:
            strength = "Moderate"
        else:
            strength = "Large"

        if effect > 0:
            direction = (
                "Canceled bookings tend to have higher values"
            )
        elif effect < 0:
            direction = (
                "Canceled bookings tend to have lower values"
            )
        else:
            direction = "No directional difference"

        return f"{strength} effect; {direction}"


df["effect_interpretation"] = df.apply(
    interpret_effect,
    axis=1
)

# ------------------------------------------------------------
# 3. Add independent assessment
# ------------------------------------------------------------

assessments = {
    "H1": (
        "Supported as an association. "
        "Canceled bookings had a higher median lead time."
    ),

    "H2": (
        "Downgraded. The association is statistically significant "
        "but relatively weak in magnitude."
    ),

    "H3": (
        "Supported as a strong association. "
        "Do not interpret this as evidence of causation."
    ),

    "H4": (
        "Supported as an association. Bookings with previous "
        "cancellations had a much higher observed cancellation rate."
    ),

    "H5": (
        "Reworded. Cancellation status is associated with differences "
        "in special-request distributions. Sparse high-request "
        "categories require caution."
    )
}

df["independent_assessment"] = df["hypothesis"].map(assessments)

# ------------------------------------------------------------
# 4. Add statistical reporting note
# ------------------------------------------------------------

df["statistical_note"] = (
    "All five tests were significant after Holm correction. "
    "Report underflowed p-values as p < 0.001, not p = 0."
)

# ------------------------------------------------------------
# 5. Save updated findings log
# ------------------------------------------------------------

df.to_csv(OUTPUT_PATH, index=False)

print("=" * 70)
print("CANCELSCOPE - FINDINGS LOG UPDATED")
print("=" * 70)

columns_to_display = [
    "hypothesis",
    "variable",
    "p_value_report",
    "holm_adjusted_p_report",
    "effect_size",
    "effect_interpretation",
    "independent_assessment"
]

print(df[columns_to_display].to_string(index=False))

print("\nSaved updated findings log:", OUTPUT_PATH)
print("Total hypotheses:", len(df))
