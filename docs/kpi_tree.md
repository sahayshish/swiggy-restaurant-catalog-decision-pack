# Swiggy KPI Tree

## North Star Metric

The main business objective is to increase monthly orders across restaurant listings in Tier-1 cities.

**Current value:** 480255 monthly orders.

**Formula:**

Total monthly orders = Number of restaurant listings × Average monthly orders per restaurant

1257 × 382.0644 = 480254.9508 ≈ 480255

The small difference is due to rounding.

**Owner:** Category Lead

## Influencing Metrics

| Metric | Formula or column | Current value | Owner | Business impact |
|---|---|---:|---|---|
| Restaurant listings | tier1_rows | 1257 | Restaurant Acquisition Lead | Adding relevant restaurants can give customers more choices and help increase order volume. |
| Average monthly orders per restaurant | sum(monthly_orders) / tier1_rows | 382.0644 | Demand Growth Lead | More orders per restaurant can increase overall order volume even without expanding the catalog. |
| Mid-tier restaurant listings | tier_Mid | 582 | Mid-tier Category Manager | Adding suitable Mid-tier restaurants can increase catalog availability and contribute to order growth. |

## Guardrail Metrics

| Metric | Formula | Current value | Owner | Business risk |
|---|---|---:|---|---|
| Average customer rating | mean(rating) | 4.0872 | Customer Experience Lead | Expanding the restaurant catalog too quickly may affect service quality and customer satisfaction. |
| Chain restaurant share | chain_restaurants / tier1_rows | 245 / 1257 = 19.49% | Restaurant Partnerships Lead | Too much dependence on chain restaurants may limit opportunities for independent restaurants. |
| Blank-rating share | blank_rating / rows_after_dedupe | 109 / 1620 = 6.73% | Catalog Data Quality Lead | Rapid onboarding without proper data checks may increase missing ratings and reduce the reliability of the analysis. |

The blank-rating share is calculated using all de-duplicated records before filling the missing ratings.

## Type of Analysis

The KPI tree uses descriptive analytics to explain the current performance of the synthetic restaurant dataset.

Part C moves towards prescriptive analytics by using the calculated results to recommend cuisines for further catalog investment.

## Data Source

outputs/part_a_results.txt
