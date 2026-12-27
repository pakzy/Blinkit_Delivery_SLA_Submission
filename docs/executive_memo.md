# Executive memo

To: Regional Operations Director
Subject: Three pilots for the ten-minute delivery promise

The synthetic assignment data contains 8734 usable orders across Mumbai and Bengaluru, with 77.9025% delivered within ten minutes. The problem is concentrated: Andheri evenings achieve 8.2627%, Koramangala evenings 30.5785%, and Whitefield lunch 51.4986%.

The challenge is to improve service without confusing association with cause. We removed 60 duplicate rows, corrected documented impossible entries using valid medians, and excluded 266 missing delivery outcomes. Missingness can still bias the picture. The worst cells were selected from this same sample, so their Welch result is exploratory; cause unknown.

First, pilot evening dispatch capacity in Andheri and Koramangala. Second, test shorter routes while protecting coverage. Third, pilot Fruits & Vegetables picking improvements. The model's hypothetical minutes ranking is radius (9028.5037), evening (7017.7456) and picking (2960.5123); capacity goes first because it targets the sharpest promise failure without excluding distant customers. These estimates overlap and are not guaranteed or additive savings.

The final model explains 0.6790 of observed variation. Andheri still has a positive mean residual of 0.9345 minutes, so local investigation is needed. Monitor strict on-time, median delivery, missing outcomes and coverage; do not improve the headline by hiding difficult orders.

Next step: the Regional Operations Director and Rider Capacity Manager will finalise a randomised store-evening pilot plan by 11 January 2027, with pre-specified duration, sample size and a one-sided 0.05 decision threshold before launch.
