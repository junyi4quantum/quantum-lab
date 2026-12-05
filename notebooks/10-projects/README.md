<sub>[quantum-lab](../../README.md) / notebooks / 10-projects</sub>

# 10 · Projects

> Three longer studies that combine methods from the earlier modules.

A quantum phase transition located by finite-size scaling and tracked with a variational ansatz; a quantum random-number generator built from real `ibm_fez` bits, with bias analysis and randomness extraction; and an honest benchmark of QAOA against the Goemans–Williamson approximation algorithm.

| | |
|:--|:--|
| **Concepts** | finite-size scaling · Hamiltonian variational ansatz · min-entropy · Toeplitz extraction · NIST-style tests · SDP relaxation |
| **Prerequisites** | Modules [03](../03-variational/README.md) and [05](../05-noise-mitigation/README.md). |

## Notebooks

| # | Notebook | What it does | Key result | SDK |
|:-:|:--|:--|:--|:--|
| 01 | [TFIM quantum phase transition](01_tfim_quantum_phase_transition.ipynb) | Critical field of the transverse-field Ising chain; HVA-VQE across the transition. | h_c = 1.026 from finite-size scaling; HVA-VQE fidelity ≥ 0.9989 across the transition | SciPy + PennyLane |
| 02 | [Quantum random number generator](02_quantum_random_number_generator.ipynb) | Bias of raw hardware bits, extraction, and statistical test batteries. | 160k bits from `ibm_fez`: raw bits fail monobit (bias), Toeplitz-extracted bits pass all tests | Qiskit + IBM hardware |
| 03 | [QAOA vs. Goemans–Williamson](03_qaoa_vs_goemans_williamson.ipynb) | QAOA (p ≤ 3) versus Goemans–Williamson on 48 random graphs. | GW 0.95–0.97 vs. QAOA p = 3 0.89–0.95 on 48 instances | NumPy (validated vs. Qiskit) |

## Selected figures

<table>
  <tr>
    <td width="50%" valign="top"><img src="../../figures/10_tfim_observables.png" alt="Transverse-field Ising chain across the critical point."/><br/><sub><b>Figure 1.</b> Transverse-field Ising chain across the critical point.</sub></td>
    <td width="50%" valign="top"><img src="../../figures/10_qaoa_vs_gw.png" alt="QAOA versus Goemans–Williamson approximation ratios."/><br/><sub><b>Figure 2.</b> QAOA versus Goemans–Williamson approximation ratios.</sub></td>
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

---

<sub>[← 09 · Coding challenges](../09-challenges/README.md) · [11 · Applications →](../11-applications/README.md)</sub>
