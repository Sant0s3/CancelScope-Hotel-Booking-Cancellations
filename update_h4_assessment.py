
import pandas as pd

PATH = "findings_log.csv"

df = pd.read_csv(PATH)

mask = df["hypothesis"] == "H4"

if mask.sum() != 1:
    raise ValueError("Expected exactly one H4 row in findings_log.csv")

df.loc[mask, "verification_status"] = (
    "Exploratory association supported in 2015-2016; "
    "not validated in 2017"
)

df.loc[mask, "decision"] = (
    "Initial association did not generalize to the 2017 holdout"
)

df.loc[mask, "independent_assessment"] = (
    "Downgraded. The 2015-2016 association was strong, but "
    "the direction reversed in 2017. In 2017, bookings with "
    "one or more previous cancellations had a 17.27% cancellation "
    "rate (n=278), compared with 38.85% for bookings with zero "
    "previous cancellations. Do not treat previous_cancellations "
    "as a stable standalone cancellation-risk indicator."
)

df.loc[mask, "limitations"] = (
    "Observational booking-level data with no customer ID. "
    "2017 group with previous cancellations is small (n=278). "
    "The reference period combines only July-August 2015 with "
    "January-August 2016, so month coverage is unbalanced. "
    "2017 was previously examined in an all-years analysis, "
    "so this was not a fully blind holdout."
)

# Add explicit temporal validation fields.
df["holdout_result"] = ""
df["holdout_scope"] = ""

df.loc[mask, "holdout_result"] = (
    "Not validated: direction reversed. "
    "2017: 1+ previous cancellations = 17.27%; "
    "zero previous cancellations = 38.85%. "
    "Chi-square=54.1966; Cramer's V=0.0365; p < 0.001."
)

df.loc[mask, "holdout_scope"] = (
    "January-August 2017 compared with January-August 2015-2016; "
    "reference window has incomplete 2015 coverage."
)

df.to_csv(PATH, index=False)

print("=" * 65)
print("H4 ASSESSMENT UPDATED")
print("=" * 65)

row = df.loc[mask].iloc[0]

print("\nVerification status:")
print(row["verification_status"])

print("\nIndependent assessment:")
print(row["independent_assessment"])

print("\nHoldout result:")
print(row["holdout_result"])

print(f"\nUpdated: {PATH}")
