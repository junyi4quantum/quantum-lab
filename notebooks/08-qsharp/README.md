<sub>[quantum-lab](../../README.md) / notebooks / 08-qsharp</sub>

# 08 · Q# and cross-SDK work

> The same physics in Microsoft's Q#, fault-tolerant resource estimates, and four SDKs side by side.

Q# basics driven from Python, Grover's search written in Q#, resource estimation for fault-tolerant algorithms across qubit technologies, and one circuit implemented in Qiskit, PennyLane, Cirq and Q# with explicit bit-ordering conversions.

| | |
|:--|:--|
| **Concepts** | Q# operations · qubit allocation · Grover in Q# · logical vs. physical resources · T factories · cross-SDK equivalence |
| **Prerequisites** | [02 · Algorithms](../02-algorithms/README.md). |

## Notebooks

| # | Notebook | What it does | Key result | SDK |
|:-:|:--|:--|:--|:--|
| 01 | [Q# basics & teleportation](01_qsharp_basics_and_teleportation.ipynb) | Superposition, entanglement and noisy teleportation in Q#. | Q# operations driven from Python; noisy teleportation with `DepolarizingNoise` | Q# (QDK) |
| 02 | [Grover in Q#](02_qsharp_grover_search.ipynb) | Generic Grover search in Q#; success probability and query scaling. | P ≥ 0.95 up to n = 10; π/4·√N oracle-call scaling | Q# |
| 03 | [Resource estimation](03_qsharp_resource_estimation.ipynb) | Physical-qubit and runtime estimates for arithmetic circuits. | 32-bit multiplier: 4.6 × 10⁵ physical qubits, 64 ms (gate_ns_e3) | Q# Resource Estimator |
| 04 | [One circuit, four SDKs](04_cross_framework_benchmark.ipynb) | Identical output distributions across four SDKs; Qiskit → Q# interop. | identical states (overlap 1.0000000000); Qiskit → Q# interop | Qiskit · PennyLane · Cirq · Q# |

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
