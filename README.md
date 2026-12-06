<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/banner-dark.png"/>
  <img alt="quantum-lab — a working laboratory notebook in quantum computing" src="docs/assets/banner-light.png" width="100%"/>
</picture>

<p align="center">
  <b>Hands-on quantum computing, from single qubits to fault-tolerant resource estimates.</b><br/>
  54 executed notebooks · solved Qiskit Global Summer School 2025 and 2026 labs · 6 paper replications · 5 SDKs · runs on real IBM Quantum hardware
</p>

<p align="center">
<a href="https://github.com/junyi4quantum/quantum-lab/actions/workflows/ci.yml"><img alt="CI" src="https://github.com/junyi4quantum/quantum-lab/actions/workflows/ci.yml/badge.svg"/></a> <img alt="Python 3.12" src="https://img.shields.io/badge/python-3.12-3776AB?logo=python&logoColor=white"/> <img alt="Qiskit 2.6" src="https://img.shields.io/badge/Qiskit-2.6-6929C4"/> <img alt="PennyLane 0.45" src="https://img.shields.io/badge/PennyLane-0.45-FF8C00"/> <img alt="Q# QDK 1.34" src="https://img.shields.io/badge/Q%23%20%2F%20QDK-1.34-0078D4"/> <img alt="Cirq 1.7" src="https://img.shields.io/badge/Cirq-1.7-4285F4"/> <img alt="Stim + PyMatching" src="https://img.shields.io/badge/Stim%20%2B%20PyMatching-1.16-2E7D32"/> <img alt="IBM Quantum hardware" src="https://img.shields.io/badge/hardware-ibm__fez%20%C2%B7%20IQM%20Garnet-052FAD"/> <a href="LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-lightgrey"/></a>
</p>

<p align="center">
  <a href="#overview">Overview</a> ·
  <a href="#curriculum">Curriculum</a> ·
  <a href="#results-on-real-quantum-hardware">Hardware results</a> ·
  <a href="#qiskit-global-summer-school-2026">QGSS 2026</a> ·
  <a href="#qiskit-global-summer-school-2025">QGSS 2025</a> ·
  <a href="#paper-replications">Replications</a> ·
  <a href="#gallery">Gallery</a> ·
  <a href="#getting-started">Getting started</a> ·
  <a href="#references">References</a>
</p>

---

## Overview

This repository is my working lab notebook for quantum computing. Every notebook is a small, self-contained study: it
states a question, implements the circuit or algorithm from scratch (library calls only where the library *is* the
point), checks the result against an exact or analytic reference, and ends with the numbers it actually produced.
Where something did not work the first time, the notebook says so and shows the fix.

<div align="center">

| **54** | **12** | **10** | **6** | **2** | **42** |
|:-:|:-:|:-:|:-:|:-:|:-:|
| executed notebooks | modules | QGSS labs (2025 + 2026) | paper replications | quantum processors | unit tests |

</div>

<table>
  <tr>
    <td width="50%" align="center" valign="top"><img src="figures/06_chsh_sweep.png" alt="<b>Bell nonlocality.</b> CHSH sweep: ideal, noise model and <code>ibm_fez</code>."/><br/><sub><b>Bell nonlocality.</b> CHSH sweep: ideal, noise model and <code>ibm_fez</code>.</sub></td>
    <td width="50%" align="center" valign="top"><img src="figures/06_surface_code_threshold.png" alt="<b>Error correction.</b> Surface-code curves cross at the threshold."/><br/><sub><b>Error correction.</b> Surface-code curves cross at the threshold.</sub></td>
  </tr>
  <tr>
    <td width="50%" align="center" valign="top"><img src="figures/03_vqe_h2_dissociation.png" alt="<b>Quantum chemistry.</b> VQE tracks full CI where Hartree–Fock fails."/><br/><sub><b>Quantum chemistry.</b> VQE tracks full CI where Hartree–Fock fails.</sub></td>
    <td width="50%" align="center" valign="top"><img src="figures/12_kim_kicked_ising.png" alt="<b>Error mitigation on hardware.</b> Kicked-Ising dynamics with ZNE on <code>ibm_fez</code>."/><br/><sub><b>Error mitigation on hardware.</b> Kicked-Ising dynamics with ZNE on <code>ibm_fez</code>.</sub></td>
  </tr>
</table>

## Curriculum

The modules are ordered from fundamentals to research-level topics; each has its own README with learning goals,
a notebook-by-notebook summary, selected figures and references.

| Module | Focus | Notebooks | Selected result |
|:--|:--|:-:|:--|
| [**01 · Foundations**](notebooks/01-foundations/README.md) | Qubits, gates, entanglement, tomography, teleportation, CHSH | 7 | CHSH S = 2.84 ideal; Bell tomography F = 0.997 |
| [**02 · Quantum algorithms**](notebooks/02-algorithms/README.md) | Oracle algorithms, Grover, QFT/QPE, Shor, amplitude estimation, HHL, walks | 8 | Shor factors 15 and 21; AE error slope −0.77 vs. −0.50 |
| [**03 · Variational methods and Hamiltonian simulation**](notebooks/03-variational/README.md) | VQE, QAOA, Trotterisation, barren plateaus, optimisers | 5 | VQE within 1.2 × 10⁻⁵ Ha of FCI for H₂ |
| [**04 · Quantum machine learning**](notebooks/04-qml/README.md) | Variational classifiers, quantum kernels, re-uploading, Born machines | 4 | kernel SVM 0.98 at tuned bandwidth |
| [**05 · Noise and error mitigation**](notebooks/05-noise-mitigation/README.md) | Noise channels, readout mitigation, ZNE, randomized benchmarking, Lindblad dynamics, process tomography | 6 | GHZ-8 population 0.716 → 0.985 |
| [**06 · Quantum error correction**](notebooks/06-error-correction/README.md) | Repetition and Shor codes, surface-code threshold | 2 | threshold ≈ 0.67 %, Λ(5→7) = 3.4 |
| [**07 · Real quantum hardware**](notebooks/07-hardware/README.md) | Transpilation and experiments on IBM / IQM hardware | 2 | CHSH S = 2.675 on ibm_fez |
| [**08 · Q# and cross-SDK work**](notebooks/08-qsharp/README.md) | Q#, resource estimation, four-SDK cross-check | 4 | identical states across 4 SDKs |
| [**09 · Coding challenges**](notebooks/09-challenges/README.md) | Eight self-checking coding problems | 2 | optimal cloner at fidelity 5/6 |
| [**10 · Projects**](notebooks/10-projects/README.md) | Phase transition, QRNG on hardware, QAOA vs. Goemans–Williamson, quantum Galton board | 4 | h_c = 1.026 by finite-size scaling |
| [**11 · Applications**](notebooks/11-applications/README.md) | QKD, portfolio optimisation, option pricing, medical classification | 4 | QBER 0.254 under intercept–resend |
| [**12 · Paper replications**](notebooks/12-paper-replications/README.md) | Six published results reproduced at small scale | 6 | 0.6924 QAOA bound reproduced |

<details>
<summary><b>Full notebook index</b> — all 54 notebooks with their headline results</summary>

<br/>

**[01 · Foundations](notebooks/01-foundations/README.md)**

| Notebook | Headline result | Open in |
|:--|:--|:-:|
| [**Qubits & Bloch sphere**](notebooks/01-foundations/01_qubits_and_bloch_sphere.ipynb)<br/><sub>Qiskit</sub> | gate trajectories; shot-noise exponent −0.502 (theory −0.5); Haar vs. naive sampling | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/01-foundations/01_qubits_and_bloch_sphere.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/01-foundations/01_qubits_and_bloch_sphere.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| [**Gates & circuit identities**](notebooks/01-foundations/02_gates_and_circuit_identities.ipynb)<br/><sub>Qiskit</sub> | 10 identities verified; KAK: SWAP / random SU(4) need 3 CNOTs; Heron-basis compilation | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/01-foundations/02_gates_and_circuit_identities.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/01-foundations/02_gates_and_circuit_identities.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| [**Entanglement: Bell, GHZ, W**](notebooks/01-foundations/03_entanglement_bell_ghz_w.ipynb)<br/><sub>Qiskit</sub> | W keeps pairwise concurrence 2/n after particle loss; 10-qubit Page curve | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/01-foundations/03_entanglement_bell_ghz_w.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/01-foundations/03_entanglement_bell_ghz_w.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| [**Measurement & state tomography**](notebooks/01-foundations/04_measurement_and_state_tomography.ipynb)<br/><sub>Qiskit + Aer</sub> | Bell tomography F = 0.997 (ideal) / 0.932 (noise model); 1/N infidelity scaling | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/01-foundations/04_measurement_and_state_tomography.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/01-foundations/04_measurement_and_state_tomography.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| [**Teleportation & superdense coding**](notebooks/01-foundations/05_teleportation_and_superdense_coding.ipynb)<br/><sub>Qiskit dynamic circuits</sub> | feed-forward teleportation F = 0.972 vs. deferred 0.963 under 2% CX noise | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/01-foundations/05_teleportation_and_superdense_coding.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/01-foundations/05_teleportation_and_superdense_coding.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| [**CHSH Bell inequality**](notebooks/01-foundations/06_chsh_bell_inequality.ipynb)<br/><sub>Qiskit + IBM hardware</sub> | S = 2.84 (ideal), 2.72 (ibm_torino noise model); violation threshold λ = 0.293 | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/01-foundations/06_chsh_bell_inequality.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/01-foundations/06_chsh_bell_inequality.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| [**Same primitives in Cirq**](notebooks/01-foundations/07_cirq_foundations.ipynb)<br/><sub>Cirq</sub> | endianness cross-check (overlap 0.150 → 1.000 after bit reversal); GHZ parity oscillations | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/01-foundations/07_cirq_foundations.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/01-foundations/07_cirq_foundations.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |

**[02 · Quantum algorithms](notebooks/02-algorithms/README.md)**

| Notebook | Headline result | Open in |
|:--|:--|:-:|
| [**Deutsch–Jozsa & Bernstein–Vazirani**](notebooks/02-algorithms/01_deutsch_jozsa_bernstein_vazirani.ipynb)<br/><sub>Qiskit</sub> | one-query decisions; BV success 0.99 → 0.78 (n = 2 → 14) on the Heron noise model | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/02-algorithms/01_deutsch_jozsa_bernstein_vazirani.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/02-algorithms/01_deutsch_jozsa_bernstein_vazirani.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| [**Simon's algorithm**](notebooks/02-algorithms/02_simon_algorithm.ipynb)<br/><sub>Qiskit</sub> | GF(2) solver recovers 125/125 secrets in ≈ n + 1 queries | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/02-algorithms/02_simon_algorithm.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/02-algorithms/02_simon_algorithm.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| [**Grover search + 3-SAT oracle**](notebooks/02-algorithms/03_grover_search_and_sat.ipynb)<br/><sub>Qiskit</sub> | 10-qubit SAT oracle: P(satisfying) 0.845 vs. 0.375 random | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/02-algorithms/03_grover_search_and_sat.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/02-algorithms/03_grover_search_and_sat.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| [**QFT & phase estimation**](notebooks/02-algorithms/04_qft_and_phase_estimation.ipynb)<br/><sub>Qiskit</sub> | QPE recovers a 2-qubit Hamiltonian spectrum to ±2π/2⁸ | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/02-algorithms/04_qft_and_phase_estimation.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/02-algorithms/04_qft_and_phase_estimation.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| [**Shor: period finding for 15 and 21**](notebooks/02-algorithms/05_shor_period_finding.ipynb)<br/><sub>Qiskit</sub> | 15 = 3 × 5, 21 = 3 × 7 from single runs; failure modes explained per base | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/02-algorithms/05_shor_period_finding.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/02-algorithms/05_shor_period_finding.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| [**Amplitude estimation vs. Monte Carlo**](notebooks/02-algorithms/06_amplitude_estimation.ipynb)<br/><sub>Qiskit</sub> | canonical QAE + MLAE; error slope −0.77 vs. −0.50 for Monte Carlo | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/02-algorithms/06_amplitude_estimation.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/02-algorithms/06_amplitude_estimation.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| [**HHL linear solver**](notebooks/02-algorithms/07_hhl_linear_systems.ipynb)<br/><sub>Qiskit</sub> | exact solution (F = 1.000000) when eigenvalues are representable; κ⁻² post-selection cost | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/02-algorithms/07_hhl_linear_systems.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/02-algorithms/07_hhl_linear_systems.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| [**Discrete-time quantum walks**](notebooks/02-algorithms/08_quantum_walks.ipynb)<br/><sub>Qiskit</sub> | ballistic spread σ = 0.5406 t (theory 0.5412 t) vs. √t classical | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/02-algorithms/08_quantum_walks.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/02-algorithms/08_quantum_walks.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |

**[03 · Variational methods and Hamiltonian simulation](notebooks/03-variational/README.md)**

| Notebook | Headline result | Open in |
|:--|:--|:-:|
| [**VQE: H₂ dissociation curve**](notebooks/03-variational/01_vqe_h2_dissociation.ipynb)<br/><sub>PennyLane qchem</sub> | within 1.2 × 10⁻⁵ Ha of FCI at all 16 geometries | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/03-variational/01_vqe_h2_dissociation.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/03-variational/01_vqe_h2_dissociation.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| [**QAOA for MaxCut**](notebooks/03-variational/02_qaoa_maxcut.ipynb)<br/><sub>Qiskit</sub> | ratio 0.80 → 0.99 for p = 1 → 6; noise flattens gains beyond p = 2 | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/03-variational/02_qaoa_maxcut.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/03-variational/02_qaoa_maxcut.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| [**Trotter–Suzuki simulation**](notebooks/03-variational/03_trotter_hamiltonian_simulation.ipynb)<br/><sub>Qiskit</sub> | infidelity slopes −1.95 / −4.03 (1st / 2nd order); optimal step count under noise | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/03-variational/03_trotter_hamiltonian_simulation.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/03-variational/03_trotter_hamiltonian_simulation.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| [**Barren plateaus**](notebooks/03-variational/04_barren_plateaus.ipynb)<br/><sub>PennyLane</sub> | global-cost gradient variance falls 1.7e-2 → 4.4e-7 from 2 to 10 qubits | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/03-variational/04_barren_plateaus.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/03-variational/04_barren_plateaus.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| [**Optimiser benchmark**](notebooks/03-variational/05_optimizer_benchmark.ipynb)<br/><sub>PennyLane</sub> | QNG reaches chemical accuracy in 26 iterations; SPSA cheapest per circuit early on | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/03-variational/05_optimizer_benchmark.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/03-variational/05_optimizer_benchmark.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |

**[04 · Quantum machine learning](notebooks/04-qml/README.md)**

| Notebook | Headline result | Open in |
|:--|:--|:-:|
| [**Variational classifier**](notebooks/04-qml/01_variational_classifier.ipynb)<br/><sub>PennyLane + sklearn</sub> | test accuracy 0.93 vs. RBF-SVM 1.00, MLP 0.89, logistic 0.87 | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/04-qml/01_variational_classifier.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/04-qml/01_variational_classifier.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| [**Quantum kernel SVM**](notebooks/04-qml/02_quantum_kernel_svm.ipynb)<br/><sub>Qiskit + sklearn</sub> | 0.98 accuracy at tuned bandwidth; exponential kernel concentration demonstrated | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/04-qml/02_quantum_kernel_svm.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/04-qml/02_quantum_kernel_svm.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| [**Data re-uploading**](notebooks/04-qml/03_data_reuploading_classifier.ipynb)<br/><sub>PennyLane</sub> | single-qubit classifier: 0.49 (1 layer) → 0.935 (3 layers) | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/04-qml/03_data_reuploading_classifier.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/04-qml/03_data_reuploading_classifier.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| [**Quantum circuit Born machine**](notebooks/04-qml/04_quantum_circuit_born_machine.ipynb)<br/><sub>PennyLane</sub> | 3×3 bars-and-stripes: 68% of mass on the 14 valid images (2.7% at random) | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/04-qml/04_quantum_circuit_born_machine.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/04-qml/04_quantum_circuit_born_machine.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |

**[05 · Noise and error mitigation](notebooks/05-noise-mitigation/README.md)**

| Notebook | Headline result | Open in |
|:--|:--|:-:|
| [**Noise channels & decoherence**](notebooks/05-noise-mitigation/01_noise_channels_and_decoherence.ipynb)<br/><sub>Qiskit Aer</sub> | T1 / T2 fits recover 120.5 / 81.9 µs (true 120 / 80); Heron calibration statistics | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/05-noise-mitigation/01_noise_channels_and_decoherence.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/05-noise-mitigation/01_noise_channels_and_decoherence.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| [**Readout-error mitigation**](notebooks/05-noise-mitigation/02_readout_error_mitigation.ipynb)<br/><sub>Qiskit</sub> | GHZ-8 population 0.716 → 0.985 after correction | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/05-noise-mitigation/02_readout_error_mitigation.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/05-noise-mitigation/02_readout_error_mitigation.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| [**Zero-noise extrapolation**](notebooks/05-noise-mitigation/03_zero_noise_extrapolation.ipynb)<br/><sub>Qiskit</sub> | mean bias −0.037 → −0.005 at equal spread | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/05-noise-mitigation/03_zero_noise_extrapolation.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/05-noise-mitigation/03_zero_noise_extrapolation.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| [**Randomized benchmarking**](notebooks/05-noise-mitigation/04_randomized_benchmarking.ipynb)<br/><sub>Qiskit</sub> | interleaved RB: r_SX = 4.9e-4 vs. injected 5.0e-4 | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/05-noise-mitigation/04_randomized_benchmarking.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/05-noise-mitigation/04_randomized_benchmarking.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| [**Lindblad open-system dynamics**](notebooks/05-noise-mitigation/05_lindblad_open_systems.ipynb)<br/><sub>QuTiP + Qiskit Aer</sub> | Liouvillian propagator ≡ Aer thermal-relaxation channel (F = 1.0000000000); entanglement sudden death at the predicted times | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/05-noise-mitigation/05_lindblad_open_systems.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/05-noise-mitigation/05_lindblad_open_systems.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| [**Process tomography & χ matrix**](notebooks/05-noise-mitigation/06_process_fidelity_chi_matrix.ipynb)<br/><sub>Qiskit Aer</sub> | noisy-CNOT F<sub>pro</sub> 0.9629 vs exact 0.9622; positivity projection biases F by up to −0.08; SPAM inflates r 2.5× | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/05-noise-mitigation/06_process_fidelity_chi_matrix.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/05-noise-mitigation/06_process_fidelity_chi_matrix.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |

**[06 · Quantum error correction](notebooks/06-error-correction/README.md)**

| Notebook | Headline result | Open in |
|:--|:--|:-:|
| [**Repetition & Shor codes**](notebooks/06-error-correction/01_repetition_and_shor_codes.ipynb)<br/><sub>Qiskit dynamic circuits</sub> | Shor code corrects all 36 single-qubit error cases (F = 1.000000) | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/06-error-correction/01_repetition_and_shor_codes.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/06-error-correction/01_repetition_and_shor_codes.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| [**Surface-code threshold**](notebooks/06-error-correction/02_surface_code_threshold_stim.ipynb)<br/><sub>Stim + PyMatching</sub> | threshold ≈ 0.67%; Λ(5→7) = 3.4 at p = 0.2% | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/06-error-correction/02_surface_code_threshold_stim.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/06-error-correction/02_surface_code_threshold_stim.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |

**[07 · Real quantum hardware](notebooks/07-hardware/README.md)**

| Notebook | Headline result | Open in |
|:--|:--|:-:|
| [**Transpilation & routing**](notebooks/07-hardware/01_transpilation_and_routing.ipynb)<br/><sub>Qiskit transpiler</sub> | noise-aware layout ESP 0.85 vs. 0.67 trivial; heavy-hex routing costs | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/07-hardware/01_transpilation_and_routing.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/07-hardware/01_transpilation_and_routing.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| [**Experiments on IBM Quantum hardware**](notebooks/07-hardware/02_ibm_hardware_experiments.ipynb)<br/><sub>Qiskit Runtime</sub> | 11 experiments on `ibm_fez` (137 s QPU): CHSH S = 2.675, Bell F = 0.958, repetition-code suppression d = 3 → 5 | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/07-hardware/02_ibm_hardware_experiments.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/07-hardware/02_ibm_hardware_experiments.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |

**[08 · Q# and cross-SDK work](notebooks/08-qsharp/README.md)**

| Notebook | Headline result | Open in |
|:--|:--|:-:|
| [**Q# basics & teleportation**](notebooks/08-qsharp/01_qsharp_basics_and_teleportation.ipynb)<br/><sub>Q# (QDK)</sub> | Q# operations driven from Python; noisy teleportation with `DepolarizingNoise` | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/08-qsharp/01_qsharp_basics_and_teleportation.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/08-qsharp/01_qsharp_basics_and_teleportation.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| [**Grover in Q#**](notebooks/08-qsharp/02_qsharp_grover_search.ipynb)<br/><sub>Q#</sub> | P ≥ 0.95 up to n = 10; π/4·√N oracle-call scaling | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/08-qsharp/02_qsharp_grover_search.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/08-qsharp/02_qsharp_grover_search.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| [**Resource estimation**](notebooks/08-qsharp/03_qsharp_resource_estimation.ipynb)<br/><sub>Q# Resource Estimator</sub> | 32-bit multiplier: 4.6 × 10⁵ physical qubits, 64 ms (gate_ns_e3) | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/08-qsharp/03_qsharp_resource_estimation.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/08-qsharp/03_qsharp_resource_estimation.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| [**One circuit, four SDKs**](notebooks/08-qsharp/04_cross_framework_benchmark.ipynb)<br/><sub>Qiskit · PennyLane · Cirq · Q#</sub> | identical states (overlap 1.0000000000); Qiskit → Q# interop | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/08-qsharp/04_cross_framework_benchmark.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/08-qsharp/04_cross_framework_benchmark.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |

**[09 · Coding challenges](notebooks/09-challenges/README.md)**

| Notebook | Headline result | Open in |
|:--|:--|:-:|
| [**Part 1**](notebooks/09-challenges/01_challenges_part1.ipynb)<br/><sub>PennyLane</sub> | swap test, Hadamard test, 1-CNOT state prep, quantum Zeno | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/09-challenges/01_challenges_part1.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/09-challenges/01_challenges_part1.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| [**Part 2**](notebooks/09-challenges/02_challenges_part2.ipynb)<br/><sub>PennyLane</sub> | GHZ game, variational compilation, optimal cloner (5/6), bomb tester | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/09-challenges/02_challenges_part2.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/09-challenges/02_challenges_part2.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |

**[10 · Projects](notebooks/10-projects/README.md)**

| Notebook | Headline result | Open in |
|:--|:--|:-:|
| [**TFIM quantum phase transition**](notebooks/10-projects/01_tfim_quantum_phase_transition.ipynb)<br/><sub>SciPy + PennyLane</sub> | h_c = 1.026 from finite-size scaling; HVA-VQE fidelity ≥ 0.9989 across the transition | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/10-projects/01_tfim_quantum_phase_transition.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/10-projects/01_tfim_quantum_phase_transition.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| [**Quantum random number generator**](notebooks/10-projects/02_quantum_random_number_generator.ipynb)<br/><sub>Qiskit + IBM hardware</sub> | 160k bits from `ibm_fez`: raw bits fail monobit (bias), Toeplitz-extracted bits pass all tests | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/10-projects/02_quantum_random_number_generator.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/10-projects/02_quantum_random_number_generator.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| [**QAOA vs. Goemans–Williamson**](notebooks/10-projects/03_qaoa_vs_goemans_williamson.ipynb)<br/><sub>NumPy (validated vs. Qiskit)</sub> | GW 0.95–0.97 vs. QAOA p = 3 0.89–0.95 on 48 instances | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/10-projects/03_qaoa_vs_goemans_williamson.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/10-projects/03_qaoa_vs_goemans_williamson.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| [**Quantum Galton board**](notebooks/10-projects/04_quantum_galton_board.ipynb)<br/><sub>PennyLane + Qiskit Aer</sub> | exact to 2×10⁻¹⁶ (N ≤ 12); rail sampler beats peg board under noise, TVD 0.090 vs 0.247 at N = 8 | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/10-projects/04_quantum_galton_board.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/10-projects/04_quantum_galton_board.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |

**[11 · Applications](notebooks/11-applications/README.md)**

| Notebook | Headline result | Open in |
|:--|:--|:-:|
| [**BB84 quantum key distribution**](notebooks/11-applications/01_bb84_quantum_key_distribution.ipynb)<br/><sub>Qiskit + NumPy</sub> | intercept–resend QBER 0.254 (theory 0.25); key rate follows 1 − 2h(Q), zero beyond Q = 0.110 | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/11-applications/01_bb84_quantum_key_distribution.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/11-applications/01_bb84_quantum_key_distribution.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| [**Portfolio optimisation with CVaR-QAOA**](notebooks/11-applications/02_portfolio_optimization_cvar_qaoa.ipynb)<br/><sub>Qiskit (validated) + NumPy</sub> | 8 assets, budget 4: P(optimum) 0.041 with CVaR p = 3 vs. 0.020 expectation vs. 1/256 uniform | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/11-applications/02_portfolio_optimization_cvar_qaoa.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/11-applications/02_portfolio_optimization_cvar_qaoa.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| [**Option pricing with amplitude estimation**](notebooks/11-applications/03_option_pricing_amplitude_estimation.ipynb)<br/><sub>Qiskit</sub> | MLAE error ∝ N^−0.92 vs. Monte Carlo N^−0.48; European call 0.10911 (grid 0.10909) | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/11-applications/03_option_pricing_amplitude_estimation.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/11-applications/03_option_pricing_amplitude_estimation.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| [**Breast-cancer classification: quantum vs. classical**](notebooks/11-applications/04_breast_cancer_quantum_classifiers.ipynb)<br/><sub>PennyLane + scikit-learn</sub> | classical 0.96 accuracy; quantum kernel 0.76 → 0.94 after bandwidth tuning; VQC 0.90 | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/11-applications/04_breast_cancer_quantum_classifiers.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/11-applications/04_breast_cancer_quantum_classifiers.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |

**[12 · Paper replications](notebooks/12-paper-replications/README.md)**

| Notebook | Headline result | Open in |
|:--|:--|:-:|
| [**Peruzzo et al. 2014 — VQE for HeH⁺**](notebooks/12-paper-replications/01_peruzzo2014_heh_vqe.ipynb)<br/><sub>PennyLane</sub> | full-CI curve to 2e-15 Ha; 10⁴ shots/term needed for chemical accuracy | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/12-paper-replications/01_peruzzo2014_heh_vqe.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/12-paper-replications/01_peruzzo2014_heh_vqe.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| [**Farhi et al. 2014 — QAOA p = 1 on 3-regular graphs**](notebooks/12-paper-replications/02_farhi2014_qaoa_3regular.ipynb)<br/><sub>Qiskit + NumPy</sub> | 0.6924 bound reproduced analytically and on 30 random graphs (min ratio 0.6925) | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/12-paper-replications/02_farhi2014_qaoa_3regular.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/12-paper-replications/02_farhi2014_qaoa_3regular.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| [**Mitarai et al. 2018 — quantum circuit learning**](notebooks/12-paper-replications/03_mitarai2018_quantum_circuit_learning.ipynb)<br/><sub>PennyLane</sub> | x², eˣ, sin πx, \|x\| fitted with RMSE 0.030–0.038; parameter shift = autodiff | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/12-paper-replications/03_mitarai2018_quantum_circuit_learning.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/12-paper-replications/03_mitarai2018_quantum_circuit_learning.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| [**Schuld et al. 2021 — data re-uploading as Fourier series**](notebooks/12-paper-replications/04_schuld2021_fourier_expressivity.ipynb)<br/><sub>PennyLane</sub> | spectrum = {−r…r}; degree-5 target needs r ≥ 5 (MSE 0.034 → 3e-5) | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/12-paper-replications/04_schuld2021_fourier_expressivity.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/12-paper-replications/04_schuld2021_fourier_expressivity.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| [**Huang et al. 2020 — classical shadows**](notebooks/12-paper-replications/05_huang2020_classical_shadows.ipynb)<br/><sub>NumPy</sub> | snapshot variance 2.8 / 8.9 / 27.0 vs. 3^k bound; error ∝ N^−1/2 for 249 observables | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/12-paper-replications/05_huang2020_classical_shadows.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/12-paper-replications/05_huang2020_classical_shadows.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| [**Kim et al. 2023 — kicked Ising + ZNE (12 qubits)**](notebooks/12-paper-replications/06_kim2023_kicked_ising_zne.ipynb)<br/><sub>Qiskit + Aer</sub> | mean error 0.049 → 0.009 with ZNE (FakeFez model); on `ibm_fez` 0.037 → 0.015 | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/12-paper-replications/06_kim2023_kicked_ising_zne.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/12-paper-replications/06_kim2023_kicked_ising_zne.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |

</details>

## Results on real quantum hardware

Experiments were executed on **`ibm_fez`** (IBM Heron r2, 156 qubits) through the IBM Quantum Open Plan, with a
cross-check on **IQM Garnet**. Raw counts and calibration snapshots are committed in [`data/hardware/`](data/hardware)
and [`qgss-2026/hardware/`](qgss-2026/hardware), so every analysis re-runs offline; the main analysis is in
[`07-hardware/02`](notebooks/07-hardware/02_ibm_hardware_experiments.ipynb).

<div align="center">

| Experiment | `ibm_fez` | IQM Garnet | Ideal |
|:--|:-:|:-:|:-:|
| ***Entanglement and nonlocality*** | | | |
| CHSH value *S*(π/4) | 2.675 | 2.752 | 2.828 |
| Bell-state fidelity (tomography) | 0.958 | 0.960 | 1 |
| GHZ-8 population, raw / readout-mitigated | 0.844 / 0.926 | 0.772 / 0.859 | 1 |
| GHZ-12 population, raw / readout-mitigated | 0.788 / 0.891 | — | 1 |
| GHZ-12 by dynamic circuit, *P*(0…0) + *P*(1…1) <sup>a</sup> | 0.396 | — | 1 |
| ***Protocols and algorithms*** | | | |
| Teleportation fidelity, feed-forward / deferred | 0.943 / 0.969 | — | 1 |
| Grover search (*n* = 3), success probability | 0.779 | — | 0.945 |
| ***Error suppression and characterisation*** | | | |
| Repetition code, logical error of \|1<sub>L</sub>⟩: bare / *d* = 3 / *d* = 5 | 6.8 % / 2.1 % / 0.58 % | — | — |
| ZNE, mean \|error\|: raw → readout → linear ZNE | 0.050 → 0.021 → 0.010 | — | 0 |
| Kicked Ising (12-qubit ring), mean \|error\|: raw → readout → ZNE <sup>b</sup> | 0.037 → 0.026 → 0.015 | — | 0 |
| Single-qubit randomized benchmarking, error per Clifford | 2.3 × 10⁻⁴ | — | — |

<sub><sup>a</sup> [QGSS 2026 Lab 2](qgss-2026/lab-2/QGSS2026_Lab2.ipynb) · <sup>b</sup> [Kim *et al.* 2023 replication](notebooks/12-paper-replications/06_kim2023_kicked_ising_zne.ipynb) · all other rows: [`07-hardware/02`](notebooks/07-hardware/02_ibm_hardware_experiments.ipynb). The IQM CHSH entry is the maximum over the measured angles.</sub>

</div>

<table>
  <tr>
    <td width="50%" align="center" valign="top"><img src="figures/07_hw_ghz.png" alt="<b>GHZ states on <code>ibm_fez</code></b>, raw and readout-mitigated."/><br/><sub><b>GHZ states on <code>ibm_fez</code></b>, raw and readout-mitigated.</sub></td>
    <td width="50%" align="center" valign="top"><img src="figures/07_hw_repetition_code.png" alt="<b>Repetition code</b> with mid-circuit syndromes: logical error falls with distance."/><br/><sub><b>Repetition code</b> with mid-circuit syndromes: logical error falls with distance.</sub></td>
  </tr>
</table>

## Qiskit Global Summer School 2026

[`qgss-2026/`](qgss-2026/README.md) contains my solutions to all five QGSS 2026 labs — transpilation, dynamic circuits,
error mitigation (PNA, TREX, PEC, shaded lightcones), optimisation with QAOA/PCE, and sample-based quantum
diagonalisation. The online grader is replaced by local checks (`self_check.py`). Every hardware cell sits behind a
`RUN_ON_HARDWARE` flag: the committed notebooks load the results of my `ibm_fez` run and fall back to clearly labelled
local stand-ins when no stored result exists, so each lab runs end to end without an IBM Quantum account.

<div align="center">

| Lab | Local simulation | `ibm_fez` (5 Dec 2026) |
|:--|:--|:--|
| [**Lab 1 · transpilation**](qgss-2026/lab-1/QGSS2026_Lab1.ipynb) | 15-qubit GHZ: depth 125 → 33, fidelity 0.41 → 0.47 (FakeTorino) | — |
| [**Lab 2 · dynamic circuits**](qgss-2026/lab-2/QGSS2026_Lab2.ipynb) | 12-qubit constant-depth GHZ, P(GHZ) = 0.60 | **0.40** |
| [**Lab 3 · error mitigation**](qgss-2026/lab-3/QGSS2026_Lab3.ipynb) | PNA 10q 9.24 → 10.00; ⟨Z₇⟩ 0.858 → 0.980 (PEC + SLC) | **PNA 8.95 → 9.87 (ideal 10); ⟨Z₇⟩ 0.866 → 0.898; SLC cuts γ² 18.9 → 1.35** |
| [**Lab 4b · optimisation (PCE)**](qgss-2026/lab-4/QGSS2026_Lab4b.ipynb) | partition difference 1429–2659 (shot noise only) | **TREX 231, ZNE 1179, none 1255** (of 78010) |
| [**Lab 4c · SQD for N₂**](qgss-2026/lab-4/QGSS2026_Lab4c.ipynb) | −108.840 Ha from synthetic samples | **−108.837 Ha** (CCSD −108.910); 2000/2000 distinct raw bitstrings |

</div>

<sub>Upstream material © IBM / Qiskit community, Apache-2.0 — see [`qgss-2026/NOTICE`](qgss-2026/NOTICE).</sub>

## Qiskit Global Summer School 2025

[`qgss-2025/`](qgss-2025/README.md) holds the five QGSS 2025 labs as I solved them in July 2025: Qiskit patterns, famous
experiments (double slit, CHSH, teleportation), QAOA under noise with layout selection and ZNE, sample-based quantum
diagonalisation for N₂, and quantum error correction up to the gross code. All **29/29** graded exercises were accepted by
the official grader at the time. The labs now re-run offline in a pinned Qiskit 2.1 environment with local checks, and
[`ANSWERS.md`](qgss-2025/ANSWERS.md) compares every answer with the official solution, including one that passed the
grader but was not general.

<div align="center">

| Lab | Local run | Hardware (2025) |
|:--|:--|:--|
| [**Lab 1 · famous experiments**](qgss-2025/lab-1/QGSS2025_Lab1.ipynb) | CHSH win probability 0.847 (classical 0.75); teleportation on FakeTorino P(0) = 0.984 | — |
| [**Lab 2 · QAOA under noise**](qgss-2025/lab-2/QGSS2025_Lab2.ipynb) | 5-node Max-cut: P(solution) 0.64 / 0.72 / 0.78 on fake Brisbane / Sherbrooke / Torino | **`ibm_torino` ⟨H⟩ −2.752 → −3.568 with DD + twirling + TREX + ZNE** <sup>c</sup> |
| [**Lab 3 · SQD for N₂**](qgss-2025/lab-3/QGSS2025_Lab3.ipynb) | −108.969 Ha from IBM's stored device samples (exact −109.047) | — |
| [**Lab 4 · error correction**](qgss-2025/lab-4/QGSS2025_Lab4.ipynb) | Steane syndrome decoding; k = 2 (toric) vs 12 (gross) on 144 qubits | — |

</div>

<sub><sup>c</sup> Measured on a 5-qubit operator produced by a bug in my exercise-2 function (since fixed), not the intended 7-node problem; see the lab's notes. Upstream material © IBM / Qiskit community, Apache-2.0 — see [`qgss-2025/NOTICE`](qgss-2025/NOTICE).</sub>

## Paper replications

Each replication states the claim being tested, reproduces it at small scale and ends with an explicit
*reproduced / simplified / not replicated* table. These are reproductions of published work, not original research.

| # | Paper | Claim tested | Status | Notebook |
|:-:|:--|:--|:-:|:-:|
| **01** | **Peruzzo *et al.* (2014)**<br/><sub>Nat. Commun. **5**, 4213 · [doi:10.1038/ncomms5213](https://doi.org/10.1038/ncomms5213)</sub> | VQE recovers the HeH⁺ bond-dissociation curve | <img src="https://img.shields.io/badge/partial-d29922" alt="partial"/><br/><sub>simulator; no photonic hardware</sub> | [view](notebooks/12-paper-replications/01_peruzzo2014_heh_vqe.ipynb)<br/><a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/12-paper-replications/01_peruzzo2014_heh_vqe.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/12-paper-replications/01_peruzzo2014_heh_vqe.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| **02** | **Farhi, Goldstone & Gutmann (2014)**<br/><sub>arXiv:1411.4028 · [doi:10.48550/arXiv.1411.4028](https://doi.org/10.48550/arXiv.1411.4028)</sub> | p = 1 QAOA cuts ≥ 0.6924 of the edges of any 3-regular graph | <img src="https://img.shields.io/badge/reproduced-2ea44f" alt="reproduced"/><br/><sub>analytic + numerical</sub> | [view](notebooks/12-paper-replications/02_farhi2014_qaoa_3regular.ipynb)<br/><a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/12-paper-replications/02_farhi2014_qaoa_3regular.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/12-paper-replications/02_farhi2014_qaoa_3regular.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| **03** | **Mitarai *et al.* (2018)**<br/><sub>Phys. Rev. A **98**, 032309 · [doi:10.1103/PhysRevA.98.032309](https://doi.org/10.1103/PhysRevA.98.032309)</sub> | Shallow circuits learn 1-D functions with parameter-shift gradients | <img src="https://img.shields.io/badge/partial-d29922" alt="partial"/><br/><sub>reduced size</sub> | [view](notebooks/12-paper-replications/03_mitarai2018_quantum_circuit_learning.ipynb)<br/><a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/12-paper-replications/03_mitarai2018_quantum_circuit_learning.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/12-paper-replications/03_mitarai2018_quantum_circuit_learning.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| **04** | **Schuld, Sweke & Meyer (2021)**<br/><sub>Phys. Rev. A **103**, 032430 · [doi:10.1103/PhysRevA.103.032430](https://doi.org/10.1103/PhysRevA.103.032430)</sub> | Data encoding fixes the Fourier frequencies a model can express | <img src="https://img.shields.io/badge/reproduced-2ea44f" alt="reproduced"/><br/><sub>main 1-D demonstrations</sub> | [view](notebooks/12-paper-replications/04_schuld2021_fourier_expressivity.ipynb)<br/><a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/12-paper-replications/04_schuld2021_fourier_expressivity.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/12-paper-replications/04_schuld2021_fourier_expressivity.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| **05** | **Huang, Kueng & Preskill (2020)**<br/><sub>Nat. Phys. **16**, 1050 · [doi:10.1038/s41567-020-0932-7](https://doi.org/10.1038/s41567-020-0932-7)</sub> | Random-Pauli shadows predict many observables from few snapshots | <img src="https://img.shields.io/badge/partial-d29922" alt="partial"/><br/><sub>8-qubit TFIM ground state</sub> | [view](notebooks/12-paper-replications/05_huang2020_classical_shadows.ipynb)<br/><a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/12-paper-replications/05_huang2020_classical_shadows.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/12-paper-replications/05_huang2020_classical_shadows.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| **06** | **Kim *et al.* (2023)**<br/><sub>Nature **618**, 500 · [doi:10.1038/s41586-023-06096-3](https://doi.org/10.1038/s41586-023-06096-3)</sub> | Error mitigation gives accurate expectation values on a noisy processor | <img src="https://img.shields.io/badge/partial-d29922" alt="partial"/><br/><sub>12 qubits; simulator and `ibm_fez`</sub> | [view](notebooks/12-paper-replications/06_kim2023_kicked_ising_zne.ipynb)<br/><a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/12-paper-replications/06_kim2023_kicked_ising_zne.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/12-paper-replications/06_kim2023_kicked_ising_zne.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |

## Gallery

<table>
  <tr>
    <td width="33%" align="center" valign="top"><img src="figures/01_gate_trajectories.png" alt="Gates as Bloch-sphere rotations"/><br/><sub>Gates as Bloch-sphere rotations</sub></td>
    <td width="33%" align="center" valign="top"><img src="figures/03_page_curve.png" alt="Page curve vs. GHZ"/><br/><sub>Page curve vs. GHZ</sub></td>
    <td width="33%" align="center" valign="top"><img src="figures/02_quantum_walk_distribution.png" alt="Quantum vs. classical walk"/><br/><sub>Quantum vs. classical walk</sub></td>
  </tr>
  <tr>
    <td width="33%" align="center" valign="top"><img src="figures/02_shor_phases.png" alt="Shor phase peaks"/><br/><sub>Shor phase peaks</sub></td>
    <td width="33%" align="center" valign="top"><img src="figures/03_qaoa_landscape.png" alt="QAOA p = 1 landscape"/><br/><sub>QAOA p = 1 landscape</sub></td>
    <td width="33%" align="center" valign="top"><img src="figures/03_barren_plateau_qubits.png" alt="Barren plateaus"/><br/><sub>Barren plateaus</sub></td>
  </tr>
  <tr>
    <td width="33%" align="center" valign="top"><img src="figures/04_vqc_decision_boundary.png" alt="Variational classifier boundary"/><br/><sub>Variational classifier boundary</sub></td>
    <td width="33%" align="center" valign="top"><img src="figures/05_zne_extrapolation.png" alt="Zero-noise extrapolation"/><br/><sub>Zero-noise extrapolation</sub></td>
    <td width="33%" align="center" valign="top"><img src="figures/08_re_qubit_models.png" alt="Fault-tolerant cost by qubit technology"/><br/><sub>Fault-tolerant cost by qubit technology</sub></td>
  </tr>
  <tr>
    <td width="33%" align="center" valign="top"><img src="figures/11_bb84_key_rate.png" alt="BB84 secret-key rate"/><br/><sub>BB84 secret-key rate</sub></td>
    <td width="33%" align="center" valign="top"><img src="figures/12_farhi_qaoa_p1.png" alt="QAOA p = 1 guarantee"/><br/><sub>QAOA p = 1 guarantee</sub></td>
    <td width="33%" align="center" valign="top"><img src="figures/07_hw_repetition_code.png" alt="Repetition code on hardware"/><br/><sub>Repetition code on hardware</sub></td>
  </tr>
</table>

## Engineering notes

Pitfalls met along the way, each now handled explicitly in the code:

* **`PauliEvolutionGate` is simulated exactly.** `Statevector.evolve` and `Operator` use the gate's matrix exponential and
  ignore the Trotter `synthesis`; you have to `decompose()` to see Trotter error at all (`03-variational/03`).
* **Controlled Grover operators need the global phase.** Q = −A S₀ A† S_χ: the minus sign is invisible for Grover search
  but flips the eigenphases once Q is controlled in amplitude estimation (`02-algorithms/06`).
* **Transpiler level ≥ 2 permutes output qubits.** Compare with `Operator.from_circuit`, not `Operator`, after
  `ElidePermutations` (`01-foundations/02`).
* **ZNE folding has to survive the transpiler.** Fold on the logical circuit with barriers and transpile at
  `optimization_level=0` with a fixed layout; otherwise U†U cancels (`05-noise-mitigation/03`).
* **HVA needs the right boundary conditions.** A uniform-angle HVA reaches the TFIM ground state on a ring with n/2 layers
  but plateaus at 4–8% energy error on the open chain (`10-projects/01`).
* **Bit ordering.** Qiskit is little-endian, Cirq / PennyLane / Q# `dump_machine` are big-endian; every cross-SDK
  comparison reverses explicitly (`01-foundations/07`, `08-qsharp/04`).
* **Results text is written last.** Several first-draft conclusions were wrong once the numbers came in (e.g. the
  QAOA p = 1 ratio, the quantum-kernel optimum), so every "Results" cell quotes the executed output.

## Getting started

```bash
conda env create -f environment.yml      # or: python -m venv .venv && pip install -r requirements.txt && pip install -e .
conda activate qlab
pytest                                    # 42 unit tests (qlab helpers, QGSS self-checks)
python scripts/run_all_notebooks.py --module 01-foundations   # re-execute a module (or omit --module for all)
```

**Run in the cloud.** Every notebook starts with *Open in Colab / Kaggle / nbviewer* buttons, and each table above has the
same links. A setup cell at the top of each notebook detects Colab or Kaggle, clones this repository, installs the
dependencies from [`requirements-colab.txt`](requirements-colab.txt) and switches to the notebook's folder; locally it does
nothing. On Kaggle, enable *Internet* in the notebook settings first. Hardware notebooks read the stored results in
`data/hardware/`, so no IBM Quantum account is needed to reproduce the analyses.

Tested on Windows 11 and Ubuntu (CI) with Python 3.12. Re-executing every notebook takes about 2.5 hours on a 12-core
laptop; the longest are the QAOA-vs-Goemans–Williamson benchmark and the TFIM project. The QGSS labs use their own
pinned environments, described in [`qgss-2026/README.md`](qgss-2026/README.md) and [`qgss-2025/README.md`](qgss-2025/README.md).

<details>
<summary><b>Repository layout</b></summary>

```
quantum-lab/
├── notebooks/            # 54 executed notebooks in 12 modules (outputs committed)
├── qgss-2026/            # Qiskit Global Summer School 2026 labs, solved (own requirements file)
├── qgss-2025/            # Qiskit Global Summer School 2025 labs, solved (pinned Qiskit 2.1 environment)
├── src/qlab/             # shared helpers: plotting style, state analysis, tomography, mitigation, circuit builders
├── tests/                # pytest suite: qlab helpers + QGSS self-checks (42 tests)
├── data/hardware/        # raw counts + calibration snapshots from IBM Quantum runs
├── figures/              # every figure, regenerated by the notebooks
├── scripts/run_all_notebooks.py
├── .github/workflows/ci.yml
├── requirements.txt / environment.yml / pyproject.toml
└── LICENSE
```
</details>

**Conventions.** Fixed random seeds throughout; figures use the colour-blind-safe Okabe–Ito palette via
`qlab.set_style()` and are written to [`figures/`](figures) by `qlab.savefig`; bitstrings follow Qiskit's little-endian
order unless stated otherwise.

## References

<details open>
<summary><b>Methods and background</b></summary>

1. M. A. Nielsen and I. L. Chuang, *Quantum Computation and Quantum Information*, Cambridge University Press (2010).
2. V. Havlíček *et al.*, Supervised learning with quantum-enhanced feature spaces, *Nature* **567**, 209 (2019). [doi:10.1038/s41586-019-0980-2](https://doi.org/10.1038/s41586-019-0980-2)
3. J. R. McClean *et al.*, Barren plateaus in quantum neural network training landscapes, *Nat. Commun.* **9**, 4812 (2018).
4. M. Cerezo *et al.*, Cost function dependent barren plateaus in shallow parametrized quantum circuits, *Nat. Commun.* **12**, 1791 (2021).
5. L. Zhou *et al.*, Quantum approximate optimization algorithm: performance, mechanism, and implementation on near-term devices, *Phys. Rev. X* **10**, 021067 (2020).
6. Y. Suzuki *et al.*, Amplitude estimation without phase estimation, *Quantum Inf. Process.* **19**, 75 (2020). [doi:10.1007/s11128-019-2565-2](https://doi.org/10.1007/s11128-019-2565-2)
7. A. Pérez-Salinas *et al.*, Data re-uploading for a universal quantum classifier, *Quantum* **4**, 226 (2020).
8. W.-W. Ho and T. H. Hsieh, Efficient variational simulation of non-trivial quantum states, *SciPost Phys.* **6**, 029 (2019).
9. K. Temme, S. Bravyi and J. M. Gambetta, Error mitigation for short-depth quantum circuits, *Phys. Rev. Lett.* **119**, 180509 (2017). [doi:10.1103/PhysRevLett.119.180509](https://doi.org/10.1103/PhysRevLett.119.180509)
10. E. Magesan *et al.*, Efficient measurement of quantum gate error by interleaved randomized benchmarking, *Phys. Rev. Lett.* **109**, 080505 (2012).
11. C. Gidney, Stim: a fast stabilizer circuit simulator, *Quantum* **5**, 497 (2021); O. Higgott and C. Gidney, Sparse Blossom: correcting a million errors per core second with minimum-weight matching, arXiv:2303.15933 (2023).
12. V. Bužek and M. Hillery, Quantum copying: beyond the no-cloning theorem, *Phys. Rev. A* **54**, 1844 (1996).
</details>

<details>
<summary><b>Applications (module 11)</b></summary>

1. C. H. Bennett and G. Brassard, Quantum cryptography: public key distribution and coin tossing, reprinted in *Theor. Comput. Sci.* **560**, 7 (2014). [doi:10.1016/j.tcs.2014.05.025](https://doi.org/10.1016/j.tcs.2014.05.025)
2. P. W. Shor and J. Preskill, Simple proof of security of the BB84 quantum key distribution protocol, *Phys. Rev. Lett.* **85**, 441 (2000). [doi:10.1103/PhysRevLett.85.441](https://doi.org/10.1103/PhysRevLett.85.441)
3. P. Kl. Barkoutsos *et al.*, Improving variational quantum optimization using CVaR, *Quantum* **4**, 256 (2020). [doi:10.22331/q-2020-04-20-256](https://doi.org/10.22331/q-2020-04-20-256)
4. N. Stamatopoulos *et al.*, Option pricing using quantum computers, *Quantum* **4**, 291 (2020). [doi:10.22331/q-2020-07-06-291](https://doi.org/10.22331/q-2020-07-06-291)
5. G. Brassard, P. Høyer, M. Mosca and A. Tapp, Quantum amplitude amplification and estimation, *Contemp. Math.* **305**, 53 (2002). [doi:10.1090/conm/305/05215](https://doi.org/10.1090/conm/305/05215)
</details>

The six replicated papers are listed with DOIs in [Paper replications](#paper-replications); module-specific reading
lists are in each module README.

## License

Released under the [MIT License](LICENSE). The notebooks under `qgss-2025/` and `qgss-2026/` are derived from Apache-2.0
material; see [`qgss-2025/NOTICE`](qgss-2025/NOTICE) and [`qgss-2026/NOTICE`](qgss-2026/NOTICE).
