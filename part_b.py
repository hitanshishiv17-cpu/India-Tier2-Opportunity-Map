import sys
sys.path.insert(0, ".")

import pandas as pd
from helpers import fmt

def run_part_b():
    # Load the cleaned dataset created in Part A
    df = pd.read_csv("data/cleaned_districts.csv")

    # Keep only Tier-2 districts
    tier2 = df[df["city_tier"] == "Tier-2"].copy()

    # 1. State-wise performance table
    state_table = (
        tier2.groupby("state")
        .agg(
            districts=("district_id", "count"),
            mean_growth_pct=("growth_pct", "mean"),
            mean_literacy_pct=("literacy_pct", "mean"),
            mean_internet_pct=("internet_users_pct", "mean")
        )
        .reset_index()
        .sort_values("mean_growth_pct", ascending=False)
    )

    state_table.to_csv("outputs/part_b_state_table.csv", index=False, float_format="%.4f")

    # 2. Correlation analysis
    indicators = [
        "growth_pct",
        "literacy_pct",
        "internet_users_pct",
        "per_capita_income_inr"
    ]

    corr = tier2[indicators].corr()

    corr_output = corr.copy()
    corr_output.insert(0, "indicator", corr_output.index)
    corr_output.to_csv("outputs/part_b_correlation.csv", index=False, float_format="%.4f")

    # 3. Identify correlations above 0.70
    pairs = []
    for i in range(len(indicators)):
        for j in range(i + 1, len(indicators)):
            value = corr.iloc[i, j]
            if abs(value) > 0.70:
                pairs.append(f"{indicators[i]} & {indicators[j]}")

    pairs_text = "; ".join(pairs) if pairs else "none"

    # 4. Find the leading state for each indicator
    growth_leader = state_table.loc[state_table["mean_growth_pct"].idxmax()]
    literacy_leader = state_table.loc[
        state_table["mean_literacy_pct"].idxmax()
    ]
    internet_leader = state_table.loc[
        state_table["mean_internet_pct"].idxmax()
    ]

    results = {
        "state_count_tier2": tier2["state"].nunique(),
        "top_state_by_growth": growth_leader["state"],
        "top_state_growth_pct": growth_leader["mean_growth_pct"],
        "top_state_by_literacy": literacy_leader["state"],
        "top_state_literacy_pct": literacy_leader["mean_literacy_pct"],
        "top_state_by_internet": internet_leader["state"],
        "top_state_internet_pct": internet_leader["mean_internet_pct"],
        "corr_growth_literacy": corr.loc["growth_pct", "literacy_pct"],
        "corr_growth_internet": corr.loc["growth_pct", "internet_users_pct"],
        "corr_literacy_internet": corr.loc["literacy_pct", "internet_users_pct"],
        "corr_internet_income": corr.loc["internet_users_pct", "per_capita_income_inr"],
        "corr_literacy_income": corr.loc["literacy_pct", "per_capita_income_inr"],
        "pairs_above_0_70": pairs_text,
        "pairs_above_0_70_count": len(pairs)
    }

    with open("outputs/part_b_results.txt", "w") as f:
        for key, value in results.items():
            f.write(f"{key} = {fmt(value)}\n")

    print("PART B COMPLETED")
    print("\n".join(f"{k} = {fmt(v)}" for k, v in results.items()))
    print("\nState table and correlation matrix saved in outputs/")

if __name__ == "__main__":
    run_part_b()
