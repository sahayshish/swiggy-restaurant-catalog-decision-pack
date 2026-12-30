# AI Verification Log

## Objective

The purpose of this verification is to check whether the AI-generated recommendations are supported by the results calculated in the project.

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
| 10 | South Indian's larger restaurant count causes it to drop out under Quality and Headroom. | outputs/part_c_results.txt confirms the ranking changes, but the analysis does not isolate the individual effect of restaurant count. | unsupported |

## 2. Defects Identified

### Defect 1: Recommendations outside the project scope

In the baseline experiment, the AI recommended Korean, Mexican and Vietnamese cuisines. However, none of these cuisines is included in the 12-cuisine synthetic dataset.

Without access to the project data, the AI provided general recommendations that did not address our specific business analysis.

### Defect 2: Unverified external information

The baseline response mentioned growth indices of 17x for Korean cuisine and 6x for Vietnamese cuisine.

These figures cannot be checked against our project outputs. They may be relevant to external market research, but they cannot be treated as verified evidence for this project.

### Defect 3: Unsupported explanation in the guided response

The guided response attributed South Indian's drop in ranking to its larger number of existing restaurants.

However, several scoring weights change across the alternative scenarios. While the change in ranking is correct, the analysis does not establish that restaurant count alone explains it.

## 3. Baseline versus Guided Comparison

The baseline experiment showed that an AI assistant without project-specific information can provide recommendations that fall outside the scope of the analysis.

Providing the grounding pack improved the relevance, accuracy and traceability of the recommendations.

However, the guided experiment also showed that even when the numerical results are correct, AI-generated explanations still need to be verified independently.

## 4. Human Accountability

The AI assistant operates as a Level 2 Co-pilot and supports the analyst rather than replacing human decision-making.

The analyst is responsible for checking the data, verifying AI-generated claims and explaining the limitations of the analysis.

The final decision on catalog investment remains with the category lead.
