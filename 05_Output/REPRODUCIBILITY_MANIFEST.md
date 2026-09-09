# Reproducibility Manifest

## Status

- full pipeline reproduction audit: **PASS**
- analytical interpretation: **FROZEN**
- analytical decisions changed by reproduction backfill: **NO**
- canonical analytical files modified by reproduction backfill: **NO**

## Environment

- `requirements.txt` — `48ee9dbf164ec7438470efa7b3847688dc1010a88d020a7777ace4934c1fcace`
- `environment-lock.txt` — `27a96fd1dbd91fc920bcb79f3c48a1b42ac9cf9bdc1fc4e43778e12ec4bc0dfe`

The reproduction environment is captured by the project-local Python environment and the frozen dependency lock.

## Canonical analytical manifest

`00_Control/ANALYTICAL_FILE_SHA256.txt` contains 53 frozen source, analytical and QA entries.

The full-pipeline audit verified all 53 entries successfully.

## Reproduction sequence

```text
10 -> 20 -> 30 -> 40 -> 50 -> 60 -> 70 -> 80 -> 90
```

## Stage 10

Script: `scripts/10_build_treated_panel.py`

Script SHA-256: `2588180f3834d52305c54a88548b47b1ca6b5eb85bf0ca8c77dbf6767145913b`

Inputs:

- `01_Source/raw/counts/*.csv`

Outputs:

- `02_Data/treated_site_wave_panel.csv` — `44612de61ade5ea5e88c669621a90b721502cea7095b7e136e287cd33aa85173`

QA: `04_QA/STAGE_10_REPRODUCTION_QA.md`

QA SHA-256: `404b629452dcbce56cc4ee29961ed3f7e5bc0be40144c2c888288877d11c3638`

## Stage 20

Script: `scripts/20_build_structural_donor_universe.py`

Script SHA-256: `07fb003e4b382895915cb90acd40e7d5574ae24288c929cf6f6cff0e488828b7`

Inputs:

- `01_Source/raw/1_Monitoring_locations.csv`
- `01_Source/raw/2_Availability_matrix.csv`
- `01_Source/raw/counts/*.csv`

Outputs:

- `02_Data/structural_donor_universe.csv` — `d3b7dd216b0be8cb3a037ce4a75ed75305fe6f6ab891043cb82e21ecac2843a5`

QA: `04_QA/STAGE_20_REPRODUCTION_QA.md`

QA SHA-256: `8d559f1acb5e8feaed59d6647b2698b4f9d59b4516b1289c4db38daffec08d63`

## Stage 30

Script: `scripts/30_apply_spatial_contamination.py`

Script SHA-256: `0a0818b86caab31341397ab365757a0314ea3c31f3cb878e7f466ea82207230f`

Inputs:

- `02_Data/structural_donor_universe.csv`

Outputs:

- `02_Data/spatial_contamination_screen.csv` — `e0360227ab9797450d3ba8ca2a8818e6f25112463a5a74cbcd99265fa43ae681`
- `02_Data/admissible_donor_pool.csv` — `0413798d71146af745b2bb79a3f5a3f04e2f440d206aaa7268a31d88eeea5cbd`

QA: `04_QA/STAGE_30_REPRODUCTION_QA.md`

QA SHA-256: `48fe5bea957498332d44ef9f9e9848429704d18620b7847a8561c5b1fcaee220`

## Stage 40

Script: `scripts/40_build_pretreatment_diagnostics.py`

Script SHA-256: `de04318f01fc6de1dbd15e2e188cc7536c51c80b43e4433165bbac0e887cf104`

Inputs:

- `02_Data/treated_site_wave_panel.csv`
- `02_Data/admissible_donor_pool.csv`
- `01_Source/raw/counts/*.csv`

Outputs:

- `03_Analysis/pre_treatment_donor_diagnostics.csv` — `d434e9f213537c268a10487776fa6430ff99372af9bb173e5e4cfd23be80b072`

QA: `04_QA/STAGE_40_REPRODUCTION_QA.md`

QA SHA-256: `b1e0c648c125f8b335674f9283115b029641caed07af6a1420615c11d69c3591`

## Stage 50

Script: `scripts/50_freeze_counterfactual_method.py`

Script SHA-256: `3d295042a51cd9c135c50ae702134d8b7eb5287a71d792c2440085bf8add21e2`

Inputs:

- `03_Analysis/pre_treatment_donor_diagnostics.csv`
- `02_Data/treated_site_wave_panel.csv`
- `01_Source/raw/counts/*.csv`

Outputs:

- `03_Analysis/frozen_primary_donor_sets.csv` — `f7623dfe103445fc22f0b8d40f7f4ad3b9b9a2cfd46e8315a33b633773b1f0e1`
- `03_Analysis/pre_treatment_ensemble_validation.csv` — `57fa8a257b2c66ac272467eba58c5f96d2be4be5dba303d12de954adc19acbe6`

QA: `04_QA/STAGE_50_REPRODUCTION_QA.md`

QA SHA-256: `91546a7536d0ba12a5f8d11b528c77e0df718d0727c9178e20148521979f3e8e`

## Stage 60

Script: `scripts/60_estimate_primary_2019.py`

Script SHA-256: `24bbc8051ce4bd4bdbc6747e3b3e12b5728cf73f7a1bed50526be48975dfab8a`

Inputs:

- `02_Data/treated_site_wave_panel.csv`
- `03_Analysis/pre_treatment_donor_diagnostics.csv`
- `01_Source/raw/counts/*.csv`

Outputs:

- `03_Analysis/primary_2019_counterfactual_results.csv` — `d266955c46ca89be050f576f0d11cebfa4125686af615e0e23b3a8b7d2e02e7b`
- `03_Analysis/primary_2019_site_summary.csv` — `558d939f5ac485cb193f09b521eec002a5243ff3ac238ac734af3e54853572f5`

QA: `04_QA/STAGE_60_REPRODUCTION_QA.md`

QA SHA-256: `37d102094be8d5330a1242ebef097838252f81108603b17b2824b493f8de6a9d`

## Stage 70

Script: `scripts/70_run_placebo_robustness.py`

Script SHA-256: `1ff5653f4dd7eb376a197c1338736cc0aff0be3de4257efe415a0eeb98b2f1a4`

Inputs:

- `02_Data/admissible_donor_pool.csv`
- `01_Source/raw/counts/*.csv`
- `03_Analysis/primary_2019_site_summary.csv`
- `03_Analysis/pre_treatment_ensemble_validation.csv`

Outputs:

- `03_Analysis/placebo_counterfactual_diagnostics.csv` — `74c1694080aa8f5486b9139ff889906739bb8d372fccfc3466507bb9511d4d6a`
- `03_Analysis/placebo_extremeness_summary.csv` — `64eb6c14f8fdda4aaecaffafa93204da8829f1c733399ce9ac48eaffaacfe4a7`

QA: `04_QA/STAGE_70_REPRODUCTION_QA.md`

QA SHA-256: `ef9cf1adf7e50eacbfe05c8f3de26b760bc91e85efc7725e749d750e089f1df7`

## Stage 80

Script: `scripts/80_run_supplementary_analysis.py`

Script SHA-256: `69c6924acc375e9f87a98d6e597f50af81a4da375805c9e8909afc07194a8798`

Inputs:

- `02_Data/treated_site_wave_panel.csv`
- `03_Analysis/pre_treatment_donor_diagnostics.csv`
- `02_Data/admissible_donor_pool.csv`
- `01_Source/raw/counts/*.csv`

Outputs:

- `03_Analysis/supplementary_treated_site_results.csv` — `a6cf9e7bfa4f0d8a315ae182a06c808a2b4662fb8feb592de9792d22673b2fc8`
- `03_Analysis/short_history_placebo_diagnostics.csv` — `d1993d65d274d429238732253be203e741614d7c690b7697cb53f7ce0eb1b4ac`
- `03_Analysis/short_history_placebo_summary.csv` — `a9ccaadd1a0c4977e03e7f543377544e52dcdbf19f4f921e5d80436520420462`

QA: `04_QA/STAGE_80_REPRODUCTION_QA.md`

QA SHA-256: `9b7c217e18d0ca009c471d51764b82b7cd395eb80bd56fa5b938b0831158a556`

## Stage 90

Script: `scripts/90_build_publication_outputs.py`

Script SHA-256: `bcc74841882eaf5956c954eb43c9413565f4eb8bb216fba0defd48bfdb6bbe84`

Inputs:

- `03_Analysis/*.csv`

Outputs:

- `05_Output/figures/01_primary_site_effects.png` — `788043629b80f0c2934663350a3d21a3f68a5a15518b01d7199f80465890fe75`
- `05_Output/figures/02_placebo_distribution.png` — `bc367dc1178ff017a36ba15d095411ea287d0ce7a640c42848d0a9151af3ee3e`
- `05_Output/figures/03_all_treated_site_results.png` — `bde68f5963fc47b97c593ef4d545e2b23c9436dad9b3be6ddbacc42bf058d42e`
- `05_Output/figures/04_primary_prefit_validation.png` — `35636701dd6d5e322ac4302fc718175954b7100680f1c27f5b10b4e6de37e684`
- `05_Output/tables/treated_site_results_summary.csv` — `6ca1ae0b90e35f8b15d8be782d1dbf9fc364fac4ac2f7211da20c7f49eceb1b4`

QA: `04_QA/PUBLICATION_REPRODUCIBILITY_QA.md`

QA SHA-256: `b2d845ed9e5b660eaa37787e743d422f388fbbac0f61cf18d009e082be931859`

## Byte-identical analytical reproduction

Stages 10–80 reproduce 14 frozen canonical analytical outputs byte-for-byte.

The verified canonical/reproduction pairs are:

- `02_Data/treated_site_wave_panel.csv` == `04_QA/analytical_reproduction/stage10/treated_site_wave_panel.csv` — `44612de61ade5ea5e88c669621a90b721502cea7095b7e136e287cd33aa85173`
- `02_Data/structural_donor_universe.csv` == `04_QA/analytical_reproduction/stage20/structural_donor_universe.csv` — `d3b7dd216b0be8cb3a037ce4a75ed75305fe6f6ab891043cb82e21ecac2843a5`
- `02_Data/spatial_contamination_screen.csv` == `04_QA/analytical_reproduction/stage30/spatial_contamination_screen.csv` — `e0360227ab9797450d3ba8ca2a8818e6f25112463a5a74cbcd99265fa43ae681`
- `02_Data/admissible_donor_pool.csv` == `04_QA/analytical_reproduction/stage30/admissible_donor_pool.csv` — `0413798d71146af745b2bb79a3f5a3f04e2f440d206aaa7268a31d88eeea5cbd`
- `03_Analysis/pre_treatment_donor_diagnostics.csv` == `04_QA/analytical_reproduction/stage40/pre_treatment_donor_diagnostics.csv` — `d434e9f213537c268a10487776fa6430ff99372af9bb173e5e4cfd23be80b072`
- `03_Analysis/frozen_primary_donor_sets.csv` == `04_QA/analytical_reproduction/stage50/frozen_primary_donor_sets.csv` — `f7623dfe103445fc22f0b8d40f7f4ad3b9b9a2cfd46e8315a33b633773b1f0e1`
- `03_Analysis/pre_treatment_ensemble_validation.csv` == `04_QA/analytical_reproduction/stage50/pre_treatment_ensemble_validation.csv` — `57fa8a257b2c66ac272467eba58c5f96d2be4be5dba303d12de954adc19acbe6`
- `03_Analysis/primary_2019_counterfactual_results.csv` == `04_QA/analytical_reproduction/stage60/primary_2019_counterfactual_results.csv` — `d266955c46ca89be050f576f0d11cebfa4125686af615e0e23b3a8b7d2e02e7b`
- `03_Analysis/primary_2019_site_summary.csv` == `04_QA/analytical_reproduction/stage60/primary_2019_site_summary.csv` — `558d939f5ac485cb193f09b521eec002a5243ff3ac238ac734af3e54853572f5`
- `03_Analysis/placebo_counterfactual_diagnostics.csv` == `04_QA/analytical_reproduction/stage70/placebo_counterfactual_diagnostics.csv` — `74c1694080aa8f5486b9139ff889906739bb8d372fccfc3466507bb9511d4d6a`
- `03_Analysis/placebo_extremeness_summary.csv` == `04_QA/analytical_reproduction/stage70/placebo_extremeness_summary.csv` — `64eb6c14f8fdda4aaecaffafa93204da8829f1c733399ce9ac48eaffaacfe4a7`
- `03_Analysis/supplementary_treated_site_results.csv` == `04_QA/analytical_reproduction/stage80/supplementary_treated_site_results.csv` — `a6cf9e7bfa4f0d8a315ae182a06c808a2b4662fb8feb592de9792d22673b2fc8`
- `03_Analysis/short_history_placebo_diagnostics.csv` == `04_QA/analytical_reproduction/stage80/short_history_placebo_diagnostics.csv` — `d1993d65d274d429238732253be203e741614d7c690b7697cb53f7ce0eb1b4ac`
- `03_Analysis/short_history_placebo_summary.csv` == `04_QA/analytical_reproduction/stage80/short_history_placebo_summary.csv` — `a9ccaadd1a0c4977e03e7f543377544e52dcdbf19f4f921e5d80436520420462`

## Frozen publication outputs

- `05_Output/figures/01_primary_site_effects.png` — `788043629b80f0c2934663350a3d21a3f68a5a15518b01d7199f80465890fe75`
- `05_Output/figures/02_placebo_distribution.png` — `bc367dc1178ff017a36ba15d095411ea287d0ce7a640c42848d0a9151af3ee3e`
- `05_Output/figures/03_all_treated_site_results.png` — `bde68f5963fc47b97c593ef4d545e2b23c9436dad9b3be6ddbacc42bf058d42e`
- `05_Output/figures/04_primary_prefit_validation.png` — `35636701dd6d5e322ac4302fc718175954b7100680f1c27f5b10b4e6de37e684`
- `05_Output/tables/treated_site_results_summary.csv` — `6ca1ae0b90e35f8b15d8be782d1dbf9fc364fac4ac2f7211da20c7f49eceb1b4`
- `05_Output/FINAL_INTERPRETATION.md` — `88d91b0f907195e1a98178e21936082e225c2c3532da2ef42aa78a19f2b440f3`
- `README.md` — `eaebf2aabe9bc05bbd3ca703142e8af01abb5fd2029246955b38779c7f3715f0`
- `05_Output/REPORT.md` — `734bed65d63ac50a85af103e2a0a4152eab217343463cbab960f96eef052076b`

## Interpretation boundary

Successful numerical reproduction does not strengthen the causal status of the observational design.

The frozen interpretation retains these boundaries:

- comparison-adjusted gap != proven causal effect
- site-level change != route-wide effect
- route heterogeneity != proven redistribution
- positive site gap != mode shift
- negative site gap != intervention harm
- placebo extremeness != randomization inference
- pre/post growth != counterfactual outperformance
- no single route effect != no intervention impact
- seven monitoring counters != seven independent treatments

## Backfill disclosure

Stages 10–80 were backfilled after the original analytical decisions had been made.

Their purpose is reproduction of the frozen analytical state, not retrospective redesign.

The backfilled implementations were first written into QA reproduction directories and required byte-identical agreement with the canonical analytical outputs.

## Placebo timing disclosure

The full-history and short-history placebo procedures were specified after the relevant treatment outcomes had been inspected.

They are therefore post-outcome robustness diagnostics and not preregistered randomization inference.

## Public-release boundary

TfL's Transport Data Service licence was checked on 9 September 2026.

The current licence permits copying, publishing, distributing, transmitting and adapting TfL open data subject to its conditions and attribution requirements.

The public repository nevertheless excludes the large raw quarterly source CSV files from Git version control for repository-size and provenance reasons.

Source acquisition information and frozen SHA-256 hashes are retained.

See `DATA_LICENSE.md` and `NOTICE.md`.

This independent project must not imply TfL endorsement.

