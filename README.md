# Berkeley Earth entity-identity experiment

Reproducible test of whether pooling Berkeley Earth city-country labels that map to multiple coordinate pairs materially alters temperature trends.

The frozen prior and decision rule are in `idea_prior.md`. Run:

```bash
python analyze.py /path/to/GlobalLandTemperaturesByCity.csv artifacts
```

The headline finding, exact table, chart, metrics, and run record are under `artifacts/`.
