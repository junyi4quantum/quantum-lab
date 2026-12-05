<sub>[quantum-lab](../../README.md) / notebooks / 06-error-correction</sub>

# 06 · Quantum error correction

> From the three-qubit code to a surface-code threshold.

Repetition and phase-flip codes with feed-forward correction, Shor's nine-qubit code, and circuit-level surface-code memory experiments decoded with minimum-weight perfect matching. The threshold and the error-suppression factor Λ are extracted from simulation.

| | |
|:--|:--|
| **Concepts** | stabilisers · syndrome extraction · logical error rate · code distance · circuit-level noise · MWPM decoding · threshold · Λ |
| **Prerequisites** | [01 · Foundations](../01-foundations/README.md) and [05 · Noise](../05-noise-mitigation/README.md). |

## Notebooks

| # | Notebook | What it does | Key result | Open in |
|:-:|:--|:--|:--|:-:|
| **01** | [**Repetition & Shor codes**](01_repetition_and_shor_codes.ipynb)<br/><sub>Qiskit dynamic circuits</sub> | Bit-flip, phase-flip and Shor codes with mid-circuit syndrome measurement. | Shor code corrects all 36 single-qubit error cases (F = 1.000000) | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/06-error-correction/01_repetition_and_shor_codes.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/06-error-correction/01_repetition_and_shor_codes.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| **02** | [**Surface-code threshold**](02_surface_code_threshold_stim.ipynb)<br/><sub>Stim + PyMatching</sub> | Rotated surface-code memory in Stim, decoded with PyMatching; threshold and Λ. | threshold ≈ 0.67%; Λ(5→7) = 3.4 at p = 0.2% | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/06-error-correction/02_surface_code_threshold_stim.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/06-error-correction/02_surface_code_threshold_stim.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |

## Selected figures

<table>
  <tr>
    <td width="50%" valign="top"><img src="../../figures/06_surface_code_threshold.png" alt="Surface-code logical error rates cross near the threshold."/><br/><sub><b>Figure 1.</b> Surface-code logical error rates cross near the threshold.</sub></td>
    <td width="50%" valign="top"><img src="../../figures/06_shor_code_grid.png" alt="Shor's code corrects every single-qubit error."/><br/><sub><b>Figure 2.</b> Shor's code corrects every single-qubit error.</sub></td>
  </tr>
</table>

## Running this module

```bash
python scripts/run_all_notebooks.py --module 06-error-correction
```

Notebooks execute top to bottom with fixed seeds and write their figures to [`figures/`](../../figures). Each ends with a **Results** cell that quotes the executed output.

## Further reading

1. P. W. Shor, *Scheme for reducing decoherence in quantum computer memory*, Phys. Rev. A **52**, R2493 (1995).
2. A. G. Fowler, M. Mariantoni, J. M. Martinis and A. N. Cleland, *Surface codes: towards practical large-scale quantum computation*, Phys. Rev. A **86**, 032324 (2012).
3. C. Gidney, *Stim: a fast stabilizer circuit simulator*, Quantum **5**, 497 (2021).
4. O. Higgott and C. Gidney, *Sparse Blossom: correcting a million errors per core second with minimum-weight matching*, arXiv:2303.15933 (2023).

---

<sub>[← 05 · Noise and error mitigation](../05-noise-mitigation/README.md) · [07 · Real quantum hardware →](../07-hardware/README.md)</sub>
