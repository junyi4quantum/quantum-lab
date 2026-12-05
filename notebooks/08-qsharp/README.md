<sub>[quantum-lab](../../README.md) / notebooks / 08-qsharp</sub>

# 08 · Q# and cross-SDK work

> The same physics in Microsoft's Q#, fault-tolerant resource estimates, and four SDKs side by side.

Q# basics driven from Python, Grover's search written in Q#, resource estimation for fault-tolerant algorithms across qubit technologies, and one circuit implemented in Qiskit, PennyLane, Cirq and Q# with explicit bit-ordering conversions.

| | |
|:--|:--|
| **Concepts** | Q# operations · qubit allocation · Grover in Q# · logical vs. physical resources · T factories · cross-SDK equivalence |
| **Prerequisites** | [02 · Algorithms](../02-algorithms/README.md). |

## Notebooks

| # | Notebook | What it does | Key result | Open in |
|:-:|:--|:--|:--|:-:|
| **01** | [**Q# basics & teleportation**](01_qsharp_basics_and_teleportation.ipynb)<br/><sub>Q# (QDK)</sub> | Superposition, entanglement and noisy teleportation in Q#. | Q# operations driven from Python; noisy teleportation with `DepolarizingNoise` | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/08-qsharp/01_qsharp_basics_and_teleportation.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/08-qsharp/01_qsharp_basics_and_teleportation.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| **02** | [**Grover in Q#**](02_qsharp_grover_search.ipynb)<br/><sub>Q#</sub> | Generic Grover search in Q#; success probability and query scaling. | P ≥ 0.95 up to n = 10; π/4·√N oracle-call scaling | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/08-qsharp/02_qsharp_grover_search.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/08-qsharp/02_qsharp_grover_search.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| **03** | [**Resource estimation**](03_qsharp_resource_estimation.ipynb)<br/><sub>Q# Resource Estimator</sub> | Physical-qubit and runtime estimates for arithmetic circuits. | 32-bit multiplier: 4.6 × 10⁵ physical qubits, 64 ms (gate_ns_e3) | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/08-qsharp/03_qsharp_resource_estimation.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/08-qsharp/03_qsharp_resource_estimation.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| **04** | [**One circuit, four SDKs**](04_cross_framework_benchmark.ipynb)<br/><sub>Qiskit · PennyLane · Cirq · Q#</sub> | Identical output distributions across four SDKs; Qiskit → Q# interop. | identical states (overlap 1.0000000000); Qiskit → Q# interop | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/08-qsharp/04_cross_framework_benchmark.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/08-qsharp/04_cross_framework_benchmark.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |

## Selected figures

<table>
  <tr>
    <td width="50%" valign="top"><img src="../../figures/08_re_qubit_models.png" alt="Fault-tolerant cost by qubit technology."/><br/><sub><b>Figure 1.</b> Fault-tolerant cost by qubit technology.</sub></td>
    <td width="50%" valign="top"><img src="../../figures/08_cross_framework_agreement.png" alt="Four SDKs produce the same distribution."/><br/><sub><b>Figure 2.</b> Four SDKs produce the same distribution.</sub></td>
  </tr>
</table>

## Running this module

```bash
python scripts/run_all_notebooks.py --module 08-qsharp
```

Notebooks execute top to bottom with fixed seeds and write their figures to [`figures/`](../../figures). Each ends with a **Results** cell that quotes the executed output.

## Further reading

1. M. E. Beverland et al., *Assessing requirements to scale to practical quantum advantage*, arXiv:2211.07629 (2022).
2. Microsoft, *Azure Quantum Development Kit documentation* (2026).

---

<sub>[← 07 · Real quantum hardware](../07-hardware/README.md) · [09 · Coding challenges →](../09-challenges/README.md)</sub>
