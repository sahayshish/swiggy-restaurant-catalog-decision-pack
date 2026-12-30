# Swiggy Restaurant Data Dictionary

| Table | Column | Meaning | Unit or Allowed Values | Owning Team | Data-Quality Risk |
|---|---|---|---|---|---|
| restaurants_raw | restaurant_id | Unique ID assigned to each restaurant listing | Integer | Catalog Operations | 45 exact duplicate rows were removed to prevent double-counting restaurants and orders. |
| restaurants_raw | restaurant_name | Name of the restaurant displayed to customers | Text | Restaurant Onboarding | Different restaurants may have similar names, so names cannot reliably identify individual listings. |
| restaurants_raw | city | City in which the restaurant operates | Text; 12 canonical cities | Catalog Operations | 91 records have inconsistent city names. The 24 different spellings were standardised into 12 cities. |
| restaurants_raw | cuisine | Main cuisine offered by the restaurant | Text; 12 canonical cuisines | Category Management | 84 records have inconsistent cuisine names. The 21 different spellings were standardised into 12 cuisines. |
| restaurants_raw | price_for_two | Typical cost of a meal for two people | INR; valid under the cleaning rule up to 3000 | Pricing Operations | 13 prices exceed INR 3000. Incorrect prices can place restaurants in the wrong price tier. |
| restaurants_raw | rating | Average rating given by customers | Decimal; 0 to 5 | Customer Experience | 109 ratings are missing and 14 exceed the maximum valid rating of 5. These issues can affect average rating calculations. |
| restaurants_raw | rating_count | Total number of customer ratings received | Non-negative integer | Reviews Operations | A restaurant with very few ratings may have a less reliable average rating. |
| restaurants_raw | monthly_orders | Total orders received by a restaurant in one month | Non-negative integer | Order Analytics | 13 records contain negative order counts, which can lead to incorrect order-volume calculations. |
| restaurants_raw | is_chain | Indicates whether a restaurant belongs to a chain | Yes or No; cleaned to 1 or 0 | Restaurant Partnerships | 89 records contain inconsistent formats such as yes, Y, no and N, which can affect chain restaurant classification. |

## Data Sources

- outputs/part_a_results.txt
- outputs/part_a_audit.txt

Except for the duplicate count, all data-quality issues were counted after removing duplicates and before correcting the data.
