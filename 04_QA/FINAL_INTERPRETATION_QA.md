# Final Interpretation QA

FINAL_INTERPRETATION_FROZEN=YES

ROUTE_LEVEL_POOLING_REJECTED=YES

PRIMARY_ROUTE_EFFECT_PERCENTAGE_REPORTED=NO

PRIMARY_TREATMENT_N=3

SECONDARY_FULL_HISTORY_N=2

SECONDARY_SHORT_HISTORY_N=2

## Evidence hierarchy

1. Primary full-history counterfactual results.
2. Fit-qualified full-history placebo diagnostics.
3. Secondary full-history treated-site results.
4. Secondary short-history results.
5. Short-history placebo diagnostics.

## Interpretation rule

Secondary estimates may contextualize heterogeneity but may not override
the frozen primary estimator.

Large post-treatment estimates at sites with weak pre-fit are not promoted
into primary evidence because of their magnitude.

## Final analytical decision

The project supports a spatial-heterogeneity conclusion.

It does not support a single pooled causal route-effect estimate.

FINAL_ANALYSIS_STATE=INTERPRETATION_FROZEN
