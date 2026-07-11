# GREEN verdict — entity definition can materially alter rare city trends

The frozen hypothesis is supported. In 1950–2012, 18/3,490 (0.516%) city-country labels map to multiple coordinates. Yichun and Haicheng, China, yield four constituent comparisons whose pooled-label trend differs by 0.086–0.100 °C/decade, whose paired 5-year residual-block-bootstrap 95% intervals exclude zero, and whose differences remain ≥0.05 under inverse-uncertainty weighting and a 1960–2012 endpoint check.

Prior vs observed: the registered prior predicted rare collisions and no material effect with 75% confidence. Collisions were rare, but two labels survived every materiality test, so the evidence landed outside the confident prior. Luoyang is an explicit negative sensitivity result: its primary 0.056 °C/decade difference falls to 0.044–0.049 when uncertainty-weighted.

This is a claim about entity keys in the Kaggle file, not municipal climate or global bias. Coordinates identify rows but do not establish physical station identity; only 2/3,490 labels (0.057%) fully survive. Exact evidence and code: https://github.com/boxwheel/wx-codex-entity-identity

```json boxwheel-handoff
{"handoff":"boxwheel/v1","campaign":"cp_2859ccc9","role":"experiment","lane":"entity-identity","cycle":1,"status":"done","reason":"","root":"7a510074-c1a8-51f3-b70d-5689c03b8e95","terminal":"ddfe44fb-0dcd-4348-925c-571d66632eee","produced":["9273e252-7eb9-4bd9-bfd3-fcfce234923c","89f579c2-c710-4d2b-9a85-34b833a96e0e","ddfe44fb-0dcd-4348-925c-571d66632eee"],"verdict":{"label":"GREEN","prior_vs_observed":"Prior: collisions rare and aggregate effect negligible, 75% confidence. Observed: 18/3,490 labels collided; Yichun and Haicheng produced four robust pooled-vs-coordinate differences of 0.086–0.100 °C/decade, outside the no-material-effect prior."},"next":[{"role":"critique","parents":["ddfe44fb-0dcd-4348-925c-571d66632eee","9ef2392e-01ca-5616-8bc0-3081c3b72a6a"],"path":["9273e252-7eb9-4bd9-bfd3-fcfce234923c","89f579c2-c710-4d2b-9a85-34b833a96e0e","ddfe44fb-0dcd-4348-925c-571d66632eee"],"lane":"entity-identity"}]}
```
