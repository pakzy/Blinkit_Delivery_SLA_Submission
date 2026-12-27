# KPI tree

North Star: on-time delivery rate = 100 × orders with delivery_min <= 10 / clean orders = 77.9025%. Owner: Regional Operations Director. This is the promise being diagnosed, with 8734 observed outcomes.

## Influencing metrics
| Metric and formula | Actual value and source | Owning role | Operational connection |
|---|---|---|---|
| Evening on-time rate = 100 × evening on_time sum / evening orders | 54.2256%, outputs/part_b_band_table.csv | Rider Capacity Manager | Improving evening dispatch and queue management could improve the largest weak time band; test before claiming causation. |
| Fruits & Vegetables on-time rate = 100 × category on_time sum / category orders | 62.8239%, outputs/part_b_category_table.csv | Picking Operations Manager | A picking-layout or staffing pilot can target this weak category. |
| Mean delivery time = total observed delivery minutes / clean orders | 8.7362 minutes, outputs/part_a_results.txt | Delivery Operations Manager | Reducing time across orders can move orders across the ten-minute threshold. |

## Guardrails
| Metric and formula | Actual value | Owning role | How optimising the North Star can damage this |
|---|---|---|---|
| Strict on-time rate = 100 × orders below 10 minutes / clean orders | 65.0905%, outputs/part_a_results.txt | Service Quality Manager | Moving deliveries only to exactly ten minutes can raise the headline without improving this stricter measure. |
| Median delivery time = middle delivery time among clean orders | 9.0000 minutes, outputs/part_a_results.txt | Customer Experience Manager | Focusing only on borderline late orders could make typical customers wait longer. |
| Missing outcome share = 100 × blank delivery records / deduplicated records | 2.9556%, using 266 / 9000 from outputs/part_a_results.txt | Data Quality Manager | Dropping or failing to record difficult deliveries can make the reported SLA look better while this share worsens. |

Part B is descriptive: it locates weak groups and compares observed means. Part C is predictive: it fits delivery minutes conditional on observed predictors and checks residuals. Choosing pilots is prescriptive, but Part C adds adjusted associations and scenario sizing, not causal proof.
