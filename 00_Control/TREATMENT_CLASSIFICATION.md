# Treatment Classification

## Intervention

TfL Cycle Superhighway / Cycleway 6 section b.

Primary corridor:
Stonecutter Street / Farringdon Street to Judd Street / King's Cross area.

Formal public opening:
20 September 2018.

TfL investment reporting records phase 2 from Stonecutter Junction to
Judd Street as complete on 30 October 2018.

Therefore the intervention must be treated as progressively implemented
during 2018 rather than as an instantaneous treatment on 20 September.

## Frozen primary treatment set

| Site ID | Location | Strategic panel | Clean pre waves 2014–2017 | 2019 waves | Classification |
|---|---|---:|---:|---:|---|
| ML0049 | Farringdon Street | 1 | 16 | 4 | TREATED |
| ML0066 | Farringdon Road (near station) | 1 | 16 | 4 | TREATED |
| ML0189 | Greville Street | 1 | 16 | 4 | TREATED |
| ML0190 | Saffron Hill | 1 | 16 | 4 | TREATED |
| ML0206 | Warner Street | 1 | 9 | 4 | TREATED |
| ML0207 | Pakenham Street | 1 | 9 | 4 | TREATED |
| ML0073 | Gray's Inn Road (north) | 1 | 16 | 4 | TREATED |

PRIMARY_TREATMENT_N=7

## Frozen exclusion set

| Site ID | Location | Reason |
|---|---|---|
| ML0132 | Charterhouse Street | Directly affected / adjacent to CS6 junction works; unsuitable donor |
| ML0095 | King's Cross Road | Nearby but not on the documented CS6 section-b alignment |
| ML0092 | Gray's Inn Road (south) | Located on the wrong Gray's Inn Road segment for section-b treatment |

These locations must not enter the primary untreated donor pool.

## Supporting-only legacy sites

Non-strategic legacy Cycleway monitoring sites may be used as supporting
or validation evidence but are not part of the primary longitudinal
treatment panel.

They must not replace the strategic-panel treatment set merely because
their legacy IDs refer to Cycleway monitoring.

## Temporal classification

Clean pre-treatment:
2014 Q1 through 2017 Q4.

Construction / treatment transition:
2018 Q1 through 2018 Q3.

Early-post / transition sensitivity:
2018 Q4.

Primary post-treatment:
2019 Q1 through 2019 Q4.

Primary estimates should report sensitivity to:
- excluding 2019 Q1;
- using only matched seasonal waves;
- excluding 2018 Q4 entirely.

Pandemic-period observations are not part of the primary treatment-effect
estimation window.

## Interpretation

The seven treatment sites represent observed cycling counts at strategic
monitoring locations located on the documented CS6 section-b alignment.

They do not constitute seven independently assigned interventions.

Site-level estimates must be reported before any pooled route-level summary.

Pooling must account for:
- spatial dependence;
- shared intervention exposure;
- heterogeneous street design;
- differing baseline count levels;
- differing pre-period availability.

## Claim limits

TREATMENT_SITE != RANDOMLY_ASSIGNED_SITE

SEVEN_COUNTERS != SEVEN_INDEPENDENT_TREATMENTS

ROUTE_LEVEL_ESTIMATE != POPULATION_AVERAGE_TREATMENT_EFFECT

POST_2018_DIFFERENCE != CAUSAL_EFFECT

GOOD_PRE_FIT != VALID_COUNTERFACTUAL

NEARBY_CONTROL != UNEXPOSED_CONTROL
