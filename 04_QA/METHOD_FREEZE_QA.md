# Method Freeze QA

## Decision

COUNTERFACTUAL_METHOD_FROZEN=YES

POST_TREATMENT_OUTCOME_INSPECTED=NO

## Primary method

Top-10 equal-weight normalized donor ensemble.

Treatment N = 5 full-pre-period sites.

Frozen treatment-donor memberships = 50.

## Sensitivities

- top-5 equal-weight ensemble;
- top-20 equal-weight ensemble;
- shorter-history separate analysis for ML0206 and ML0207;
- previously frozen 500 m and 1,500 m spatial-buffer alternatives.

## Synthetic weighting

Optimized synthetic-control weighting is not used in the primary
estimator because donor dimensionality is high relative to the
16-wave clean pre-treatment period.

## Unlock rule

2019 outcomes may be inspected only after this specification, frozen
donor membership file and pre-treatment ensemble-validation file have
been written and hashed.

METHOD_FREEZE != CAUSAL_IDENTIFICATION
