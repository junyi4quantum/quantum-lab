<sub>[quantum-lab](../../README.md) / notebooks / 12-paper-replications</sub>

# 12 · Paper replications

> Six influential papers reproduced at small scale, with an explicit account of what is and is not replicated.

Each notebook names the paper and its DOI, states the claim being tested, reproduces the core result on a simulator (and, for Kim et al., on `ibm_fez`), and ends with a table marking every element as reproduced, simplified or not replicated. These are replications of published results, not original research.

| | |
|:--|:--|
| **Concepts** | VQE · QAOA performance guarantees · parameter-shift rule · Fourier spectra of quantum models · classical shadows · zero-noise extrapolation |
| **Prerequisites** | Modules [03](../03-variational/README.md), [04](../04-qml/README.md) and [05](../05-noise-mitigation/README.md). |

## Notebooks

| # | Notebook | What it does | Key result | Open in |
|:-:|:--|:--|:--|:-:|
| **01** | [**Peruzzo et al. 2014 — VQE for HeH⁺**](01_peruzzo2014_heh_vqe.ipynb)<br/><sub>PennyLane</sub> | VQE on HeH⁺ (STO-3G): full-CI curve and the cost of finite sampling. | full-CI curve to 2e-15 Ha; 10⁴ shots/term needed for chemical accuracy | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/12-paper-replications/01_peruzzo2014_heh_vqe.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/12-paper-replications/01_peruzzo2014_heh_vqe.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| **02** | [**Farhi et al. 2014 — QAOA p = 1 on 3-regular graphs**](02_farhi2014_qaoa_3regular.ipynb)<br/><sub>Qiskit + NumPy</sub> | The 0.6924 guarantee for p = 1 QAOA on 3-regular graphs. | 0.6924 bound reproduced analytically and on 30 random graphs (min ratio 0.6925) | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/12-paper-replications/02_farhi2014_qaoa_3regular.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/12-paper-replications/02_farhi2014_qaoa_3regular.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| **03** | [**Mitarai et al. 2018 — quantum circuit learning**](03_mitarai2018_quantum_circuit_learning.ipynb)<br/><sub>PennyLane</sub> | 1-D regression with quantum circuit learning; parameter-shift gradients. | x², eˣ, sin πx, \|x\| fitted with RMSE 0.030–0.038; parameter shift = autodiff | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/12-paper-replications/03_mitarai2018_quantum_circuit_learning.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/12-paper-replications/03_mitarai2018_quantum_circuit_learning.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| **04** | [**Schuld et al. 2021 — data re-uploading as Fourier series**](04_schuld2021_fourier_expressivity.ipynb)<br/><sub>PennyLane</sub> | Encoding repetitions set the accessible Fourier frequencies. | spectrum = {−r…r}; degree-5 target needs r ≥ 5 (MSE 0.034 → 3e-5) | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/12-paper-replications/04_schuld2021_fourier_expressivity.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/12-paper-replications/04_schuld2021_fourier_expressivity.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| **05** | [**Huang et al. 2020 — classical shadows**](05_huang2020_classical_shadows.ipynb)<br/><sub>NumPy</sub> | Random-Pauli shadows: variance bounds and error scaling for 249 observables. | snapshot variance 2.8 / 8.9 / 27.0 vs. 3^k bound; error ∝ N^−1/2 for 249 observables | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/12-paper-replications/05_huang2020_classical_shadows.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/12-paper-replications/05_huang2020_classical_shadows.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| **06** | [**Kim et al. 2023 — kicked Ising + ZNE (12 qubits)**](06_kim2023_kicked_ising_zne.ipynb)<br/><sub>Qiskit + Aer</sub> | 12-qubit kicked-Ising dynamics with ZNE, on a noise model and on ibm_fez. | mean error 0.049 → 0.009 with ZNE (FakeFez model); on `ibm_fez` 0.037 → 0.015 | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/12-paper-replications/06_kim2023_kicked_ising_zne.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/12-paper-replications/06_kim2023_kicked_ising_zne.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |

## Selected figures

<table>
  <tr>
    <td width="50%" valign="top"><img src="../../figures/12_kim_kicked_ising.png" alt="Kicked Ising with ZNE: FakeFez model (left) and ibm_fez (right)."/><br/><sub><b>Figure 1.</b> Kicked Ising with ZNE: FakeFez model (left) and ibm_fez (right).</sub></td>
    <td width="50%" valign="top"><img src="../../figures/12_farhi_qaoa_p1.png" alt="p = 1 QAOA edge expectation and approximation ratios."/><br/><sub><b>Figure 2.</b> p = 1 QAOA edge expectation and approximation ratios.</sub></td>
  </tr>
</table>

## Running this module

```bash
python scripts/run_all_notebooks.py --module 12-paper-replications
```

Notebooks execute top to bottom with fixed seeds and write their figures to [`figures/`](../../figures). Each ends with a **Results** cell that quotes the executed output.

## Further reading

1. A. Peruzzo et al., Nat. Commun. **5**, 4213 (2014). [doi:10.1038/ncomms5213](https://doi.org/10.1038/ncomms5213)
2. E. Farhi, J. Goldstone and S. Gutmann, arXiv:1411.4028 (2014). [doi:10.48550/arXiv.1411.4028](https://doi.org/10.48550/arXiv.1411.4028)
3. K. Mitarai, M. Negoro, M. Kitagawa and K. Fujii, Phys. Rev. A **98**, 032309 (2018). [doi:10.1103/PhysRevA.98.032309](https://doi.org/10.1103/PhysRevA.98.032309)
4. M. Schuld, R. Sweke and J. J. Meyer, Phys. Rev. A **103**, 032430 (2021). [doi:10.1103/PhysRevA.103.032430](https://doi.org/10.1103/PhysRevA.103.032430)
5. H.-Y. Huang, R. Kueng and J. Preskill, Nat. Phys. **16**, 1050 (2020). [doi:10.1038/s41567-020-0932-7](https://doi.org/10.1038/s41567-020-0932-7)
6. Y. Kim et al., Nature **618**, 500 (2023). [doi:10.1038/s41586-023-06096-3](https://doi.org/10.1038/s41586-023-06096-3)

---

<sub>[← 11 · Applications](../11-applications/README.md)</sub>
