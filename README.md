# TfL Cycleway 6 Section B — Counterfactual Evaluation

## Overview

This project evaluates how robust estimated changes in monitored cycling volumes associated with the 2018 Cycleway 6 section-b intervention are to alternative counterfactual construction and adjustment methods.

**Research question:** How robust is the estimated change in cycling volumes associated with the 2018 Cycleway 6 section-b intervention to alternative counterfactual construction and adjustment methods?

The analysis deliberately does not report a single route-wide causal treatment-effect percentage. It evaluates site-level counterfactual differences, pre-treatment fit, donor sensitivity, spatial contamination and placebo robustness.

## Main result

The preferred top-10 comparison-adjusted 2019 gaps for the three primary sites are:

| Site | Location | Annual gap |
|---|---|---:|
| ML0049 | Farringdon Street | -9.4% |
| ML0066 | Farringdon Road (near station) | +12.3% |
| ML0073 | Gray's Inn Road (north) | -30.0% |

Signs are stable across top-5, top-10 and top-20 donor ensembles, but the direction differs between sites.

Fit-qualified placebo diagnostics indicate that ML0049 and ML0066 are not unusual relative to comparable placebo variation. ML0073 shows a comparatively unusual negative divergence, but the evidence does not support treating that result as definitive causal identification.

Supplementary analysis finds:

- ML0189 Greville Street: +95.8%, secondary because of weak full-history pre-fit;
- ML0190 Saffron Hill: +99.5%, secondary because of weak full-history pre-fit;
- ML0206 Warner Street: +29.5%, secondary nine-wave design, relatively unusual positive placebo divergence;
- ML0207 Pakenham Street: +4.3%, secondary nine-wave design, ordinary placebo variation.

The preferred interpretation is therefore **spatial heterogeneity and counterfactual sensitivity**, not a common route-wide effect.

## Explore the evidence

- [Full analytical report](05_Output/REPORT.md)
- [Reproduction pipeline](00_Control/REPRODUCTION_PIPELINE.md)
- [Reproducibility manifest](05_Output/REPRODUCIBILITY_MANIFEST.md)
- [Frozen analytical release (v1.0.0)](https://github.com/mackenziereading19/TfL-C6-Counterfactual-Evaluation/releases/tag/v1.0.0)

## Design

Cycleway 6 section b formally opened on 20 September 2018.

Temporal design:

- clean pre-treatment: 2014 Q1–2017 Q4;
- construction/transition: 2018 Q1–Q3;
- early post/transition sensitivity: 2018 Q4;
- primary post-treatment period: 2019 Q1–Q4.

The outcome is the summed TfL cycling count for private cycles and cycle-hire bikes across two directions and 64 quarter-hour intervals.

Seven treatment-associated monitoring locations were identified. Five have the complete 16-wave clean pre-history. Pre-outcome counterfactual-fit assessment retained ML0049, ML0066 and ML0073 as the primary evidence set. ML0189 and ML0190 remain secondary full-history sites. ML0206 and ML0207 have nine-wave histories and are analysed separately.

## Donor construction

Starting from 199 Central London candidate monitoring sites:

- 134 satisfied the strict treated-like measurement architecture;
- 37 were excluded by the primary spatial/network contamination screen;
- 97 remained admissible.

The primary spatial rule excludes sites within 1,000 m of a treated counter, together with explicitly connected Cycleway 6 phase-1 / Blackfriars corridor locations.

## Matching and estimator

Donor ranking uses pre-treatment data only:

- Pearson correlation;
- normalized RMSE;
- normalized trend difference;
- seasonal-profile RMSE.

Mean-level ratio is retained as a diagnostic.

Each series is normalized to its own clean pre-treatment mean. The preferred counterfactual is the equal-weight mean of the top 10 ranked donors. Top-5 and top-20 ensembles provide sensitivity checks.

Optimized synthetic weights are not used as the primary estimator because 97 potential donors relative to 16 pre-treatment waves creates substantial overfitting and non-uniqueness risk.

## Placebo robustness

Each of the 97 admissible donors is treated once as a placebo. Its remaining 96 candidates are reranked using the same pre-treatment procedure and a top-10 normalized counterfactual is constructed.

Real treatment results are compared only with placebo sites whose top-10 pre-period RMSE is less than or equal to the real treatment site's pre-period RMSE.

These placebo statistics are **post-outcome robustness diagnostics**, not randomization inference or randomized-treatment p-values.

## Reproducibility

The analytical pipeline is implemented in:

- `scripts/10_build_treated_panel.py`
- `scripts/20_build_structural_donor_universe.py`
- `scripts/30_apply_spatial_contamination.py`
- `scripts/40_build_pretreatment_diagnostics.py`
- `scripts/50_freeze_counterfactual_method.py`
- `scripts/60_estimate_primary_2019.py`
- `scripts/70_run_placebo_robustness.py`
- `scripts/80_run_supplementary_analysis.py`
- `scripts/90_build_publication_outputs.py`

Stages 10–80 reproduce 14 frozen canonical analytical outputs byte-for-byte. The full analytical manifest contains 53 verified entries. Publication outputs also pass their reproduction gate.

See `00_Control/REPRODUCTION_PIPELINE.md`, `00_Control/ANALYTICAL_FILE_SHA256.txt`, `04_QA/`, and `05_Output/`.

## Claim boundaries

- comparison-adjusted gap != proven causal effect;
- site-level change != route-wide effect;
- route heterogeneity != proven redistribution;
- positive site gap != mode shift;
- negative site gap != intervention harm;
- placebo extremeness != randomization inference;
- pre/post growth != counterfactual outperformance;
- no single route effect != no intervention impact;
- seven monitoring counters != seven independent treatments.

## Data licensing and public release

TfL's Transport Data Service licence was checked on 9 September 2026. It permits copying, publishing, distributing, transmitting and adapting TfL open data subject to the licence conditions and required attribution.

This repository nevertheless excludes the large raw quarterly source CSVs from Git version control as a repository-size and provenance decision. Source acquisition information and SHA-256 hashes are retained so the analytical inputs remain independently identifiable.

Required TfL attribution and the data-licensing boundary are documented in `NOTICE.md` and `DATA_LICENSE.md`.

This is an independent project and does not imply TfL endorsement.

## Licence

The original analytical software in `scripts/` is released under the MIT
License. See `LICENSE`.

That licence does not relicense Transport for London data, Ordnance Survey
material, Geomni material, trademarks, attribution notices, or other
third-party rights. See `DATA_LICENSE.md` and `NOTICE.md`.

## Status

- analytical interpretation: **FROZEN**
- full pipeline reproduction audit: **PASS**
- route-level pooling: **REJECTED**
- primary sites: **3**
- secondary full-history sites: **2**
- secondary short-history sites: **2**
