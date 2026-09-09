# Stage 50 Reproduction QA

STAGE_50_REPRODUCTION_GATE=PASS

## Canonical outputs

`03_Analysis/frozen_primary_donor_sets.csv`

SHA-256:

`f7623dfe103445fc22f0b8d40f7f4ad3b9b9a2cfd46e8315a33b633773b1f0e1`

`03_Analysis/pre_treatment_ensemble_validation.csv`

SHA-256:

`57fa8a257b2c66ac272467eba58c5f96d2be4be5dba303d12de954adc19acbe6`

## Backfilled implementation

`scripts/50_freeze_counterfactual_method.py`

## Reproduction outputs

`04_QA/analytical_reproduction/stage50/frozen_primary_donor_sets.csv`

`04_QA/analytical_reproduction/stage50/pre_treatment_ensemble_validation.csv`

DONOR_SETS_BYTE_IDENTICAL_TO_CANONICAL=YES

VALIDATION_BYTE_IDENTICAL_TO_CANONICAL=YES

## Frozen estimator

Each site is normalized to its own 2014 Q1 through 2017 Q4 mean.

The primary counterfactual estimator is the equal-weight mean of the
top 10 Stage-40 ranked donors.

Each frozen top-10 donor therefore receives weight 0.1.

Pre-treatment sensitivity validation additionally evaluates:

- top 5;
- top 20.

No optimized synthetic-control weights are introduced.

## Pre-fit evidence hierarchy

Primary:

- ML0049;
- ML0066;
- ML0073.

Secondary full-history:

- ML0189;
- ML0190.

This reproduction does not derive that classification from a newly
introduced numerical threshold.

The primary/secondary evidence classification remains the frozen
pre-outcome design decision documented in:

`04_QA/PRIMARY_PREFIT_GATE.md`

NO_RETROSPECTIVE_NUMERICAL_GATE_INVENTED=YES

PRIMARY_SITE_SELECTION_USED_POST_OUTCOME=NO

## Boundary

GOOD_PRE_FIT != CAUSAL_IDENTIFICATION

DONOR_RANK != OPTIMIZED_SYNTHETIC_WEIGHT

REPRODUCTION_SCRIPT_CREATED_AFTER_ANALYSIS=YES

ANALYTICAL_METHOD_CHANGED=NO

CANONICAL_ANALYTICAL_FILE_MODIFIED=NO
