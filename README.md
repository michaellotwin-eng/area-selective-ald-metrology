# Sparse defects in area-selective atomic layer deposition

**A high selectivity measurement alone cannot establish a low particle count.** The same deposited volume can be distributed among a few large islands or many small ones. A size cutoff can even reverse which surface appears cleaner.

[Notebook](selectivity.ipynb) · [Source data](observations.csv) · [Metrology recommendation](metrology.md) · [Research brief](research-brief.md)

## Composition measurements and selectivity

Li et al. [1, Fig. 3b–c] define selectivity as

$$S_X = (R_{gs}-R_{ns})/(R_{gs}+R_{ns}),$$

where the two R values are atomic compositions on growth and non-growth surfaces. On patterned Cu/SiO₂ with F-SAM inhibition, the reported selectivity after 30 Al₂O₃ cycles was **63.2% before wiping** and **99.9% after wiping**. The latter describes the residual material. Neither measurement establishes a particle removal fraction or a maximum island size.

On separate F-SAM-modified Si witnesses [1, Fig. 1d–e], the Al/(Al + Si) XPS ratio at 25 cycles was 13.1% before wiping and below detection after wiping. The thickness curve in [2, Fig. S4] also follows wiping. The analysis therefore fits the available as-deposited composition response and treats physical volume separately.

![Panel A compares two fits to the measured pre-wipe signal. Panels B–D show synthetic equal volumes, different size distributions and the effect of inspection area.](results/selectivity.png)

**Figure 1.** Panel A shows measurements and descriptive fits. Bars indicate estimated graphical reading uncertainty for the three visually extracted points. Panels B–D use assumed populations independent of the fit parameters. Equivalent thickness is deposited volume divided by projected area, expressed in picometers. Local island diameters are in nanometers.

## Sensitivity to the activation window

Two assumed activation windows, after cycles 11–19 or 22–24, were compared using identical two-parameter saturating response functions. Each cohort grows with its age. The response scale combines site density, growth and instrumental sensitivity. Only four quantitative observations were available. The 10-cycle nondetect was excluded from the loss.

| Activation | In-sample RMSE, percentage points | Predicted Al/(Al + Si) at cycle 25 |
|---|---:|---:|
| Early | 3.56 | 10.73% |
| Late | 6.11 | 4.28% |

The late schedule underpredicts the 25-cycle observation by 8.82 percentage points. Its RMSE exceeds the early result by 1.78–3.25 points across eight combinations of ±3 percentage-point shifts at 50, 75 and 100 cycles. Both fits underestimate the final signal. The comparison favors the early window under the assumed response law. It cannot establish nucleation timing independently of that law or determine island density.

## Island density at fixed deposited volume

The synthetic calculation assumes hemispheres with diameter increasing by 2 nm per cycle after activation. Density times mean cubed diameter fixes the volume per area. Solving for the late density at cycle 30 gives the following results.

| Synthetic population | Islands per µm² | Mean diameter | Equivalent thickness | Illustrative contrast |
|---|---:|---:|---:|---:|
| Early, sparse | 0.100 | 30 nm | 0.770 pm | 99.949% |
| Late, concentrated | 1.029 | 14 nm | 0.770 pm | 99.949% |

The contrast assumes an ideal volume-linear detector and a 3 nm growth reference at cycle 30. Its numerical value has no calibration to the paper. The equality is constructed at one cycle. The two trajectories differ earlier.

At a 10 nm cutoff, a 1 µm² field misses the sparse population 90.5% of the time under homogeneous Poisson sampling. At a 20 nm cutoff, the late population becomes entirely invisible even though it is 10.29 times denser. **Collect a size-resolved count before wiping at cycle 30**, with validated sensitivity down to 10 nm across 50 µm². The [sampling protocol](metrology.md) explains how to interpret an empty field.

## Reproduction

Use Python 3.12 in a clean environment. From the repository root, run

```sh
python -m pip install -r requirements.txt
python run.py
```

The runner validates and executes the notebook and refreshes the figure and four tables. Alternatively, run all cells in a Jupyter Python kernel with the same packages. No external data download or random sampling is required.

- [Pointwise fits](results/fits.csv) and [reading sensitivity](results/reading_sensitivity.csv) use only Fig. 1d.
- [Synthetic growth](results/synthetic_growth.csv) and [inspection sensitivity](results/inspection.csv) contain model results. Infinite required area denotes zero visible density.
- [Observations](observations.csv) records the removal state, source panel and units. Values marked reported come from the accompanying text. Blank reading uncertainties indicate no graphical estimate. ND denotes a nondetect. Approximate marker readings use linear axes with estimated half-widths of 3 percentage points for Fig. 1d and 0.15 nm for Fig. S4. These are visual tolerances, independent of experimental uncertainty.

## References

1. Li, C. et al. [Burst Nucleation in Area-Selective Atomic Layer Deposition](https://doi.org/10.1021/acsami.5c07184). *ACS Applied Materials & Interfaces* **17**, 43777–43785 (2025). Figs. 1d–e, 2a and 3a–c and accompanying discussion.
2. Li et al. [Supporting information](https://doi.org/10.1021/acsami.5c07184.s001), Fig. S4, p. S5.

The [MIT license](LICENSE) covers the original code and project materials. The source article and supporting information remain subject to their respective terms.

<!-- Summary of area-selective ALD composition and defect metrology. -->
