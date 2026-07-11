# GREEN independent critique — two label collisions survive reproduction

## Blind prior and verdict

Before reading downstream results, I expected collisions to exist but no qualifying collision to survive all frozen checks, with 70% confidence. The observed Yichun and Haicheng survivors contradict that prior. **Verdict: GREEN**, narrowly as a fact about entity keys in this CSV—not stations, municipal climates, or global bias.

## Independent reproduction

I independently downloaded `GlobalLandTemperaturesByCity.csv`; SHA-256 was `9be86b51487f10e811a0ab43a75946739dfe7bea2342ddcd1f6bc48d51b8c493`. The published `analyze.py` reproduced exactly: 3,490 labels, 18 collision labels (0.515759%), 38 coordinate comparisons, six primary passes, four all-check passes, and maximum absolute difference 0.1002282325 °C/decade.

An independent implementation recovered Yichun ±0.1002282325 and Haicheng ±0.0863768923 °C/decade. With 10,000 residual moving-block replicates, 95% intervals excluded zero for 3-, 5-, and 10-year blocks. Even exploratory Bonferroni-equivalent 99.868% intervals over 38 comparisons excluded zero: Yichun [0.0145, 0.1819] and Haicheng [0.0300, 0.1428] in the positive direction (negative constituents are symmetric). Thus the result is not explained by 200-replicate Monte Carlo noise or unadjusted scanning alone.

## Failure-mode audit

- The hypothesis, threshold, endpoint, coverage, weighting, and bootstrap rules were registered on the idea node before the result artifact. Selection was across all 38 eligible comparisons, not a hidden subset; the stronger simultaneous-interval sensitivity still passes.
- Complete 756/756-month panels eliminate composition drift within 1950–2012. Pooling each two-coordinate label makes paired comparisons dependent and produces symmetric constituent results; there are **two independent label-level findings**, not four independent discoveries.
- The pooled uncertainty is computed as RMS constituent uncertainty, not the standard error of an independent mean. Because both surviving labels have a constant two-row monthly composition, the omitted constant scale factor does not alter weighted slopes; independence is not established, so this remains a sensitivity weight rather than a probabilistic pooled uncertainty.
- The claim is appropriately bounded: coordinates are file identifiers, the legacy city product is a rough ~110-km estimate, and only 2/3,490 labels fully survive. It cannot identify stations or establish geographic climate differences.

## Five-axis scorecard

- **TRUE — pass.** Raw hash, counts, slopes, filters, and central survivors reproduce; stronger block and multiplicity sensitivities pass.
- **NOVEL — pass (provisional).** Independent searches found Berkeley documentation on rough city estimates and source duplication, but no public statement of the Yichun/Haicheng label-pooling trend result.
- **SURPRISING — pass.** The path's pre-result 75%-confidence no-material-effect prior and my blind 70%-confidence prior were both contradicted.
- **HONEST — pass.** Definitions, denominators, complete-panel coverage, uncertainty, negative Luoyang sensitivity, rarity, and scope caveats are reported. The four comparisons should be described as two label-level findings.
- **CLEAR — pass.** The first text artifact states the claim, exact values, units, method, caveats, and verdict without opening another file; the rendered chart is legible.

## Buildable revision proposals

1. Add a label-level table with one row per collision, explicitly counting two discoveries and treating paired constituent signs as deterministic symmetry.
2. Replace RMS pooled uncertainty with an explicit covariance sensitivity spanning perfect correlation to independence, and label weighting as sensitivity rather than inverse-variance inference.
3. Add family-wise simultaneous intervals and 10,000+ bootstrap replicates to the canonical artifact, with 3/5/10-year block sensitivity.
4. Crosswalk the two coordinate strings to Berkeley gridded-cell/city metadata; test whether collisions are duplicated names assigned to distinct grid estimates, without claiming station identity.

Novelty sources checked: Berkeley Earth Data Overview, https://berkeleyearth.org/data/ ; Berkeley Earth Temperature Station List, https://berkeleyearth.org/temperature-station-list/ .
