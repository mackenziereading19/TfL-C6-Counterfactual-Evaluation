# Primary Pre-treatment Fit Gate

## Timing

This decision was made after inspecting pre-treatment reconstruction
diagnostics but before inspecting any 2019 treatment or donor outcomes.

POST_TREATMENT_OUTCOME_INSPECTED=NO

## Purpose

Treatment locations remain classified spatially as treated sites.

However, inclusion in the primary comparison-adjusted estimator additionally
requires sufficiently credible pre-treatment reconstruction by the frozen
top-10 donor ensemble.

Treatment classification and estimator eligibility are therefore separate.

## Primary pre-fit assessment

| Site | Top-10 pre RMSE | Top-10 pre correlation | Decision |
|---|---:|---:|---|
| ML0049 | 0.0962 | 0.8487 | PRIMARY |
| ML0066 | 0.1206 | 0.7591 | PRIMARY |
| ML0073 | 0.0941 | 0.8319 | PRIMARY |
| ML0189 | 0.2002 | 0.6521 | SECONDARY |
| ML0190 | 0.1561 | 0.5712 | SECONDARY |

PRIMARY_COUNTERFACTUAL_TREATMENT_N=3

SECONDARY_FULL_HISTORY_TREATMENT_N=2

## Decision rationale

ML0049, ML0066 and ML0073 show materially stronger reconstruction of their
16-wave clean pre-treatment trajectories.

ML0189 and ML0190 are retained as treated locations but are not included in
the primary route-level counterfactual estimator because their pre-treatment
counterfactual reconstruction is materially weaker.

This downgrade occurs before any post-treatment outcome inspection.

## Threshold status

No numerical acceptance threshold was preregistered before viewing the
pre-treatment diagnostics.

The primary/secondary classification is therefore an evidence-informed
pre-treatment design decision, not a prospectively preregistered threshold.

This limitation must be reported transparently.

## Sensitivity

ML0189 and ML0190 will later be reported separately using their already
frozen donor ensembles.

Their results must not determine whether the primary three-site estimate is
reported.

ML0206 and ML0207 remain separate shorter-history supplementary sites.

## Claim boundary

POOR_PRE_FIT != NO_INTERVENTION_EFFECT

GOOD_PRE_FIT != VALID_CAUSAL_COUNTERFACTUAL

PRIMARY_SITE_SELECTION_USED_POST_OUTCOME=NO
