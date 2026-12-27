
# KPI Tree – India Tier-2 Opportunity Map

## 1. North Star KPI

**Mean Opportunity Score of the Top 10 Tier-2 Districts**

This measures the average weighted opportunity score of the ten highest-ranked districts.

Formula:

Mean Opportunity Score = Sum of top 10 district scores / 10

## 2. KPI Breakdown

The opportunity score is calculated using three standardised indicators:

| KPI | Weight | Meaning |
|---|---:|---|
| Population growth | 40% | Measures demographic growth potential |
| Literacy | 30% | Acts as an indicator of education levels |
| Internet access | 30% | Indicates digital accessibility |

Formula:

Opportunity Score = (0.40 × Z-growth) + (0.30 × Z-literacy) + (0.30 × Z-internet)

Z-scores are calculated using the Tier-2 district pool as the reference group.

## 3. KPI Hierarchy

North Star: Mean Opportunity Score of Top 10 Districts

- Population growth component
  - Population in 2011
  - Population in 2021
  - Growth percentage

- Literacy component
  - Literacy percentage

- Digital access component
  - Internet users percentage

## 4. Guardrail Metrics

| Guardrail | Value | Why it matters |
|---|---:|---|
| Duplicate demographic records | 12 | Prevents double counting |
| Impossible literacy records | 3 | Indicates data-quality problems |
| Zero-population records removed | 2 | Prevents invalid growth calculations |
| Blank internet values | 14 | Indicates missing digital information |
| Economy-only rows | 10 | Shows records excluded by inner join |
| Tier-2 mean income | INR 85,338.1682 | Provides an additional economic indicator |

## 5. KPI Ownership

| KPI | Responsible role |
|---|---|
| Data quality | Data Analyst |
| Population growth | Demographic Analyst |
| Literacy | Research Analyst |
| Internet access | Digital Research Analyst |
| Opportunity score | Data Analyst |
| Final launch decision | Business Strategy Team |

## 6. KPI Interpretation

The model is descriptive because it summarises the supplied district indicators.

It is not a predictive model of actual sales, profitability or consumer demand.

It is prescriptive only in the limited sense that it helps shortlist districts for further research. Final launch decisions require human judgement and real-world validation.

## 7. Important Limitation

The dataset is synthetic. The opportunity score is a screening measure and must not be interpreted as a verified prediction of commercial success.

The Tier-2 mean values are reference statistics used in the analysis. Since z-scores are centred on the Tier-2 pool, changes in these averages do not independently determine the final ranking.
