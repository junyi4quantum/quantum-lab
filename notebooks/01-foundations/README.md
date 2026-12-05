<sub>[quantum-lab](../../README.md) / notebooks / 01-foundations</sub>

# 01 · Foundations

> Single qubits, gates, entanglement, measurement and the first non-classical experiment.

The building blocks every later module relies on: statevectors and the Bloch sphere, gate identities and compilation to a native basis, entanglement measures, tomography, teleportation with mid-circuit measurement, and a CHSH violation that is later repeated on real hardware. The module closes by rebuilding the same primitives in Cirq to make qubit-ordering conventions explicit.

| | |
|:--|:--|
| **Concepts** | Bloch sphere · Born rule · shot noise · KAK / Euler decompositions · Schmidt decomposition · concurrence · state tomography · dynamic circuits · CHSH |
| **Prerequisites** | Linear algebra (complex vectors, unitary matrices, tensor products). |

## Notebooks

| # | Notebook | What it does | Key result | Open in |
|:-:|:--|:--|:--|:-:|
| **01** | [**Qubits & Bloch sphere**](01_qubits_and_bloch_sphere.ipynb)<br/><sub>Qiskit</sub> | Map states to Bloch vectors, visualise gates as rotations, check the Born rule and 1/√N shot noise. | gate trajectories; shot-noise exponent −0.502 (theory −0.5); Haar vs. naive sampling | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/01-foundations/01_qubits_and_bloch_sphere.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/01-foundations/01_qubits_and_bloch_sphere.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| **02** | [**Gates & circuit identities**](02_gates_and_circuit_identities.ipynb)<br/><sub>Qiskit</sub> | Verify circuit identities, Euler/KAK decompositions and compile to the Heron native gate set. | 10 identities verified; KAK: SWAP / random SU(4) need 3 CNOTs; Heron-basis compilation | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/01-foundations/02_gates_and_circuit_identities.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/01-foundations/02_gates_and_circuit_identities.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| **03** | [**Entanglement: Bell, GHZ, W**](03_entanglement_bell_ghz_w.ipynb)<br/><sub>Qiskit</sub> | Prepare Bell, GHZ and W states; Schmidt spectra, entropy, concurrence, robustness to particle loss. | W keeps pairwise concurrence 2/n after particle loss; 10-qubit Page curve | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/01-foundations/03_entanglement_bell_ghz_w.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/01-foundations/03_entanglement_bell_ghz_w.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| **04** | [**Measurement & state tomography**](04_measurement_and_state_tomography.ipynb)<br/><sub>Qiskit + Aer</sub> | Pauli-basis measurement and linear-inversion tomography with projection onto physical states. | Bell tomography F = 0.997 (ideal) / 0.932 (noise model); 1/N infidelity scaling | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/01-foundations/04_measurement_and_state_tomography.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/01-foundations/04_measurement_and_state_tomography.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| **05** | [**Teleportation & superdense coding**](05_teleportation_and_superdense_coding.ipynb)<br/><sub>Qiskit dynamic circuits</sub> | Teleportation with feed-forward (`if_test`) vs. deferred measurement; superdense coding. | feed-forward teleportation F = 0.972 vs. deferred 0.963 under 2% CX noise | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/01-foundations/05_teleportation_and_superdense_coding.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/01-foundations/05_teleportation_and_superdense_coding.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| **06** | [**CHSH Bell inequality**](06_chsh_bell_inequality.ipynb)<br/><sub>Qiskit + IBM hardware</sub> | Sweep the measurement angle, violate CHSH and find the noise level at which the violation disappears. | S = 2.84 (ideal), 2.72 (ibm_torino noise model); violation threshold λ = 0.293 | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/01-foundations/06_chsh_bell_inequality.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/01-foundations/06_chsh_bell_inequality.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| **07** | [**Same primitives in Cirq**](07_cirq_foundations.ipynb)<br/><sub>Cirq</sub> | Same circuits in Cirq; explicit big- vs. little-endian cross-checks against Qiskit. | endianness cross-check (overlap 0.150 → 1.000 after bit reversal); GHZ parity oscillations | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/01-foundations/07_cirq_foundations.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/01-foundations/07_cirq_foundations.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |

## Selected figures

<table>
  <tr>
    <td width="50%" valign="top"><img src="../../figures/01_gate_trajectories.png" alt="Single-qubit gates as rotations of the Bloch vector."/><br/><sub><b>Figure 1.</b> Single-qubit gates as rotations of the Bloch vector.</sub></td>
    <td width="50%" valign="top"><img src="../../figures/06_chsh_sweep.png" alt="CHSH value versus measurement angle: ideal, noise model and ibm_fez."/><br/><sub><b>Figure 2.</b> CHSH value versus measurement angle: ideal, noise model and ibm_fez.</sub></td>
  </tr>
</table>

## Running this module

```bash
python scripts/run_all_notebooks.py --module 01-foundations
```

Notebooks execute top to bottom with fixed seeds and write their figures to [`figures/`](../../figures). Each ends with a **Results** cell that quotes the executed output.

## Further reading

1. M. A. Nielsen and I. L. Chuang, *Quantum Computation and Quantum Information*, Cambridge University Press (2010).
2. J. F. Clauser, M. A. Horne, A. Shimony and R. A. Holt, *Proposed experiment to test local hidden-variable theories*, Phys. Rev. Lett. **23**, 880 (1969).
3. C. H. Bennett et al., *Teleporting an unknown quantum state via dual classical and Einstein–Podolsky–Rosen channels*, Phys. Rev. Lett. **70**, 1895 (1993).
4. W. K. Wootters, *Entanglement of formation of an arbitrary state of two qubits*, Phys. Rev. Lett. **80**, 2245 (1998).
5. W. Dür, G. Vidal and J. I. Cirac, *Three qubits can be entangled in two inequivalent ways*, Phys. Rev. A **62**, 062314 (2000).

---

<sub>[02 · Quantum algorithms →](../02-algorithms/README.md)</sub>
