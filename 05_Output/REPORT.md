# Counterfactual Evaluation of TfL Cycleway 6 Section B

## Executive summary

This evaluation examines how robust changes in monitored cycling volumes following the 2018 Cycleway 6 section-b intervention are to the construction of an external counterfactual from comparable Central London monitoring locations.

The analysis goes beyond simple before-and-after comparison. It constructs a structurally compatible donor universe, excludes spatially contaminated comparison sites, ranks donors using pre-treatment behaviour only, estimates site-level counterfactual gaps, tests sensitivity to donor-ensemble size, and benchmarks the results against placebo locations.

The evidence does not support a single route-wide treatment-effect percentage.

For the three primary treatment locations, the preferred top-10 comparison-adjusted annual 2019 gaps are:

- ML0049 Farringdon Street: **-9.4%**
- ML0066 Farringdon Road near station: **+12.3%**
- ML0073 Gray's Inn Road north: **-30.0%**

The direction of each site's result is stable across top-5, top-10 and top-20 donor ensembles, but direction differs substantially between sites.

Fit-qualified placebo comparisons indicate that ML0049 and ML0066 are not unusual relative to comparable placebo variation. ML0073 is more unusual on the negative side, but its placebo result does not justify a definitive causal claim.

Supplementary sites provide further evidence of heterogeneity. ML0189 and ML0190 show very large positive gaps but have weaker full-history pre-treatment reconstruction. ML0206, using a nine-wave design, shows a +29.5% gap that is relatively unusual in its fit-qualified placebo distribution. ML0207 shows only +4.3% and is not unusual.

The most defensible conclusion is therefore that Cycleway 6 section b was followed by **spatially heterogeneous local changes whose interpretation depends materially on counterfactual construction**. These data do not support reducing the intervention to one route-wide causal percentage.

## 1. Evaluation question

The frozen research question is:

> How robust is the estimated change in cycling volumes associated with the 2018 Cycleway 6 section-b intervention to alternative counterfactual construction and adjustment methods?

This framing deliberately avoids treating a descriptive increase or decrease as automatically causal.

## 2. Intervention and temporal design

Cycleway 6 section b formally opened on 20 September 2018, following progressive construction during 2018.

The frozen temporal design is:

- 2014 Q1–2017 Q4: clean pre-treatment period
- 2018 Q1–Q3: construction / transition period
- 2018 Q4: early post / transition sensitivity
- 2019 Q1–Q4: primary post-treatment period

Pandemic-period observations are excluded from the primary analysis.

## 3. Outcome construction

The source data are TfL active-travel monitoring counts.

For each site and quarterly wave, the cycling outcome is the sum of:

- private cycles
- cycle-hire bikes

across:

- two directions
- 64 quarter-hour intervals
- a 16-hour survey day

The resulting measure is therefore a site-day cycling count for each monitoring wave.

## 4. Treatment locations and evidence hierarchy

Seven monitoring locations were classified as associated with the Cycleway 6 section-b alignment:

- ML0049 Farringdon Street
- ML0066 Farringdon Road near station
- ML0189 Greville Street
- ML0190 Saffron Hill
- ML0206 Warner Street
- ML0207 Pakenham Street
- ML0073 Gray's Inn Road north

Five sites have the complete 16-wave clean pre-treatment history.

Pre-outcome counterfactual-fit assessment retained three sites as the primary evidence set:

- ML0049
- ML0066
- ML0073

ML0189 and ML0190 remain secondary full-history sites because their pre-treatment reconstruction was weaker.

ML0206 and ML0207 have only nine clean pre-treatment waves and are analysed separately as secondary short-history sites.

No numerical pre-fit acceptance threshold had been prospectively preregistered. The primary/secondary split is therefore a frozen pre-outcome design judgement rather than a retrospectively invented mechanical rule.

## 5. Donor-universe construction

The candidate comparison universe begins with 199 Central London monitoring locations.

A strict measurement-architecture screen retains only sites that match the treated counters' observational structure.

This produces:

- 199 initial Central candidates
- 134 structurally compatible donor sites
- 37 primary spatial/network exclusions
- 97 admissible donor sites

The primary spatial exclusion removes sites within 1,000 m of any treated counter.

Three explicitly connected Cycleway 6 phase-1 / Blackfriars corridor locations are also flagged, producing 37 unique exclusions.

Sensitivity indicators are retained for 500 m and 1,500 m buffers.

Spatial admissibility reduces obvious contamination but does not prove the remaining donor sites are unaffected by other transport, streetscape or land-use interventions.

## 6. Pre-treatment matching

For each full-history treatment site, all 97 admissible donors are evaluated using only the 16 clean pre-treatment waves.

The matching diagnostics are:

1. Pearson correlation
2. normalized RMSE
3. normalized linear-trend difference
4. seasonal-profile RMSE

A mean-level ratio is also retained diagnostically.

Each of the four matching criteria is ranked independently. The ranks are summed to produce the composite pre-fit score, with normalized RMSE used as a tie-breaker.

This yields 485 treatment-donor diagnostic pairs.

## 7. Counterfactual estimator

Each treatment and donor time series is normalized to its own clean pre-treatment mean.

The preferred estimator is the equal-weight mean of the top 10 ranked donors.

Sensitivity analyses use:

- top 5 donors
- top 10 donors
- top 20 donors

Optimized synthetic-control weights are not used as the primary estimator because the number of potential donors is large relative to the number of pre-treatment waves, creating substantial risk of overfitting and non-unique solutions.

## 8. Pre-treatment fit

Top-10 pre-treatment performance for the five full-history treatment sites is:

| Site | Pre-RMSE | Pre-correlation | Evidence class |
|---|---:|---:|---|
| ML0049 | 0.0962 | 0.8487 | Primary |
| ML0066 | 0.1206 | 0.7591 | Primary |
| ML0073 | 0.0941 | 0.8319 | Primary |
| ML0189 | 0.2002 | 0.6521 | Secondary |
| ML0190 | 0.1561 | 0.5712 | Secondary |

The three primary sites display materially stronger reconstruction overall than ML0189 and ML0190.

## 9. Primary 2019 results

### ML0049 — Farringdon Street

Preferred top-10 annual gap:

**-9.4%**

Quarter-level top-10 gaps:

- Q1: +0.4%
- Q2: -18.6%
- Q3: -18.2%
- Q4: +2.9%

Q2–Q4 gap:

**-12.2%**

Sensitivity:

- top 5: -5.9%
- top 10: -9.4%
- top 20: -8.0%

The negative annual direction is stable, although the magnitude is not unusual relative to fit-qualified placebo variation.

### ML0066 — Farringdon Road near station

Preferred top-10 annual gap:

**+12.3%**

Quarter-level top-10 gaps:

- Q1: -15.9%
- Q2: +20.3%
- Q3: +21.4%
- Q4: +21.3%

Q2–Q4 gap:

**+21.0%**

Sensitivity:

- top 5: +13.4%
- top 10: +12.3%
- top 20: +6.2%

The positive annual direction is stable, but the estimate is not unusual relative to fit-qualified placebo variation.

### ML0073 — Gray's Inn Road north

Preferred top-10 annual gap:

**-30.0%**

Quarter-level top-10 gaps:

- Q1: -33.2%
- Q2: -12.4%
- Q3: -34.1%
- Q4: -42.3%

Q2–Q4 gap:

**-29.1%**

Sensitivity:

- top 5: -28.6%
- top 10: -30.0%
- top 20: -23.5%

The negative divergence is large and stable across ensemble sizes.

## 10. Placebo diagnostics

Each of the 97 admissible donor sites is treated once as a placebo treatment.

For each placebo:

1. that site is removed from its own donor candidate pool
2. the remaining 96 sites are ranked using the same pre-treatment diagnostics
3. a top-10 equal-weight normalized counterfactual is constructed
4. the same 2019 annual gap definition is applied

The full placebo annual-gap distribution is broad:

- 5th percentile: approximately -26.2%
- 10th percentile: approximately -19.1%
- 25th percentile: approximately -10.4%
- median: approximately +0.3%
- 75th percentile: approximately +11.5%
- 90th percentile: approximately +34.7%
- 95th percentile: approximately +41.4%

This shows that sizable comparison-adjusted gaps can occur among non-treatment monitoring sites under the same observational design.

For treatment-site comparisons, only placebos with pre-treatment RMSE less than or equal to the actual treatment site's pre-treatment RMSE are retained.

### ML0049

- actual annual gap: -9.4%
- actual pre-RMSE: 0.0962
- qualified placebos: 19
- placebos at least as extreme: 11
- descriptive extremeness: 0.6000
- signed percentile: 31.6%

### ML0066

- actual annual gap: +12.3%
- actual pre-RMSE: 0.1206
- qualified placebos: 38
- placebos at least as extreme: 15
- descriptive extremeness: 0.4103
- signed percentile: 84.2%

### ML0073

- actual annual gap: -30.0%
- actual pre-RMSE: 0.0941
- qualified placebos: 17
- placebos at least as extreme: 1
- descriptive extremeness: 0.1111
- signed percentile: 0%

The Gray's Inn Road result is therefore comparatively unusual relative to similarly well-fitted placebos.

However, these diagnostics were specified after the primary outcomes had been inspected. They are post-outcome robustness evidence, not preregistered randomization inference.

## 11. Supplementary full-history evidence

### ML0189 — Greville Street

- clean pre-treatment waves: 16
- annual comparison-adjusted gap: **+95.8%**

### ML0190 — Saffron Hill

- clean pre-treatment waves: 16
- annual comparison-adjusted gap: **+99.5%**

Both results are large, but both sites had materially weaker pre-treatment reconstruction.

Their large positive post-treatment differences are therefore not a reason to promote them retrospectively into the primary evidence set.

## 12. Supplementary short-history evidence

ML0206 and ML0207 each have nine clean pre-treatment waves and are analysed under their own short-history designs.

### ML0206 — Warner Street

- pre-waves: 9
- pre-RMSE: 0.1599
- pre-correlation: 0.9480
- annual comparison-adjusted gap: **+29.5%**
- qualified placebos: 76
- placebos at least as extreme: 6
- descriptive extremeness: 0.0909
- signed percentile: 93.4%

Warner Street therefore shows a relatively unusual positive supplementary divergence.

### ML0207 — Pakenham Street

- pre-waves: 9
- pre-RMSE: 0.0623
- pre-correlation: 0.7963
- annual comparison-adjusted gap: **+4.3%**
- qualified placebos: 12
- placebos at least as extreme: 9
- descriptive extremeness: 0.7692
- signed percentile: 66.7%

Pakenham Street is not unusual relative to its fit-qualified placebo distribution.

## 13. Interpretation

The evidence is inconsistent with a uniform route-wide response.

Across primary sites, one estimate is positive and two are negative. Supplementary evidence adds several positive site-level divergences, including one relatively unusual short-history result.

The appropriate conclusion is therefore spatial heterogeneity rather than a single common effect.

Possible explanations include:

- local route redistribution
- route-choice differences
- construction and transition effects
- background cycling growth differences
- land-use change
- local network context
- residual counterfactual misspecification

The present analysis cannot distinguish reliably between these mechanisms.

In particular:

**route heterogeneity does not prove redistribution.**

## 14. Relationship to descriptive pre/post evidence

These counterfactual results do not necessarily contradict descriptive evidence showing cycling growth after Cycleway 6.

A monitoring location can increase relative to its own historical baseline while performing below its external counterfactual if comparable Central London locations increased more rapidly.

Therefore:

**pre/post growth is not equivalent to counterfactual outperformance.**

## 15. Limitations

### Observational design

Treatment was not randomized. Matching cannot eliminate all time-varying confounding.

### Small primary evidence set

Only three monitoring locations meet the frozen primary evidence standard.

### Spatial dependence

The seven monitoring counters are not seven independent treatment assignments.

### Other interventions

Admissible donor locations may have experienced other transport or urban changes not captured by the contamination screen.

### Monitoring frequency

Quarterly site-day observations are repeated snapshots rather than continuous flow measurements.

### Counterfactual validity

Strong pre-treatment fit improves credibility but does not establish causal identification.

### Post-outcome placebo specification

The placebo diagnostics were added after viewing the treatment outcomes.

### Short-history comparability

ML0206 and ML0207 use nine-wave designs and are not directly equivalent to the 16-wave full-history evidence.

## 16. Conclusion

Cycleway 6 section b was followed by highly heterogeneous changes in monitored cycling volumes across its alignment.

After adjustment using pre-treatment-matched Central London comparison locations, most primary site-level differences were not unusual relative to placebo variation. Gray's Inn Road showed a comparatively unusual negative divergence, while supplementary Warner Street showed a comparatively unusual positive divergence.

The analysis therefore rejects route-level pooling as the primary summary.

The defensible conclusion is that **counterfactual choice, local network context and spatial heterogeneity materially affect inference about the intervention**.

This does not imply that Cycleway 6 had no effect. It means that these observational monitoring data do not support reducing the intervention to one route-wide causal treatment-effect percentage.

## 17. Claim boundaries

- comparison-adjusted gap != proven causal effect
- site-level change != route-wide effect
- route heterogeneity != proven redistribution
- positive site gap != mode shift
- negative site gap != intervention harm
- placebo extremeness != randomization inference
- pre/post growth != counterfactual outperformance
- no single route effect != no intervention impact
- seven monitoring counters != seven independent treatments
