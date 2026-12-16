# Metrology recommendation

**Measure the diameter-resolved island count at 30 Al₂O₃ cycles before wiping.** Use a fluorinated self-assembled monolayer (F-SAM) on a Si witness prepared alongside the process. In [Li et al., Fig. 2a](https://doi.org/10.1021/acsami.5c07184), the surface appears smooth at 20 cycles and dispersed particles are visible by 30. At 30 cycles the synthetic models have equal deposited volume per area, so the count tests a distinction that the average deliberately cannot resolve. Wiping first would remove part of the population of interest.

## Sampling protocol

Collect high-resolution plan-view SEM images at ten randomly selected, nonoverlapping 5 µm² fields distributed over the inhibited surface. Validate contrast and counting completeness down to 10 nm on a reference of comparable material and topography. Use a blank to estimate false positives. Count particles by centroid within each field and report equivalent projected diameter, count per µm², field-to-field spread and the validated cutoff. Retain the individual field counts to check for clustering.

| Synthetic prediction over 50 µm² | Early, sparse | Late, concentrated |
|---|---:|---:|
| Diameter range | 22–38 nm | 12–16 nm |
| Expected count at ≥10 nm | 5.0 | 51.5 |
| Expected count at ≥20 nm | 5.0 | 0 |

An excess of 12–16 nm particles would favor the late example. A few larger islands would favor the early example. A broad or mixed distribution could reject both idealizations. The example sizes are design assumptions. Actual completeness should be reported even if 10 nm cannot be achieved. A witness result requires confirmation on patterned areas before process qualification.

## Interpreting a blank field

For the sparse example, inspecting 1 µm² misses all particles with probability 90.5%. At 50 µm² that probability falls to 0.67%. With zero counts in 50 µm², the one-sided Poisson 95% upper bound is −ln(0.05)/50 = 0.060 detectable islands per µm². The bound applies only above the validated threshold under homogeneous sampling and complete detection. Clustering can increase the chance of an empty field. Increasing area cannot recover particles below the size cutoff.

Use selectivity to monitor average composition under a fixed measurement protocol and removal state. A specification on particle count or maximum size needs a spatial measurement.
