import sys
sys.path.insert(0, ".")
from helpers import welch_test, fmt
from part_a import clean_orders


def summary_table(df, key):
    grouped = df.groupby(key)
    table = grouped["order_id"].count().to_frame("orders")
    table["on_time_pct"] = grouped["on_time"].mean() * 100
    table["mean_delivery_min"] = grouped["delivery_min"].mean()
    return table.reset_index().sort_values("on_time_pct").reset_index(drop=True)


def analyse_groups(df):
    df = df.copy()
    df["cell"] = df["cluster"] + " | " + df["band"]
    cells = summary_table(df, "cell")
    cells = cells[cells["orders"] >= 150].reset_index(drop=True)
    bands = summary_table(df, "band")
    categories = summary_table(df, "category")
    clusters = summary_table(df, "cluster")
    bottlenecks = cells["cell"].head(3).tolist()
    in_bottleneck = df["cell"].isin(bottlenecks)
    results = {"cells_with_150_or_more": len(cells)}
    for i in range(3):
        results["bottleneck_" + str(i + 1)] = cells.loc[i, "cell"]
        results["bottleneck_" + str(i + 1) + "_on_time_pct"] = float(cells.loc[i, "on_time_pct"])
    results["fourth_lowest_cell"] = cells.loc[3, "cell"]
    results["fourth_lowest_on_time_pct"] = float(cells.loc[3, "on_time_pct"])
    for key, table in [("band", bands), ("category", categories), ("cluster", clusters)]:
        results["lowest_" + key] = table.loc[0, key]
        results["lowest_" + key + "_on_time_pct"] = float(table.loc[0, "on_time_pct"])
    results["bottleneck_orders"] = int(in_bottleneck.sum())
    test1 = welch_test(df.loc[~in_bottleneck, "delivery_min"], df.loc[in_bottleneck, "delivery_min"])
    test2 = welch_test(df.loc[df["cluster"] == "Thane", "delivery_min"], df.loc[df["cluster"] == "Powai", "delivery_min"])
    for number, test in [(1, test1), (2, test2)]:
        for key, value in zip(["mean_a", "mean_b", "t", "df", "p_one_tail"], test):
            results["test" + str(number) + "_" + key] = float(value)
        results["test" + str(number) + "_reject_h0"] = bool(test[4] < 0.05)
    return cells, bands, categories, clusters, results


if __name__ == "__main__":
    raw, df, a = clean_orders()
    cells, bands, categories, clusters, results = analyse_groups(df)
    for name, table in [("cell", cells), ("band", bands), ("category", categories), ("cluster", clusters)]:
        table.to_csv("outputs/part_b_" + name + "_table.csv", index=False, float_format="%.4f")
    with open("outputs/part_b_results.txt", "w") as f:
        for key, value in results.items():
            f.write(key + " = " + fmt(value) + "\n")
    print("Part B complete")
