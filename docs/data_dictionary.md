# Swiggy Restaurant Data Dictionary

| Table | Column | Meaning | Unit or Allowed Values | Owning Team | Data-Quality Risk |
|---|---|---|---|---|---|
| restaurants_raw | restaurant_id | Unique restaurant listing identifier | Integer | Catalog Operations | 45 exact duplicate rows were removed. Duplicate records can inflate restaurant counts and orders. |
| restaurants_raw | restaurant_name | Display name of the restaurant | Text | Restaurant Onboarding | Similar restaurant names may exist, making names unreliable as unique identifiers. |
| restaurants_raw | city | City where the restaurant operates | Text; 12 canonical cities | Catalog Operations | 91 rows contain inconsistent city spellings. There were 24 distinct raw spellings representing 12 cities. |
| restaurants_raw | cuisine | Primary cuisine served | Text; 12 canonical cuisines | Category Management | 84 rows contain inconsistent cuisine spellings. There were 21 distinct raw spellings representing 12 cuisines. |
| restaurants_raw | price_for_two | Typical meal price for two people | INR; valid under the cleaning rule up to 3000 | Pricing Operations | 13 values exceed INR 3000, potentially causing incorrect price-tier classifications. |
| restaurants_raw | rating | Average customer rating | Decimal; 0 to 5 | Customer Experience | 109 missing ratings and 14 ratings above 5 can distort customer satisfaction metrics. |
| restaurants_raw | rating_count | Number of ratings received | Non-negative integer | Reviews Operations | Ratings based on fewer reviews may be less reliable than those based on many reviews. |
| restaurants_raw | monthly_orders | Number of orders received in one month | Non-negative integer | Order Analytics | 13 negative order counts can distort total and average order volumes. |
| restaurants_raw | is_chain | Whether the restaurant belongs to a chain | Yes or No; cleaned to 1 or 0 | Restaurant Partnerships | 89 records contain nonstandard values such as yes, Y, no or N. |

## Data Sources

- outputs/part_a_results.txt
- outputs/part_a_audit.txt

All defect counts, except the number of duplicates
removed, were calculated after de-duplication and
before applying corrections.
