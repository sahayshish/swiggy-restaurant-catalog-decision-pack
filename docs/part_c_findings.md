# Part C: Catalog Investment Recommendation

## 1. Recommended Cuisines

Based on the prescribed investment scoring model,
the following three cuisines are recommended for
additional catalog investment.

| Cuisine | Mean Orders | Mean Rating | Restaurants | Investment Score |
|---|---:|---:|---:|---:|
| Biryani | 590.3534 | 4.1004 | 116 | 0.8050 |
| South Indian | 442.5410 | 4.1838 | 122 | 0.3730 |
| Mughlai | 332.2267 | 4.2032 | 75 | 0.2326 |

These recommendations balance demand per restaurant,
customer ratings and existing restaurant availability.

## 2. Sensitivity Analysis and Stability

Biryani is the only cuisine that appears in the top three
across all four weighting scenarios. Therefore, it is the
most stable recommendation under the tested assumptions.

South Indian remains in the top three under the base and
demand scenarios, while Mughlai remains in the top three
under the base and headroom scenarios.

Both South Indian and Mughlai should be treated as
conditional recommendations. Additional catalog expansion
should begin with limited pilots before wider implementation.

## 3. Gap Between Third and Fourth Rank

Mughlai has an investment score of 0.2326, while
fourth-ranked Desserts has a score of 0.2063.

Score difference = 0.2326 - 0.2063 = 0.0263.

This small difference indicates that changes in business
priorities could alter the third-ranked recommendation.

## 4. Caveats and Limitations

The relationship between cuisine characteristics and order
volumes does not establish causation. Higher investment
scores do not guarantee that adding more restaurants
will increase overall orders.

The dataset is synthetic and represents only a single
monthly snapshot. It does not capture historical trends,
seasonality or the incremental profitability of adding
new restaurant listings.

## Data Sources

- outputs/part_b_cuisine_table.csv
- outputs/part_c_scores.csv
- outputs/part_c_results.txt
