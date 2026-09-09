# Pre-treatment Matching QA

## Decision

PRE_TREATMENT_DIAGNOSTICS_GATE=PASS

## Data blindness

All donor diagnostics and ranks use only 2014 Q1 through 2017 Q4.

No 2019 donor or treatment outcome is used in the calculations.

No treatment-effect estimate has been calculated.

## Primary treatment sites used at this stage

Only the five treatment sites with complete 16-wave clean pre-period
coverage are included in primary donor matching diagnostics.

ML0206 and ML0207 remain treatment sites but require a separate
shorter-pre-period matching/sensitivity design.

## Diagnostics

- pre-period Pearson correlation;
- RMSE after normalization by each site's own pre-period mean;
- donor/treatment mean-level ratio;
- normalized linear trend difference;
- normalized quarterly seasonal-profile RMSE.

## Ranking

Correlation, normalized RMSE, trend difference and seasonal RMSE are
ranked independently within each treatment site.

The four ranks are summed into a composite pre-fit rank.

No post-treatment information contributes to the rank.

## Boundary

HIGH_PRE_FIT != VALID_COUNTERFACTUAL

PRE_TREATMENT_SIMILARITY != PARALLEL_TRENDS_PROOF

No final donor set has yet been selected.
