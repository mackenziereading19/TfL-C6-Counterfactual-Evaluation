# Primary 2019 Results QA

## State

POST_TREATMENT_OUTCOME_UNLOCKED=YES

PRIMARY_EFFECT_ESTIMATION_RUN=YES

## Design integrity

The 2019 outcomes were inspected only after:

- treatment classification was frozen;
- structural donor eligibility was frozen;
- spatial contamination rules were frozen;
- pre-treatment matching diagnostics were run;
- top-10 donor memberships were frozen;
- the counterfactual estimator was frozen;
- the primary three-site pre-fit gate was frozen.

No donor membership or estimator weight was changed using 2019 outcomes.

## Primary estimator

Top-10 equal-weight normalized donor ensemble.

Primary treatment sites:

- ML0049;
- ML0066;
- ML0073.

## Sensitivities

- top-5 donor ensemble;
- top-20 donor ensemble;
- Q2-Q4 2019 estimate excluding Q1.

## Reporting order

Site-level estimates must be interpreted before any pooled route-level
summary is calculated.

## Claim boundary

2019_COUNTERFACTUAL_GAP != PROVEN_CAUSAL_EFFECT

OBSERVED_MINUS_COUNTERFACTUAL != MODE_SHIFT

PRIMARY_THREE_SITE_RESULT != ALL_OF_C6
