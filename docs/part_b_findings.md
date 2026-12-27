# Part B findings

## (a) Three bottlenecks
There are 24 cluster/band cells with at least 150 orders. The lowest on-time cells are Andheri | Evening at 8.2627%, Koramangala | Evening at 30.5785%, and Whitefield | Lunch at 51.4986%. Together they contain 1323 orders. The fourth-lowest is Powai | Evening at 70.1717%; its gap above the third is 70.1717 - 51.4986 = 18.6731 percentage points. See outputs/part_b_cell_table.csv.

## (b) Aggregate checks
The weakest band is Evening (54.2256%), category is Fruits & Vegetables (62.8239%), and cluster is Andheri (64.9351%). Their tables are outputs/part_b_band_table.csv, outputs/part_b_category_table.csv and outputs/part_b_cluster_table.csv. A single cluster average hides concentration in its evening or lunch cell; band averages mix places with very different performance.

## (c) Boundary convention
The <= 10 definition gives 77.9025% on time, versus 65.0905% for < 10. The 12.8120-percentage-point difference is orders recorded at exactly ten minutes. We retain the specified <= 10 rule; reporting only the friendlier headline would hide sensitivity to rounding and the promise boundary.

## (d) Test 1
Group a is outside the three selected bottleneck cells; group b is inside them. H0: mean(a) >= mean(b). H1: mean(a) < mean(b). At alpha = 0.05, means are 8.1374 versus 12.0907 minutes; t = -52.8482, df = 1676.2445, one-tail p = 0.0000 (rounded, below 0.05), so reject H0. A Type I error means funding these cells on an apparent difference when the claimed population ordering is false. The cells were selected as the worst using the same data: this selection bias makes the test overstate independent evidence. Treat it as exploratory and validate on new periods.

## (e) Test 2
Group a is Thane and group b is Powai. H0: mean(Thane) >= mean(Powai); H1: mean(Thane) < mean(Powai), alpha = 0.05. Means are 8.2602 and 8.3104 minutes; t = -0.6139, df = 2882.7790, one-tail p = 0.2697. Do not reject H0. This is not proof of equality. A Type II error would miss a real Thane advantage, potentially overlooking an operating practice worth testing. See outputs/part_b_results.txt for both tests.

## (f) Where is not why
These comparisons show where late deliveries concentrate, not why. Correlation is not causation: traffic or store picking congestion could be a lurking variable associated with both time band and delivery time. The mechanism is cause unknown until a targeted experiment or stronger operational evidence supports it.
