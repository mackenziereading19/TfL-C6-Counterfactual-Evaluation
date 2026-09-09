# Stage 80 Reproduction QA

STAGE_80_REPRODUCTION_GATE=PASS

SUPPLEMENTARY_RESULTS_BYTE_IDENTICAL_TO_CANONICAL=YES

SHORT_PLACEBO_DIAGNOSTICS_BYTE_IDENTICAL_TO_CANONICAL=YES

SHORT_PLACEBO_SUMMARY_BYTE_IDENTICAL_TO_CANONICAL=YES

## Evidence classes

Secondary full-history:

- ML0189;
- ML0190.

These retain their previously frozen 16-wave Stage-40 donor rankings.

Secondary short-history:

- ML0206;
- ML0207.

Each short-history site uses exactly the nine clean-pre waves available
to that treated site.

## Short-history placebo design

Each of the 97 admissible sites is treated once as a placebo under each
short-history target design.

For every placebo run:

- the placebo site is removed from its own donor candidate set;
- the remaining 96 sites are ranked using the same diagnostics;
- only the target design site's exact nine-wave pre-history is used;
- the top-10 equal-weight normalized ensemble is used;
- the 2019 annual ratio-of-means gap is calculated.

SHORT_HISTORY_PLACEBO_ROW_N=194

## Fit qualification

Placebo sites qualify where:

`PlaceboPreRMSE <= ActualShortHistoryPreRMSE`

Reproduced results:

- ML0206: 76 qualified, 6 at least as extreme, extremeness 0.09090909090909091;
- ML0207: 12 qualified, 9 at least as extreme, extremeness 0.7692307692307693.

The plus-one extremeness construction is retained.

## Timing

Short-history placebo analysis was run after inspection of the
supplementary 2019 results.

SHORT_HISTORY_PLACEBO_OUTCOME_BLIND=NO

## Boundary

SUPPLEMENTARY_RESULT != PRIMARY_EFFECT_ESTIMATE

SHORT_HISTORY_ESTIMATE != FULL_HISTORY_ESTIMATE

SHORT_HISTORY_PLACEBO_EXTREMENESS != RANDOMIZATION_INFERENCE

CONSISTENT_SIGN != PROVEN_COMMON_CAUSAL_MECHANISM

ANALYTICAL_METHOD_CHANGED=NO

CANONICAL_ANALYTICAL_FILE_MODIFIED=NO
