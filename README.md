# Blinkit Delivery SLA Diagnostic

This project analyses the assignment's synthetic Mumbai and Bengaluru orders. It is not a claim about Blinkit's actual operations. The audience is a regional operations director choosing three fixes.

## Reproduce
Verified with Python 3.13.18 in the existing free Colab runtime. Use Python 3.13 with the pinned package versions in requirements.txt. From the repository root, run these commands in order:

```text
pip install -r requirements.txt
python3 generate_data.py
python3 code/part_a.py
python3 code/part_b.py
python3 code/part_c.py
```

The data folder is generated locally and deliberately excluded from submission. Code, results, CSV tables and written answers are included. No notebook, screenshot or external link is needed to read the decision pack.

## Raw-data fingerprint

These lines are reproduced by Part A and saved in outputs/fingerprint.txt:

```text
orders_raw.csv rows = 9060
sum of items = 37016
sum of store_id = 59229
```

## File guide
- generate_data.py and helpers.py: supplied assignment files, unchanged.
- code/part_a.py: cleaning, derived fields and fingerprint.
- code/part_b.py: single-key grouped tables and the two Welch tests.
- code/part_c.py: supplied OLS helper, fix sizing and cluster residuals.
- outputs/: computed evidence. Run the three scripts to regenerate it.
- docs/: KPI tree, dictionary, findings, chart specification and executive memo.
- agent/: assistant specification, numeric grounding, genuine baseline/guided runs and claim verification.

## Cleaning rationale
1. Keep the first exact duplicate so the same order is not counted twice and row order is preserved.
2. Count blank values, impossible values and raw spellings after deduplication so quality counts describe unique records.
3. Standardise only the provided spelling variants so identical places/categories form the same group.
4. Compute both medians on deduplicated valid observations before any replacement; median replacement limits the influence of the documented typing errors.
5. Replace only delivery times above 90 minutes and distances above 10 km; do not silently alter valid observations.
6. Leave missing delivery times missing, then exclude those records from SLA and modelling calculations rather than inventing an outcome.
7. Use normalised dates, the four specified hour bands, and integer flags to make the comparisons reproducible.
8. Count exactly 10 minutes as on time, and report the strict below-10 alternative as a guardrail.

## Method and limits
The analysis uses basic functions, masks, map/apply, one-key groupby and the supplied statistical helpers. Parts B and C reuse Part A's cleaning function. No paid API or advanced modelling library is used. Results use full precision internally and four decimals for reported floats. A p-value printed as 0.0000 is rounded, not evidence of an exactly zero probability. Hypothetical minutes saved are associations under the specified scenarios, not measured causal benefits or additive forecasts.

## AI assistance disclosure
ChatGPT helped prepare and review the simple code and written explanations. The supplied generator and helpers were preserved. Numerical claims were checked against executed outputs. The agent folder separately records actual assistant conversations and their verification; it does not present invented transcripts as experiments.
