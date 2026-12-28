# Swiggy Decision Dashboard - Chart Specification

## Chart 1: Total Monthly Orders by Cuisine

**Business question:** Which cuisines generate the highest
total monthly order volume?

**Chart type:** Horizontal bar chart.

**Visualisation rule:** Comparison of categorical values.

**X-axis:** Total monthly orders, measured in orders.

**Y-axis:** Cuisine names, sorted by total orders descending.

**Baseline:** Zero. A truncated baseline could exaggerate
differences in bar lengths. A lie factor above 1 indicates exaggeration.

**Colour:** Use a consistent blue hue, with orange highlighting
the selected cuisine. Use a colour-blind-friendly palette
and avoid rainbow colours.

### Underlying Data

| Cuisine | Total Monthly Orders |
|---|---:|
| North Indian | 97609 |
| Fast Food | 72194 |
| Biryani | 68481 |
| South Indian | 53990 |
| Chinese | 53622 |
| Pizza | 32215 |
| Mughlai | 24917 |
| Desserts | 21060 |
| Street Food | 20337 |
| Bakery | 16951 |
| Continental | 10464 |
| Healthy Bowls | 8415 |

Source: outputs/part_b_cuisine_table.csv

## Chart 2: Average Monthly Orders by Price Tier

**Business question:** Which price tier generates the highest
average monthly orders per restaurant?

**Chart type:** Vertical bar chart.

**Visualisation rule:** Comparison of categorical values.

**X-axis:** Price tiers.

**Y-axis:** Average monthly orders per restaurant,
measured in orders per restaurant per month.

**Baseline:** Zero, to avoid exaggerating differences
between price tiers.

**Colour:** Use a consistent blue hue for all bars and
orange to highlight the leading segment. Use a
colour-blind-friendly palette.

### Underlying Data

| Price Tier | Mean Monthly Orders |
|---|---:|
| Mid | 433.1409 |
| Budget | 361.4941 |
| Premium | 325.3695 |
| Luxe | 172.4222 |

Source: outputs/part_b_tier_table.csv

## Chart 3: Cuisine Investment Scores

**Business question:** Which cuisines should be prioritised
for additional catalog investment?

**Chart type:** Horizontal diverging bar chart.

**Visualisation rule:** Comparison and ranking of
positive and negative numerical scores.

**X-axis:** Investment score, a dimensionless value.

**Y-axis:** Cuisine names, sorted by investment score descending.

**Baseline:** Zero. Positive scores extend to the right
and negative scores extend to the left. Removing the
zero reference would distort the interpretation.

**Colour:** Use colour-blind-friendly blue for positive
scores and orange for negative scores. Highlight the
top three using labels or outlines. Stronger saturation
may represent greater score magnitude.

### Underlying Data

| Cuisine | Investment Score |
|---|---:|
| Biryani | 0.8050 |
| South Indian | 0.3730 |
| Mughlai | 0.2326 |
| Desserts | 0.2063 |
| Bakery | 0.1634 |
| North Indian | 0.0914 |
| Pizza | -0.1612 |
| Healthy Bowls | -0.2448 |
| Fast Food | -0.2628 |
| Street Food | -0.2928 |
| Chinese | -0.3842 |
| Continental | -0.5259 |

Source: outputs/part_c_scores.csv

## Dashboard Layout

Use a tiled dashboard layout with the cuisine order
volume chart and price-tier chart at the top and
the investment score chart below.

The cuisine order volume chart acts as a filter for
the other two charts. Selecting a cuisine recalculates
the price-tier averages for that cuisine and filters
the investment score chart to the selected cuisine.

Provide a cuisine dropdown filter with an All option
so the category lead can return to the complete view.

Investment scores must retain their original values
from the full-catalog scoring model rather than
recalculating z-scores on filtered subsets.
