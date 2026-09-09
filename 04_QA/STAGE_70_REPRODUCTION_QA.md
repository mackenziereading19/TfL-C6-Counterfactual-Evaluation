# Stage 70 Reproduction QA

STAGE_70_REPRODUCTION_GATE=PASS

## Canonical outputs

`03_Analysis/placebo_counterfactual_diagnostics.csv`

SHA-256:

`74c1694080aa8f5486b9139ff889906739bb8d372fccfc3466507bb9511d4d6a`

`03_Analysis/placebo_extremeness_summary.csv`

SHA-256:

`64eb6c14f8fdda4aaecaffafa93204da8829f1c733399ce9ac48eaffaacfe4a7`

## Backfilled implementation

`scripts/70_run_placebo_robustness.py`

## Placebo design reproduced

Each of the 97 admissible donor sites is treated once as a placebo
treatment.

For each placebo:

- the site itself is removed from the comparison pool;
- the remaining 96 sites are ranked using the same pre-treatment-only
  diagnostics as Stage 40;
- the top 10 are combined as an equal-weight normalized ensemble;
- pre-treatment RMSE and correlation are calculated;
- the 2019 annual proportional gap uses the same ratio-of-means
  definition as Stage 60.

PLACEBO_SITE_N=97

PLACEBO_DONOR_CANDIDATE_N_PER_SITE=96

PLACEBO_ENSEMBLE_SIZE=10

## Fit-qualified real-treatment comparison

For each real primary treatment, only placebo sites satisfying:

`PlaceboPreRMSE <= ActualTreatmentPreRMSE`

are retained.

Frozen reproduced counts:

- ML0049: 19 qualified, 11 at least as extreme;
- ML0066: 38 qualified, 15 at least as extreme;
- ML0073: 17 qualified, 1 at least as extreme.

The descriptive two-sided extremeness statistic is:

`(PlacebosAtLeastAsExtreme + 1) / (QualifiedPlaceboN + 1)`

This reproduces:

- ML0049: 0.6000;
- ML0066: 0.41025641025641024;
- ML0073: 0.1111111111111111.

Signed percentile is the share of fit-qualified placebo annual gaps less
than or equal to the actual treatment gap.

## Timing disclosure

The placebo analysis was specified after inspection of the primary
2019 results.

PLACEBO_ANALYSIS_OUTCOME_BLIND=NO

## Boundary

PLACEBO_EXTREMENESS != RANDOMIZATION_INFERENCE

PLACEBO_EXTREMENESS != RANDOMIZED_TREATMENT_P_VALUE

PLACEBO_OUTLIER != PROVEN_CAUSAL_EFFECT

REPRODUCTION_SCRIPT_CREATED_AFTER_ANALYSIS=YES

ANALYTICAL_METHOD_CHANGED=NO

CANONICAL_ANALYTICAL_FILE_MODIFIED=NO
