import sys
sys.path.insert(0, ".")
import pandas as pd
from helpers import load_csv, drop_exact_duplicates, count_distinct, fmt


def cluster_name(value):
    names = {"andheri": "Andheri", "andheri w": "Andheri", "powai": "Powai", "thane": "Thane", "koramangala": "Koramangala", "kormangala": "Koramangala", "whitefield": "Whitefield", "white field": "Whitefield", "hsr": "HSR Layout", "hsr layout": "HSR Layout"}
    return names[value.strip().lower()]


def category_name(value):
    return value.strip().lower().replace("and", "&").title()


def get_hour(value):
    return int(value[11:13])


def get_band(hour):
    if hour <= 10:
        return "Morning"
    if hour <= 14:
        return "Lunch"
    if hour <= 18:
        return "Afternoon"
    return "Evening"


def clean_orders():
    raw = load_csv("data/orders_raw.csv")
    df = drop_exact_duplicates(raw).copy()
    results = {"raw_rows": len(raw), "duplicate_rows": len(raw) - len(df), "rows_after_dedupe": len(df), "blank_delivery_min": int(df["delivery_min"].isna().sum()), "impossible_delivery": int((df["delivery_min"] > 90).sum()), "impossible_distance": int((df["distance_km"] > 10).sum()), "distinct_cluster_spellings_before": count_distinct(df["cluster"]), "distinct_category_spellings_before": count_distinct(df["category"])}
    df["cluster"] = df["cluster"].map(cluster_name)
    df["category"] = df["category"].map(category_name)
    results["distinct_cluster_after"] = count_distinct(df["cluster"])
    results["distinct_category_after"] = count_distinct(df["category"])
    delivery_median = df.loc[df["delivery_min"] <= 90, "delivery_min"].median()
    distance_median = df.loc[df["distance_km"] <= 10, "distance_km"].median()
    results["median_valid_delivery"] = float(delivery_median)
    results["median_valid_distance"] = float(distance_median)
    df.loc[df["delivery_min"] > 90, "delivery_min"] = delivery_median
    df.loc[df["distance_km"] > 10, "distance_km"] = distance_median
    df = df.dropna(subset=["delivery_min"]).copy()
    df["order_date"] = pd.to_datetime(df["order_ts"]).dt.normalize()
    df["order_hour"] = df["order_ts"].map(get_hour)
    df["band"] = df["order_hour"].map(get_band)
    df["on_time"] = (df["delivery_min"] <= 10).astype(int)
    df["on_time_strict"] = (df["delivery_min"] < 10).astype(int)
    df["fruits_veg"] = (df["category"] == "Fruits & Vegetables").astype(int)
    df["evening_peak"] = (df["band"] == "Evening").astype(int)
    results["rows_clean"] = len(df)
    results["distinct_order_dates"] = count_distinct(df["order_date"])
    results["orders_mumbai"] = int((df["city"] == "Mumbai").sum())
    results["orders_bengaluru"] = int((df["city"] == "Bengaluru").sum())
    results["on_time_pct"] = float(df["on_time"].mean() * 100)
    results["on_time_pct_strict"] = float(df["on_time_strict"].mean() * 100)
    results["mean_delivery_min"] = float(df["delivery_min"].mean())
    results["median_delivery_min"] = float(df["delivery_min"].median())
    results["fruits_veg_orders"] = int(df["fruits_veg"].sum())
    results["evening_peak_orders"] = int(df["evening_peak"].sum())
    return raw, df, results


if __name__ == "__main__":
    raw, df, results = clean_orders()
    with open("outputs/fingerprint.txt", "w") as f:
        f.write("orders_raw.csv rows = " + str(len(raw)) + "\n")
        f.write("sum of items = " + str(int(raw["items"].sum())) + "\n")
        f.write("sum of store_id = " + str(int(raw["store_id"].sum())) + "\n")
    with open("outputs/part_a_results.txt", "w") as f:
        for key, value in results.items():
            f.write(key + " = " + fmt(value) + "\n")
    print("Part A complete")
