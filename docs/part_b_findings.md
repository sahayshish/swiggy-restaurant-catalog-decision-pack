# Part B: Business Findings

## 1. Cuisine Performance

North Indian cuisine leads in total monthly orders with 97,609 orders. However, Biryani receives the highest average monthly orders per restaurant at 590.3534.

North Indian has 192 restaurant listings, while Biryani has 116. This shows why total orders alone may not be the best measure for comparing cuisine performance. A cuisine with more restaurants can generate higher total orders even if its average demand per restaurant is lower.

## 2. Price-tier and Combination Performance

Mid-tier restaurants receive the highest average monthly orders at 433.1409 per restaurant.

Among cuisine-price combinations with at least 10 restaurant listings, Mid-tier Biryani performs the best, averaging 627.2469 monthly orders per restaurant.

## 3. Hypothesis Test 1: Premium vs Mid

**H0:** Mean monthly orders of Premium restaurants are greater than or equal to those of Mid-tier restaurants.

**H1:** Mean monthly orders of Premium restaurants are lower than those of Mid-tier restaurants.

**Significance level:** 0.05

**One-tailed p-value:** 0.0000 (rounded to four decimal places).

**Decision:** Reject H0.

Premium restaurants receive an average of 325.3695 monthly orders, while Mid-tier restaurants receive 433.1409.

Since the p-value is below the significance level of 0.05, there is sufficient statistical evidence that Premium restaurants receive fewer average monthly orders than Mid-tier restaurants.

A Type I error would mean concluding that Premium restaurants receive fewer orders when their actual population mean is equal to or higher than that of Mid-tier restaurants.

## 4. Hypothesis Test 2: Pizza vs Mughlai

**H0:** Mean monthly orders of Pizza restaurants are greater than or equal to those of Mughlai restaurants.

**H1:** Mean monthly orders of Pizza restaurants are lower than those of Mughlai restaurants.

**Significance level:** 0.05

**One-tailed p-value:** 0.4979.

**Decision:** Fail to reject H0.

Since the p-value is greater than 0.05, there is insufficient statistical evidence to conclude that Pizza restaurants receive fewer average monthly orders than Mughlai restaurants.

This does not prove that both cuisines are equally popular or that Pizza performs better than or equal to Mughlai.

A Type II error would occur if Pizza restaurants actually received fewer average orders than Mughlai restaurants, but the statistical test failed to detect that difference.

## 5. Correlation and Causation

City could be a lurking variable because customer demand and restaurant price distributions may vary across cities.

Although the analysis shows a relationship between price tier and order volume, we cannot conclude that price alone causes the difference in restaurant orders.

## Data Sources

- outputs/part_b_results.txt
- outputs/part_b_cuisine_table.csv
- outputs/part_b_tier_table.csv
- outputs/part_b_cell_table.csv
