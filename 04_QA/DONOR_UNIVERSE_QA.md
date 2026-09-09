# Donor Universe QA

## Decision

STRUCTURAL_DONOR_UNIVERSE_GATE=PASS

## Frozen primary structural rule

Primary donors must naturally use the same measurement architecture
as the treated panel.

No harmonisation of additional rounds, paths or motor-vehicle modes
is used in the primary analysis.

Eligibility requires:

- TfL strategic CIO panel membership;
- functional area 01 Central;
- not one of the seven treatment sites;
- not one of the three already frozen exposure exclusions;
- 16 clean pre-treatment waves;
- four 2019 waves;
- exactly 256 records per site-wave;
- exactly 64 quarter-hour intervals;
- exactly two directions;
- only Private cycles and Cycle hire bikes;
- Round A only;
- Path n/a only.

Initial Central candidates after treatment/exposure exclusions: 199.

Strict structural donors retained: 134.

Structurally rejected locations: 65.

## Selection blindness

No post-treatment cycling total was used to select or rank donors.

No treatment-effect estimate has been calculated.

No pre-treatment similarity ranking has yet been calculated.

## Remaining gate

Spatial and network contamination exclusions must be frozen before
pre-treatment similarity is examined.

STRUCTURALLY_ELIGIBLE_DONOR != VALID_COUNTERFACTUAL
