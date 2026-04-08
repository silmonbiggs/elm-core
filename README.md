# elm-core

A mechanistic ordinary differential equation (ODE) model of mouse aging,
calibrated to the National Institute on Aging Interventions Testing Program
(ITP). The model tracks four coupled aging subsystems — mitochondrial
heteroplasmy, DNA damage, epigenetic drift, and cellular senescence — through
shared NAD+ metabolism and SASP signaling. It reproduces the lifespan
extensions observed in six ITP-validated compounds (rapamycin, acarbose,
canagliflozin, 17α-estradiol, aspirin, glycine) within ±1 percentage point
for males and ±5 pp for out-of-sample female predictions.

This repository contains the open-source ITP-calibrated core of the
Extensible Longevity Model (ELM) used in the paper *"Four Biological
Mechanisms Predict ITP Sex Differences from Male Data Alone"* (Biggs,
preprint, 2026).

## Installation

```bash
git clone https://github.com/silmonbiggs/elm-core.git
cd elm-core
pip install -e .
```

Requires Python 3.9 or later, NumPy, SciPy, Matplotlib.

## Quickstart

```python
from elm import run_itp_compound

# Reproduce rapamycin male lifespan extension
result, extension = run_itp_compound('rapamycin', sex='M')
print(f"Rapamycin (M): +{extension:.1f}%")  # +23.2%

# Female prediction (out-of-sample)
result, extension = run_itp_compound('rapamycin', sex='F')
print(f"Rapamycin (F): +{extension:.1f}%")  # +26.8%
```

## Reproducing the paper

```bash
# Verify the model reproduces all 12 ITP targets within tolerance
python tests/smoke_test.py

# Run the pathway unit tests
python tests/test_pathways.py

# Run the parameter sensitivity analysis (used in supplementary table S5)
python scripts/oat_sensitivity.py
```

## Walkthrough

`notebooks/ModelCheck.ipynb` is a term-by-term computational notebook that
inspects the model's behavior across the lifespan: heteroplasmy dynamics,
NAD+ synthesis and consumption, DNA damage and repair, and the contribution
of each subsystem to biological age. It is the reading order for someone who
wants to understand what the model is doing rather than what it predicts.

## Paper

The accompanying paper, with full mathematical specification, calibration
methodology, sex-mechanism derivations, and parameter provenance tables, is
in `paper/`:

- `paper1_sex_differences.tex` / `.pdf` — main text
- `supplementary.tex` / `.pdf` — equations, parameters, sensitivity
- `references.bib`

## Repository structure

```
elm-core/
├── elm/                    # Core ODE model and ITP compound database
│   ├── model.py            # Simulation engine (7 ODE state variables)
│   ├── compounds.py        # 6 ITP compounds + validation targets
│   ├── pathways.py         # Pathway parameters with literature provenance
│   ├── sex_mechanisms.py   # 4 mechanistic explanations for sex differences
│   ├── dose_response.py    # Per-compound Hill dose-response curves
│   └── plotting.py         # Publication figure generation
├── tests/
│   ├── smoke_test.py       # All 12 ITP targets reproduce within tolerance
│   └── test_pathways.py    # Unit tests for pathway functions
├── scripts/
│   ├── oat_sensitivity.py        # One-at-a-time parameter sensitivity
│   ├── reproduce_all.py          # End-to-end paper reproduction
│   └── generate_paper1_reference.py
├── notebooks/
│   └── ModelCheck.ipynb    # Term-by-term model walkthrough
└── paper/                  # Paper LaTeX sources, figures, references
```

## Citation

If you use this code, please cite the preprint:

```bibtex
@article{biggs2026elm,
  title   = {Four Biological Mechanisms Predict ITP Sex Differences from Male Data Alone},
  author  = {Biggs, Silmon James},
  year    = {2026},
  journal = {bioRxiv (preprint)},
  note    = {Code: https://github.com/silmonbiggs/elm-core}
}
```

## License

MIT — see [LICENSE](LICENSE).

---

Extended modules covering additional compounds, behavioral inputs, and
biomarker translation are available through [Longrun Bio](https://longrun.bio).
