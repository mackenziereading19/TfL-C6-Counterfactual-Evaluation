# Placebo Diagnostics QA

## Status

PLACEBO_DIAGNOSTICS_RUN=YES

## Timing disclosure

This placebo analysis was specified after the primary 2019 site-level
results had been inspected.

It is therefore a post-outcome robustness diagnostic and must not be
described as preregistered or outcome-blind.

## Procedure

Each of the 97 admissible donor sites is treated in turn as a placebo
treatment site.

Its remaining 96 donor candidates are ranked using the same
pre-treatment-only diagnostic structure used for the real treatments.

A top-10 equal-weight normalized ensemble is then constructed.

The placebo 2019 annual proportional gap is calculated using the same
normalization and annual effect definition as the primary estimator.

## Fit-qualified comparison

For each real treatment site, the primary extremeness comparison uses
only placebo sites whose top-10 pre-period RMSE is less than or equal
to the actual treatment site's pre-period RMSE.

The reported extremeness statistic is descriptive/permutation-style
robustness evidence, not a randomized-treatment p-value.

## Boundary

PLACEBO_EXTREMENESS != RANDOMIZATION_INFERENCE

PLACEBO_OUTLIER != PROVEN_CAUSAL_EFFECT
