# AI Verification Log

## Objective

Verify the accuracy of the guided AI response against
the independently calculated project results.

## 1. Claim Verification

| No. | AI Claim | Verification Source and Value | Verdict |
|---|---|---|---|
| 1 | The cleaned dataset contains 1257 restaurant listings. | outputs/part_a_results.txt: tier1_rows = 1257 | supported |
| 2 | Biryani ranks first with a score of 0.8050. | outputs/part_c_results.txt: pick_1 = Biryani; pick_1_score = 0.8050 | supported |
| 3 | South Indian ranks second with a score of 0.3730. | outputs/part_c_results.txt: pick_2 = South Indian; pick_2_score = 0.3730 | supported |
| 4 | Mughlai ranks third with a score of 0.2326. | outputs/part_c_results.txt: pick_3 = Mughlai; pick_3_score = 0.2326 | supported |
| 5 | Biryani is the only stable cuisine across all four weighting scenarios. | outputs/part_c_results.txt: stable_in_all_four = Biryani; count_stable_in_all_four = 1 | supported |
| 6 | Biryani receives 590.3534 mean orders per restaurant. | outputs/part_b_results.txt: top_cuisine_mean_orders = 590.3534 | supported |
| 7 | Mughlai leads fourth-ranked Desserts by 0.0263 points. | outputs/part_c_scores.csv: 0.2326 - 0.2063 = 0.0263 | supported |
| 8 | The Pizza versus Mughlai test fails to reject H0. | outputs/part_b_results.txt: test2_p_one_tail = 0.4979; test2_reject_h0 = no | supported |
| 9 | South Indian appears in the top three in two of the four scenarios. | outputs/part_c_results.txt: Base and Demand rankings include South Indian. | supported |
| 10 | South Indian's larger restaurant count causes it to drop out under Quality and Headroom. | outputs/part_c_results.txt confirms the ranking changes, but changes in multiple scoring weights prevent isolation of restaurant count as the sole explanation. | unsupported |

## 2. Defects Identified

### Defect 1: Unsupported baseline recommendations

The baseline assistant recommended Korean, Mexican and
Vietnamese cuisines. None of these cuisines appears in
the 12-cuisine project dataset.

These recommendations are therefore unsupported for
this particular synthetic business analysis.

### Defect 2: External data unavailable for verification

The baseline assistant cited growth indices such as
17x for Korean and 6x for Vietnamese cuisine.

These figures cannot be verified using the committed
project outputs. This does not establish that the
external figures are false, but they cannot be used as
evidence for this project's decision.

### Defect 3: Over-attribution in the guided response

The guided assistant attributed South Indian's loss of
ranking under alternative scenarios to its existing
restaurant count.

However, multiple weights change across the scenarios,
so the restaurant count alone cannot be identified as
the sole explanation for the ranking change.

## 3. Baseline versus Guided Comparison

The baseline response relied on external information and
recommended cuisines outside the scope of our dataset.

The grounding pack improved the relevance, numerical
accuracy and traceability of the guided recommendations.

However, grounding did not eliminate the need for human
verification, particularly when interpreting why rankings
change across different scenarios.

## 4. Human Accountability

The AI assistant operates as a Level 2 Co-pilot.

The analyst remains responsible for validating all claims,
checking source files and communicating uncertainty.

Final catalog investment decisions remain with the
category lead.
