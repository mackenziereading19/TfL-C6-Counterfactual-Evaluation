# Stage 60 Reproduction QA

STAGE_60_REPRODUCTION_GATE=PASS

## Canonical outputs

`03_Analysis/primary_2019_counterfactual_results.csv`

SHA-256:

`d266955c46ca89be050f576f0d11cebfa4125686af615e0e23b3a8b7d2e02e7b`

`03_Analysis/primary_2019_site_summary.csv`

SHA-256:

`558d939f5ac485cb193f09b521eec002a5243ff3ac238ac734af3e54853572f5`

## Backfilled implementation

`scripts/60_estimate_primary_2019.py`

## Reproduction outputs

`04_QA/analytical_reproduction/stage60/primary_2019_counterfactual_results.csv`

`04_QA/analytical_reproduction/stage60/primary_2019_site_summary.csv`

RESULTS_BYTE_IDENTICAL_TO_CANONICAL=YES

SUMMARY_BYTE_IDENTICAL_TO_CANONICAL=YES

## Frozen estimator reproduced

Primary treatment sites:

- ML0049;
- ML0066;
- ML0073.

Ensemble sensitivities:

- top 5;
- top 10;
- top 20.

Each treatment and donor series is normalized to its own 2014 Q1 through
2017 Q4 mean.

Quarter-level proportional gap:

`ObservedNormalized / CounterfactualNormalized - 1`

Annual proportional gap:

ratio of the mean 2019 observed normalized value to the mean 2019
counterfactual normalized value, minus one.

Q2-Q4 proportional gap uses the same ratio-of-means construction after
excluding 2019 Q1.

## Frozen top-10 annual estimates

- ML0049: -9.4017%;
- ML0066: +12.3276%;
- ML0073: -30.0471%.

## Boundary

PRIMARY_THREE_SITE_RESULT != ALL_OF_C6

COMPARISON_ADJUSTED_GAP != PROVEN_CAUSAL_EFFECT

SITE_LEVEL_CHANGE != ROUTE_WIDE_EFFECT

ROUTE_LEVEL_POOLING_PERFORMED=NO

REPRODUCTION_SCRIPT_CREATED_AFTER_ANALYSIS=YES

ANALYTICAL_METHOD_CHANGED=NO

CANONICAL_ANALYTICAL_FILE_MODIFIED=NO
