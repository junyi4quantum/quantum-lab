<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/banner-dark.png"/>
  <img alt="quantum-lab — a working laboratory notebook in quantum computing" src="docs/assets/banner-light.png" width="100%"/>
</picture>

<p align="center">
  <b>Hands-on quantum computing, from single qubits to fault-tolerant resource estimates.</b><br/>
  51 executed notebooks · solved Qiskit Global Summer School 2026 labs · 6 paper replications · 5 SDKs · runs on real IBM Quantum hardware
</p>

<p align="center">
<a href="https://github.com/junyi4quantum/quantum-lab/actions/workflows/ci.yml"><img alt="CI" src="https://github.com/junyi4quantum/quantum-lab/actions/workflows/ci.yml/badge.svg"/></a> <img alt="Python 3.12" src="https://img.shields.io/badge/python-3.12-3776AB?logo=python&logoColor=white"/> <img alt="Qiskit 2.6" src="https://img.shields.io/badge/Qiskit-2.6-6929C4"/> <img alt="PennyLane 0.45" src="https://img.shields.io/badge/PennyLane-0.45-FF8C00"/> <img alt="Q# QDK 1.34" src="https://img.shields.io/badge/Q%23%20%2F%20QDK-1.34-0078D4"/> <img alt="Cirq 1.7" src="https://img.shields.io/badge/Cirq-1.7-4285F4"/> <img alt="Stim + PyMatching" src="https://img.shields.io/badge/Stim%20%2B%20PyMatching-1.16-2E7D32"/> <img alt="IBM Quantum hardware" src="https://img.shields.io/badge/hardware-ibm__fez%20%C2%B7%20IQM%20Garnet-052FAD"/> <a href="LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-lightgrey"/></a>
</p>

<p align="center">
  <a href="#overview">Overview</a> ·
  <a href="#curriculum">Curriculum</a> ·
  <a href="#results-on-real-quantum-hardware">Hardware results</a> ·
  <a href="#qiskit-global-summer-school-2026">QGSS 2026</a> ·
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

| **51** | **12** | **5** | **6** | **2** | **42** |
|:-:|:-:|:-:|:-:|:-:|:-:|
| executed notebooks | modules | QGSS 2026 labs | paper replications | quantum processors | unit tests |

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
| [**05 · Noise and error mitigation**](notebooks/05-noise-mitigation/README.md) | Noise channels, readout mitigation, ZNE, randomized benchmarking | 4 | GHZ-8 population 0.716 → 0.985 |
| [**06 · Quantum error correction**](notebooks/06-error-correction/README.md) | Repetition and Shor codes, surface-code threshold | 2 | threshold ≈ 0.67 %, Λ(5→7) = 3.4 |
| [**07 · Real quantum hardware**](notebooks/07-hardware/README.md) | Transpilation and experiments on IBM / IQM hardware | 2 | CHSH S = 2.675 on ibm_fez |
| [**08 · Q# and cross-SDK work**](notebooks/08-qsharp/README.md) | Q#, resource estimation, four-SDK cross-check | 4 | identical states across 4 SDKs |
| [**09 · Coding challenges**](notebooks/09-challenges/README.md) | Eight self-checking coding problems | 2 | optimal cloner at fidelity 5/6 |
| [**10 · Projects**](notebooks/10-projects/README.md) | Phase transition, QRNG on hardware, QAOA vs. Goemans–Williamson | 3 | h_c = 1.026 by finite-size scaling |
| [**11 · Applications**](notebooks/11-applications/README.md) | QKD, portfolio optimisation, option pricing, medical classification | 4 | QBER 0.254 under intercept–resend |
| [**12 · Paper replications**](notebooks/12-paper-replications/README.md) | Six published results reproduced at small scale | 6 | 0.6924 QAOA bound reproduced |

<details>
<summary><b>Full notebook index</b> — all 51 notebooks with their headline results</summary>

<br/>

**[01 · Foundations](notebooks/01-foundations/README.md)**

| Notebook | SDK | Headline result |
|:--|:--|:--|
| [Qubits & Bloch sphere](notebooks/01-foundations/01_qubits_and_bloch_sphere.ipynb) | Qiskit | gate trajectories; shot-noise exponent −0.502 (theory −0.5); Haar vs. naive sampling |
| [Gates & circuit identities](notebooks/01-foundations/02_gates_and_circuit_identities.ipynb) | Qiskit | 10 identities verified; KAK: SWAP / random SU(4) need 3 CNOTs; Heron-basis compilation |
| [Entanglement: Bell, GHZ, W](notebooks/01-foundations/03_entanglement_bell_ghz_w.ipynb) | Qiskit | W keeps pairwise concurrence 2/n after particle loss; 10-qubit Page curve |
| [Measurement & state tomography](notebooks/01-foundations/04_measurement_and_state_tomography.ipynb) | Qiskit + Aer | Bell tomography F = 0.997 (ideal) / 0.932 (noise model); 1/N infidelity scaling |
| [Teleportation & superdense coding](notebooks/01-foundations/05_teleportation_and_superdense_coding.ipynb) | Qiskit dynamic circuits | feed-forward teleportation F = 0.972 vs. deferred 0.963 under 2% CX noise |
| [CHSH Bell inequality](notebooks/01-foundations/06_chsh_bell_inequality.ipynb) | Qiskit + IBM hardware | S = 2.84 (ideal), 2.72 (ibm_torino noise model); violation threshold λ = 0.293 |
| [Same primitives in Cirq](notebooks/01-foundations/07_cirq_foundations.ipynb) | Cirq | endianness cross-check (overlap 0.150 → 1.000 after bit reversal); GHZ parity oscillations |

**[02 · Quantum algorithms](notebooks/02-algorithms/README.md)**

| Notebook | SDK | Headline result |
|:--|:--|:--|
| [Deutsch–Jozsa & Bernstein–Vazirani](notebooks/02-algorithms/01_deutsch_jozsa_bernstein_vazirani.ipynb) | Qiskit | one-query decisions; BV success 0.99 → 0.78 (n = 2 → 14) on the Heron noise model |
| [Simon's algorithm](notebooks/02-algorithms/02_simon_algorithm.ipynb) | Qiskit | GF(2) solver recovers 125/125 secrets in ≈ n + 1 queries |
| [Grover search + 3-SAT oracle](notebooks/02-algorithms/03_grover_search_and_sat.ipynb) | Qiskit | 10-qubit SAT oracle: P(satisfying) 0.845 vs. 0.375 random |
| [QFT & phase estimation](notebooks/02-algorithms/04_qft_and_phase_estimation.ipynb) | Qiskit | QPE recovers a 2-qubit Hamiltonian spectrum to ±2π/2⁸ |
| [Shor: period finding for 15 and 21](notebooks/02-algorithms/05_shor_period_finding.ipynb) | Qiskit | 15 = 3 × 5, 21 = 3 × 7 from single runs; failure modes explained per base |
| [Amplitude estimation vs. Monte Carlo](notebooks/02-algorithms/06_amplitude_estimation.ipynb) | Qiskit | canonical QAE + MLAE; error slope −0.77 vs. −0.50 for Monte Carlo |
| [HHL linear solver](notebooks/02-algorithms/07_hhl_linear_systems.ipynb) | Qiskit | exact solution (F = 1.000000) when eigenvalues are representable; κ⁻² post-selection cost |
| [Discrete-time quantum walks](notebooks/02-algorithms/08_quantum_walks.ipynb) | Qiskit | ballistic spread σ = 0.5406 t (theory 0.5412 t) vs. √t classical |

**[03 · Variational methods and Hamiltonian simulation](notebooks/03-variational/README.md)**

| Notebook | SDK | Headline result |
|:--|:--|:--|
| [VQE: H₂ dissociation curve](notebooks/03-variational/01_vqe_h2_dissociation.ipynb) | PennyLane qchem | within 1.2 × 10⁻⁵ Ha of FCI at all 16 geometries |
| [QAOA for MaxCut](notebooks/03-variational/02_qaoa_maxcut.ipynb) | Qiskit | ratio 0.80 → 0.99 for p = 1 → 6; noise flattens gains beyond p = 2 |
| [Trotter–Suzuki simulation](notebooks/03-variational/03_trotter_hamiltonian_simulation.ipynb) | Qiskit | infidelity slopes −1.95 / −4.03 (1st / 2nd order); optimal step count under noise |
| [Barren plateaus](notebooks/03-variational/04_barren_plateaus.ipynb) | PennyLane | global-cost gradient variance falls 1.7e-2 → 4.4e-7 from 2 to 10 qubits |
| [Optimiser benchmark](notebooks/03-variational/05_optimizer_benchmark.ipynb) | PennyLane | QNG reaches chemical accuracy in 26 iterations; SPSA cheapest per circuit early on |

**[04 · Quantum machine learning](notebooks/04-qml/README.md)**

| Notebook | SDK | Headline result |
|:--|:--|:--|
| [Variational classifier](notebooks/04-qml/01_variational_classifier.ipynb) | PennyLane + sklearn | test accuracy 0.93 vs. RBF-SVM 1.00, MLP 0.89, logistic 0.87 |
| [Quantum kernel SVM](notebooks/04-qml/02_quantum_kernel_svm.ipynb) | Qiskit + sklearn | 0.98 accuracy at tuned bandwidth; exponential kernel concentration demonstrated |
| [Data re-uploading](notebooks/04-qml/03_data_reuploading_classifier.ipynb) | PennyLane | single-qubit classifier: 0.49 (1 layer) → 0.935 (3 layers) |
| [Quantum circuit Born machine](notebooks/04-qml/04_quantum_circuit_born_machine.ipynb) | PennyLane | 3×3 bars-and-stripes: 68% of mass on the 14 valid images (2.7% at random) |

**[05 · Noise and error mitigation](notebooks/05-noise-mitigation/README.md)**

| Notebook | SDK | Headline result |
|:--|:--|:--|
| [Noise channels & decoherence](notebooks/05-noise-mitigation/01_noise_channels_and_decoherence.ipynb) | Qiskit Aer | T1 / T2 fits recover 120.5 / 81.9 µs (true 120 / 80); Heron calibration statistics |
| [Readout-error mitigation](notebooks/05-noise-mitigation/02_readout_error_mitigation.ipynb) | Qiskit | GHZ-8 population 0.716 → 0.985 after correction |
| [Zero-noise extrapolation](notebooks/05-noise-mitigation/03_zero_noise_extrapolation.ipynb) | Qiskit | mean bias −0.037 → −0.005 at equal spread |
| [Randomized benchmarking](notebooks/05-noise-mitigation/04_randomized_benchmarking.ipynb) | Qiskit | interleaved RB: r_SX = 4.9e-4 vs. injected 5.0e-4 |

**[06 · Quantum error correction](notebooks/06-error-correction/README.md)**

| Notebook | SDK | Headline result |
|:--|:--|:--|
| [Repetition & Shor codes](notebooks/06-error-correction/01_repetition_and_shor_codes.ipynb) | Qiskit dynamic circuits | Shor code corrects all 36 single-qubit error cases (F = 1.000000) |
| [Surface-code threshold](notebooks/06-error-correction/02_surface_code_threshold_stim.ipynb) | Stim + PyMatching | threshold ≈ 0.67%; Λ(5→7) = 3.4 at p = 0.2% |

**[07 · Real quantum hardware](notebooks/07-hardware/README.md)**

| Notebook | SDK | Headline result |
|:--|:--|:--|
| [Transpilation & routing](notebooks/07-hardware/01_transpilation_and_routing.ipynb) | Qiskit transpiler | noise-aware layout ESP 0.85 vs. 0.67 trivial; heavy-hex routing costs |
| [Experiments on IBM Quantum hardware](notebooks/07-hardware/02_ibm_hardware_experiments.ipynb) | Qiskit Runtime | 11 experiments on `ibm_fez` (137 s QPU): CHSH S = 2.675, Bell F = 0.958, repetition-code suppression d = 3 → 5 |

**[08 · Q# and cross-SDK work](notebooks/08-qsharp/README.md)**

| Notebook | SDK | Headline result |
|:--|:--|:--|
| [Q# basics & teleportation](notebooks/08-qsharp/01_qsharp_basics_and_teleportation.ipynb) | Q# (QDK) | Q# operations driven from Python; noisy teleportation with `DepolarizingNoise` |
| [Grover in Q#](notebooks/08-qsharp/02_qsharp_grover_search.ipynb) | Q# | P ≥ 0.95 up to n = 10; π/4·√N oracle-call scaling |
| [Resource estimation](notebooks/08-qsharp/03_qsharp_resource_estimation.ipynb) | Q# Resource Estimator | 32-bit multiplier: 4.6 × 10⁵ physical qubits, 64 ms (gate_ns_e3) |
| [One circuit, four SDKs](notebooks/08-qsharp/04_cross_framework_benchmark.ipynb) | Qiskit · PennyLane · Cirq · Q# | identical states (overlap 1.0000000000); Qiskit → Q# interop |

**[09 · Coding challenges](notebooks/09-challenges/README.md)**

| Notebook | SDK | Headline result |
|:--|:--|:--|
| [Part 1](notebooks/09-challenges/01_challenges_part1.ipynb) | PennyLane | swap test, Hadamard test, 1-CNOT state prep, quantum Zeno |
| [Part 2](notebooks/09-challenges/02_challenges_part2.ipynb) | PennyLane | GHZ game, variational compilation, optimal cloner (5/6), bomb tester |

**[10 · Projects](notebooks/10-projects/README.md)**

| Notebook | SDK | Headline result |
|:--|:--|:--|
| [TFIM quantum phase transition](notebooks/10-projects/01_tfim_quantum_phase_transition.ipynb) | SciPy + PennyLane | h_c = 1.026 from finite-size scaling; HVA-VQE fidelity ≥ 0.9989 across the transition |
| [Quantum random number generator](notebooks/10-projects/02_quantum_random_number_generator.ipynb) | Qiskit + IBM hardware | 160k bits from `ibm_fez`: raw bits fail monobit (bias), Toeplitz-extracted bits pass all tests |
| [QAOA vs. Goemans–Williamson](notebooks/10-projects/03_qaoa_vs_goemans_williamson.ipynb) | NumPy (validated vs. Qiskit) | GW 0.95–0.97 vs. QAOA p = 3 0.89–0.95 on 48 instances |

**[11 · Applications](notebooks/11-applications/README.md)**

| Notebook | SDK | Headline result |
|:--|:--|:--|
| [BB84 quantum key distribution](notebooks/11-applications/01_bb84_quantum_key_distribution.ipynb) | Qiskit + NumPy | intercept–resend QBER 0.254 (theory 0.25); key rate follows 1 − 2h(Q), zero beyond Q = 0.110 |
| [Portfolio optimisation with CVaR-QAOA](notebooks/11-applications/02_portfolio_optimization_cvar_qaoa.ipynb) | Qiskit (validated) + NumPy | 8 assets, budget 4: P(optimum) 0.041 with CVaR p = 3 vs. 0.020 expectation vs. 1/256 uniform |
| [Option pricing with amplitude estimation](notebooks/11-applications/03_option_pricing_amplitude_estimation.ipynb) | Qiskit | MLAE error ∝ N^−0.92 vs. Monte Carlo N^−0.48; European call 0.10911 (grid 0.10909) |
| [Breast-cancer classification: quantum vs. classical](notebooks/11-applications/04_breast_cancer_quantum_classifiers.ipynb) | PennyLane + scikit-learn | classical 0.96 accuracy; quantum kernel 0.76 → 0.94 after bandwidth tuning; VQC 0.90 |

**[12 · Paper replications](notebooks/12-paper-replications/README.md)**

| Notebook | SDK | Headline result |
|:--|:--|:--|
| [Peruzzo et al. 2014 — VQE for HeH⁺](notebooks/12-paper-replications/01_peruzzo2014_heh_vqe.ipynb) | PennyLane | full-CI curve to 2e-15 Ha; 10⁴ shots/term needed for chemical accuracy |
| [Farhi et al. 2014 — QAOA p = 1 on 3-regular graphs](notebooks/12-paper-replications/02_farhi2014_qaoa_3regular.ipynb) | Qiskit + NumPy | 0.6924 bound reproduced analytically and on 30 random graphs (min ratio 0.6925) |
| [Mitarai et al. 2018 — quantum circuit learning](notebooks/12-paper-replications/03_mitarai2018_quantum_circuit_learning.ipynb) | PennyLane | x², eˣ, sin πx, \|x\| fitted with RMSE 0.030–0.038; parameter shift = autodiff |
| [Schuld et al. 2021 — data re-uploading as Fourier series](notebooks/12-paper-replications/04_schuld2021_fourier_expressivity.ipynb) | PennyLane | spectrum = {−r…r}; degree-5 target needs r ≥ 5 (MSE 0.034 → 3e-5) |
| [Huang et al. 2020 — classical shadows](notebooks/12-paper-replications/05_huang2020_classical_shadows.ipynb) | NumPy | snapshot variance 2.8 / 8.9 / 27.0 vs. 3^k bound; error ∝ N^−1/2 for 249 observables |
| [Kim et al. 2023 — kicked Ising + ZNE (12 qubits)](notebooks/12-paper-replications/06_kim2023_kicked_ising_zne.ipynb) | Qiskit + Aer | mean error 0.049 → 0.009 with ZNE (FakeFez model); on `ibm_fez` 0.037 → 0.015 |

</details>

## Results on real quantum hardware

Experiments were executed on **`ibm_fez`** (IBM Heron r2, 156 qubits) through the IBM Quantum Open Plan, with a
cross-check on **IQM Garnet**. Raw counts and calibration snapshots are committed in [`data/hardware/`](data/hardware)
and [`qgss-2026/hardware/`](qgss-2026/hardware), so every analysis re-runs offline; the main analysis is in
[`07-hardware/02`](notebooks/07-hardware/02_ibm_hardware_experiments.ipynb).

<div align="center">

| experiment | `ibm_fez` (IBM Heron r2) | IQM Garnet | ideal |
|---|---|---|---|
| CHSH value S(π/4) | 2.675 | 2.752 (max) | 2.828 |
| Bell-state fidelity (tomography) | 0.958 | 0.960 | 1 |
| GHZ-8 population raw / readout-mitigated | 0.844 / 0.926 | 0.772 / 0.859 | 1 |
| GHZ-12 population raw / mitigated | 0.788 / 0.891 | — | 1 |
| teleportation fidelity: feed-forward / deferred | 0.943 / 0.969 | — | 1 |
| Grover n = 3 success | 0.779 | — | 0.945 |
| repetition code, logical error of \|1_L⟩: bare / d = 3 / d = 5 | 6.8% / 2.1% / 0.58% | — | — |
| ZNE mean \|error\|: raw → readout → linear ZNE | 0.050 → 0.021 → 0.010 | — | 0 |
| single-qubit RB error per Clifford | 2.3e-4 | — | — |
| dynamic-circuit GHZ-12, P(0…0) + P(1…1) ([QGSS Lab 2](qgss-2026/lab-2/QGSS2026_Lab2.ipynb)) | 0.396 | — | 1 |
| kicked Ising, 12-qubit ring, mean \|error\|: raw → readout → ZNE ([Kim 2023 replication](notebooks/12-paper-replications/06_kim2023_kicked_ising_zne.ipynb)) | 0.037 → 0.026 → 0.015 | — | 0 |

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

| Lab | Local simulation | `ibm_fez` |
|---|---|---|
| 1 · transpilation | 15-qubit GHZ: depth 125 → 33, fidelity 0.41 → 0.47 (FakeTorino) | — |
| 2 · dynamic circuits | 12-qubit constant-depth GHZ, P(GHZ) = 0.60 | **0.40** |
| 3 · error mitigation | PNA 10q 9.24 → 10.00; ⟨Z₇⟩ 0.858 → 0.980 (PEC + SLC) | **PNA 8.95 → 9.87 (ideal 10); ⟨Z₇⟩ 0.866 → 0.898; SLC cuts γ² 18.9 → 1.35** |
| 4b · optimisation (PCE) | partition difference 1429–2659 (shot noise only) | **TREX 231, ZNE 1179, none 1255** (of 78010) |
| 4c · SQD for N₂ | −108.840 Ha from synthetic samples | **−108.837 Ha** (CCSD −108.910); 2000/2000 distinct raw bitstrings |

</div>

<sub>Upstream material © IBM / Qiskit community, Apache-2.0 — see [`qgss-2026/NOTICE`](qgss-2026/NOTICE).</sub>

## Paper replications

Each replication states the claim being tested, reproduces it at small scale and ends with an explicit
*reproduced / simplified / not replicated* table. These are reproductions of published work, not original research.

| # | Paper | Status | Notebook |
|:-:|:--|:--|:--|
| 01 | Peruzzo *et al.*, *A variational eigenvalue solver on a photonic quantum processor*, *Nat. Commun.* **5**, 4213 (2014). [doi:10.1038/ncomms5213](https://doi.org/10.1038/ncomms5213) | Partial — simulator, no photonic hardware | [open](notebooks/12-paper-replications/01_peruzzo2014_heh_vqe.ipynb) |
| 02 | Farhi, Goldstone & Gutmann, *A quantum approximate optimization algorithm*, arXiv:1411.4028 (2014). [doi:10.48550/arXiv.1411.4028](https://doi.org/10.48550/arXiv.1411.4028) | Reproduced — analytic + numerical | [open](notebooks/12-paper-replications/02_farhi2014_qaoa_3regular.ipynb) |
| 03 | Mitarai *et al.*, *Quantum circuit learning*, *Phys. Rev. A* **98**, 032309 (2018). [doi:10.1103/PhysRevA.98.032309](https://doi.org/10.1103/PhysRevA.98.032309) | Partial — reduced size | [open](notebooks/12-paper-replications/03_mitarai2018_quantum_circuit_learning.ipynb) |
| 04 | Schuld, Sweke & Meyer, *Effect of data encoding on the expressive power of variational quantum machine-learning models*, *Phys. Rev. A* **103**, 032430 (2021). [doi:10.1103/PhysRevA.103.032430](https://doi.org/10.1103/PhysRevA.103.032430) | Reproduced — main 1-D demonstrations | [open](notebooks/12-paper-replications/04_schuld2021_fourier_expressivity.ipynb) |
| 05 | Huang, Kueng & Preskill, *Predicting many properties of a quantum system from very few measurements*, *Nat. Phys.* **16**, 1050 (2020). [doi:10.1038/s41567-020-0932-7](https://doi.org/10.1038/s41567-020-0932-7) | Partial — 8-qubit TFIM ground state | [open](notebooks/12-paper-replications/05_huang2020_classical_shadows.ipynb) |
| 06 | Kim *et al.*, *Evidence for the utility of quantum computing before fault tolerance*, *Nature* **618**, 500 (2023). [doi:10.1038/s41586-023-06096-3](https://doi.org/10.1038/s41586-023-06096-3) | Partial — 12 qubits, simulator and ibm_fez | [open](notebooks/12-paper-replications/06_kim2023_kicked_ising_zne.ipynb) |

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

Tested on Windows 11 and Ubuntu (CI) with Python 3.12. Re-executing every notebook takes about 2.5 hours on a 12-core
laptop; the longest are the QAOA-vs-Goemans–Williamson benchmark and the TFIM project. The QGSS labs use their own
pinned environment, described in [`qgss-2026/README.md`](qgss-2026/README.md).

<details>
<summary><b>Repository layout</b></summary>

```
quantum-lab/
├── notebooks/            # 51 executed notebooks in 12 modules (outputs committed)
├── qgss-2026/            # Qiskit Global Summer School 2026 labs, solved (own requirements file)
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

Released under the [MIT License](LICENSE). The notebooks under `qgss-2026/` are derived from Apache-2.0 material;
see [`qgss-2026/NOTICE`](qgss-2026/NOTICE).
