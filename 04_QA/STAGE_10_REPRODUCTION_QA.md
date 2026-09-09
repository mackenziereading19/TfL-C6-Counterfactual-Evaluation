# Stage 10 Reproduction QA

STAGE_10_REPRODUCTION_GATE=PASS

## Canonical output

`02_Data/treated_site_wave_panel.csv`

Canonical SHA-256:

`44612de61ade5ea5e88c669621a90b721502cea7095b7e136e287cd33aa85173`

## Backfilled implementation

`scripts/10_build_treated_panel.py`

## Reproduction output

`04_QA/analytical_reproduction/stage10/treated_site_wave_panel.csv`

Reproduced SHA-256:

`44612de61ade5ea5e88c669621a90b721502cea7095b7e136e287cd33aa85173`

BYTE_IDENTICAL_TO_CANONICAL=YES

## Structural assertions

- treated site-wave rows: 126;
- clean-pre rows: 98;
- primary-post rows: 28;
- five full-history treatment sites: 20 waves each;
- ML0206 and ML0207: 13 waves each;
- every retained site-wave has 256 raw rows;
- every retained site-wave has 64 time intervals;
- every retained site-wave has two directions;
- total cycling equals private cycles plus cycle-hire bikes.

## Boundary

REPRODUCTION_SCRIPT_CREATED_AFTER_ANALYSIS=YES

ANALYTICAL_METHOD_CHANGED=NO

CANONICAL_ANALYTICAL_FILE_MODIFIED=NO
