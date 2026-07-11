# Berkeley Earth entity-identity experiment

Reproducible test of whether pooling Berkeley Earth city-country labels that map to multiple coordinate pairs materially alters temperature trends.

The frozen prior and decision rule are in `idea_prior.md`. Run:

```bash
python analyze.py /path/to/GlobalLandTemperaturesByCity.csv artifacts
```

The headline finding, exact table, chart, metrics, and run record are under `artifacts/`.

## Independent Layer-3 critique

Independent Layer-3 reproduction for campaign `cp_2859ccc9`. The check downloads the pinned Berkeley Earth Kaggle CSV separately, verifies its SHA-256, reruns the experiment's published code, and applies 10,000-replicate block-length and multiplicity sensitivity checks.

Run from this directory after placing `GlobalLandTemperaturesByCity.csv` at `../data/`:

```bash
python independent_check.py
```

The frozen reviewer prior is in `REVIEW_PRIOR.md`; exact sensitivity outputs are in `independent_results.json`.
