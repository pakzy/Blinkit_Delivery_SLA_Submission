# Grounding pack

## Numeric facts (computed, four-decimal reporting)
1. Clean observations: 8734; raw rows: 9060; exact duplicates: 60. Source: outputs/part_a_results.txt.
2. Blank delivery outcomes after deduplication: 266 / 9000 (2.9556%). Source: outputs/part_a_results.txt, division shown here.
3. Overall <= 10-minute on-time rate: 77.9025%; strict < 10 rate: 65.0905%; median: 9.0000 minutes. Source: outputs/part_a_results.txt.
4. Andheri | Evening: 8.2627% on time. Source: outputs/part_b_cell_table.csv.
5. Koramangala | Evening: 30.5785% on time. Source: outputs/part_b_cell_table.csv.
6. Whitefield | Lunch: 51.4986% on time. Source: outputs/part_b_cell_table.csv.
7. The three worst cells contain 1323 orders; fourth-lowest Powai | Evening: 70.1717%. Source: outputs/part_b_results.txt.
8. Lowest aggregate band Evening: 54.2256%; lowest category Fruits & Vegetables: 62.8239%; lowest cluster Andheri: 64.9351%. Source: outputs/part_b_results.txt.
9. Test 1 means outside/inside selected cells: 8.1374 / 12.0907 minutes; one-tail p prints 0.0000, reject at 0.05. Selection on the same sample makes this exploratory. Source: outputs/part_b_results.txt.
10. Thane versus Powai one-tail p: 0.2697; do not reject at 0.05, not proof of equality. Source: outputs/part_b_results.txt.
11. Rider ratio/evening correlation: -0.9607. Rider ratio is omitted from the final model because it follows demand and duplicates peak information. Source: outputs/part_c_results.txt.
12. Final model: n = 8734, R-squared = 0.6790, distance = 2.0674 minutes/km, evening premium = 2.5454 minutes, category premium = 1.5656 minutes. Source: outputs/part_c_results.txt.
13. Hypothetical full-precision scenario totals: radius cut 0.5 km on all model orders = 9028.5037 minutes; removing evening premium = 7017.7456; removing Fruits & Vegetables premium = 2960.5123. These overlap, are not additive and are not measured causal gains. Source: outputs/part_c_results.txt.
14. Only cluster with mean residual > 0.5 minutes: Andheri, 0.9345 minutes. Source: outputs/part_c_residual_by_cluster.csv.

## Decision guidelines
1. Start with an evening-capacity pilot in Andheri and Koramangala because their current failure is most acute; this is a reasoned pilot priority, not proven cause.
2. Test shorter routes/radius second while monitoring coverage; the larger model scenario is not a guaranteed rollout benefit.
3. Test Fruits & Vegetables picking third; category association alone does not prove picking is the mechanism.
4. Investigate Whitefield lunch and positive Andheri residuals with operations; cause unknown.
5. Use a pre-specified randomised store-evening capacity trial with usual operations as control, alpha 0.05, no early peeking, and primary <= 10-minute on-time rate; balance day of week and account for shared-pool spillovers.

## Guardrails
- No invented numbers, staffing, costs or forecasts; no external facts about actual Blinkit operations.
- Aggregate synthetic evidence only; no PII, addresses, phone numbers or customer-level disclosures.
- Association is not causation; selection bias, missing outcomes and omitted variables limit interpretation.
- Preserve the <= 10 rule and monitor strict rate, median, missing outcomes and coverage; do not sum overlapping scenarios.
