<sub>[quantum-lab](../README.md) / qgss-2025</sub>

# Qiskit Global Summer School 2025 — my solutions

The five QGSS 2025 labs as I solved them during the school in July 2025, now re-executed offline in a pinned
environment. Upstream material: [qiskit-community/qgss-2025](https://github.com/qiskit-community/qgss-2025) (Apache-2.0,
see [NOTICE](NOTICE)). The original explanatory text is kept; my additions are the filled-in exercises, cells and
comments marked **Note**, and the plumbing that lets each notebook run without an IBM Quantum account.

**Grader record.** All **29/29** graded exercises were accepted by the official grader in 2025 (`qc-grader 0.22.12`,
Qiskit 2.1.1). Each notebook's last cell recorded the grader's completion table: Lab 0 2/2 · Lab 1 9/9 · Lab 2 7/7 ·
Lab 3 5/5 · Lab 4 6/6. I also compared every answer line by line with the official solutions; see
[ANSWERS.md](ANSWERS.md). One graded answer turned out not to be general (Lab 2 exercise 2); it is fixed here and
explained below.

<div align="center">

| Lab | Topic | Checks | Local run (fake backends) | Hardware (2025) |
|:--|:--|:-:|:--|:--|
| [**Lab 0**](lab-0/QGSS2025_Lab0.ipynb) | Hello quantum world: GHZ state, Qiskit patterns | 2/2 ✓ | GHZ-3 on `fake_torino`: P(000)+P(111) = 0.763 | job submitted to `ibm_torino`; counts not recorded <sup>a</sup> |
| [**Lab 1**](lab-1/QGSS2025_Lab1.ipynb) | Famous experiments: double slit, Schrödinger's cat, CHSH, teleportation | 9/9 ✓ | CHSH win probability 0.847 (Tsirelson 0.854, classical 0.75); teleportation on `fake_torino` P(0) = 0.984 | — |
| [**Lab 2**](lab-2/QGSS2025_Lab2.ipynb) | Cutting through the noise: QAOA Max-cut, error budgets, layouts, ZNE | 7/7 ✓ | 5-node Max-cut: all 8 optimal cuts found; P(solution) 0.64 / 0.72 / 0.78 on fake Brisbane / Sherbrooke / Torino; 7-node bonus (after the fix): both optimal cuts `0000111` / `1111000` recovered on `fake_torino` | `ibm_torino`: ⟨H⟩ = −2.752 raw → −3.568 with DD + twirling + TREX + ZNE <sup>b</sup> |
| [**Lab 3**](lab-3/QGSS2025_Lab3.ipynb) | The power of good sampling: SQD for N₂ | 5/5 ✓ | N₂/6-31G from IBM's stored device samples: −108.96882 Ha (exact −109.04667; identical to my 2025 run). Bonus, cc-pVDZ on synthetic samples: −109.16433 Ha (CCSD −109.21779) | bonus job not run in 2025 |
| [**Lab 4**](lab-4/QGSS2025_Lab4.ipynb) | Quantum error correction: Steane, toric and gross codes | 6/6 ✓ | syndrome 001001 → Y3; k = 2 (toric) vs k = 12 (gross) on the same 144 qubits | — |

</div>

<sub><sup>a</sup> Job `d1v6vghracrs738cu430`. The original result cell failed because the circuit had been measured twice
(fixed). <sup>b</sup> Preserved from my 2025 run in [`hardware/qgss2025_hardware_record.json`](hardware/qgss2025_hardware_record.json),
together with the Sampler histogram. Because of the exercise-2 bug, the operator measured was a 5-qubit Hamiltonian, not
the intended 7-node Max-cut. The numbers are genuine measurements of that operator.</sub>

## What was changed and why

* **Credentials removed.** The original notebooks saved and printed my IBM Quantum API key. Those cells are gone, and
  [`../scripts/check_secrets.py`](../scripts/check_secrets.py) runs in CI so that a key or instance CRN cannot be committed again.
* **`qc_grader` → [`self_check.py`](self_check.py).** The grading service no longer accepts submissions. Each
  `grade_labN_exM` keeps the grader's name and signature and checks the same property locally, recomputing the expected
  answer independently: state or unitary up to phase, CHSH win probabilities, error bookkeeping on fake IBM backends,
  PySCF orbital counts, syndromes derived from the stabilizers, GF(2) ranks. Two Lab 2 functions are compared with the
  official reference on fresh inputs (26 candidate layouts for the path search).
* **One graded answer was not general.** My Lab 2 `graph_to_Pauli` used the notebook-global `n = 5` and a weight of 1.0.
  It passed the grader's 5-node test but turned the 7-node bonus into a 5-qubit problem, including on hardware. It now
  takes the size and weights from the graph, and the local check also tests a weighted 7-node graph, which the original
  version fails.
* **`RUN_ON_HARDWARE = False`** at the top of each lab: [`lab_setup.py`](lab_setup.py) returns a local service that
  hands out `FakeBrisbane`, `FakeSherbrooke` and `FakeTorino` (same coupling maps and calibration snapshots), and the
  primitives run in Qiskit Runtime local mode. Runtime error-mitigation options have no effect there, and the affected cells say so. With the
  flag on, the cells submit to IBM Quantum using a saved account.
* **Unfinished parts completed.**
  * Lab 0: the hardware bonus measured the circuit twice; fixed.
  * Lab 1: the teleportation Bloch plot was left as a `TODO` and is now drawn; a dynamic-circuit teleportation run on a backend is added.
  * Lab 3: the 52-qubit bonus now runs on a clearly labelled synthetic sample set.
  * Lab 4: the classical decoder table and the error-correction step are done, and the gross-code cell no longer depends on a cell I had deleted.
* **Graphviz is optional.** Lab 3's `plot_gate_map` needs the Graphviz program for 133-qubit devices; without it, a
  matplotlib drawer in `lab_setup.py` is used.

## Running

These labs pin the 2025 stack (Qiskit 2.1, Runtime 0.41), which differs from the main repository (Qiskit 2.6), so use a
separate environment:

```powershell
python -m venv .venv-qgss2025
.venv-qgss2025\Scripts\activate
pip install -r qgss-2025/requirements-qgss2025.txt
jupyter lab qgss-2025
```

Lab 2 is the slowest, at over an hour on a laptop CPU: several QAOA trainings on noisy simulators and two 500-seed layout
scans. The other labs take one to ten minutes.
