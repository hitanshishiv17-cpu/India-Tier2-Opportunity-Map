
# Chart Specification – India Tier-2 Opportunity Map

## Chart 1: Tier-2 District Opportunity Ranking

**Business question:** Which Tier-2 districts have the highest overall opportunity scores?

**Chart type:** Horizontal bar chart.

**Data source:** outputs/part_c_top10.csv

**X-axis:** Opportunity score (standardised weighted score).

**Y-axis:** District names.

**Rule:** Display the ten districts in descending order of score. Highlight the top three districts.

**Zero baseline:** The score axis should include zero because scores can be positive or negative. Avoid truncating the axis in a way that exaggerates differences.

**Lie factor:** Bar lengths must remain proportional to the numerical scores.

## Chart 2: Population Growth vs Internet Access

**Business question:** Do districts with higher population growth also have higher internet access?

**Chart type:** Scatter plot.

**Data source:** Cleaned Tier-2 district dataset.

**X-axis:** Internet users percentage (%).

**Y-axis:** Population growth percentage (%).

**Rule:** Each point represents one district. Use a trend line only as a descriptive guide.

**Zero baseline:** Both axes should begin at zero where the full data range permits, without hiding meaningful observations.

**Lie factor:** Use consistent scales and avoid distorting the relationship through selective axis limits.

**Interpretation:** Correlation does not establish causation.

## Chart 3: State-Level Tier-2 Performance

**Business question:** Which states have stronger average Tier-2 district indicators?

**Chart type:** Grouped bar chart.

**Data source:** outputs/part_b_state_table.csv

**X-axis:** State names.

**Y-axis:** Mean percentage (%).

**Series:** Mean population growth, mean literacy and mean internet access.

**Rule:** Compare the three indicators across states. Use a consistent percentage scale.

**Zero baseline:** Start the bar axis at zero because bar length represents magnitude.

**Lie factor:** Keep all bars on the same scale and avoid truncated baselines.

## Colour and Accessibility Rules

- Use a colourblind-friendly palette.
- Avoid rainbow colour schemes.
- Use consistent colours for the same indicators across charts.
- Include readable labels and legends.
- Do not rely on colour alone to communicate important information.

## Suggested Dashboard Layout

1. Top section: Ten highest-ranked districts.
2. Middle section: Population growth versus internet access.
3. Bottom section: State-level performance comparison.

## Suggested Filters

- State
- District
- City tier
- Opportunity score range

## Data Summary

The main scoring model uses:

- Population growth: 40%
- Literacy: 30%
- Internet access: 30%

All scores are calculated using standardised indicators across the Tier-2 district pool.

The dataset is synthetic and should not be interpreted as verified real-world district performance.
