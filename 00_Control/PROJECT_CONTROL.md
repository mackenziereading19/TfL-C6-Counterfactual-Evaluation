# TfL C6 Counterfactual Evaluation

## State

IMPLEMENTATION — GO

## Core question

How robust is the estimated change in cycling volumes associated with the
2018 Cycleway 6 section-b intervention to alternative counterfactual
construction and adjustment methods?

## Intervention

TfL Cycleway 6 section b:
Stonecutter Street / Farringdon Street to King's Cross.

Official opening:
20 September 2018.

The intervention was implemented progressively during 2018, so the official
opening date must not be treated as an instantaneous treatment boundary.

## Frozen treatment and exclusion sets

Primary treated strategic-panel sites:
- ML0049 — Farringdon Street
- ML0066 — Farringdon Road (near station)
- ML0189 — Greville Street
- ML0190 — Saffron Hill
- ML0206 — Warner Street
- ML0207 — Pakenham Street
- ML0073 — Gray's Inn Road (north)

Primary treatment N:
7.

Frozen donor exclusions:
- ML0132 — Charterhouse Street
- ML0095 — King's Cross Road
- ML0092 — Gray's Inn Road (south)

Detailed classification and evidence boundaries are recorded in:
`00_Control/TREATMENT_CLASSIFICATION.md`

## Temporal design

Clean pre-period:
2014 Q1 through 2017 Q4.

Construction / transition exclusion:
2018 Q1 through 2018 Q3.

Early post sensitivity:
2018 Q4.

Primary post:
2019 Q2 and 2019 Q4.

Pandemic-era observations must not be pooled naively into the primary
pre/post estimate.

## Candidate evaluation methods

Feasibility order:

1. descriptive treated-site trajectories;
2. matched comparison / difference-in-differences;
3. comparative interrupted-time-series style analysis;
4. weighted or synthetic counterfactual only if pre-treatment diagnostics
   justify it.

No method is pre-authorised merely because it is technically available.

## Donor-pool principle

Potential controls must come from TfL strategic-panel locations with
overlapping temporal coverage.

Exclude or test sensitivity to:
- C6 section-b corridor locations;
- nearby locations plausibly exposed to spillovers;
- sites affected by major contemporaneous cycling interventions;
- locations with inadequate pre-period coverage;
- locations with materially incompatible pre-treatment trajectories.

## Claim boundaries

CYCLING_COUNT_CHANGE != TOTAL_CYCLING_CHANGE

CYCLING_COUNT_CHANGE != MODE_SHIFT

POST_INTERVENTION_CHANGE != CAUSAL_EFFECT

CONTROL_ADJUSTED_ESTIMATE != PROOF_OF_CAUSATION

PARALLEL_PRE_TRENDS != RANDOM_ASSIGNMENT

STRATEGIC_PANEL_SITE != REPRESENTATIVE_POPULATION

ROUTE_PROXIMITY != TREATMENT_EXPOSURE

OFF_ROUTE_SITE != UNEXPOSED_CONTROL

OFFICIAL_OPENING_DATE != INSTANTANEOUS_TREATMENT

SYNTHETIC_CONTROL_FIT != TRUE_COUNTERFACTUAL

STATISTICAL_SIGNIFICANCE != POLICY_SIGNIFICANCE

## Feasibility gates remaining

GO to implementation only if:

1. treatment-site membership is spatially verified;
2. required count files can be retrieved reproducibly;
3. clean pre-period observations exist at treatment sites;
4. 2019 post-period observations exist;
5. a plausible uncontaminated donor pool exists;
6. pre-treatment comparison diagnostics are adequate;
7. the resulting analysis adds methodological value beyond TfL's published
   descriptive evaluation.

## Current decision

Continue feasibility.

Do not yet:
- bulk-download all TfL counts;
- claim causal effects;
- select controls by convenience;
- implement synthetic control;
- publish a repository;
- register the project as COMPLETE or full GO.


## Raw measurement feasibility decision

Raw measurement QA passed.

Twenty Central count files covering the clean 2014–2017 pre-period and
2019 post-period have been frozen and hash-manifested.

Across the treatment panel, observed site-wave records use a stable
16-hour quarter-hourly structure and stable cycling mode definitions.

Implementation is authorised.

Counterfactual validity remains unresolved and must be assessed before
causal interpretation.

See:
`04_QA/RAW_MEASUREMENT_QA.md`

## Final analytical interpretation

The counterfactual analysis is complete.

Primary post-treatment estimates were heterogeneous across the three
full-history treatment locations with acceptable pre-treatment
reconstruction.

Fit-qualified placebo analysis showed that the Farringdon site-level
differences were not unusual within the admissible Central London
comparison population.

Gray's Inn Road showed a comparatively unusual negative divergence.

Supplementary analysis identified a comparatively unusual positive
divergence at Warner Street, while other supplementary treatment locations
showed either ordinary changes or estimates limited by weak pre-treatment
fit.

Route-level pooling is not authorised as the primary result.

The preferred project conclusion is spatial heterogeneity and
counterfactual sensitivity rather than a single route-wide treatment-effect
percentage.

See:

`05_Output/FINAL_INTERPRETATION.md`

`04_QA/FINAL_INTERPRETATION_QA.md`
