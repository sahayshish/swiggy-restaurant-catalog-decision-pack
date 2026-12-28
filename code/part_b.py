import sys
sys.path.insert(0, ".")

import pandas as pd
from pathlib import Path
from helpers import welch_test
from part_a import clean_data, write_results


def cuisine_table(df):

    grouped = df.groupby("cuisine")

    table = pd.DataFrame({
        "restaurants": grouped["restaurant_id"].count(),
        "total_orders": grouped["monthly_orders"].sum(),
        "mean_orders": grouped["monthly_orders"].mean(),
        "mean_rating": grouped["rating"].mean()
    })

    return table.sort_values(
        by="total_orders",
        ascending=False
    )


def diagnose(df):

    results = {}

    # Cuisine-wise analysis
    cuisines = cuisine_table(df)

    # Price-tier analysis
    grouped_tier = df.groupby("price_tier")

    tiers = pd.DataFrame({
        "restaurants": grouped_tier["restaurant_id"].count(),
        "total_orders": grouped_tier["monthly_orders"].sum(),
        "mean_orders": grouped_tier["monthly_orders"].mean()
    })

    tiers = tiers.sort_values(
        by="mean_orders",
        ascending=False
    )

    # Cuisine-price combination analysis
    df = df.copy()

    df["cell"] = df["cuisine"] + " | " + df["price_tier"]

    grouped_cell = df.groupby("cell")

    cells = pd.DataFrame({
        "restaurants": grouped_cell["restaurant_id"].count(),
        "mean_orders": grouped_cell["monthly_orders"].mean()
    })

    cells = cells[cells["restaurants"] >= 10]

    cells = cells.sort_values(
        by="mean_orders",
        ascending=False
    )

    # Identify leading cuisines
    mean_leaders = cuisines.sort_values(
        by="mean_orders",
        ascending=False
    )

    results["top_cuisine_by_total_orders"] = cuisines.index[0]

    results["top_cuisine_total_orders"] = int(
        cuisines.iloc[0]["total_orders"]
    )

    results["top_cuisine_by_mean_orders"] = mean_leaders.index[0]

    results["top_cuisine_mean_orders"] = float(
        mean_leaders.iloc[0]["mean_orders"]
    )

    results["top_price_tier_by_mean_orders"] = tiers.index[0]

    for tier in ["Budget", "Mid", "Premium", "Luxe"]:
        results[f"mean_orders_{tier}"] = float(
            tiers.loc[tier, "mean_orders"]
        )

    results["cells_with_10_or_more"] = len(cells)
    results["best_cell"] = cells.index[0]

    results["best_cell_mean_orders"] = float(
        cells.iloc[0]["mean_orders"]
    )

    # Hypothesis Test 1: Premium vs Mid
    premium = df.loc[
        df["price_tier"] == "Premium", "monthly_orders"
    ]

    mid = df.loc[
        df["price_tier"] == "Mid", "monthly_orders"
    ]

    mean_a, mean_b, t, dof, p = welch_test(premium, mid)

    results["test1_mean_a"] = float(mean_a)
    results["test1_mean_b"] = float(mean_b)
    results["test1_t"] = float(t)
    results["test1_df"] = float(dof)
    results["test1_p_one_tail"] = float(p)
    results["test1_reject_h0"] = bool(p < 0.05)

    # Hypothesis Test 2: Pizza vs Mughlai
    pizza = df.loc[
        df["cuisine"] == "Pizza", "monthly_orders"
    ]

    mughlai = df.loc[
        df["cuisine"] == "Mughlai", "monthly_orders"
    ]

    mean_a, mean_b, t, dof, p = welch_test(pizza, mughlai)

    results["test2_mean_a"] = float(mean_a)
    results["test2_mean_b"] = float(mean_b)
    results["test2_t"] = float(t)
    results["test2_df"] = float(dof)
    results["test2_p_one_tail"] = float(p)
    results["test2_reject_h0"] = bool(p < 0.05)

    return cuisines, tiers, cells, results


if __name__ == "__main__":

    Path("outputs").mkdir(exist_ok=True)

    # Reuse cleaned data from Part A
    df, _, _ = clean_data()

    # Perform Part B analysis
    cuisines, tiers, cells, results = diagnose(df)

    # Save cuisine table
    cuisines.to_csv(
        "outputs/part_b_cuisine_table.csv",
        index_label="cuisine",
        float_format="%.4f"
    )

    # Save price-tier table
    tiers.to_csv(
        "outputs/part_b_tier_table.csv",
        index_label="price_tier",
        float_format="%.4f"
    )

    # Save cuisine-price combination table
    cells.to_csv(
        "outputs/part_b_cell_table.csv",
        index_label="cell",
        float_format="%.4f"
    )

    # Save all calculated results
    write_results(
        "outputs/part_b_results.txt",
        results
    )

    print(Path("outputs/part_b_results.txt").read_text())
