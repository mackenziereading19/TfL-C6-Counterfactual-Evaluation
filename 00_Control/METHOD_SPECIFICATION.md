# Counterfactual Method Specification

## State

METHOD_FROZEN_BEFORE_POST_OUTCOME_INSPECTION=YES

## Primary estimand

Intervention-associated proportional change in observed cycling volume at
C6 section-b treatment monitoring locations relative to a comparison-based
counterfactual.

This is not interpreted automatically as a causal treatment effect.

## Primary treatment analysis set

Treatment sites with complete 16-wave clean pre-treatment histories:

- ML0049 — Farringdon Street
- ML0066 — Farringdon Road (near station)
- ML0073 — Gray's Inn Road (north)
- ML0189 — Greville Street
- ML0190 — Saffron Hill

ML0206 and ML0207 remain treatment locations but are excluded from the
primary full-history estimator because only nine clean pre-treatment waves
are available.

They will be analysed separately as a supplementary shorter-history
sensitivity.

## Normalisation

Each treatment and donor series is divided by its own mean cycling volume
over the applicable clean pre-treatment period.

Therefore:

NORMALISED_VALUE = WAVE_TOTAL / SITE_PRE_PERIOD_MEAN

This puts treatment and donor trajectories on a comparable relative-change
scale without requiring similar absolute cycling volumes.

## Primary donor ensemble

For each primary treatment site:

1. use the frozen 97-site spatially admissible donor pool;
2. rank donors using the already frozen pre-treatment-only composite
   diagnostic;
3. select the top 10 donors by FinalPreFitRank;
4. normalise each donor by its own 2014–2017 mean;
5. take the unweighted arithmetic mean of those ten normalised donor
   trajectories.

No 2019 outcome contributes to donor membership or weighting.

## Sensitivity donor ensembles

Repeat the analysis with:

- top 5 pre-fit donors;
- top 20 pre-fit donors.

These are sensitivity estimators and do not replace the frozen top-10
primary estimator.

## Why equal weighting

The primary analysis does not optimize synthetic-control weights.

There are 97 admissible donors but only 16 clean pre-treatment waves.

A flexible weighted synthetic control would therefore have substantial
scope to overfit the pre-period and generate unstable/non-unique solutions.

Equal weighting of a pre-selected ensemble preserves transparent donor
selection and materially limits researcher degrees of freedom.

Synthetic or regularized weighting may be explored only as a separately
labelled sensitivity analysis after the primary result is established.

## Primary post-treatment window

2019 Q1 through 2019 Q4.

Sensitivity:
- exclude 2019 Q1;
- seasonal comparisons;
- alternative spatial buffers already frozen at 500 m and 1,500 m.

## Effect metrics

For each treatment site and post-treatment wave:

ABSOLUTE_NORMALISED_GAP =
    OBSERVED_NORMALISED - COUNTERFACTUAL_NORMALISED

PROPORTIONAL_GAP =
    OBSERVED_NORMALISED / COUNTERFACTUAL_NORMALISED - 1

Site-level results must be shown before any pooled route summary.

## Route-level summary

Any route-level result must be a summary of the five primary site-level
estimates.

The five treatment counters must not be represented as five independent
randomized interventions.

Primary route summary:
equal-weight mean of site-level proportional gaps.

Alternative weighting by baseline cycling volume may be reported only as
a sensitivity analysis.

## Short-history treatment sites

ML0206 and ML0207:

- use only waves jointly available in their clean pre-period;
- rank donors independently over that same restricted pre-period;
- do not mix their shorter-history estimator into the primary five-site
  result without explicit labelling.

## Claim boundaries

COMPARISON_ADJUSTED_GAP != PROVEN_CAUSAL_EFFECT

GOOD_ENSEMBLE_PRE_FIT != TRUE_COUNTERFACTUAL

TOP_10_DONORS != UNIQUE_VALID_CONTROL_SET

NORMALISATION != REMOVAL_OF_CONFOUNDING

ROUTE_MEAN != POPULATION_AVERAGE_TREATMENT_EFFECT

## Pre-treatment reconstruction gate

After freezing the top-10 donor method, pre-treatment ensemble reconstruction
was evaluated before any 2019 outcome was inspected.

Primary estimator sites:

- ML0049 — Farringdon Street
- ML0066 — Farringdon Road (near station)
- ML0073 — Gray's Inn Road (north)

Primary treatment N:
3.

Secondary full-history treated sites:

- ML0189 — Greville Street
- ML0190 — Saffron Hill

These two sites remain genuine intervention monitoring locations but are
excluded from the primary route-level estimator because their frozen
top-10 ensembles reconstruct the pre-treatment trajectory materially less
well.

See:
`04_QA/PRIMARY_PREFIT_GATE.md`

This classification was made using pre-treatment evidence only.
