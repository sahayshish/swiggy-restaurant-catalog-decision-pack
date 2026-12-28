# Swiggy Catalog Decision Grounding Pack

## Business Context

This analysis uses synthetic restaurant data from
eight Tier-1 cities. It does not represent actual
Swiggy restaurant records or business performance.

## Verified Business Facts

| Fact | Value | Source File |
|---|---|---|
| Cleaned Tier-1 restaurant listings | 1257 | outputs/part_a_results.txt |
| Total monthly orders | 480255 | outputs/part_a_results.txt |
| Average customer rating | 4.0872 | outputs/part_a_results.txt |
| Highest total orders by cuisine | North Indian, 97609 | outputs/part_b_results.txt |
| Highest mean orders per restaurant | Biryani, 590.3534 | outputs/part_b_results.txt |
| Mid-tier mean orders | 433.1409 | outputs/part_b_results.txt |
| Premium-tier mean orders | 325.3695 | outputs/part_b_results.txt |
| Best eligible cuisine-price combination | Biryani - Mid, 627.2469 | outputs/part_b_results.txt |
| Premium vs Mid hypothesis test | p = 0.0000 (rounded), reject H0 | outputs/part_b_results.txt |
| Pizza vs Mughlai hypothesis test | p = 0.4979, fail to reject H0 | outputs/part_b_results.txt |
| First-ranked cuisine | Biryani, score 0.8050 | outputs/part_c_results.txt |
| Second-ranked cuisine | South Indian, score 0.3730 | outputs/part_c_results.txt |
| Third-ranked cuisine | Mughlai, score 0.2326 | outputs/part_c_results.txt |
| Fourth-ranked cuisine | Desserts, score 0.2063 | outputs/part_c_scores.csv |
| Stable cuisine across all scenarios | Biryani | outputs/part_c_results.txt |
| Number of stable cuisines | 1 | outputs/part_c_results.txt |

## Base Investment Recommendations

| Cuisine | Mean Orders | Mean Rating | Restaurants | Score |
|---|---:|---:|---:|---:|
| Biryani | 590.3534 | 4.1004 | 116 | 0.8050 |
| South Indian | 442.5410 | 4.1838 | 122 | 0.3730 |
| Mughlai | 332.2267 | 4.2032 | 75 | 0.2326 |

Sources:

- outputs/part_b_cuisine_table.csv
- outputs/part_c_scores.csv

## Sensitivity Analysis

| Scenario | Top Three Cuisines |
|---|---|
| Base | Biryani; South Indian; Mughlai |
| Demand | Biryani; North Indian; South Indian |
| Quality | Desserts; Bakery; Biryani |
| Headroom | Biryani; Mughlai; Bakery |

Source: outputs/part_c_results.txt

## Decision Guidelines

1. Rank cuisines using the prescribed investment score:
   0.50 x demand z-score + 0.30 x rating z-score
   - 0.20 x restaurant count z-score.

2. Do not recommend cuisines based only on total orders.
   Consider demand per restaurant, quality and headroom.

3. A stable recommendation must appear in the top three
   under all four weighting scenarios.

4. Hypothesis tests use a significance level of 0.05.
   Failure to reject H0 does not prove equality.

5. Treat unstable recommendations as conditional and
   validate them through limited pilots before expansion.

6. Recognise that the dataset represents a single monthly
   snapshot and cannot establish causal relationships.

## Guardrails

- Do not invent or use unsupported numerical claims.
- Do not disclose personally identifiable information.
- Do not misrepresent synthetic data as actual Swiggy data.
- Do not guarantee business outcomes.
- Final decisions require human verification and approval.
