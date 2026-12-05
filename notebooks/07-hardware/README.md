<sub>[quantum-lab](../../README.md) / notebooks / 07-hardware</sub>

# 07 · Real quantum hardware

> Transpilation for heavy-hex devices, and a series of small experiments on IBM and IQM processors.

How circuits are mapped onto restricted connectivity and native gates, followed by a set of small experiments executed on `ibm_fez` (IBM Heron r2) with an IQM Garnet cross-check: GHZ states, Bell tomography, teleportation, small algorithms, randomized benchmarking, a repetition code with mid-circuit syndromes, and zero-noise extrapolation. Raw results are stored in [`data/hardware/`](../../data/hardware), so the notebook re-runs without an account.

| | |
|:--|:--|
| **Concepts** | heavy-hex coupling · SABRE routing · noise-aware layout · Sampler V2 · readout mitigation on hardware · dynamic circuits on hardware |
| **Prerequisites** | [05 · Noise and error mitigation](../05-noise-mitigation/README.md). |

## Notebooks

| # | Notebook | What it does | Key result | Open in |
|:-:|:--|:--|:--|:-:|
| **01** | [**Transpilation & routing**](01_transpilation_and_routing.ipynb)<br/><sub>Qiskit transpiler</sub> | Layout, routing and optimisation levels on a heavy-hex fake backend. | noise-aware layout ESP 0.85 vs. 0.67 trivial; heavy-hex routing costs | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/07-hardware/01_transpilation_and_routing.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/07-hardware/01_transpilation_and_routing.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| **02** | [**Experiments on IBM Quantum hardware**](02_ibm_hardware_experiments.ipynb)<br/><sub>Qiskit Runtime</sub> | GHZ, tomography, teleportation, algorithms, RB, repetition code and ZNE on ibm_fez, with an IQM Garnet comparison. | 11 experiments on `ibm_fez` (137 s QPU): CHSH S = 2.675, Bell F = 0.958, repetition-code suppression d = 3 → 5 | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/07-hardware/02_ibm_hardware_experiments.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/07-hardware/02_ibm_hardware_experiments.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |

## Selected figures

<table>
  <tr>
    <td width="50%" valign="top"><img src="../../figures/07_hw_ghz.png" alt="GHZ populations on ibm_fez, raw and readout-mitigated."/><br/><sub><b>Figure 1.</b> GHZ populations on ibm_fez, raw and readout-mitigated.</sub></td>
    <td width="50%" valign="top"><img src="../../figures/07_hw_repetition_code.png" alt="Repetition code on hardware: logical error falls with distance."/><br/><sub><b>Figure 2.</b> Repetition code on hardware: logical error falls with distance.</sub></td>
  </tr>
</table>

## Running this module

```bash
python scripts/run_all_notebooks.py --module 07-hardware
```

Notebooks execute top to bottom with fixed seeds and write their figures to [`figures/`](../../figures). Each ends with a **Results** cell that quotes the executed output.

## Further reading

1. G. Li, Y. Ding and Y. Xie, *Tackling the qubit mapping problem for NISQ-era quantum devices*, ASPLOS (2019).
2. IBM Quantum documentation, *Qiskit Runtime primitives* (2026).

---

<sub>[← 06 · Quantum error correction](../06-error-correction/README.md) · [08 · Q# and cross-SDK work →](../08-qsharp/README.md)</sub>
