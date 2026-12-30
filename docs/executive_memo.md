# Executive Memo

**To:** Category Lead, Swiggy

**Subject:** Tier-1 Cuisine Catalog Investment Priorities

## Problem

The category team needs to identify which cuisines deserve additional restaurant listings. Relying only on total orders could favour cuisines that already have a large restaurant catalog, overlooking those with stronger demand per restaurant.

## Challenge

The synthetic dataset contained 45 duplicate records and 109 missing ratings after de-duplication. After cleaning, the analysis covered 1257 Tier-1 restaurant listings generating 480255 monthly orders.

Mid-tier restaurants receive an average of 433.1409 monthly orders per restaurant, compared with 325.3695 for Premium restaurants. Although the difference is statistically significant, it does not establish causation (cause unknown).

## Resolution

Biryani should be the first priority for catalog expansion. With an investment score of 0.8050 and average monthly orders of 590.3534 per restaurant, it is the only cuisine that remains in the top three across all four weighting scenarios.

South Indian (0.3730) and Mughlai (0.2326) should be considered for limited pilots rather than immediate large-scale expansion.

Mughlai leads fourth-ranked Desserts by just 0.0263 points (0.2326 - 0.2063), indicating that changes in business priorities could affect the final shortlist.

Since the analysis uses synthetic data covering a single month, it cannot predict additional demand or profitability.

**Next step:** The Category Lead, supported by the Restaurant Acquisition Team, should finalise a monitored pilot plan by 15 January 2027. Track orders per restaurant and customer ratings before deciding whether to expand further.

## Sources

- outputs/part_a_results.txt
- outputs/part_b_results.txt
- outputs/part_c_results.txt
- outputs/part_c_scores.csv
