<sub>[quantum-lab](../../README.md) / notebooks / 04-qml</sub>

# 04 · Quantum machine learning

> Classifiers, kernels and generative models, always next to a classical baseline.

A variational classifier, fidelity-kernel support-vector machines, single-qubit data re-uploading and a quantum circuit Born machine. Every model is compared with standard classical baselines, and the notebooks show the failure modes as well as the successes (kernel concentration, bandwidth sensitivity).

| | |
|:--|:--|
| **Concepts** | angle embedding · fidelity kernels · kernel concentration · data re-uploading · Born machines · MMD loss |
| **Prerequisites** | [03 · Variational methods](../03-variational/README.md); basic scikit-learn. |

## Notebooks

| # | Notebook | What it does | Key result | Open in |
|:-:|:--|:--|:--|:-:|
| **01** | [**Variational classifier**](01_variational_classifier.ipynb)<br/><sub>PennyLane + sklearn</sub> | Variational classifier on two-moons versus RBF-SVM, MLP and logistic regression. | test accuracy 0.93 vs. RBF-SVM 1.00, MLP 0.89, logistic 0.87 | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/04-qml/01_variational_classifier.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/04-qml/01_variational_classifier.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| **02** | [**Quantum kernel SVM**](02_quantum_kernel_svm.ipynb)<br/><sub>Qiskit + sklearn</sub> | ZZ-feature-map kernels, bandwidth tuning, kernel concentration and shot noise. | 0.98 accuracy at tuned bandwidth; exponential kernel concentration demonstrated | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/04-qml/02_quantum_kernel_svm.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/04-qml/02_quantum_kernel_svm.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| **03** | [**Data re-uploading**](03_data_reuploading_classifier.ipynb)<br/><sub>PennyLane</sub> | Universal classification on a single qubit by re-uploading data. | single-qubit classifier: 0.49 (1 layer) → 0.935 (3 layers) | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/04-qml/03_data_reuploading_classifier.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/04-qml/03_data_reuploading_classifier.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| **04** | [**Quantum circuit Born machine**](04_quantum_circuit_born_machine.ipynb)<br/><sub>PennyLane</sub> | Generative model for 3×3 bars-and-stripes trained with an MMD loss. | 3×3 bars-and-stripes: 68% of mass on the 14 valid images (2.7% at random) | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/04-qml/04_quantum_circuit_born_machine.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/04-qml/04_quantum_circuit_born_machine.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |

## Selected figures

<table>
  <tr>
    <td width="50%" valign="top"><img src="../../figures/04_vqc_decision_boundary.png" alt="Decision boundary of the variational classifier."/><br/><sub><b>Figure 1.</b> Decision boundary of the variational classifier.</sub></td>
    <td width="50%" valign="top"><img src="../../figures/04_kernel_concentration.png" alt="Kernel concentration: off-diagonal entries vanish with qubit number."/><br/><sub><b>Figure 2.</b> Kernel concentration: off-diagonal entries vanish with qubit number.</sub></td>
  </tr>
</table>

## Running this module

```bash
python scripts/run_all_notebooks.py --module 04-qml
```

Notebooks execute top to bottom with fixed seeds and write their figures to [`figures/`](../../figures). Each ends with a **Results** cell that quotes the executed output.

## Further reading

1. V. Havlíček et al., *Supervised learning with quantum-enhanced feature spaces*, Nature **567**, 209 (2019). [doi:10.1038/s41586-019-0980-2](https://doi.org/10.1038/s41586-019-0980-2)
2. A. Pérez-Salinas et al., *Data re-uploading for a universal quantum classifier*, Quantum **4**, 226 (2020).
3. J.-G. Liu and L. Wang, *Differentiable learning of quantum circuit Born machines*, Phys. Rev. A **98**, 062324 (2018).
4. M. Benedetti et al., *A generative modeling approach for benchmarking and training shallow quantum circuits*, npj Quantum Inf. **5**, 45 (2019).

---

<sub>[← 03 · Variational methods and Hamiltonian simulation](../03-variational/README.md) · [05 · Noise and error mitigation →](../05-noise-mitigation/README.md)</sub>
