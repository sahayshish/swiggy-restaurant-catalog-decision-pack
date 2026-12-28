import sys
sys.path.insert(0, ".")

import pandas as pd
from pathlib import Path
from part_a import clean_data, write_results
from part_b import cuisine_table


def score_cuisines(cuisines):

    # Calculate z-scores
    z = pd.DataFrame(index=cuisines.index)

    for column in ["mean_orders", "mean_rating", "restaurants"]:

        z["z_" + column] = (
            cuisines[column] - cuisines[column].mean()
        ) / cuisines[column].std()

    # Function to calculate and rank weighted scores
    def ranking(weights):

        score = (
            weights[0] * z["z_mean_orders"]
            + weights[1] * z["z_mean_rating"]
            + weights[2] * z["z_restaurants"]
        )

        return z.assign(score=score).sort_values(
            by="score",
            ascending=False
        )

    # Calculate base ranking
    base = ranking((0.50, 0.30, -0.20))

    # Alternative weighting scenarios
    alternatives = {
        "demand": ranking((0.70, 0.20, -0.10)),
        "quality": ranking((0.30, 0.50, -0.20)),
        "headroom": ranking((0.40, 0.20, -0.40))
    }

    # Identify base recommendations
    picks = list(base.index[:3])

    results = {}

    results["pick_1"] = picks[0]
    results["pick_2"] = picks[1]
    results["pick_3"] = picks[2]

    results["pick_1_score"] = float(
        base.loc[picks[0], "score"]
    )

    results["pick_2_score"] = float(
        base.loc[picks[1], "score"]
    )

    results["pick_3_score"] = float(
        base.loc[picks[2], "score"]
    )

    # Store top three cuisines for each alternative
    for name, table in alternatives.items():

        results[f"top3_{name}"] = "; ".join(
            table.index[:3]
        )

    # Identify stable recommendations
    stable = [
        cuisine for cuisine in picks
        if all(
            cuisine in table.index[:3]
            for table in alternatives.values()
        )
    ]

    results["stable_in_all_four"] = (
        "; ".join(stable) if stable else "none"
    )

    results["count_stable_in_all_four"] = len(stable)

    return base, results


if __name__ == "__main__":

    Path("outputs").mkdir(exist_ok=True)

    # Reuse Part A cleaned dataset
    df, _, _ = clean_data()

    # Reuse Part B full-precision cuisine table
    cuisines = cuisine_table(df)

    # Perform Part C analysis
    scores, results = score_cuisines(cuisines)

    # Save the complete investment score table
    scores.to_csv(
        "outputs/part_c_scores.csv",
        index_label="cuisine",
        float_format="%.4f"
    )

    # Save investment and sensitivity results
    write_results(
        "outputs/part_c_results.txt",
        results
    )

    # Display results
    print(Path("outputs/part_c_results.txt").read_text())
