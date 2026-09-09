# Stage 40 Reproduction QA

STAGE_40_REPRODUCTION_GATE=PASS

## Canonical output

`03_Analysis/pre_treatment_donor_diagnostics.csv`

Canonical SHA-256:

`d434e9f213537c268a10487776fa6430ff99372af9bb173e5e4cfd23be80b072`

## Backfilled implementation

`scripts/40_build_pretreatment_diagnostics.py`

## Reproduction output

`04_QA/analytical_reproduction/stage40/pre_treatment_donor_diagnostics.csv`

Reproduced SHA-256:

`d434e9f213537c268a10487776fa6430ff99372af9bb173e5e4cfd23be80b072`

BYTE_IDENTICAL_TO_CANONICAL=YES

## Reproduced design

Primary matching-stage treatment sites:

5.

Admissible donor sites:

97.

Treatment-donor diagnostic pairs:

485.

All diagnostics use only 2014 Q1 through 2017 Q4.

Diagnostics reproduced:

- Pearson correlation;
- normalized RMSE;
- donor/treatment pre-period mean-level ratio;
- normalized linear trend difference;
- quarterly seasonal-profile RMSE.

Each metric is ranked independently within treatment site.

The four ranks are summed and the final pre-fit rank is ordered by:

1. composite rank;
2. normalized RMSE as tie-breaker.

## Boundary

POST_TREATMENT_SELECTION_USED=NO

PRE_TREATMENT_SIMILARITY != VALID_CAUSAL_COUNTERFACTUAL

REPRODUCTION_SCRIPT_CREATED_AFTER_ANALYSIS=YES

ANALYTICAL_METHOD_CHANGED=NO

CANONICAL_ANALYTICAL_FILE_MODIFIED=NO
