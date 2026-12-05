<sub>[quantum-lab](../../README.md) / notebooks / 02-algorithms</sub>

# 02 · Quantum algorithms

> The canonical algorithms, each checked against its classical cost and run under a realistic noise model.

Oracle algorithms with provable query separations (Deutsch–Jozsa, Bernstein–Vazirani, Simon), amplitude amplification, the quantum Fourier transform and phase estimation, Shor's period finding for small semiprimes, amplitude estimation, the HHL linear solver and discrete-time quantum walks. Each notebook compares against the classical alternative and shows where noise erodes the advantage.

| | |
|:--|:--|
| **Concepts** | query complexity · GF(2) linear algebra · amplitude amplification · QFT · phase estimation · continued fractions · amplitude estimation · condition number · ballistic spreading |
| **Prerequisites** | [01 · Foundations](../01-foundations/README.md). |

## Notebooks

| # | Notebook | What it does | Key result | Open in |
|:-:|:--|:--|:--|:-:|
| **01** | [**Deutsch–Jozsa & Bernstein–Vazirani**](01_deutsch_jozsa_bernstein_vazirani.ipynb)<br/><sub>Qiskit</sub> | One-query decisions; BV success versus secret length on a heavy-hex noise model. | one-query decisions; BV success 0.99 → 0.78 (n = 2 → 14) on the Heron noise model | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/02-algorithms/01_deutsch_jozsa_bernstein_vazirani.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/02-algorithms/01_deutsch_jozsa_bernstein_vazirani.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| **02** | [**Simon's algorithm**](02_simon_algorithm.ipynb)<br/><sub>Qiskit</sub> | Simon's algorithm with a GF(2) solver for the hidden period. | GF(2) solver recovers 125/125 secrets in ≈ n + 1 queries | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/02-algorithms/02_simon_algorithm.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/02-algorithms/02_simon_algorithm.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| **03** | [**Grover search + 3-SAT oracle**](03_grover_search_and_sat.ipynb)<br/><sub>Qiskit</sub> | Grover iterations, multiple solutions, over-rotation and a 3-SAT oracle. | 10-qubit SAT oracle: P(satisfying) 0.845 vs. 0.375 random | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/02-algorithms/03_grover_search_and_sat.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/02-algorithms/03_grover_search_and_sat.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| **04** | [**QFT & phase estimation**](04_qft_and_phase_estimation.ipynb)<br/><sub>Qiskit</sub> | QFT as a phase wheel, period finding, and QPE precision for a 2-qubit spectrum. | QPE recovers a 2-qubit Hamiltonian spectrum to ±2π/2⁸ | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/02-algorithms/04_qft_and_phase_estimation.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/02-algorithms/04_qft_and_phase_estimation.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| **05** | [**Shor: period finding for 15 and 21**](05_shor_period_finding.ipynb)<br/><sub>Qiskit</sub> | Order finding for N = 15 and 21, continued fractions, and failure modes per base. | 15 = 3 × 5, 21 = 3 × 7 from single runs; failure modes explained per base | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/02-algorithms/05_shor_period_finding.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/02-algorithms/05_shor_period_finding.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| **06** | [**Amplitude estimation vs. Monte Carlo**](06_amplitude_estimation.ipynb)<br/><sub>Qiskit</sub> | Canonical and maximum-likelihood amplitude estimation versus Monte Carlo. | canonical QAE + MLAE; error slope −0.77 vs. −0.50 for Monte Carlo | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/02-algorithms/06_amplitude_estimation.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/02-algorithms/06_amplitude_estimation.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| **07** | [**HHL linear solver**](07_hhl_linear_systems.ipynb)<br/><sub>Qiskit</sub> | HHL on a 2×2 system: clock-register size, condition number and post-selection cost. | exact solution (F = 1.000000) when eigenvalues are representable; κ⁻² post-selection cost | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/02-algorithms/07_hhl_linear_systems.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/02-algorithms/07_hhl_linear_systems.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| **08** | [**Discrete-time quantum walks**](08_quantum_walks.ipynb)<br/><sub>Qiskit</sub> | Coined walks on a cycle: ballistic versus diffusive spreading, coin dependence. | ballistic spread σ = 0.5406 t (theory 0.5412 t) vs. √t classical | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/02-algorithms/08_quantum_walks.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/02-algorithms/08_quantum_walks.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |

## Selected figures

<table>
  <tr>
    <td width="50%" valign="top"><img src="../../figures/02_grover_iterations.png" alt="Grover success probability versus number of iterations."/><br/><sub><b>Figure 1.</b> Grover success probability versus number of iterations.</sub></td>
    <td width="50%" valign="top"><img src="../../figures/02_ae_scaling.png" alt="Amplitude-estimation error scaling versus Monte Carlo."/><br/><sub><b>Figure 2.</b> Amplitude-estimation error scaling versus Monte Carlo.</sub></td>
  </tr>
</table>

## Running this module

```bash
python scripts/run_all_notebooks.py --module 02-algorithms
```

Notebooks execute top to bottom with fixed seeds and write their figures to [`figures/`](../../figures). Each ends with a **Results** cell that quotes the executed output.

## Further reading

1. D. Deutsch and R. Jozsa, *Rapid solution of problems by quantum computation*, Proc. R. Soc. Lond. A **439**, 553 (1992).
2. D. R. Simon, *On the power of quantum computation*, SIAM J. Comput. **26**, 1474 (1997).
3. L. K. Grover, *Quantum mechanics helps in searching for a needle in a haystack*, Phys. Rev. Lett. **79**, 325 (1997).
4. P. W. Shor, *Polynomial-time algorithms for prime factorization and discrete logarithms on a quantum computer*, SIAM J. Comput. **26**, 1484 (1997).
5. G. Brassard, P. Høyer, M. Mosca and A. Tapp, *Quantum amplitude amplification and estimation*, Contemp. Math. **305**, 53 (2002). [doi:10.1090/conm/305/05215](https://doi.org/10.1090/conm/305/05215)
6. Y. Suzuki et al., *Amplitude estimation without phase estimation*, Quantum Inf. Process. **19**, 75 (2020). [doi:10.1007/s11128-019-2565-2](https://doi.org/10.1007/s11128-019-2565-2)
7. A. W. Harrow, A. Hassidim and S. Lloyd, *Quantum algorithm for linear systems of equations*, Phys. Rev. Lett. **103**, 150502 (2009).
8. Y. Aharonov, L. Davidovich and N. Zagury, *Quantum random walks*, Phys. Rev. A **48**, 1687 (1993).

---

<sub>[← 01 · Foundations](../01-foundations/README.md) · [03 · Variational methods and Hamiltonian simulation →](../03-variational/README.md)</sub>
