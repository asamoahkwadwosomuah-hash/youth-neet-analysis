"""
02_build_dashboard.py
------------------------
Builds a 4-panel dashboard visualizing regional and urban/rural patterns
in youth NEET rates across Ghana (2022 AHIES data, Ghana Statistical Service).
"""

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker

df = pd.read_csv("../data/ghana_youth_neet_by_region.csv")

GREEN = "#046A38"   # Ghana flag green
GOLD = "#FCD116"    # Ghana flag gold
RED = "#CE1126"     # Ghana flag red

fig, axes = plt.subplots(2, 2, figsize=(15, 12))
fig.suptitle("Ghana Youth NEET (Not in Employment, Education or Training) — 2022 AHIES Data",
             fontsize=15, fontweight="bold")
fig.text(0.5, 0.955, "Source: Ghana Statistical Service, AHIES Q3 2022 Labour Statistics Report",
         ha="center", fontsize=9, style="italic", color="gray")

# 1. Regional ranking (Q3, Total) — highest to lowest
q3 = df[(df["locality"] == "Total") & (df["quarter"] == "Q3")].sort_values("neet_rate_pct", ascending=True)
colors = [RED if v >= 25 else (GOLD if v >= 20 else GREEN) for v in q3["neet_rate_pct"]]
axes[0, 0].barh(q3["region"], q3["neet_rate_pct"], color=colors)
axes[0, 0].set_title("Youth NEET Rate by Region (Q3 2022)")
axes[0, 0].set_xlabel("NEET Rate (%)")
axes[0, 0].axvline(23.7, color="black", linestyle="--", linewidth=1, label="National avg (23.7%)")
axes[0, 0].legend(fontsize=8)

# 2. National trend over 2022, urban vs rural vs total
locality_trend = df.groupby(["quarter", "locality"]).apply(
    lambda g: g["neet_count"].sum() / g["youth_population"].sum() * 100
).unstack()
for loc, color in zip(["Urban", "Total", "Rural"], [RED, "black", GREEN]):
    axes[0, 1].plot(locality_trend.index, locality_trend[loc], marker="o", label=loc, color=color, linewidth=2)
axes[0, 1].set_title("National NEET Rate Trend, 2022 (by Locality)")
axes[0, 1].set_ylabel("NEET Rate (%)")
axes[0, 1].legend()
axes[0, 1].grid(alpha=0.3)
axes[0, 1].yaxis.set_major_formatter(mticker.PercentFormatter())

# 3. Change in NEET rate, Q1 -> Q3, by region
q1 = df[(df["locality"] == "Total") & (df["quarter"] == "Q1")].set_index("region")["neet_rate_pct"]
q3_idx = df[(df["locality"] == "Total") & (df["quarter"] == "Q3")].set_index("region")["neet_rate_pct"]
change = (q3_idx - q1).sort_values()
colors2 = [GREEN if v < 0 else RED for v in change]
axes[1, 0].barh(change.index, change.values, color=colors2)
axes[1, 0].set_title("Change in Youth NEET Rate, Q1 → Q3 2022")
axes[1, 0].set_xlabel("Percentage-Point Change")
axes[1, 0].axvline(0, color="black", linewidth=0.8)

# 4. Top 5 highest-NEET regions — absolute number of NEET youth (Q3)
top5 = q3.nlargest(5, "neet_rate_pct")
axes[1, 1].bar(top5["region"], top5["neet_count"] / 1000, color=RED)
axes[1, 1].set_title("Top 5 Highest-NEET Regions — Youth Affected (Q3 2022)")
axes[1, 1].set_ylabel("Youth NEET (thousands)")
axes[1, 1].tick_params(axis="x", rotation=20)
for i, v in enumerate(top5["neet_count"] / 1000):
    axes[1, 1].text(i, v + 5, f"{v:.0f}K", ha="center", fontsize=9)

plt.tight_layout(rect=[0, 0, 1, 0.94])
plt.savefig("../outputs/dashboard.png", dpi=150, bbox_inches="tight")
print("Saved ../outputs/dashboard.png")
