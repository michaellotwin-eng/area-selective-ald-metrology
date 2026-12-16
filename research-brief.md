# Limits of selectivity as a defect metric

**Research brief · Evidence and test design**

Li et al. define selectivity as the difference in atomic composition between growth and non-growth surfaces divided by the sum, S = (R_gs − R_ns)/(R_gs + R_ns). With S expressed as a fraction, the observable constrains R_ns/R_gs = (1 − S)/(1 + S). It contains no spatial coordinates or particle counts.

## Verified evidence

| Experiment | Before wiping | After wiping |
|---|---|---|
| Patterned Cu/SiO₂ with F-SAM inhibition, 30 Al₂O₃ cycles [1, Fig. 3b–c] | 63.2% selectivity | 99.9% selectivity |
| F-SAM on Si, 25 cycles [1, Fig. 1d–e] | 13.1% Al/(Al + Si) by XPS | Below detection (<0.1%) |
| F-SAM on Si, 40 cycles [1, Fig. 1e] [2, Fig. S4] | Separate morphology measurements | 1.21% Al/(Al + Si) and approximately 0.1 nm of remaining film |

The patterned comparison implies composition ratios of approximately 0.226 and 0.00050, respectively, using rounded selectivities. Neither ratio estimates the fraction of particles removed. A near-zero thickness read from Fig. S4 has a visual uncertainty of about ±0.15 nm. The entire series is **after wiping**. Combining its values with as-deposited XPS would conflate growth, removal and instrument response.

## Analysis plan and decision point

1. Fit both birth schedules to the same pre-wipe F-SAM composition series in Fig. 1d. Preserve nondetects as censored observations. Check the effect of reading uncertainty on the fits.
2. In a separate synthetic calculation, equate total island volume per area at cycle 30. For similar shapes, that amount scales with number density times the third moment of diameter. Equal amounts permit different counts and size distributions.
3. Vary the diameter cutoff and sampled area independently. Report the chance of seeing at least one particle and the chance of missing the entire population.
4. Obtain one size-resolved count on an unwiped F-SAM witness at cycle 30. Fig. 2a shows a smooth surface at 20 cycles and dispersed particles at 30. A count at 30 tests the two histories directly while particles are still distinguishable. Calibrate detection before interpreting an empty field.

## Primary sources

1. C. Li et al., [Burst Nucleation in Area-Selective Atomic Layer Deposition](https://doi.org/10.1021/acsami.5c07184), *ACS Applied Materials & Interfaces* **17**, 43777–43785 (2025). See Results and Discussion around Figs. 1–3.
2. [Supporting information](https://doi.org/10.1021/acsami.5c07184.s001), Fig. S4, p. S5.

<!-- Research brief on selectivity and sparse defect detection. -->
