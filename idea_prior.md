# Frozen hypothesis and registered prior

**Hypothesis:** At least one Berkeley Earth `City`–`Country` label maps to multiple coordinate pairs whose 1950–2012 monthly-anomaly trends differ enough that pooling rows by label changes the estimated trend by at least **0.05 °C/decade** relative to one or more coordinate-defined entities.

**Reference point / decision rule:** Define an entity either as (`City`, `Country`) or as (`City`, `Country`, `Latitude`, `Longitude`). For coordinate entities having at least 80% monthly coverage in 1950–2012, fit OLS to monthly calendar-month anomalies. A collision is *material* if the pooled label slope differs from any constituent coordinate slope by ≥0.05 °C/decade and the difference's 95% moving-block-bootstrap interval excludes zero. GREEN requires at least one material collision that survives a 1960–2012 endpoint sensitivity and inverse-variance weighting using Berkeley's reported uncertainty. Otherwise REFUTED.

**Registered prior before inspecting dataset rows:** Inherited from gated candidate C05: collisions will be rare and their aggregate effect negligible, with **75% confidence**. More specifically, I expect fewer than 1% of city-country labels to map to multiple coordinates, and no qualifying label to meet the materiality rule. These numerical refinements were frozen before reading the CSV.

The primary outcome is collision-level, not a claim about global or population-weighted climate. Coordinate strings are dataset identifiers, not proof of distinct physical stations; all conclusions will retain that caveat.
