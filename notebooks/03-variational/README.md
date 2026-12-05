<sub>[quantum-lab](../../README.md) / notebooks / 03-variational</sub>

# 03 · Variational methods and Hamiltonian simulation

> Hybrid quantum–classical algorithms, their landscapes, and product-formula simulation.

The variational quantum eigensolver on a molecular dissociation curve, QAOA for MaxCut, Trotter–Suzuki product formulas with their error scaling, the barren-plateau phenomenon, and a head-to-head comparison of classical optimisers on the same VQE problem.

| | |
|:--|:--|
| **Concepts** | VQE · UCC / hardware-efficient ansätze · QAOA · Trotter error · barren plateaus · quantum natural gradient · SPSA |
| **Prerequisites** | [01 · Foundations](../01-foundations/README.md); basic optimisation. |

## Notebooks

| # | Notebook | What it does | Key result | Open in |
|:-:|:--|:--|:--|:-:|
| **01** | [**VQE: H₂ dissociation curve**](01_vqe_h2_dissociation.ipynb)<br/><sub>PennyLane qchem</sub> | H₂ potential-energy curve with VQE against full CI at 16 bond lengths. | within 1.2 × 10⁻⁵ Ha of FCI at all 16 geometries | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/03-variational/01_vqe_h2_dissociation.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/03-variational/01_vqe_h2_dissociation.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| **02** | [**QAOA for MaxCut**](02_qaoa_maxcut.ipynb)<br/><sub>Qiskit</sub> | QAOA landscapes and approximation ratio versus depth, ideal and noisy. | ratio 0.80 → 0.99 for p = 1 → 6; noise flattens gains beyond p = 2 | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/03-variational/02_qaoa_maxcut.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/03-variational/02_qaoa_maxcut.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| **03** | [**Trotter–Suzuki simulation**](03_trotter_hamiltonian_simulation.ipynb)<br/><sub>Qiskit</sub> | First- and second-order Trotter error scaling; optimal step count under noise. | infidelity slopes −1.95 / −4.03 (1st / 2nd order); optimal step count under noise | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/03-variational/03_trotter_hamiltonian_simulation.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/03-variational/03_trotter_hamiltonian_simulation.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| **04** | [**Barren plateaus**](04_barren_plateaus.ipynb)<br/><sub>PennyLane</sub> | Gradient variance versus qubit number and depth for global and local costs. | global-cost gradient variance falls 1.7e-2 → 4.4e-7 from 2 to 10 qubits | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/03-variational/04_barren_plateaus.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/03-variational/04_barren_plateaus.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| **05** | [**Optimiser benchmark**](05_optimizer_benchmark.ipynb)<br/><sub>PennyLane</sub> | Gradient descent, Adam, quantum natural gradient and SPSA on one VQE problem. | QNG reaches chemical accuracy in 26 iterations; SPSA cheapest per circuit early on | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/03-variational/05_optimizer_benchmark.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/03-variational/05_optimizer_benchmark.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |

## Selected figures

<table>
  <tr>
    <td width="50%" valign="top"><img src="../../figures/03_vqe_h2_dissociation.png" alt="VQE follows full CI across the H₂ dissociation curve."/><br/><sub><b>Figure 1.</b> VQE follows full CI across the H₂ dissociation curve.</sub></td>
    <td width="50%" valign="top"><img src="../../figures/03_barren_plateau_qubits.png" alt="Exponential decay of gradient variance with qubit number."/><br/><sub><b>Figure 2.</b> Exponential decay of gradient variance with qubit number.</sub></td>
  </tr>
</table>

## Running this module

```bash
python scripts/run_all_notebooks.py --module 03-variational
```

Notebooks execute top to bottom with fixed seeds and write their figures to [`figures/`](../../figures). Each ends with a **Results** cell that quotes the executed output.

## Further reading

1. A. Peruzzo et al., *A variational eigenvalue solver on a photonic quantum processor*, Nat. Commun. **5**, 4213 (2014). [doi:10.1038/ncomms5213](https://doi.org/10.1038/ncomms5213)
2. E. Farhi, J. Goldstone and S. Gutmann, *A quantum approximate optimization algorithm*, arXiv:1411.4028 (2014).
3. S. Lloyd, *Universal quantum simulators*, Science **273**, 1073 (1996).
4. J. R. McClean et al., *Barren plateaus in quantum neural network training landscapes*, Nat. Commun. **9**, 4812 (2018).
5. M. Cerezo et al., *Cost function dependent barren plateaus in shallow parametrized quantum circuits*, Nat. Commun. **12**, 1791 (2021).
6. J. Stokes, J. Izaac, N. Killoran and G. Carleo, *Quantum natural gradient*, Quantum **4**, 269 (2020).
7. L. Zhou et al., *Quantum approximate optimization algorithm: performance, mechanism, and implementation on near-term devices*, Phys. Rev. X **10**, 021067 (2020).

---

<sub>[← 02 · Quantum algorithms](../02-algorithms/README.md) · [04 · Quantum machine learning →](../04-qml/README.md)</sub>
