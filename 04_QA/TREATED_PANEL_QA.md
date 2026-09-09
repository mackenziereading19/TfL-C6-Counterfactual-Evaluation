# Treated Panel QA

## Decision

TREATED_PANEL_GATE=PASS

## Aggregation unit

One row per strategic treatment SiteID × Wave.

Canonical cycling volume:

`Private cycles + Cycle hire bikes`

Counts are summed across the two observed travel directions and all
64 quarter-hour intervals comprising the standardized 16-hour wave.

Date is retained only as source provenance and is not treated as an
independent repeated-day observation.

## Logical-key QA

Canonical raw observation key:

`SiteID × Wave × Time × Direction × Mode`

Duplicate logical keys detected: 0.

Invalid or negative Count values detected: 0.

Unexpected Round values detected: 0.

Unexpected Path values detected: 0.

Unexpected Mode values detected: 0.

## Panel dimensions

Source files: 20.

Observed treatment site-wave rows: 126.

Expected treatment site-wave rows: 126.

The 14 absent combinations are the previously frozen availability
gaps for ML0206 and ML0207.

## Site coverage

| Site | Clean pre | 2019 post | Min wave total | Max wave total |
|---|---:|---:|---:|---:|
| ML0049 | 16 | 4 | 4707 | 9138 |
| ML0066 | 16 | 4 | 2856 | 6000 |
| ML0073 | 16 | 4 | 1123 | 2484 |
| ML0189 | 16 | 4 | 118 | 584 |
| ML0190 | 16 | 4 | 89 | 371 |
| ML0206 | 9 | 4 | 294 | 877 |
| ML0207 | 9 | 4 | 933 | 1440 |

## Remaining boundary

TREATED_PANEL_GATE_PASS != COUNTERFACTUAL_VALIDITY_PASS

No intervention effect has yet been estimated.

Donor selection must be defined and frozen before post-treatment
effect estimates are inspected.
