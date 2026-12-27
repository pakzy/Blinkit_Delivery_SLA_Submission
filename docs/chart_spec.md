# Chart specification

These are specifications with actual plotted values, not image files.

## 1. Where does the promise break most?
Use a horizontal comparison bar chart of the four worst cluster/time-band cells. This is a comparison question: a bar chart supports ranking and precise comparison. Y-axis: cell name (text); X-axis: on-time rate (%), fixed 0–100. Start bars at zero because their lengths encode the value; a cropped baseline can make the lie factor greater than 1 and exaggerate the difference. Use one dark blue hue for all bars and direct labels; do not imply an ordered scale through unrelated hues. Mark the top three with text, not colour alone. Values from outputs/part_b_cell_table.csv:

| cell | orders | on_time_pct | mean_delivery_min |
| --- | --- | --- | --- |
| Andheri \| Evening | 472 | 8.2627 | 13.6377 |
| Koramangala \| Evening | 484 | 30.5785 | 11.8079 |
| Whitefield \| Lunch | 367 | 51.4986 | 10.4741 |
| Powai \| Evening | 466 | 70.1717 | 9.4871 |

## 2. Is the weakness shared across time bands?
Use a horizontal comparison bar chart with categorical Y-axis band in clock order Morning, Lunch, Afternoon, Evening; X-axis on-time rate (%), 0–100. The question compares bands rather than a continuous time series, so do not join these aggregate categories as if they were a trend. Use zero-based bars; truncating the scale would exaggerate relative differences (lie factor > 1). Keep one blue hue, explicit percentages and order labels. If highlighting Evening, use an outline and a label; colour-blind readers must not need hue alone. Values from outputs/part_b_band_table.csv (listed in the source's performance order; display in clock order):

| band | orders | on_time_pct | mean_delivery_min |
| --- | --- | --- | --- |
| Evening | 2757 | 54.2256 | 10.4918 |
| Lunch | 2272 | 84.6391 | 8.2606 |
| Morning | 1914 | 91.2226 | 7.7476 |
| Afternoon | 1791 | 91.5690 | 7.6935 |

## 3. Which clusters have unexplained delay after adjustment?
Use a diverging horizontal comparison bar chart: Y-axis cluster, X-axis mean observed-minus-predicted delivery time in minutes. Show a zero reference and symmetric limits based on the largest absolute residual; negative residuals must remain visible. A zero-centred axis is meaningful for signed residuals; cropping it would exaggerate positive or negative delay and produce a misleading lie factor. Use blue for nonpositive and orange for positive values, with signed direct labels and a +0.5-minute reference. Saturation may indicate ordered magnitude, but avoid a rainbow palette; add text for the flagged threshold so colour blindness does not hide the decision. These are cluster means, not a distribution or causal effects. Values from outputs/part_c_residual_by_cluster.csv:

| cluster | residual |
| --- | --- |
| Andheri | 0.9345 |
| Koramangala | 0.3145 |
| Whitefield | 0.1895 |
| Powai | -0.4657 |
| HSR Layout | -0.4916 |
| Thane | -0.4986 |

## Dashboard arrangement and filtering
Use tiled placement: cell ranking on top, band comparison and residual check below, so floating objects do not overlap on smaller screens. The band chart acts as a cross-filter for the cell ranking and residual chart: selecting Evening recomputes those summaries on Evening orders using the already fitted row-level predictions. Label residuals as selected-band mean errors from the fixed all-data model; do not imply refitting. The reader also gets a city filter (Mumbai, Bengaluru or both), with all three summaries recomputed from the same clean order subset. Keep the chosen filters, denominators and full-data model label visible. The value tables above are the unfiltered default. Clicking a cell can additionally filter a detail order table. Never filter precomputed averages without recomputing the numerator/denominator, and never change the <= 10-minute rule.
