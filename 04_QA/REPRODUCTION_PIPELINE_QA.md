# Reproduction Pipeline QA

REPRODUCTION_PIPELINE_GATE=PASS

ANALYTICAL_INTERPRETATION_FROZEN=YES

ANALYTICAL_FILE_MANIFEST_CREATED=YES

BACKFILL_SCRIPTS_MAY_CHANGE_METHOD=NO

## Manifest

Canonical analytical file hashes are recorded in:

`00_Control/ANALYTICAL_FILE_SHA256.txt`

Manifest entry count:

53

## Rule

All backfilled analytical scripts must initially write to a separate QA
reproduction directory.

A canonical frozen output may be replaced only if its regenerated file is
proven equivalent to the frozen analytical artifact and replacement is
explicitly authorised.

ANALYTICAL_DECISIONS_CHANGED=NO
