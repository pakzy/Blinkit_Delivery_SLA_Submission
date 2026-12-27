# Part C findings

## Model review
The candidate predictors are items, distance_km, evening_peak, fruits_veg and riders_per_open_order. Rider ratio versus evening correlation is -0.9607; items versus distance is -0.0158. The rider/peak absolute correlation exceeds 0.70. Multicollinearity inflates standard errors, makes individual coefficients unstable and can give misleading signs or significance.

The full model has R-squared 0.6792, evening coefficient 2.7852 and rider coefficient 0.2662. The positive rider sign must not be interpreted as evidence that adding riders slows delivery: the ratio follows demand, duplicates the peak signal and was not randomised. Drop riders from the final model for the specified direct-lever/overlap reason. The final model uses 8734 orders, R-squared 0.6790, with ordered coefficients and p-values in outputs/part_c_regression.csv. The small R-squared change does not identify a causal effect.

Final adjusted associations are 0.3472 extra minutes per item, 2.0674 per km, 2.5454 for evening and 1.5656 for Fruits & Vegetables, other included predictors held fixed. Each final p-value prints 0.0000 at four decimals, not an exactly zero probability.

## Three scenarios and operational priorities
| Modelled minutes rank | Scenario | Calculation at full coefficient precision | Hypothetical total minutes saved |
|---|---|---|---|
| 1 | shorter_radius_0_5km | distance coefficient × 0.5 × 8734 | 9028.5037 |
| 2 | evening_peak_capacity | evening coefficient × 2757 evening orders | 7017.7456 |
| 3 | fruits_veg_picking | category coefficient × 1891 category orders | 2960.5123 |

Operational priority 1 is an evening-capacity pilot in Andheri and Koramangala, whose evening on-time rates are 8.2627% and 30.5785%. Priority 2 is a shorter-route/radius pilot, associated with 2.0674 minutes per km, including investigation of Whitefield lunch (51.4986% on time); its specific cause remains unknown. Priority 3 is Fruits & Vegetables picking, the weakest category at 62.8239% on time. Capacity precedes the largest numerical scenario because it targets the most acute existing promise failure without first removing distant customers from coverage.

These are scenario proxies, not staffing quantities or measured benefits. The evening scenario assumes removing the whole adjusted evening premium; picking assumes removing the whole category premium. A 0.5-km cut for every order is the brief's arithmetic, not a feasible routing plan for every short order. Do not add overlapping scenario totals or convert saved minutes into guaranteed on-time percentages. Check coverage, demand displacement, service quality and cost in pilots.

## Residual check
Residual = observed delivery minutes - the row-wise model prediction. Clusters with mean residual > 0.5 minutes: Andheri. The largest is Andheri at 0.9345 minutes, from outputs/part_c_residual_by_cluster.csv. Positive residuals suggest unexplained local delay, not a proven mechanism; cause unknown. Cluster averages also hide time-specific residual variation.

## Randomised A/B test for priority 1
Randomise comparable store-evening shifts within the targeted clusters to usual capacity (control) or a pre-specified extra-capacity dispatch plan (treatment). Keep rider pools separate where possible; if spillover cannot be controlled, randomise the whole shared-pool store group instead. Balance days of week and measure all eligible orders, including missing-outcome share. Primary metric: <= 10-minute on-time rate. H0: treatment on-time rate <= control; H1: treatment > control; one-sided alpha = 0.05. Pre-specify duration, sample-size requirement and analysis at the randomisation unit, with no early peeking. Monitor strict on-time, median time, coverage and missing outcomes. The observational regression motivates this trial; it does not prove the trial will succeed.
