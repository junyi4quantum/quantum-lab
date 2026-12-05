# Qiskit Global Summer School 2026 — my solutions

Worked solutions to the five QGSS 2026 labs, executed end to end on my laptop.
Upstream material: [qiskit-community/qgss-2026](https://github.com/qiskit-community/qgss-2026) (Apache-2.0, see [NOTICE](NOTICE)).
The original explanatory text is kept; my additions are the filled-in TODO cells, short notes marked **Note**, and the
plumbing that lets each notebook run without an IBM Quantum account.

| Lab | Topic | Checks | Headline result (local run) |
|---|---|---|---|
| [Lab 0](lab-0/QGSS2026_Lab0.ipynb) | Setup, Sampler/Estimator V2, first circuits | all ✓ | 6-qubit target state {000010: 0.5, 111101: 0.5} |
| [Lab 1](lab-1/QGSS2026_Lab1.ipynb) | Circuit construction & transpilation | 7/7 ✓ | 15-qubit GHZ on FakeTorino: depth 125 → 33, fidelity 0.408 → 0.469 |
| [Lab 2](lab-2/QGSS2026_Lab2.ipynb) | Dynamic circuits (mid-circuit measurement, feed-forward) | 7/7 ✓ | 12-qubit constant-depth GHZ on FakeFez: P(0…0)+P(1…1) = 0.602 |
| [Lab 3](lab-3/QGSS2026_Lab3.ipynb) | Error mitigation: PNA, TREX, PEC, shaded lightcones (SLC) | 5/5 ✓ | ⟨Z₇⟩ 0.858 → 0.980 with PEC+SLC; sampling overhead γ² 8.18 → 1.67 |
| [Lab 4a](lab-4/QGSS2026_Lab4a.ipynb) | Quantum advantage tracker | 2/2 ✓ | answers read from the public tracker, snapshot in `lab-4/tracker_snapshot.json` |
| [Lab 4b](lab-4/QGSS2026_Lab4b.ipynb) | Optimisation: number partitioning with QAOA / PCE | 16/16 ✓ | PCE on 11 qubits for 160 numbers: partition differences 1429–2659 (sum 78010); bonus: difference 0 |
| [Lab 4c](lab-4/QGSS2026_Lab4c.ipynb) | Sample-based quantum diagonalisation (SQD), N₂ | all ✓ | best SQD −108.8395 Ha (HF −108.3306, CCSD −108.9095) from stand-in samples |

`self_check.py` replaces the school's online grader (`qc_grader`), which needs a QGSS account and no longer accepts
submissions. Each check tests the property the grader tested (state, unitary up to phase, energy within tolerance, …)
and prints a ✓ line, so a notebook that runs top to bottom with only ✓ lines is a passing notebook.

## Hardware vs. local runs

Every cell that would submit to an IBM QPU is behind a flag at the top of the notebook:

```python
RUN_ON_HARDWARE = False      # Labs 0, 2, 3, 4b, 4c
```

With the flag off, a cell first looks for a stored hardware result in `hardware/` (written by my hardware run
script, which is not part of this repo), and if there is none it runs a local stand-in — a fake backend with a
noise model (FakeManilaV2, FakeTorino, FakeFez) or, in Lab 4c, synthetic samples. Every such cell prints where its
numbers came from, e.g. `(samples: stand-in samples (HF + 8% bit flips), no hardware run stored)`.

**Stand-in numbers are not hardware numbers.** In particular:

- **Lab 3** uses a sparse Pauli-Lindblad noise model of the same form the noise learner would produce
  (`lab3_support.calibration_noise_result`). It shows the mitigation methods working; it is not a characterisation of a device.
- **Lab 4b**: Qiskit Aer does not apply the runtime's resilience options, so the "TREX / ZNE / PEC" local runs differ
  only by shot noise. The comparison between methods is only meaningful with hardware results.
- **Lab 4c**: SQD needs samples from a real device to be interesting. Locally I use the Hartree–Fock bitstring with
  8 % random bit flips; configuration recovery then does most of the work. The energy above is a pipeline check, not an SQD result.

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
