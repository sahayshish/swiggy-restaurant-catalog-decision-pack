import sys
sys.path.insert(0, ".")

from pathlib import Path
from helpers import load_csv, drop_exact_duplicates, count_distinct, fmt


def standardise_city(value):
    value = value.strip().lower()

    synonyms = {
        "bangalore": "Bengaluru",
        "new delhi": "Delhi",
        "bombay": "Mumbai",
        "calcutta": "Kolkata",
        "madras": "Chennai"
    }

    return synonyms.get(value, value.title())


def standardise_cuisine(value):
    value = value.strip().lower().replace("-", " ")

    if value == "fastfood":
        value = "fast food"

    return value.title()


def standardise_chain(value):
    value = value.strip().lower()
    return 1 if value in ["yes", "y"] else 0


def classify_price_tier(price):
    if price < 300:
        return "Budget"
    elif price < 600:
        return "Mid"
    elif price < 1000:
        return "Premium"
    else:
        return "Luxe"


def clean_data():

    # Load raw data
    df = load_csv("data/restaurants_raw.csv")

    results = {}

    # Rule 1: Remove duplicates
    results["raw_rows"] = len(df)

    df = drop_exact_duplicates(df).copy()

    results["duplicate_rows"] = results["raw_rows"] - len(df)
    results["rows_after_dedupe"] = len(df)

    # Rule 2: Count data defects
    results["blank_rating"] = int(df["rating"].isna().sum())
    results["impossible_rating"] = int((df["rating"] > 5).sum())
    results["impossible_price"] = int((df["price_for_two"] > 3000).sum())
    results["negative_orders"] = int((df["monthly_orders"] < 0).sum())

    results["distinct_city_spellings_before"] = count_distinct(df["city"])
    results["distinct_cuisine_spellings_before"] = count_distinct(df["cuisine"])

    # Additional audit counts for the data dictionary
    audit = {
        "city_noncanonical_rows": int(
            (df["city"] != df["city"].map(standardise_city)).sum()
        ),
        "cuisine_noncanonical_rows": int(
            (df["cuisine"] != df["cuisine"].map(standardise_cuisine)).sum()
        ),
        "is_chain_noncanonical_rows": int(
            (~df["is_chain"].isin(["Yes", "No"])).sum()
        )
    }

    # Rule 3: Standardise text
    df["city"] = df["city"].map(standardise_city)
    df["cuisine"] = df["cuisine"].map(standardise_cuisine)
    df["is_chain"] = df["is_chain"].map(standardise_chain)

    results["distinct_city_after"] = count_distinct(df["city"])
    results["distinct_cuisine_after"] = count_distinct(df["cuisine"])

    # Rule 4: Calculate medians before replacement
    results["median_valid_rating"] = float(
        df.loc[df["rating"] <= 5, "rating"].median()
    )

    results["median_valid_price"] = float(
        df.loc[df["price_for_two"] <= 3000, "price_for_two"].median()
    )

    results["median_valid_orders"] = float(
        df.loc[df["monthly_orders"] >= 0, "monthly_orders"].median()
    )

    # Correct impossible values
    df.loc[df["rating"] > 5, "rating"] = results["median_valid_rating"]

    df.loc[df["price_for_two"] > 3000, "price_for_two"] = results["median_valid_price"]

    df.loc[df["monthly_orders"] < 0, "monthly_orders"] = results["median_valid_orders"]

    # Rule 5: Fill missing ratings
    results["mean_rating_observed"] = float(df["rating"].mean())

    df["rating"] = df["rating"].fillna(
        results["mean_rating_observed"]
    )

    # Rule 6: Filter Tier-1 cities
    tier1_cities = [
        "Mumbai", "Delhi", "Bengaluru", "Hyderabad",
        "Chennai", "Kolkata", "Pune", "Ahmedabad"
    ]

    df = df[df["city"].isin(tier1_cities)].copy()

    results["tier1_rows"] = len(df)

    results["tier2_rows_excluded"] = (
        results["rows_after_dedupe"] - len(df)
    )

    results["chain_restaurants"] = int(df["is_chain"].sum())

    # Rule 7: Create price tiers
    df["price_tier"] = df["price_for_two"].map(
        classify_price_tier
    )

    for tier in ["Budget", "Mid", "Premium", "Luxe"]:
        results[f"tier_{tier}"] = int(
            (df["price_tier"] == tier).sum()
        )

    # Calculate final business KPIs
    results["total_monthly_orders"] = int(
        df["monthly_orders"].sum()
    )

    results["mean_monthly_orders"] = float(
        df["monthly_orders"].mean()
    )

    results["mean_rating_clean"] = float(
        df["rating"].mean()
    )

    return df, results, audit


def write_results(path, results):
    with open(path, "w") as file:
        for key, value in results.items():
            file.write(f"{key} = {fmt(value)}\n")


if __name__ == "__main__":

    Path("outputs").mkdir(exist_ok=True)

    # Generate dataset fingerprint
    raw = load_csv("data/restaurants_raw.csv")

    fingerprint = (
        f"restaurants_raw.csv rows = {len(raw)}\n"
        f"sum of monthly_orders = {int(raw['monthly_orders'].sum())}\n"
        f"sum of price_for_two = {int(raw['price_for_two'].sum())}\n"
    )

    Path("outputs/fingerprint.txt").write_text(fingerprint)

    # Run data cleaning
    df, results, audit = clean_data()

    # Save calculated results
    write_results("outputs/part_a_results.txt", results)

    # Save supplementary data-quality counts
    write_results("outputs/part_a_audit.txt", audit)

    # Display results
    print(Path("outputs/part_a_results.txt").read_text())
