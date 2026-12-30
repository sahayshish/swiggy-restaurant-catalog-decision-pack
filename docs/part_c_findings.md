# Part C: Catalog Investment Recommendation

## 1. Recommended Cuisines

Based on the investment scoring model, Biryani, South Indian and Mughlai emerge as the three leading cuisines for further catalog expansion.

| Cuisine      | Mean Orders | Mean Rating | Restaurants | Investment Score |
| ------------ | ----------: | ----------: | ----------: | ---------------: |
| Biryani      |    590.3534 |      4.1004 |         116 |           0.8050 |
| South Indian |    442.5410 |      4.1838 |         122 |           0.3730 |
| Mughlai      |    332.2267 |      4.2032 |          75 |           0.2326 |

Biryani has the strongest average demand per restaurant. South Indian offers a combination of relatively strong demand and good customer ratings, while Mughlai has the highest customer rating and the fewest existing restaurants among the three recommended cuisines.

The scoring model considers these factors together rather than relying only on total order volume.

## 2. Sensitivity Analysis and Stability

Biryani stands out because it remains among the top three cuisines across all four weighting scenarios. This makes it the most reliable recommendation under the tested assumptions.

South Indian appears in the top three under the base and demand scenarios. Mughlai appears in the top three under the base and headroom scenarios.

Since these two recommendations depend on the importance assigned to different business factors, they should be treated as conditional. Limited pilots can help evaluate their potential before expanding the catalog further.

## 3. Gap Between Third and Fourth Rank

Mughlai has an investment score of 0.2326, followed by Desserts at 0.2063.

Score difference = 0.2326 - 0.2063 = 0.0263.

The small gap shows that the third recommendation is sensitive to changes in business priorities. Desserts could become a stronger candidate under a different weighting scenario.

## 4. Caveats and Limitations

A higher investment score does not guarantee that adding more restaurants will generate additional orders. The analysis identifies relationships between business metrics but does not establish causation.

The dataset is synthetic and covers only one month. It does not account for seasonal demand, historical trends or the profitability of adding new restaurant listings.

These limitations should be considered before implementing any recommendation in a real business environment.

## Data Sources

- outputs/part_b_cuisine_table.csv
- outputs/part_c_scores.csv
- outputs/part_c_results.txt
