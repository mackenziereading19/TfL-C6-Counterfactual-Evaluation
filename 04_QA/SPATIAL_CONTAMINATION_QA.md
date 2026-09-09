# Spatial Contamination QA

## Decision

SPATIAL_CONTAMINATION_GATE=PASS

## Primary rule

The primary admissible donor pool excludes:

- any structurally eligible donor located less than 1,000 metres
  from any frozen C6 section-b treatment monitoring location;
- locations explicitly identified as being on the directly connected
  C6 phase-1 / Blackfriars corridor.

The rule was frozen before pre-treatment trajectory matching and before
any post-treatment effect estimate was calculated.

## Sensitivity definitions

Spatial sensitivity analyses will later repeat donor construction using:

- 500 metre treatment buffer;
- 1,500 metre treatment buffer.

These alternatives do not replace the frozen 1,000 metre primary rule.

## Counts

Structural donor universe: 134.

Within 500 m of treatment: 9.

Within 1,000 m of treatment: 35.

Within 1,500 m of treatment: 56.

Explicit connected phase-1 corridor flags: 3.

Primary spatial exclusions: 37.

Primary admissible donor pool: 97.

## Boundary

OUTSIDE_1000M != GUARANTEED_UNEXPOSED

SPATIAL_ADMISSIBILITY != VALID_COUNTERFACTUAL

The remaining donor pool must next be evaluated using only
pre-treatment outcomes and frozen matching diagnostics.
