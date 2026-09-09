# Publication Reproducibility QA

PUBLICATION_REPRODUCIBILITY_GATE=PASS

## Scope

Publication-facing figures and the treated-site summary table were rebuilt
from frozen analytical outputs using:

`scripts/90_build_publication_outputs.py`

The rebuild was written to:

`04_QA/publication_reproduction/`

No frozen analytical input was modified.

## Environment

System Python:
Python 3.14.6

Project environment:

`.venv/`

Minimal declared dependency file:

`requirements.txt`

Exact installed environment snapshot:

`environment-lock.txt`

## Deterministic output check

The following regenerated outputs matched the SHA-256 hashes of the
publication copies exactly:

- 01_primary_site_effects.png
- 02_placebo_distribution.png
- 03_all_treated_site_results.png
- 04_primary_prefit_validation.png
- treated_site_results_summary.csv

## Boundary

PUBLICATION_REBUILD != ANALYTICAL_RERUN

ANALYTICAL_DECISIONS_CHANGED=NO
