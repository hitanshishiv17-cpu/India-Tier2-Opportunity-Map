import sys
sys.path.insert(0, ".")

import pandas as pd
from helpers import fmt

def run_part_c():

    # Load cleaned dataset
    df = pd.read_csv("data/cleaned_districts.csv")

    # Select Tier-2 districts
    tier2 = df[df["city_tier"] == "Tier-2"].copy()

    # Indicators used for scoring
    indicators = {
        "growth_pct": "z_growth",
        "literacy_pct": "z_literacy",
        "internet_users_pct": "z_internet"
    }

    # Calculate Z-scores using sample standard deviation
    for column, z_column in indicators.items():
        tier2[z_column] = (
            tier2[column] - tier2[column].mean()
        ) / tier2[column].std()

    # Base scoring weights
    base_weights = {
        "z_growth": 0.40,
        "z_literacy": 0.30,
        "z_internet": 0.30
    }

    # Calculate base score
    tier2["score"] = sum(
        tier2[column] * weight
        for column, weight in base_weights.items()
    )

    # Rank districts
    ranked = tier2.sort_values(
        "score", ascending=False
    ).reset_index(drop=True)

    # Save top 10 districts
    top10 = ranked.head(10)[
        ["district_id", "state", "district",
         "z_growth", "z_literacy", "z_internet", "score"]
    ]

    top10.to_csv(
        "outputs/part_c_top10.csv",
        index=False,
        float_format="%.4f"
    )

    base_ids = set(top10["district_id"])

    # Alternative scoring weights
    alternatives = {
        "growth": {
            "z_growth": 0.60,
            "z_literacy": 0.20,
            "z_internet": 0.20
        },
        "literacy": {
            "z_growth": 0.20,
            "z_literacy": 0.50,
            "z_internet": 0.30
        },
        "digital": {
            "z_growth": 0.25,
            "z_literacy": 0.25,
            "z_internet": 0.50
        }
    }

    alternative_top10 = {}

    for name, weights in alternatives.items():
        alt_score = sum(
            tier2[column] * weight
            for column, weight in weights.items()
        )

        alt_ranked = tier2.assign(
            alternative_score=alt_score
        ).sort_values(
            "alternative_score", ascending=False
        )

        alternative_top10[name] = set(
            alt_ranked.head(10)["district_id"]
        )

    # Count overlap with base top 10
    growth_overlap = len(base_ids & alternative_top10["growth"])
    literacy_overlap = len(base_ids & alternative_top10["literacy"])
    digital_overlap = len(base_ids & alternative_top10["digital"])

    # Districts appearing in all four top-10 lists
    stable_ids = (
        base_ids
        & alternative_top10["growth"]
        & alternative_top10["literacy"]
        & alternative_top10["digital"]
    )

    stable_order = [
        district_id for district_id in top10["district_id"]
        if district_id in stable_ids
    ]

    # Results
    results = {
        "rank_1_district_id": ranked.iloc[0]["district_id"],
        "rank_1_score": ranked.iloc[0]["score"],
        "rank_2_district_id": ranked.iloc[1]["district_id"],
        "rank_2_score": ranked.iloc[1]["score"],
        "rank_3_district_id": ranked.iloc[2]["district_id"],
        "rank_3_score": ranked.iloc[2]["score"],
        "rank_10_district_id": ranked.iloc[9]["district_id"],
        "rank_10_score": ranked.iloc[9]["score"],
        "rank_11_score": ranked.iloc[10]["score"],
        "overlap_with_base_growth": growth_overlap,
        "overlap_with_base_literacy": literacy_overlap,
        "overlap_with_base_digital": digital_overlap,
        "stable_in_all_four_count": len(stable_ids),
        "stable_in_all_four_ids": "; ".join(map(str, stable_order)) if stable_order else "none",
        "top10_states_distinct": top10["state"].nunique()
    }

    with open("outputs/part_c_results.txt", "w") as f:
        for key, value in results.items():
            f.write(f"{key} = {fmt(value)}\n")

    print("PART C COMPLETED")
    print("\n".join(f"{key} = {fmt(value)}" for key, value in results.items()))
    print("\nTop 10 districts:")
    print(top10.to_string(index=False))

if __name__ == "__main__":
    run_part_c()
