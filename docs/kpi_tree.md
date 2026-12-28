# Swiggy KPI Tree

## North Star Metric

Monthly orders across Tier-1 restaurant listings.

**Current value:** 480255 monthly orders.

Formula:

Total monthly orders = Number of restaurant listings × Average monthly orders per restaurant

1257 × 382.0644 = 480254.9508 ≈ 480255

The difference is due to rounding.

**Owner:** Category Lead

## Influencing Metrics

| Metric | Formula or column | Current value | Owner | Business impact |
|---|---|---:|---|---|
| Restaurant listings | tier1_rows | 1257 | Restaurant Acquisition Lead | Adding suitable restaurants can increase total order volume. |
| Average monthly orders per restaurant | sum(monthly_orders) / tier1_rows | 382.0644 | Demand Growth Lead | Increasing orders per restaurant can increase total monthly orders. |
| Mid-tier restaurant listings | tier_Mid | 582 | Mid-tier Category Manager | Increasing suitable Mid-tier listings can change the catalog mix and contribute to overall order volume. |

## Guardrail Metrics

| Metric | Formula | Current value | Owner | Business risk |
|---|---|---:|---|---|
| Average customer rating | mean(rating) | 4.0872 | Customer Experience Lead | Aggressive restaurant expansion could reduce customer satisfaction. |
| Chain restaurant share | chain_restaurants / tier1_rows | 245 / 1257 = 19.49% | Restaurant Partnerships Lead | Excessive focus on chains could reduce opportunities for independent restaurants. |
| Blank-rating share | blank_rating / rows_after_dedupe | 109 / 1620 = 6.73% | Catalog Data Quality Lead | Rapid onboarding could increase missing ratings and reduce data reliability. |

The blank-rating share is measured across all
de-duplicated records before imputation.

## Type of Analysis

This KPI tree represents descriptive analytics because
it explains current business performance.

Part C adds prescriptive analytics by recommending
which cuisines should receive more catalog investment.

## Data Source

outputs/part_a_results.txt
