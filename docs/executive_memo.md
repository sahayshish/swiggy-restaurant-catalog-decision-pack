# Executive Memo

**To:** Category Lead, Swiggy

**Subject:** Tier-1 Cuisine Catalog Investment Priorities

## Problem

The category team needs to identify which cuisines deserve
additional restaurant listings. Total order volume alone
may favour cuisines that already have a large catalog.

## Challenge

The synthetic restaurant dataset contained 45 duplicate
records and 109 missing ratings after de-duplication.
After cleaning, the analysis covered 1257 Tier-1 restaurant
listings generating 480255 monthly orders.

Mid-tier restaurants averaged 433.1409 monthly orders,
compared with 325.3695 for Premium restaurants.
However, the relationship does not establish causation
(cause unknown).

## Resolution

Biryani should receive first priority with an investment
score of 0.8050 and average monthly orders of 590.3534
per restaurant. It is the only cuisine that remains in
the top three across all four weighting scenarios.

South Indian (0.3730) and Mughlai (0.2326) should be
treated as conditional recommendations and evaluated
through limited pilots.

Mughlai leads fourth-ranked Desserts by only
0.0263 points (0.2326 - 0.2063), so changes in
business priorities could alter the shortlist.

The synthetic dataset represents a single monthly
snapshot and cannot establish future incremental demand
or profitability.

The Category Lead, supported by the Restaurant Acquisition
Team, should finalise a monitored pilot plan by
15 January 2027, tracking orders per restaurant and
customer ratings before considering wider expansion.

## Sources

- outputs/part_a_results.txt
- outputs/part_b_results.txt
- outputs/part_c_results.txt
- outputs/part_c_scores.csv
