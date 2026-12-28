# Part B: Business Findings

## 1. Cuisine Performance

North Indian cuisine generates the highest total monthly
orders at 97,609, while Biryani generates the highest
average monthly orders per restaurant at 590.3534.

North Indian has 192 restaurant listings compared with
Biryani's 116. This explains why a cuisine can lead in
total orders without leading in orders per restaurant.

## 2. Price-tier and Combination Performance

Mid-tier restaurants perform best, with an average
of 433.1409 monthly orders per restaurant.

The highest-performing eligible cuisine-price combination
is Biryani | Mid, with 627.2469 average monthly orders
per restaurant.

## 3. Hypothesis Test 1: Premium vs Mid

H0: Mean monthly orders of Premium restaurants are
greater than or equal to Mid-tier restaurants.

H1: Mean monthly orders of Premium restaurants are
lower than Mid-tier restaurants.

Significance level: 0.05

One-tailed p-value: 0.0000 (rounded to four decimal places).

Decision: Reject H0.

Premium restaurants average 325.3695 monthly orders,
compared with 433.1409 for Mid-tier restaurants.

There is statistically significant evidence that Premium
restaurants receive fewer average orders than Mid-tier
restaurants.

A Type I error would occur if we concluded that Premium
restaurants receive fewer average orders when their actual
population mean is greater than or equal to that of
Mid-tier restaurants.

## 4. Hypothesis Test 2: Pizza vs Mughlai

H0: Mean monthly orders of Pizza restaurants are greater
than or equal to Mughlai restaurants.

H1: Mean monthly orders of Pizza restaurants are lower
than Mughlai restaurants.

Significance level: 0.05

One-tailed p-value: 0.4979.

Decision: Fail to reject H0.

There is insufficient statistical evidence to conclude
that Pizza restaurants receive fewer average monthly
orders than Mughlai restaurants.

Failing to reject H0 does not prove that Pizza performs
at least as well as Mughlai or that both cuisines
are equally popular.

A Type II error would occur if Pizza restaurants actually
received fewer average orders than Mughlai restaurants,
but our test failed to detect the difference.

## 5. Correlation and Causation

City is a potential lurking variable because different
cities may have different customer demand and restaurant
price distributions.

The observed relationship between price tier and order
volume does not establish causation.

## Data Sources

- outputs/part_b_results.txt
- outputs/part_b_cuisine_table.csv
- outputs/part_b_tier_table.csv
- outputs/part_b_cell_table.csv
