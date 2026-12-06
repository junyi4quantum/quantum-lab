<sub>[quantum-lab](../../README.md) / notebooks / 10-projects</sub>

# 10 · Projects

> Four longer studies that combine methods from the earlier modules.

A quantum phase transition located by finite-size scaling and tracked with a variational ansatz; a quantum random-number generator built from real `ibm_fez` bits, with bias analysis and randomness extraction; an honest benchmark of QAOA against the Goemans–Williamson approximation algorithm; and a quantum Galton board that samples arbitrary distributions (my Womanium WISER 2025 project).

| | |
|:--|:--|
| **Concepts** | finite-size scaling · Hamiltonian variational ansatz · min-entropy · Toeplitz extraction · NIST-style tests · SDP relaxation |
| **Prerequisites** | Modules [03](../03-variational/README.md) and [05](../05-noise-mitigation/README.md). |

## Notebooks

| # | Notebook | What it does | Key result | Open in |
|:-:|:--|:--|:--|:-:|
| **01** | [**TFIM quantum phase transition**](01_tfim_quantum_phase_transition.ipynb)<br/><sub>SciPy + PennyLane</sub> | Critical field of the transverse-field Ising chain; HVA-VQE across the transition. | h_c = 1.026 from finite-size scaling; HVA-VQE fidelity ≥ 0.9989 across the transition | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/10-projects/01_tfim_quantum_phase_transition.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/10-projects/01_tfim_quantum_phase_transition.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| **02** | [**Quantum random number generator**](02_quantum_random_number_generator.ipynb)<br/><sub>Qiskit + IBM hardware</sub> | Bias of raw hardware bits, extraction, and statistical test batteries. | 160k bits from `ibm_fez`: raw bits fail monobit (bias), Toeplitz-extracted bits pass all tests | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/10-projects/02_quantum_random_number_generator.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/10-projects/02_quantum_random_number_generator.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| **03** | [**QAOA vs. Goemans–Williamson**](03_qaoa_vs_goemans_williamson.ipynb)<br/><sub>NumPy (validated vs. Qiskit)</sub> | QAOA (p ≤ 3) versus Goemans–Williamson on 48 random graphs. | GW 0.95–0.97 vs. QAOA p = 3 0.89–0.95 on 48 instances | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/10-projects/03_qaoa_vs_goemans_williamson.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/10-projects/03_qaoa_vs_goemans_williamson.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| **04** | [**Quantum Galton board**](04_quantum_galton_board.ipynb)<br/><sub>PennyLane + Qiskit Aer</sub> | My Womanium WISER 2025 project: the quantum Galton board, a rail sampler for any distribution, gate-level noise with bootstrap CIs. | exact to 2×10⁻¹⁶ (N ≤ 12); at N = 8 under noise the rail reaches TVD 0.090 vs 0.247 for the peg board | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/10-projects/04_quantum_galton_board.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/10-projects/04_quantum_galton_board.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |

## Selected figures

<table>
  <tr>
    <td width="50%" valign="top"><img src="../../figures/10_tfim_observables.png" alt="Transverse-field Ising chain across the critical point."/><br/><sub><b>Figure 1.</b> Transverse-field Ising chain across the critical point.</sub></td>
    <td width="50%" valign="top"><img src="../../figures/10_qaoa_vs_gw.png" alt="QAOA versus Goemans–Williamson approximation ratios."/><br/><sub><b>Figure 2.</b> QAOA versus Goemans–Williamson approximation ratios.</sub></td>
  </tr>
  <tr>
    <td width="50%" valign="top"><img src="../../figures/10_qgb_binomial.png" alt="Quantum Galton board distributions for 4, 8 and 12 layers."/><br/><sub><b>Figure 3.</b> Quantum Galton board: bin distributions for N = 4, 8 and 12 layers.</sub></td>
    <td width="50%" valign="top"><img src="../../figures/10_qgb_noise.png" alt="Peg board versus rail sampler under noise."/><br/><sub><b>Figure 4.</b> Peg board versus rail sampler under hardware-like noise.</sub></td>
  </tr>
</table>

## Running this module

```bash
python scripts/run_all_notebooks.py --module 10-projects
```

Notebooks execute top to bottom with fixed seeds and write their figures to [`figures/`](../../figures). Each ends with a **Results** cell that quotes the executed output.

## Further reading

1. P. Pfeuty, *The one-dimensional Ising model with a transverse field*, Ann. Phys. **57**, 79 (1970).
2. W.-W. Ho and T. H. Hsieh, *Efficient variational simulation of non-trivial quantum states*, SciPost Phys. **6**, 029 (2019).
3. M. Herrero-Collantes and J. C. Garcia-Escartin, *Quantum random number generators*, Rev. Mod. Phys. **89**, 015004 (2017).
4. M. X. Goemans and D. P. Williamson, *Improved approximation algorithms for maximum cut and satisfiability problems using semidefinite programming*, J. ACM **42**, 1115 (1995).
5. M. Carney and B. Varcoe, *Universal statistical simulator*, [arXiv:2202.01735](https://arxiv.org/abs/2202.01735) (2022).

---

<sub>[← 09 · Coding challenges](../09-challenges/README.md) · [11 · Applications →](../11-applications/README.md)</sub>
