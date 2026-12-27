
# Data Dictionary – India Tier-2 Opportunity Map

This document describes the columns in the two synthetic raw datasets.

## 1. Demographics Dataset

Source: data/demographics_raw.csv

| Column | Meaning | Unit / Allowed Values | Data Quality Risk |
|---|---|---|---|
| district_id | Unique district identifier | Integer | Duplicate records |
| state | State name | Text | Inconsistent spelling and case |
| district | District name | Text | Possible duplicate names |
| city_tier | District classification | Tier-1, Tier-2, Tier-3 | Incorrect classification |
| population_2011 | Population in 2011 | Persons | Invalid or missing values |
| population_2021 | Population in 2021 | Persons | Zero values; 2 records identified |
| literacy_pct | Literacy percentage | Percentage, 0–100 | 3 impossible values above 100 |
| urban_pct | Urban population percentage | Percentage, 0–100 | Invalid or missing values |

## 2. Digital Economy Dataset

Source: data/digital_economy_raw.csv

| Column | Meaning | Unit / Allowed Values | Data Quality Risk |
|---|---|---|---|
| district_id | District identifier used for joining | Integer | Economy-only records |
| per_capita_income_inr | Per-capita income | INR | Extreme or missing values |
| internet_users_pct | Percentage of internet users | Percentage, 0–100 | 14 blank values |
| smartphone_penetration_pct | Smartphone penetration | Percentage, 0–100 | 11 blank values |

## 3. Data Quality Summary

The original synthetic datasets contained:

- 248 demographic rows.
- 246 digital economy rows.
- 12 duplicate demographic records.
- 19 distinct state spellings before standardisation.
- 3 impossible literacy values.
- 2 records with zero population in 2021.
- 14 blank internet values.
- 11 blank smartphone values.
- 10 economy-only records after the inner join.

## 4. Data Ownership

| Dataset | Owning Team | Responsibility |
|---|---|---|
| Demographics | Demographic Research Team | Population, literacy and urbanisation |
| Digital Economy | Economic Research Team | Income, internet and smartphone indicators |

## 5. Important Notes

All datasets are synthetic and generated for this capstone project.

Missing digital values are imputed using the mean of observed values before joining.

Impossible literacy values are replaced using the median of valid literacy observations.

The two datasets are joined using district_id.

The cleaned dataset is used for subsequent analysis and opportunity scoring.
