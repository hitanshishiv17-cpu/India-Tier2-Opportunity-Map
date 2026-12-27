import sys
sys.path.insert(0, ".")

import os
import pandas as pd
from helpers import load_csv, drop_exact_duplicates, count_distinct, fmt


def standardise_state(value):
    value = value.strip().lower()

    synonyms = {
        "m.p.": "Madhya Pradesh",
        "u.p.": "Uttar Pradesh",
        "tamilnadu": "Tamil Nadu",
        "w. bengal": "West Bengal"
    }

    return synonyms.get(value, value.title())


def run_part_a():
    os.makedirs("outputs", exist_ok=True)
    os.makedirs("data", exist_ok=True)

    # 1. Load raw files
    demo_raw = load_csv("data/demographics_raw.csv")
    economy = load_csv("data/digital_economy_raw.csv")

    raw_demographic_rows = len(demo_raw)

    # Record the required data fingerprint
    fingerprint = [
        f"demographics_raw.csv rows = {len(demo_raw)}",
        f"digital_economy_raw.csv rows = {len(economy)}",
        f"sum of population_2011 = {int(demo_raw['population_2011'].sum())}",
        f"sum of per_capita_income_inr = {int(economy['per_capita_income_inr'].sum())}"
    ]

    with open("outputs/fingerprint.txt", "w") as f:
        f.write("\n".join(fingerprint) + "\n")

    # 2. Drop exact duplicates from demographics
    demo = drop_exact_duplicates(demo_raw)
    demographic_rows_after_dedupe = len(demo)
    duplicate_rows = raw_demographic_rows - demographic_rows_after_dedupe

    # 3. Count defects before correcting them
    distinct_state_spellings_before = count_distinct(demo["state"])
    impossible_literacy = int((demo["literacy_pct"] > 100).sum())
    zero_population_2021 = int((demo["population_2021"] == 0).sum())

    blank_internet = int(economy["internet_users_pct"].isna().sum())
    blank_smartphone = int(economy["smartphone_users_pct"].isna().sum())

    # 4. Standardise state names
    demo["state"] = demo["state"].map(standardise_state)
    distinct_state_after = count_distinct(demo["state"])

    # 5. Replace impossible literacy values using the valid median
    median_valid_literacy = demo.loc[
        demo["literacy_pct"] <= 100, "literacy_pct"
    ].median()

    demo.loc[demo["literacy_pct"] > 100, "literacy_pct"] = median_valid_literacy

    # 6. Fill blank digital indicators using observed means
    mean_internet_observed = economy["internet_users_pct"].mean()
    mean_smartphone_observed = economy["smartphone_users_pct"].mean()

    economy["internet_users_pct"] = economy["internet_users_pct"].fillna(
        mean_internet_observed
    )
    economy["smartphone_users_pct"] = economy["smartphone_users_pct"].fillna(
        mean_smartphone_observed
    )

    # 7. Inner join on district_id
    economy_rows = len(economy)
    merged = pd.merge(demo, economy, on="district_id", how="inner")
    inner_merge_rows = len(merged)
    economy_only_rows = economy_rows - inner_merge_rows

    # 8. Remove rows where 2021 population is zero
    merged = merged[merged["population_2021"] > 0].copy()
    rows_after_dropping_zero_population = len(merged)

    # 9. Calculate population growth
    merged["growth_pct"] = (
        (merged["population_2021"] - merged["population_2011"])
        / merged["population_2011"]
    ) * 100

    # Save cleaned data for the next project parts
    merged.to_csv("data/cleaned_districts.csv", index=False)

    # 10. Create the Tier-2 pool
    tier2 = merged[merged["city_tier"] == "Tier-2"].copy()

    districts_Tier_1 = int((merged["city_tier"] == "Tier-1").sum())
    districts_Tier_2 = int((merged["city_tier"] == "Tier-2").sum())
    districts_Tier_3 = int((merged["city_tier"] == "Tier-3").sum())

    # Required results
    results = [
        ("raw_demographic_rows", raw_demographic_rows),
        ("duplicate_rows", duplicate_rows),
        ("demographic_rows_after_dedupe", demographic_rows_after_dedupe),
        ("distinct_state_spellings_before", distinct_state_spellings_before),
        ("distinct_state_after", distinct_state_after),
        ("impossible_literacy", impossible_literacy),
        ("zero_population_2021", zero_population_2021),
        ("median_valid_literacy", median_valid_literacy),
        ("blank_internet", blank_internet),
        ("blank_smartphone", blank_smartphone),
        ("mean_internet_observed", mean_internet_observed),
        ("mean_smartphone_observed", mean_smartphone_observed),
        ("economy_rows", economy_rows),
        ("inner_merge_rows", inner_merge_rows),
        ("economy_only_rows", economy_only_rows),
        ("rows_after_dropping_zero_population", rows_after_dropping_zero_population),
        ("districts_Tier_1", districts_Tier_1),
        ("districts_Tier_2", districts_Tier_2),
        ("districts_Tier_3", districts_Tier_3),
        ("tier2_mean_growth_pct", tier2["growth_pct"].mean()),
        ("tier2_mean_literacy_pct", tier2["literacy_pct"].mean()),
        ("tier2_mean_internet_pct", tier2["internet_users_pct"].mean()),
        ("tier2_mean_income_inr", tier2["per_capita_income_inr"].mean())
    ]

    with open("outputs/part_a_results.txt", "w") as f:
        for key, value in results:
            f.write(f"{key} = {fmt(value)}\n")

    print("PART A COMPLETED SUCCESSFULLY")
    print("\n".join(f"{key} = {fmt(value)}" for key, value in results))
    print("\nFingerprint:")
    print("\n".join(fingerprint))


if __name__ == "__main__":
    run_part_a()
