# TfL Cycleway 6 Section B — Final Interpretation

## Research question

How robust is the estimated change in cycling volumes associated with the
2018 Cycleway 6 section-b intervention to alternative counterfactual
construction and adjustment methods?

## Overall finding

The analysis does not support a single, spatially uniform route-level
counterfactual effect for Cycleway 6 section b.

Instead, monitored locations show substantial spatial heterogeneity in
their 2019 cycling-volume trajectories relative to comparison-based
counterfactuals.

A pooled route-wide treatment-effect percentage is therefore not the
preferred primary result.

## Primary analysis

The primary counterfactual analysis was restricted, before post-treatment
outcomes were inspected, to three treatment locations with credible
16-wave pre-treatment reconstruction.

### ML0049 — Farringdon Street

Top-10 donor ensemble:

2019 proportional gap:
-9.4%

Q2-Q4 2019 gap:
-12.2%

Donor-ensemble sensitivity:
approximately -5.9% to -9.4%.

Fit-qualified placebo extremeness:
0.600.

Interpretation:

The observed negative comparison-adjusted difference is not unusual
relative to comparable placebo sites.

It should not be interpreted as evidence of a negative intervention effect.

### ML0066 — Farringdon Road near station

Top-10 donor ensemble:

2019 proportional gap:
+12.3%

Q2-Q4 2019 gap:
+21.0%

Donor-ensemble sensitivity:
approximately +6.2% to +13.4%.

Fit-qualified placebo extremeness:
0.410.

Interpretation:

The positive comparison-adjusted difference is not unusual relative to
the fit-qualified placebo distribution.

It is compatible with intervention-associated growth, but the observational
design cannot distinguish that confidently from ordinary site-level
variation and concurrent change.

### ML0073 — Gray's Inn Road north

Top-10 donor ensemble:

2019 proportional gap:
-30.0%

Q2-Q4 2019 gap:
-29.1%

Donor-ensemble sensitivity:
approximately -23.5% to -30.0%.

Fit-qualified placebo extremeness:
0.111.

Signed placebo percentile:
0%.

Interpretation:

Gray's Inn Road shows the most unusual negative divergence among the
primary treatment locations.

The result is suggestive of a meaningful local change or redistribution,
but the placebo evidence is not sufficiently extreme to support a strong
causal claim.

## Secondary full-history treatment sites

### ML0189 — Greville Street

Estimated 2019 gap:
+95.8%.

### ML0190 — Saffron Hill

Estimated 2019 gap:
+99.5%.

These large positive estimates are not part of the primary inference.

Both sites were downgraded before post-treatment outcome inspection because
their pre-treatment counterfactual reconstruction was materially weaker.

They may indicate substantial local cycling growth, route redistribution,
or counterfactual misspecification.

They must not be used to claim that C6 section b doubled cycling.

## Secondary short-history treatment sites

### ML0206 — Warner Street

Available clean pre-treatment waves:
9.

Estimated 2019 gap:
+29.5%.

Pre-period ensemble correlation:
0.948.

Pre-period ensemble RMSE:
0.160.

Fit-qualified short-history placebo extremeness:
0.091.

Signed placebo percentile:
93.4%.

Interpretation:

Warner Street shows a relatively unusual positive divergence compared with
placebos constructed using the same nine-wave design.

This is useful supplementary evidence of localized positive change, but it
does not meet the evidential status of the primary full-history analysis.

### ML0207 — Pakenham Street

Available clean pre-treatment waves:
9.

Estimated 2019 gap:
+4.3%.

Pre-period ensemble correlation:
0.796.

Pre-period ensemble RMSE:
0.062.

Fit-qualified short-history placebo extremeness:
0.769.

Interpretation:

Pakenham Street shows little evidence of an unusual comparison-adjusted
change.

## Spatial pattern

The seven monitoring locations do not show a common-direction response.

Observed comparison-adjusted estimates include:

- modest negative change at Farringdon Street;
- modest positive change at Farringdon Road;
- substantial negative divergence at Gray's Inn Road;
- very large but weakly reconstructed positive changes at Greville Street
  and Saffron Hill;
- a relatively unusual positive change at Warner Street;
- little unusual change at Pakenham Street.

This pattern is more consistent with heterogeneous local responses and
possible redistribution across the surrounding street network than with a
single uniform route-level effect.

## Placebo evidence

The full-history placebo distribution is wide.

Approximate 2019 placebo-gap percentiles:

- 5th: -26.0%
- 10th: -18.8%
- median: +0.3%
- 90th: +34.3%
- 95th: +39.9%

Therefore moderate site-level comparison-adjusted gaps of around 10–15%
are not unusual in this Central London monitoring environment.

This substantially limits the strength of causal interpretation that can be
attached to the Farringdon estimates.

## Relationship to TfL descriptive evaluation

TfL's own evaluation reported post-construction cycling growth at several
C6 section-b monitoring sites relative to pre-construction baselines.

The present analysis asks a different question.

It evaluates whether observed changes differ from trajectories seen at
comparison locations with similar pre-treatment behaviour.

The results therefore do not directly contradict TfL's descriptive
pre/post findings.

A site can increase relative to its own baseline while simultaneously
underperforming a counterfactual in which cycling at comparable locations
increased by more.

## Preferred conclusion

The strongest defensible conclusion is:

Cycleway 6 section b was followed by highly heterogeneous changes in
monitored cycling volumes across its alignment.

After adjustment using pre-treatment-matched Central London comparison
locations, most primary site-level differences were not unusual relative
to placebo variation.

Gray's Inn Road showed a comparatively unusual negative divergence, while
the supplementary Warner Street analysis showed a comparatively unusual
positive divergence.

The evidence therefore does not support reporting a single route-wide
causal treatment-effect percentage.

The findings instead demonstrate the importance of counterfactual choice,
local network context, and spatial heterogeneity when evaluating active
travel infrastructure using repeated monitoring counts.

## Claim boundaries

COMPARISON_ADJUSTED_GAP != PROVEN_CAUSAL_EFFECT

SITE_LEVEL_CHANGE != ROUTE_WIDE_EFFECT

ROUTE_HETEROGENEITY != PROVEN_REDISTRIBUTION

POSITIVE_SITE_GAP != MODE_SHIFT

NEGATIVE_SITE_GAP != INTERVENTION_HARM

PLACEBO_EXTREMENESS != RANDOMIZATION_INFERENCE

PRE_POST_GROWTH != COUNTERFACTUAL_OUTPERFORMANCE

NO_SINGLE_ROUTE_EFFECT != NO_INTERVENTION_IMPACT
