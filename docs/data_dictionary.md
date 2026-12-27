# Raw data dictionary

All defect counts below are after keeping the first exact duplicate and before corrections, from outputs/part_a_results.txt. There are 9060 raw rows, 60 exact duplicates and 9000 deduplicated rows.

| Table | Column | Meaning | Unit or allowed values | Owning team | Data-quality or analysis risk |
|---|---|---|---|---|---|
| orders_raw.csv | order_id | Order identifier | Integer | Order Platform | 60 exact duplicate rows would double-count orders if retained. |
| orders_raw.csv | store_id | Dispatch dark-store identifier | Integers 1–12 | Store Operations | A store is not a city; treating IDs as numeric magnitude would create a meaningless trend. |
| orders_raw.csv | cluster | Local service area | Andheri, Powai, Thane, Koramangala, Whitefield, HSR Layout after normalisation | Location Master Data | 17 raw spellings fragment the six real groups. |
| orders_raw.csv | city | Dispatch city | Mumbai or Bengaluru | Location Master Data | City aggregation can hide a weak cluster/time-band cell. |
| orders_raw.csv | category | Basket category | Dairy & Bread; Fruits & Vegetables; Snacks & Beverages; Personal Care; Household | Catalogue Operations | 10 raw spellings fragment five categories. |
| orders_raw.csv | order_ts | Order timestamp | YYYY-MM-DD HH:MM:SS, 6:00–22:59 on the generated dates | Order Platform | Comparing dates as unparsed text or changing time-zone assumptions could misclassify a band. No time-zone conversion is applied. |
| orders_raw.csv | items | Basket item count | Positive integer, items/order | Picking Operations | Basket size can confound category comparisons; it is not a measure of item weight or picking complexity. |
| orders_raw.csv | distance_km | Delivery route distance | km; valid up to 10 for this brief | Routing Operations | 42 distances above 10 km are documented unit-entry errors. |
| orders_raw.csv | riders_per_open_order | Online riders divided by open orders | Ratio, positive | Rider Capacity Operations | Follows peak demand and is highly correlated with evening_peak; it is not a random treatment. |
| orders_raw.csv | delivery_min | Recorded end-to-end delivery time | Minutes, integer in raw observations; <= 10 is on time | Delivery Operations | 266 missing outcomes and 23 values above 90 minutes require separate handling. |

Derived fields are order_date, order_hour, band (Morning 6–10, Lunch 11–14, Afternoon 15–18, Evening 19–22), on_time, on_time_strict, fruits_veg and evening_peak. Only the documented raw defects are corrected. Missing delivery outcomes are excluded, leaving 8734 rows over 28 dates; the missing-outcome selection remains a limitation.
