import sys
sys.path.insert(0, ".")
import pandas as pd
from helpers import ols_report, fmt
from part_a import clean_orders


def analyse_model(df):
    candidates = ["items", "distance_km", "evening_peak", "fruits_veg", "riders_per_open_order"]
    correlations = df[candidates].corr()
    full, full_r2, full_n = ols_report(df[candidates], df["delivery_min"])
    predictors = ["items", "distance_km", "evening_peak", "fruits_veg"]
    final, r2, n = ols_report(df[predictors], df["delivery_min"])
    results = {"corr_riders_evening_peak": float(correlations.loc["riders_per_open_order", "evening_peak"]), "corr_items_distance": float(correlations.loc["items", "distance_km"]), "full_model_r2": float(full_r2), "full_model_coef_evening_peak": float(full.loc["evening_peak", "coef"]), "full_model_coef_riders": float(full.loc["riders_per_open_order", "coef"]), "model_n": int(n), "model_r2": float(r2)}
    for term in ["intercept"] + predictors:
        results["coef_" + term] = float(final.loc[term, "coef"])
        results["p_" + term] = float(final.loc[term, "p_value"])
    fixes = pd.DataFrame({"fix": ["evening_peak_capacity", "fruits_veg_picking", "shorter_radius_0_5km"], "minutes_saved": [final.loc["evening_peak", "coef"] * df["evening_peak"].sum(), final.loc["fruits_veg", "coef"] * df["fruits_veg"].sum(), final.loc["distance_km", "coef"] * 0.5 * n]})
    fixes = fixes.sort_values("minutes_saved", ascending=False).reset_index(drop=True)
    for i in range(3):
        results["fix_rank_" + str(i + 1)] = fixes.loc[i, "fix"]
        results["fix_rank_" + str(i + 1) + "_minutes_saved"] = float(fixes.loc[i, "minutes_saved"])

    def predict(row):
        value = final.loc["intercept", "coef"]
        for term in predictors:
            value = value + final.loc[term, "coef"] * row[term]
        return value

    df = df.copy()
    df["prediction"] = df.apply(predict, axis=1)
    df["residual"] = df["delivery_min"] - df["prediction"]
    residuals = df.groupby("cluster")["residual"].mean().reset_index()
    residuals = residuals.sort_values("residual", ascending=False).reset_index(drop=True)
    flagged = sorted(residuals.loc[residuals["residual"] > 0.5, "cluster"].tolist())
    results["clusters_flagged_residual_gt_0_5"] = "; ".join(flagged) if flagged else "none"
    results["top_residual_cluster"] = residuals.loc[0, "cluster"]
    results["top_residual_cluster_mean"] = float(residuals.loc[0, "residual"])
    return final, residuals, results


if __name__ == "__main__":
    raw, df, a = clean_orders()
    table, residuals, results = analyse_model(df)
    table.index.name = "term"
    table.reset_index().to_csv("outputs/part_c_regression.csv", index=False, float_format="%.4f")
    residuals.to_csv("outputs/part_c_residual_by_cluster.csv", index=False, float_format="%.4f")
    with open("outputs/part_c_results.txt", "w") as f:
        for key, value in results.items():
            f.write(key + " = " + fmt(value) + "\n")
    print("Part C complete")
