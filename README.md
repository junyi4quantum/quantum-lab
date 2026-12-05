# quantum-lab

**Hands-on quantum computing, from single qubits to fault-tolerant resource estimates — 51 executed notebooks,
solved QGSS 2026 labs, 6 paper replications, 5 SDKs, real IBM Quantum hardware runs.**

![Python](https://img.shields.io/badge/python-3.12-blue)
![Qiskit](https://img.shields.io/badge/Qiskit-2.6-6929C4)
![PennyLane](https://img.shields.io/badge/PennyLane-0.45-FF8C00)
![Q#](https://img.shields.io/badge/Q%23%20%2F%20QDK-1.34-0078D4)
![Cirq](https://img.shields.io/badge/Cirq-1.7-4285F4)
![Stim](https://img.shields.io/badge/Stim%20%2B%20PyMatching-1.16-2E7D32)
![License](https://img.shields.io/badge/license-MIT-lightgrey)

This repository is my working lab notebook for quantum computing. Every notebook is a small, self-contained study:
it states a question, implements the circuit or algorithm from scratch (library calls only where the library *is* the
point), checks the result against an exact or analytic reference, and ends with the numbers it actually produced.
Where something didn't work the first time, the notebook says so and shows the fix.

<p align="center">
  <img src="figures/06_chsh_sweep.png" width="48%"/>
  <img src="figures/06_surface_code_threshold.png" width="48%"/>
  <img src="figures/03_vqe_h2_dissociation.png" width="48%"/>
  <img src="figures/10_tfim_observables.png" width="48%"/>
</p>

---

## Contents

| module | notebook | SDK | headline result |
|---|---|---|---|
| **01 · foundations** | [Qubits & Bloch sphere](notebooks/01-foundations/01_qubits_and_bloch_sphere.ipynb) | Qiskit | gate trajectories; shot-noise exponent −0.502 (theory −0.5); Haar vs. naive sampling |
| | [Gates & circuit identities](notebooks/01-foundations/02_gates_and_circuit_identities.ipynb) | Qiskit | 10 identities verified; KAK: SWAP / random SU(4) need 3 CNOTs; Heron-basis compilation |
| | [Entanglement: Bell, GHZ, W](notebooks/01-foundations/03_entanglement_bell_ghz_w.ipynb) | Qiskit | W keeps pairwise concurrence 2/n after particle loss; 10-qubit Page curve |
| | [Measurement & state tomography](notebooks/01-foundations/04_measurement_and_state_tomography.ipynb) | Qiskit + Aer | Bell tomography F = 0.997 (ideal) / 0.932 (noise model); 1/N infidelity scaling |
| | [Teleportation & superdense coding](notebooks/01-foundations/05_teleportation_and_superdense_coding.ipynb) | Qiskit dynamic circuits | feed-forward teleportation F = 0.972 vs. deferred 0.963 under 2% CX noise |
| | [CHSH Bell inequality](notebooks/01-foundations/06_chsh_bell_inequality.ipynb) | Qiskit + IBM hardware | S = 2.84 (ideal), 2.72 (ibm_torino noise model); violation threshold λ = 0.293 |
| | [Same primitives in Cirq](notebooks/01-foundations/07_cirq_foundations.ipynb) | Cirq | endianness cross-check (overlap 0.150 → 1.000 after bit reversal); GHZ parity oscillations |
| **02 · algorithms** | [Deutsch–Jozsa & Bernstein–Vazirani](notebooks/02-algorithms/01_deutsch_jozsa_bernstein_vazirani.ipynb) | Qiskit | one-query decisions; BV success 0.99 → 0.78 (n = 2 → 14) on the Heron noise model |
| | [Simon's algorithm](notebooks/02-algorithms/02_simon_algorithm.ipynb) | Qiskit | GF(2) solver recovers 125/125 secrets in ≈ n + 1 queries |
| | [Grover search + 3-SAT oracle](notebooks/02-algorithms/03_grover_search_and_sat.ipynb) | Qiskit | 10-qubit SAT oracle: P(satisfying) 0.845 vs. 0.375 random |
| | [QFT & phase estimation](notebooks/02-algorithms/04_qft_and_phase_estimation.ipynb) | Qiskit | QPE recovers a 2-qubit Hamiltonian spectrum to ±2π/2⁸ |
| | [Shor: period finding for 15 and 21](notebooks/02-algorithms/05_shor_period_finding.ipynb) | Qiskit | 15 = 3 × 5, 21 = 3 × 7 from single runs; failure modes explained per base |
| | [Amplitude estimation vs. Monte Carlo](notebooks/02-algorithms/06_amplitude_estimation.ipynb) | Qiskit | canonical QAE + MLAE; error slope −0.77 vs. −0.50 for Monte Carlo |
| | [HHL linear solver](notebooks/02-algorithms/07_hhl_linear_systems.ipynb) | Qiskit | exact solution (F = 1.000000) when eigenvalues are representable; κ⁻² post-selection cost |
| | [Discrete-time quantum walks](notebooks/02-algorithms/08_quantum_walks.ipynb) | Qiskit | ballistic spread σ = 0.5406 t (theory 0.5412 t) vs. √t classical |
| **03 · variational** | [VQE: H₂ dissociation curve](notebooks/03-variational/01_vqe_h2_dissociation.ipynb) | PennyLane qchem | within 1.2 × 10⁻⁵ Ha of FCI at all 16 geometries |
| | [QAOA for MaxCut](notebooks/03-variational/02_qaoa_maxcut.ipynb) | Qiskit | ratio 0.80 → 0.99 for p = 1 → 6; noise flattens gains beyond p = 2 |
| | [Trotter–Suzuki simulation](notebooks/03-variational/03_trotter_hamiltonian_simulation.ipynb) | Qiskit | infidelity slopes −1.95 / −4.03 (1st / 2nd order); optimal step count under noise |
| | [Barren plateaus](notebooks/03-variational/04_barren_plateaus.ipynb) | PennyLane | global-cost gradient variance falls 1.7e-2 → 4.4e-7 from 2 to 10 qubits |
| | [Optimiser benchmark](notebooks/03-variational/05_optimizer_benchmark.ipynb) | PennyLane | QNG reaches chemical accuracy in 26 iterations; SPSA cheapest per circuit early on |
| **04 · QML** | [Variational classifier](notebooks/04-qml/01_variational_classifier.ipynb) | PennyLane + sklearn | test accuracy 0.93 vs. RBF-SVM 1.00, MLP 0.89, logistic 0.87 |
| | [Quantum kernel SVM](notebooks/04-qml/02_quantum_kernel_svm.ipynb) | Qiskit + sklearn | 0.98 accuracy at tuned bandwidth; exponential kernel concentration demonstrated |
| | [Data re-uploading](notebooks/04-qml/03_data_reuploading_classifier.ipynb) | PennyLane | single-qubit classifier: 0.49 (1 layer) → 0.935 (3 layers) |
| | [Quantum circuit Born machine](notebooks/04-qml/04_quantum_circuit_born_machine.ipynb) | PennyLane | 3×3 bars-and-stripes: 68% of mass on the 14 valid images (2.7% at random) |
| **05 · noise & mitigation** | [Noise channels & decoherence](notebooks/05-noise-mitigation/01_noise_channels_and_decoherence.ipynb) | Qiskit Aer | T1 / T2 fits recover 120.5 / 81.9 µs (true 120 / 80); Heron calibration statistics |
| | [Readout-error mitigation](notebooks/05-noise-mitigation/02_readout_error_mitigation.ipynb) | Qiskit | GHZ-8 population 0.716 → 0.985 after correction |
| | [Zero-noise extrapolation](notebooks/05-noise-mitigation/03_zero_noise_extrapolation.ipynb) | Qiskit | mean bias −0.037 → −0.005 at equal spread |
| | [Randomized benchmarking](notebooks/05-noise-mitigation/04_randomized_benchmarking.ipynb) | Qiskit | interleaved RB: r_SX = 4.9e-4 vs. injected 5.0e-4 |
| **06 · error correction** | [Repetition & Shor codes](notebooks/06-error-correction/01_repetition_and_shor_codes.ipynb) | Qiskit dynamic circuits | Shor code corrects all 36 single-qubit error cases (F = 1.000000) |
| | [Surface-code threshold](notebooks/06-error-correction/02_surface_code_threshold_stim.ipynb) | Stim + PyMatching | threshold ≈ 0.67%; Λ(5→7) = 3.4 at p = 0.2% |
| **07 · hardware** | [Transpilation & routing](notebooks/07-hardware/01_transpilation_and_routing.ipynb) | Qiskit transpiler | noise-aware layout ESP 0.85 vs. 0.67 trivial; heavy-hex routing costs |
| | [Experiments on IBM Quantum hardware](notebooks/07-hardware/02_ibm_hardware_experiments.ipynb) | Qiskit Runtime | 11 experiments on `ibm_fez` (137 s QPU): CHSH S = 2.675, Bell F = 0.958, repetition-code suppression d = 3 → 5 |
| **08 · Q# & cross-SDK** | [Q# basics & teleportation](notebooks/08-qsharp/01_qsharp_basics_and_teleportation.ipynb) | Q# (QDK) | Q# operations driven from Python; noisy teleportation with `DepolarizingNoise` |
| | [Grover in Q#](notebooks/08-qsharp/02_qsharp_grover_search.ipynb) | Q# | P ≥ 0.95 up to n = 10; π/4·√N oracle-call scaling |
| | [Resource estimation](notebooks/08-qsharp/03_qsharp_resource_estimation.ipynb) | Q# Resource Estimator | 32-bit multiplier: 4.6 × 10⁵ physical qubits, 64 ms (gate_ns_e3) |
| | [One circuit, four SDKs](notebooks/08-qsharp/04_cross_framework_benchmark.ipynb) | Qiskit · PennyLane · Cirq · Q# | identical states (overlap 1.0000000000); Qiskit → Q# interop |
| **09 · challenges** | [Part 1](notebooks/09-challenges/01_challenges_part1.ipynb) | PennyLane | swap test, Hadamard test, 1-CNOT state prep, quantum Zeno |
| | [Part 2](notebooks/09-challenges/02_challenges_part2.ipynb) | PennyLane | GHZ game, variational compilation, optimal cloner (5/6), bomb tester |
| **10 · projects** | [TFIM quantum phase transition](notebooks/10-projects/01_tfim_quantum_phase_transition.ipynb) | SciPy + PennyLane | h_c = 1.026 from finite-size scaling; HVA-VQE fidelity ≥ 0.9989 across the transition |
| | [Quantum random number generator](notebooks/10-projects/02_quantum_random_number_generator.ipynb) | Qiskit + IBM hardware | 160k bits from `ibm_fez`: raw bits fail monobit (bias), Toeplitz-extracted bits pass all tests |
| | [QAOA vs. Goemans–Williamson](notebooks/10-projects/03_qaoa_vs_goemans_williamson.ipynb) | NumPy (validated vs. Qiskit) | GW 0.95–0.97 vs. QAOA p = 3 0.89–0.95 on 48 instances |

## Gallery

| | | |
|---|---|---|
| ![](figures/01_gate_trajectories.png) | ![](figures/03_page_curve.png) | ![](figures/02_quantum_walk_distribution.png) |
| Gates as rotations | Page curve vs. GHZ | Quantum vs. classical walk |
| ![](figures/02_shor_phases.png) | ![](figures/03_qaoa_landscape.png) | ![](figures/03_barren_plateau_qubits.png) |
| Shor phase peaks | QAOA p = 1 landscape | Barren plateaus |
| ![](figures/04_vqc_decision_boundary.png) | ![](figures/05_zne_extrapolation.png) | ![](figures/08_re_qubit_models.png) |
| VQC decision boundary | Zero-noise extrapolation | Fault-tolerant cost by qubit technology |


## Results on real quantum hardware

All raw counts and calibration snapshots are in [`data/hardware/`](data/hardware); analysis in
[`07-hardware/02`](notebooks/07-hardware/02_ibm_hardware_experiments.ipynb).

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

<p align="center">
  <img src="figures/07_hw_ghz.png" width="48%"/>
  <img src="figures/07_hw_repetition_code.png" width="48%"/>
</p>

## Things that bit me (and are now handled in the code)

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
| **11 · applications** | [BB84 quantum key distribution](notebooks/11-applications/01_bb84_quantum_key_distribution.ipynb) | Qiskit + NumPy | intercept–resend QBER 0.254 (theory 0.25); key rate follows 1 − 2h(Q), zero beyond Q = 0.110 |
| | [Portfolio optimisation with CVaR-QAOA](notebooks/11-applications/02_portfolio_optimization_cvar_qaoa.ipynb) | Qiskit (validated) + NumPy | 8 assets, budget 4: P(optimum) 0.041 with CVaR p = 3 vs. 0.020 expectation vs. 1/256 uniform |
| | [Option pricing with amplitude estimation](notebooks/11-applications/03_option_pricing_amplitude_estimation.ipynb) | Qiskit | MLAE error ∝ N^−0.92 vs. Monte Carlo N^−0.48; European call 0.10911 (grid 0.10909) |
| | [Breast-cancer classification: quantum vs. classical](notebooks/11-applications/04_breast_cancer_quantum_classifiers.ipynb) | PennyLane + scikit-learn | classical 0.96 accuracy; quantum kernel 0.76 → 0.94 after bandwidth tuning; VQC 0.90 |
| **12 · paper replications** | [Peruzzo et al. 2014 — VQE for HeH⁺](notebooks/12-paper-replications/01_peruzzo2014_heh_vqe.ipynb) | PennyLane | full-CI curve to 2e-15 Ha; 10⁴ shots/term needed for chemical accuracy |
| | [Farhi et al. 2014 — QAOA p = 1 on 3-regular graphs](notebooks/12-paper-replications/02_farhi2014_qaoa_3regular.ipynb) | Qiskit + NumPy | 0.6924 bound reproduced analytically and on 30 random graphs (min ratio 0.6925) |
| | [Mitarai et al. 2018 — quantum circuit learning](notebooks/12-paper-replications/03_mitarai2018_quantum_circuit_learning.ipynb) | PennyLane | x², eˣ, sin πx, \|x\| fitted with RMSE 0.030–0.038; parameter shift = autodiff |
| | [Schuld et al. 2021 — data re-uploading as Fourier series](notebooks/12-paper-replications/04_schuld2021_fourier_expressivity.ipynb) | PennyLane | spectrum = {−r…r}; degree-5 target needs r ≥ 5 (MSE 0.034 → 3e-5) |
| | [Huang et al. 2020 — classical shadows](notebooks/12-paper-replications/05_huang2020_classical_shadows.ipynb) | NumPy | snapshot variance 2.8 / 8.9 / 27.0 vs. 3^k bound; error ∝ N^−1/2 for 249 observables |
| | [Kim et al. 2023 — kicked Ising + ZNE (12 qubits)](notebooks/12-paper-replications/06_kim2023_kicked_ising_zne.ipynb) | Qiskit + Aer | mean error 0.049 → 0.009 with ZNE (FakeFez model); on `ibm_fez` 0.037 → 0.015 |

## Qiskit Global Summer School 2026

[`qgss-2026/`](qgss-2026/) has my solutions to all five QGSS 2026 labs (Apache-2.0 upstream material; see its
[README](qgss-2026/README.md) and [NOTICE](qgss-2026/NOTICE)). The labs cover transpilation, dynamic circuits, error
mitigation (PNA, TREX, PEC, shaded lightcones), optimisation with QAOA/PCE, and sample-based quantum diagonalisation.
The online grader is replaced by local checks (`self_check.py`). Every hardware cell sits behind a `RUN_ON_HARDWARE` flag:
the committed notebooks load the results of my run on `ibm_fez` (stored in `qgss-2026/hardware/`), and fall back to labelled
local stand-ins when no stored result exists, so each lab also runs end to end without an IBM Quantum account.

| Lab | Local simulation | `ibm_fez` |
|---|---|---|
| 1 · transpilation | 15-qubit GHZ: depth 125 → 33, fidelity 0.41 → 0.47 (FakeTorino) | — |
| 2 · dynamic circuits | 12-qubit constant-depth GHZ, P(GHZ) = 0.60 | **0.40** |
| 3 · error mitigation | PNA 10q 9.24 → 10.00; ⟨Z₇⟩ 0.858 → 0.980 (PEC + SLC) | **PNA 8.95 → 9.87 (ideal 10); ⟨Z₇⟩ 0.866 → 0.898; SLC cuts γ² 18.9 → 1.35** |
| 4b · optimisation (PCE) | partition difference 1429–2659 (shot noise only) | **TREX 231, ZNE 1179, none 1255** (of 78010) |
| 4c · SQD for N₂ | −108.840 Ha from synthetic samples | **−108.837 Ha** (CCSD −108.910); 2000/2000 distinct raw bitstrings |

## Repository layout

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

## Setup

```bash
conda env create -f environment.yml      # or: python -m venv .venv && pip install -r requirements.txt && pip install -e .
conda activate qlab
pytest                                    # 42 unit tests (qlab helpers, QGSS self-checks)
python scripts/run_all_notebooks.py --module 01-foundations   # re-execute a module (or omit --module for all)
```

Tested on Windows 11 and Ubuntu (CI) with Python 3.12. Re-executing all notebooks takes about 2.5 hours on a 12-core laptop (modules 01–10: 1 h 55 min; modules 11–12: ~30 min);
the longest are the QAOA-vs-Goemans–Williamson benchmark and the TFIM project (15–50 min each, depending on CPU load),
then barren plateaus and ZNE (~5 min each).

**Conventions.** Fixed random seeds everywhere; figures use a colour-blind-safe (Okabe–Ito) palette via `qlab.set_style()`
and are written to `figures/` by `qlab.savefig`; bitstrings follow Qiskit's little-endian order unless stated otherwise.

## References (selected)

* Nielsen & Chuang, *Quantum Computation and Quantum Information* (2010).
* Havlíček et al., Supervised learning with quantum-enhanced feature spaces, *Nature* 567, 209 (2019).
* McClean et al., Barren plateaus in quantum neural network training landscapes, *Nat. Commun.* 9, 4812 (2018);
  Cerezo et al., Cost-function-dependent barren plateaus, *Nat. Commun.* 12, 1791 (2021).
* Zhou et al., Quantum approximate optimization algorithm: performance, mechanism, and implementation, *PRX* 10, 021067 (2020).
* Suzuki et al., Amplitude estimation without phase estimation, *Quantum Inf. Process.* 19, 75 (2020).
* Pérez-Salinas et al., Data re-uploading for a universal quantum classifier, *Quantum* 4, 226 (2020).
* Ho & Hsieh, Efficient variational simulation of non-trivial quantum states, *SciPost Phys.* 6, 029 (2019).
* Magesan et al., Efficient measurement of quantum gate error by interleaved randomized benchmarking, *PRL* 109, 080505 (2012).
* Gidney, Stim: a fast stabilizer circuit simulator, *Quantum* 5, 497 (2021); Higgott & Gidney, Sparse Blossom: correcting a million errors per core second with minimum-weight matching, arXiv:2303.15933 (PyMatching 2).
* Bužek & Hillery, Quantum copying: beyond the no-cloning theorem, *PRA* 54, 1844 (1996).

**Papers replicated in module 12** (each notebook states exactly what is and is not reproduced):

* Peruzzo et al., A variational eigenvalue solver on a photonic quantum processor, *Nat. Commun.* 5, 4213 (2014). [doi:10.1038/ncomms5213](https://doi.org/10.1038/ncomms5213)
* Farhi, Goldstone & Gutmann, A quantum approximate optimization algorithm, arXiv:1411.4028 (2014). [doi:10.48550/arXiv.1411.4028](https://doi.org/10.48550/arXiv.1411.4028)
* Mitarai et al., Quantum circuit learning, *PRA* 98, 032309 (2018). [doi:10.1103/PhysRevA.98.032309](https://doi.org/10.1103/PhysRevA.98.032309)
* Schuld, Sweke & Meyer, Effect of data encoding on the expressive power of variational quantum machine-learning models, *PRA* 103, 032430 (2021). [doi:10.1103/PhysRevA.103.032430](https://doi.org/10.1103/PhysRevA.103.032430)
* Huang, Kueng & Preskill, Predicting many properties of a quantum system from very few measurements, *Nat. Phys.* 16, 1050 (2020). [doi:10.1038/s41567-020-0932-7](https://doi.org/10.1038/s41567-020-0932-7)
* Kim et al., Evidence for the utility of quantum computing before fault tolerance, *Nature* 618, 500 (2023). [doi:10.1038/s41586-023-06096-3](https://doi.org/10.1038/s41586-023-06096-3)

**Module 11 background:** Bennett & Brassard, BB84 (reprint *Theor. Comput. Sci.* 560, 7 (2014), [doi:10.1016/j.tcs.2014.05.025](https://doi.org/10.1016/j.tcs.2014.05.025));
Shor & Preskill, *PRL* 85, 441 (2000) ([doi:10.1103/PhysRevLett.85.441](https://doi.org/10.1103/PhysRevLett.85.441));
Barkoutsos et al., Improving variational quantum optimization using CVaR, *Quantum* 4, 256 (2020) ([doi:10.22331/q-2020-04-20-256](https://doi.org/10.22331/q-2020-04-20-256));
Stamatopoulos et al., Option pricing using quantum computers, *Quantum* 4, 291 (2020) ([doi:10.22331/q-2020-07-06-291](https://doi.org/10.22331/q-2020-07-06-291));
Brassard et al., Quantum amplitude amplification and estimation, *Contemp. Math.* 305, 53 (2002) ([doi:10.1090/conm/305/05215](https://doi.org/10.1090/conm/305/05215)).

## License

MIT, see [LICENSE](LICENSE). The notebooks under `qgss-2026/` are derived from Apache-2.0 material; see [qgss-2026/NOTICE](qgss-2026/NOTICE).
