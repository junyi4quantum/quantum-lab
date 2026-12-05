<sub>[quantum-lab](../README.md) / qgss-2026</sub>

# Qiskit Global Summer School 2026 — my solutions

Worked solutions to the five QGSS 2026 labs, executed end to end on my laptop.
Upstream material: [qiskit-community/qgss-2026](https://github.com/qiskit-community/qgss-2026) (Apache-2.0, see [NOTICE](NOTICE)).
The original explanatory text is kept; my additions are the filled-in TODO cells, short notes marked **Note**, and the
plumbing that lets each notebook run without an IBM Quantum account.

| Lab | Topic | Checks | Local simulation | **ibm_fez (5 Dec 2026)** |
|---|---|---|---|---|
| [Lab 0](lab-0/QGSS2026_Lab0.ipynb) | Setup, Sampler/Estimator V2, first circuits | all ✓ | 6-qubit target state {000010: 0.5, 111101: 0.5} | H\|0⟩: 500/500 counts, ⟨Z⟩ = −0.016 ± 0.018 |
| [Lab 1](lab-1/QGSS2026_Lab1.ipynb) | Circuit construction & transpilation | 7/7 ✓ | 15-qubit GHZ on FakeTorino: depth 125 → 33, fidelity 0.408 → 0.469 | — (no hardware part) |
| [Lab 2](lab-2/QGSS2026_Lab2.ipynb) | Dynamic circuits (mid-circuit measurement, feed-forward) | 7/7 ✓ | 12-qubit constant-depth GHZ: P(0…0)+P(1…1) = 0.602 | **0.396** |
| [Lab 3](lab-3/QGSS2026_Lab3.ipynb) | Error mitigation: PNA, TREX, PEC, shaded lightcones (SLC) | 5/5 ✓ | PNA 10q: 9.24 → 10.00; ⟨Z₇⟩ 0.858 → 0.980 | **PNA 10q: 8.95 → 9.55 → 9.87 (ideal 10); ⟨Z₇⟩ 0.866 → 0.898; γ² 18.9 → 1.35** |
| [Lab 4a](lab-4/QGSS2026_Lab4a.ipynb) | Quantum advantage tracker | 2/2 ✓ | answers read from the public tracker | — |
| [Lab 4b](lab-4/QGSS2026_Lab4b.ipynb) | Optimisation: number partitioning with QAOA / PCE | 16/16 ✓ | partition differences 1429–2659 (shot noise only) | **No EM 1255, TREX 231, ZNE 1179** (of 78010) |
| [Lab 4c](lab-4/QGSS2026_Lab4c.ipynb) | Sample-based quantum diagonalisation (SQD), N₂ | all ✓ | −108.8395 Ha from synthetic samples | **SQD −108.5823 Ha → with reference determinants −108.7564 → bonus −108.8366** (HF −108.3306, CCSD −108.9095) |

Hardware columns come from the stored results in [`hardware/`](hardware/); every notebook prints the job IDs it loaded. Labs 3 and 4b
show the hardware execution itself (their outputs were produced on the device), the others re-run offline from the stored results.

`self_check.py` replaces the school's online grader (`qc_grader`), which needs a QGSS account and no longer accepts
submissions. Each check tests the property the grader tested (state, unitary up to phase, energy within tolerance, …)
and prints a ✓ line, so a notebook that runs top to bottom with only ✓ lines is a passing notebook.

## Hardware vs. local runs

Every cell that would submit to an IBM QPU is behind a flag at the top of the notebook:

```python
RUN_ON_HARDWARE = False      # Labs 0, 2, 3, 4b, 4c
```

With the flag off, a cell loads the stored hardware result from `hardware/` if there is one, and otherwise runs a local
stand-in (a fake backend with a noise model, or in Lab 4c synthetic samples). With the flag on, it submits only what is not
stored yet. Each cell prints where its numbers came from (job ID, or `stand-in`).

What ran on ibm_fez (about 3 min of QPU time by the run script's estimates; the IBM dashboard has the exact figure): Lab 0 Sampler + Estimator; Lab 2 12-qubit dynamic GHZ; Lab 3 five
NoiseLearnerV3 and four Executor jobs; Lab 4b Sampler v1/v2, M3 calibration and the no-EM / TREX / ZNE Estimator jobs;
Lab 4c 2000 LUCJ samples (1818 two-qubit gates). Kept off hardware for budget reasons: the Lab 4b PEC scenario (~4.5 min alone)
and bonus training (16–35 min); those cells use the local simulator and say so.

Reading the hardware numbers:

- **Lab 2**: 0.396 vs. 0.602 in simulation. The FakeFez noise model is static and does not model mid-circuit measurement and feed-forward latency in detail, which is the likely source of the gap.
- **Lab 3**: PNA + TREX recovers 9.87 of the ideal 10 from a raw 8.95. On the 15-qubit mirror circuit, PEC restricted by shaded
  lightcones needs only γ² = 1.35 instead of 18.9 for full PEC, but it closes just 24 % of the error here (0.866 → 0.898), compared
  with 86 % against the stand-in noise model. That suggests noise the per-layer noise learner does not capture (drift between learning and execution, non-Pauli or measurement-induced errors).
- **Lab 4b**: TREX gives the most balanced partition (difference 231 of 78010); ZNE barely helps at this depth.
- **Lab 4c**: 2000 shots from a 52-qubit LUCJ circuit with 1818 two-qubit gates gave 2000 distinct bitstrings, i.e. the raw
  samples are close to noise. Plain SQD with configuration recovery reaches −108.5823 Ha (252 mHa below HF, 327 mHa above CCSD).
  Adding the low-excitation reference determinants brings it to −108.7564, and the bonus scheme (pinned references plus
  carried-over occupancies) to −108.8366, 73 mHa above CCSD. Most of that improvement comes from the classical subspace
  construction rather than from the device samples. The stand-in samples give almost the same final energy (−108.8395),
  which is the honest reading of this experiment at this circuit depth.

## Fixes to the upstream notebooks

- **Lab 3** — `executor_expectation_values` returns a *variance*; three cells (172/174/176) used it as a standard
  deviation. Cell 234 printed `exp_val_slc` / `std_slc`, which were never defined.
- **Lab 3** — `NoiseLearnerV3Options` moved module in qiskit-ibm-runtime 0.52; import updated.

## Choices in my solutions worth knowing about

- **Lab 2** — in the constant-depth GHZ for even chain lengths, the boundary qubit is uncomputed with a CX rather
  than measured: measuring it in the Z basis would collapse the GHZ state.
- **Lab 4b** — the PEC scenario (~4.5 min QPU) and the bonus training (16–35 min QPU) have their own flags
  (`RUN_PEC_ON_HARDWARE`, `RUN_BONUS_ON_HARDWARE`), off by default, because together they exceed the free Open Plan budget.
- **Lab 4c** — the 26+26-qubit layout in the lab targets a Nighthawk device. Locally I found a layout on the fake
  Nighthawk coupling map by random search (18 of 24 α–β pairs adjacent); the hardware path uses a Heron (`ibm_fez`) layout.

## Running locally

```bash
conda create -n qgss python=3.12 graphviz -c conda-forge   # graphviz provides the `dot` binary used in Lab 2
conda activate qgss
pip install -r requirements-qgss.txt
jupyter lab
```

Notes from running this on Windows:

- The Lab 0 C-API exercise (building a Qiskit C extension) needs a C toolchain; I skipped it on Windows.
  The `%%writefile` outputs (`lab-0/qgss_circuit.c`, `lab-0/setup.py`) are kept.
- Runtime local-mode primitives on the 156-qubit FakeFez can run out of memory (16 GB); the notebooks use
  `qiskit_aer.primitives.SamplerV2/EstimatorV2.from_backend` for local noisy runs instead.
- `lab3_support.py` falls back to a thread pool when process pools are unavailable (restricted environments).
- Lab 3 and Lab 4c take ~15 and ~35 minutes locally; the others run in a few minutes.
