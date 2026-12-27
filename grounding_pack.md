
# Tier-2 Opportunity Analyst: Grounding Pack

## 1. Verified Project Facts

The following facts come from the project's generated outputs.

### Part A: Data Cleaning

1. Raw demographic records: 248.
2. Exact duplicate records removed: 12.
3. Demographic records after deduplication: 236.
4. Standardised states: 12.
5. Impossible literacy values corrected: 3.
6. Records with zero population in 2021 removed: 2.
7. Final cleaned district records: 234.
8. Tier-2 districts: 107.
9. Mean Tier-2 population growth: 11.3003%.
10. Mean Tier-2 literacy: 75.5271%.
11. Mean Tier-2 internet access: 27.3951%.
12. Mean Tier-2 per-capita income: INR 85,338.1682.

### Part B: Exploratory Data Analysis

13. Number of states represented in Tier-2 districts: 12.
14. Tamil Nadu has the highest mean population growth: 15.7766%.
15. Tamil Nadu has the highest mean literacy: 81.8444%.
16. Kerala has the highest mean internet access: 46.9667%.
17. Correlation between internet access and income: 0.8077.
18. Correlation between growth and literacy: 0.1664.
19. Correlation between growth and internet access: -0.0237.
20. Correlation between literacy and internet access: 0.4018.
21. Only one indicator pair has an absolute correlation above 0.70: internet access and income.

### Part C: Opportunity Scoring

22. Base scoring weights:
   - Population growth: 40%.
   - Literacy: 30%.
   - Internet access: 30%.

23. Highest-ranked district: Jainagar, District ID 1225, West Bengal.
24. Its opportunity score: 1.9207.
25. Second-ranked district: Jaigarh, District ID 1130, Tamil Nadu.
26. Third-ranked district: Surnagar, District ID 1150, Kerala.
27. Rank 10 score: 0.8868.
28. Rank 11 score: 0.7915.
29. Six districts remain in the top 10 under all four weighting scenarios.
30. The base top 10 represents five distinct states.

## 2. Decision Guidelines

1. Prioritise districts with strong scores across population growth, literacy and internet access.

2. Give additional attention to districts that remain in the top 10 under all four weighting scenarios.

3. Do not give income an additional scoring weight without addressing its strong correlation with internet access.

4. Consider geographic concentration when selecting multiple districts for a launch.

5. Use the rank 11 district as a potential alternative because the gap between rank 10 and rank 11 is relatively small.

6. Treat opportunity scores as screening tools, not guaranteed predictions of commercial success.

## 3. Guardrails

1. The entire dataset is synthetic. Never present its district statistics as verified real-world facts.

2. Never claim that correlation proves causation.

3. Never invent missing statistics, rankings or market information.

4. Do not request, expose or process unnecessary personal or confidential information.

5. Do not recommend an actual commercial launch without independent validation of demand, competition, logistics and operating costs.

## 4. Important Interpretation

The scoring model is a decision-support framework based on three indicators.

A high score indicates relative performance within the synthetic Tier-2 district dataset. It does not establish actual consumer demand, profitability or future business success.
