"""
01_analysis.py
----------------
Analyzes regional and urban/rural patterns in youth NEET rates across
Ghana's 16 regions, using 2022 AHIES data from the Ghana Statistical Service.
"""

import pandas as pd

df = pd.read_csv("../data/ghana_youth_neet_by_region.csv")

print("=" * 65)
print("Q1. Which regions have the highest and lowest average NEET rate (Total, all 3 quarters)?")
region_avg = (
    df[df["locality"] == "Total"]
    .groupby("region")["neet_rate_pct"].mean()
    .sort_values(ascending=False)
    .round(1)
)
print(region_avg)

print("\n" + "=" * 65)
print("Q2. Urban vs. rural NEET rate — national average across quarters")
locality_avg = (
    df.groupby(["quarter", "locality"])
    .apply(lambda g: round(g["neet_count"].sum() / g["youth_population"].sum() * 100, 1))
    .unstack()
)
print(locality_avg)

print("\n" + "=" * 65)
print("Q3. Which regions show urban NEET *higher* than rural (unusual pattern)?")
pivot = df.pivot_table(index=["region", "quarter"], columns="locality", values="neet_rate_pct").reset_index()
pivot["urban_minus_rural"] = pivot["Urban"] - pivot["Rural"]
unusual = pivot[pivot["urban_minus_rural"] > 0].sort_values("urban_minus_rural", ascending=False)
print(unusual[["region", "quarter", "Urban", "Rural", "urban_minus_rural"]].to_string(index=False))

print("\n" + "=" * 65)
print("Q4. Did the national NEET rate improve or worsen across 2022 (Q1 -> Q3)?")
national = df[df["locality"] == "Total"].groupby("quarter")[["neet_count", "youth_population"]].sum()
national["rate"] = (national["neet_count"] / national["youth_population"] * 100).round(1)
print(national)
change = national.loc["Q3", "rate"] - national.loc["Q1", "rate"]
print(f"\nChange Q1 -> Q3: {change:+.1f} percentage points")

print("\n" + "=" * 65)
print("Q5. Which regions improved the most, and which worsened the most, Q1 -> Q3?")
q1 = df[(df["locality"] == "Total") & (df["quarter"] == "Q1")].set_index("region")["neet_rate_pct"]
q3 = df[(df["locality"] == "Total") & (df["quarter"] == "Q3")].set_index("region")["neet_rate_pct"]
change_by_region = (q3 - q1).sort_values()
print(change_by_region)

print("\n" + "=" * 65)
print("Q6. How many youth (absolute numbers) are NEET nationally in Q3, and in the worst 3 regions?")
q3_total = df[(df["locality"] == "Total") & (df["quarter"] == "Q3")]
print(f"National total NEET youth (Q3 2022): {q3_total['neet_count'].sum():,}")
top3 = q3_total.nlargest(3, "neet_rate_pct")
print("\nTop 3 regions by NEET rate (Q3):")
print(top3[["region", "neet_count", "youth_population", "neet_rate_pct"]].to_string(index=False))
