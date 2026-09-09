# Stage 30 Reproduction QA

STAGE_30_REPRODUCTION_GATE=PASS

## Canonical outputs

`02_Data/spatial_contamination_screen.csv`

SHA-256:

`e0360227ab9797450d3ba8ca2a8818e6f25112463a5a74cbcd99265fa43ae681`

`02_Data/admissible_donor_pool.csv`

SHA-256:

`0413798d71146af745b2bb79a3f5a3f04e2f440d206aaa7268a31d88eeea5cbd`

## Backfilled implementation

`scripts/30_apply_spatial_contamination.py`

## Reproduction outputs

`04_QA/analytical_reproduction/stage30/spatial_contamination_screen.csv`

`04_QA/analytical_reproduction/stage30/admissible_donor_pool.csv`

SCREEN_BYTE_IDENTICAL_TO_CANONICAL=YES

POOL_BYTE_IDENTICAL_TO_CANONICAL=YES

## Frozen contamination rule

Primary geometric rule:

less than 1,000 metres from any of the seven frozen treatment monitoring
locations.

Sensitivity indicators:

- less than 500 metres;
- less than 1,500 metres.

Additional network rule:

locations whose names identify the directly connected Blackfriars
phase-1 C6 corridor.

## Reproduced counts

- structural donors screened: 134;
- within 500 m: 9;
- within 1,000 m: 35;
- within 1,500 m: 56;
- explicit phase-1 flags: 3;
- primary exclusions: 37;
- primary admissible donors: 97.

## Boundary

DISTANCE_FROM_TREATED_SITE != TRUE_NETWORK_EXPOSURE

SPATIAL_ADMISSIBILITY != VALID_COUNTERFACTUAL

REPRODUCTION_SCRIPT_CREATED_AFTER_ANALYSIS=YES

ANALYTICAL_METHOD_CHANGED=NO

CANONICAL_ANALYTICAL_FILE_MODIFIED=NO
