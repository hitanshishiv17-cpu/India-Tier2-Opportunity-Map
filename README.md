
# India Tier-2 Opportunity Map

## Scoring Districts for a Consumer-Brand Launch

### 1. Project Overview

This project develops a data-driven framework to shortlist promising Tier-2 districts in India for a potential consumer-brand launch.

The project uses demographic and digital-economy indicators to clean, analyse and rank districts according to their relative opportunity scores.

The objective is to demonstrate how data analytics can support business location decisions.

**Important:** All datasets used in this project are synthetic and generated specifically for this capstone. The results do not represent verified real-world district statistics.

### 2. Business Problem

A consumer brand planning to expand into Tier-2 markets needs to identify districts with promising demographic and digital characteristics.

Selecting markets based only on population size may overlook important factors such as population growth, literacy and internet access.

This project uses a weighted scoring framework to compare districts and identify candidates for further research.

### 3. Project Objectives

- Generate and examine synthetic district-level datasets.
- Identify and correct data-quality issues.
- Analyse differences across states.
- Study relationships between demographic and economic indicators.
- Develop a weighted opportunity-scoring model.
- Test the stability of district rankings under alternative weights.
- Design an AI-powered decision-support agent.

### 4. Dataset Description

Two synthetic datasets are used:

**Demographics dataset**
- District ID
- State
- District name
- City tier
- Population in 2011
- Population in 2021
- Literacy percentage
- Urban population percentage

**Digital economy dataset**
- District ID
- Per-capita income in INR
- Internet users percentage
- Smartphone penetration percentage

The datasets contain deliberately introduced quality issues, including duplicate records, inconsistent state names, impossible literacy values, zero population values and missing digital indicators.

### 5. Methodology

The project is divided into four parts.

**Part A – Data Cleaning**

- Remove exact duplicate records.
- Standardise state names.
- Handle impossible literacy values.
- Impute missing digital indicators.
- Join demographic and digital datasets.
- Remove records with zero population in 2021.
- Calculate population growth.

**Part B – Exploratory Data Analysis**

- Compare Tier-2 indicators across states.
- Identify state leaders in growth, literacy and internet access.
- Calculate correlations between indicators.
- Examine potential multicollinearity.

**Part C – Opportunity Scoring**

The model uses standardised indicators and the following weights:

| Indicator | Weight |
|---|---:|
| Population growth | 40% |
| Literacy | 30% |
| Internet access | 30% |

Opportunity Score = 0.40(Z-growth) + 0.30(Z-literacy) + 0.30(Z-internet)

Alternative weighting scenarios are used to test ranking stability.

**Part D – AI Agent**

A Tier-2 Opportunity Analyst is designed as a human-supervised decision-support assistant.

It uses project findings and grounding instructions to explain rankings, compare indicators and identify limitations.

### 6. Key Findings

- The raw demographic dataset contained 248 rows.
- 12 duplicate demographic records were identified.
- 234 districts remained after cleaning and filtering.
- The Tier-2 analysis covered 107 districts across 12 states.
- Tamil Nadu had the highest mean Tier-2 population growth at 15.7766%.
- Kerala had the highest mean Tier-2 internet access at 46.9667%.
- Jainagar, West Bengal, ranked first in the synthetic opportunity model with a score of 1.9207.
- Six districts remained in the top ten across all four weighting scenarios.

### 7. Project Structure

```text
India-Tier2-Opportunity-Map/
│
├── README.md
├── requirements.txt
├── generate_data.py
├── helpers.py
│
├── code/
│   ├── part_a.py
│   ├── part_b.py
│   └── part_c.py
│
├── data/
│   └── Generated datasets (not committed)
│
├── outputs/
│   ├── fingerprint.txt
│   ├── part_a_results.txt
│   ├── part_b_results.txt
│   ├── part_c_results.txt
│   ├── part_b_state_table.csv
│   ├── part_b_correlation.csv
│   └── part_c_top10.csv
│
├── docs/
│   ├── kpi_tree.md
│   ├── data_dictionary.md
│   ├── part_b_findings.md
│   ├── part_c_findings.md
│   ├── chart_spec.md
│   └── executive_memo.md
│
└── agent/
    ├── agent_spec.md
    ├── grounding_pack.md
    ├── baseline_run.md
    ├── run_1.md
    └── verification_log.md
