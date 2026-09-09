# Stage 20 Reproduction QA

STAGE_20_REPRODUCTION_GATE=PASS

## Canonical output

`02_Data/structural_donor_universe.csv`

Canonical SHA-256:

`d3b7dd216b0be8cb3a037ce4a75ed75305fe6f6ab891043cb82e21ecac2843a5`

## Backfilled implementation

`scripts/20_build_structural_donor_universe.py`

## Reproduction output

`04_QA/analytical_reproduction/stage20/structural_donor_universe.csv`

Reproduced SHA-256:

`d3b7dd216b0be8cb3a037ce4a75ed75305fe6f6ab891043cb82e21ecac2843a5`

BYTE_IDENTICAL_TO_CANONICAL=YES

## Frozen structural gate

Starting Central candidate donor N:

199.

Strict treated-like structural donor N:

134.

Structural rejections:

65.

Eligibility required:

- Central strategic monitoring location;
- exclusion of seven frozen treatment sites;
- exclusion of ML0132, ML0095 and ML0092;
- 16 clean pre-treatment waves;
- four 2019 waves;
- 256 rows per retained site-wave;
- 64 time intervals;
- two directions;
- exactly Private cycles and Cycle hire bikes;
- Round A only;
- Path n/a only.

No donor harmonisation was required.

## Boundary

REPRODUCTION_SCRIPT_CREATED_AFTER_ANALYSIS=YES

POST_TREATMENT_MAGNITUDE_USED_FOR_SELECTION=NO

ANALYTICAL_METHOD_CHANGED=NO

CANONICAL_ANALYTICAL_FILE_MODIFIED=NO
