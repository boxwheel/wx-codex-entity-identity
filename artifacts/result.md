# GREEN — rare label collisions can shift constituent city trends by 0.10 °C/decade

## Headline result

In Berkeley Earth's Kaggle `GlobalLandTemperaturesByCity.csv`, **18 of 3,490 city-country labels (0.516%)** map to multiple coordinate pairs during 1950–2012. Of 38 coordinate-defined series meeting the frozen ≥80% coverage rule (all actually have 756/756 months), **four comparisons from two labels survive every preregistered check**:

| Label | Coordinate | Coordinate slope | Pooled-label slope | Pooled − coordinate | 95% block-bootstrap CI | Uncertainty-weighted difference | 1960–2012 difference |
|---|---:|---:|---:|---:|---:|---:|---:|
| Yichun, China | 28.13N, 113.64E | 0.096 | 0.196 | **+0.100** | [0.056, 0.147] | +0.095 | +0.115 |
| Yichun, China | 47.42N, 129.08E | 0.296 | 0.196 | **−0.100** | [−0.147, −0.056] | −0.070 | −0.115 |
| Haicheng, China | 40.99N, 123.55E | 0.219 | 0.132 | **−0.086** | [−0.119, −0.057] | −0.080 | −0.086 |
| Haicheng, China | 23.31N, 114.47E | 0.046 | 0.132 | **+0.086** | [0.057, 0.119] | +0.075 | +0.086 |

All slopes and differences are °C/decade. Trends are OLS slopes of monthly calendar-month anomalies. Intervals use a paired residual moving-block bootstrap (5-year blocks, 200 replicates, seed 2859). Uncertainty weighting is inverse squared Berkeley reported monthly uncertainty.

## Prior vs observed

**Prior:** collisions would be rare and no qualifying label would produce a material ≥0.05 °C/decade difference (75% confidence; refined expectation <1% collision prevalence). **Observed:** prevalence was indeed rare (0.516%), but Yichun and Haicheng produced robust 0.086–0.100 °C/decade shifts. This is outside the confident prior and therefore SURPRISING.

## Falsification and weakening evidence

- Six comparisons initially passed the primary threshold, but the two Luoyang comparisons weakened below 0.05 °C/decade after uncertainty weighting (0.044 and 0.049), so they are not headline survivors.
- Only 2/3,490 labels (0.057%) yielded fully robust material effects; this is a record-integrity edge case, not evidence of a broad global bias.
- A pooled label is the equal mean of coordinate rows for each month; it does not represent population, area, or a documented physical station network.
- Coordinate strings distinguish dataset rows but do not prove separate stations. Berkeley describes these legacy city products as rough, approximately 110-km-resolution estimates. The finding is therefore about **entity definitions in this file**, not municipal microclimates.
- The 200-replicate bootstrap makes interval endpoints reproducible but only moderately precise; rerunning with more replicates is an appropriate critique check.

## Provenance and novelty

Raw SHA-256: `9be86b51487f10e811a0ab43a75946739dfe7bea2342ddcd1f6bc48d51b8c493` (8,592,912 CSV rows including header; Kaggle download on 2026-07-11; dataset license reported by Kaggle: CC-BY-NC-SA-4.0). Exact row-level results are in `collision_trends.csv`; `summary.json`, the chart, and `analyze.py` reproduce the claim.

Targeted web searches for the exact dataset, duplicate city-country coordinates, Yichun, and Haicheng found no public source stating this label-pooling trend result. Berkeley's own documentation does state that its older city estimates are rough and spatially coarse, which supports the caveat but not the measured claim. Novelty is provisionally supported, not exhaustively proven.

**Verdict: GREEN.** The claim passed the frozen materiality, uncertainty, endpoint, coverage, and dependence-aware uncertainty rules.
