<sub>[quantum-lab](../README.md) / [qgss-2025](README.md) / ANSWERS</sub>

# QGSS 2025 — answer ledger

One row per graded exercise (29). **Grader 2025** is the verdict recorded by the official `qc-grader` in my original
notebooks. **vs. official solution** compares my code with the reference solutions published in
[qiskit-community/qgss-2025](https://github.com/qiskit-community/qgss-2025/tree/main/solutions): *same* means
identical up to formatting, *equivalent* means a different implementation with the same result. **Local check** is the
✓ line printed by [`self_check.py`](self_check.py) in the committed notebooks.

| Lab | Ex. | Task | My answer | Grader 2025 | vs. official solution | Local check |
|:-:|:-:|:--|:--|:-:|:--|:--|
| 0 | 1 | GHZ state on 3 qubits | H, CX(0,1), CX(1,2) | ✓ | same | 3-qubit GHZ state (fidelity 1.000000) |
| 0 | 2 | Transpile GHZ for coupling 0–1, 0–2 | preset pass manager, coupling list [[0,1],[0,2]] | ✓ | equivalent (the solution lists both directions) | respects coupling map [0-1, 0-2] and is equivalent to the GHZ circuit (incl. layout and routing) |
| 1 | 1-1 | Double slit: make a slit | Hadamard on the path qubit | ✓ | same | qubit leaves the slits in (/0>+/1>)/sqrt2 |
| 1 | 1-2 | Double slit: the screen | second Hadamard, measure into `c_screen` | ✓ | same | H-H interference returns /0> with certainty; measured into c_screen |
| 1 | 1-3 | Phase difference π/2 | H · P(π/2) · H | ✓ | same | phase difference pi/2 -> P(0) = 0.500 |
| 1 | 1-4 | Parameterised fringes | H · P(φ) · H with a `Parameter` | ✓ | same | parameterised H-P(phi)-H circuit: P(0) = cos^2(phi/2) for all tested phi |
| 1 | 2 | Schrödinger's cat | RX(θ), one shot | ✓ | same | RX(theta) preparation; single-shot outcome happy at theta=0, grumpy at theta=pi |
| 1 | 3 | Which-path detector | mid-circuit measurement into `c_detector` | ✓ | same | which-path measurement destroys the fringes: P(screen=0) ≈ 0.5 for phi = 0, pi/2, pi |
| 1 | 4 | CHSH circuit | Bell pair; Bob RY(±π/4) | ✓ | equivalent (if/else branches swapped) | Tsirelson-optimal strategy: P(win) = cos^2(pi/8) = 0.8536 for every (x, y) |
| 1 | 5 | CHSH win probability | explicit XOR over all outcomes | ✓ | equivalent | average win probability 0.8528 > classical bound 0.75 (Tsirelson 0.8536) |
| 1 | 6 | Teleportation | Bell pair, Bell measurement, `if_test` corrections | ✓ | same | Bob's qubit ends in /+> = Alice's input for every measurement branch (8 random branches) |
| 2 | 1 | Best qubits from calibration data | max/min scans over T1, T2, X, readout, ECR | ✓ | equivalent | best T1, T2, X-gate, readout and ECR-pair metrics match an independent scan of FakeBrisbane |
| 2 | 2 | Max-cut graph → Ising Hamiltonian | Z<sub>i</sub>Z<sub>j</sub> per edge, little-endian | ✓ | **passed the grader but was not general**: it used the notebook-global `n = 5` and weight 1.0, which turned the 7-node bonus (and my 2025 `ibm_torino` run) into a 5-qubit problem. Fixed here; the local check now also tests a weighted 7-node graph | graph -> sum of w_ij Z_i Z_j over edges (Qiskit little-endian), on a 5-node and a weighted 7-node test graph |
| 2 | 3 | Accumulated circuit error | readout + 1q + 2q error sums | ✓ | equivalent (also handles `cx`) | total / 2q / 1q / readout errors and gate counts match an independent count on FakeBrisbane and FakeTorino |
| 2 | 4 | Low-error layouts by path search | neighbour expansion under a weight threshold | ✓ | equivalent (extra no-revisit guard; identical output) | same 26 layouts and weights as the official reference on a 24-qubit FakeBrisbane patch |
| 2 | 5 | Best transpiler seed | 500-seed SABRE scan | ✓ | equivalent | seed 1 reproduces the returned layout (2q error 0.0146) and beats 25 random seeds |
| 2 | 6a | Global folding for ZNE | U (U<sup>†</sup>U)<sup>k</sup> | ✓ | equivalent (the solution uses U (UU<sup>†</sup>)<sup>k</sup>) | global folding U (U^dag U)^k: same unitary, gate count x scale for scale 1, 3, 5 (measurement-free U, as in the lab template) |
| 2 | 6b | Local folding for ZNE | G (G<sup>†</sup>G)<sup>k</sup> per gate | ✓ | equivalent | local folding G (G^dag G)^k per gate: same unitary, exactly scale x gates, measurements untouched |
| 3 | 1 | Size of the O₂/6-31G Hamiltonian | C(16,7)·C(16,5) | ✓ | same | O2/6-31G, frozen 1s cores, triplet: C(16,7) x C(16,5) = 49,969,920 determinants |
| 3 | 2 | Configuration-recovery bit flip | weight w(y) on the β string, flip the arg max | ✓ | equivalent | configuration recovery flips bit 3 (largest weight w = 0.987) -> [1, 0, 0, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 1, 0, 0] |
| 3 | 3 | Qubits for N₂/cc-pVDZ | 2·26 + 6 | ✓ | same | N2/cc-pVDZ: 26 active orbitals -> 2 x 26 + 6 ancillas = 58 qubits |
| 3 | 4 | Layout on ibm_torino | two 26-qubit chains + 6 ancillas | ✓ | identical to the official solution | two connected 26-qubit chains on ibm_torino avoiding bad qubits/edges; alpha-beta pairs p=0..20 bridged by one ancilla each (6-ancilla budget), p=24 at distance 6 |
| 3 | 5 | More LUCJ same-spin interactions | (p, p+1) and (p, p+2) | ✓ | same | same-spin J interactions to nearest and next-nearest orbitals (49 pairs) |
| 4 | 1 | Bit-flip code decoder | lookup table from S₀ = Z₂Z₁, S₁ = Z₁Z₀ | ✓ | same | bit-flip code decoder derived from Z0Z1, Z1Z2: {'00': 'I', '10': 'X0', '11': 'X1', '01': 'X2'} |
| 4 | 2 | Steane [[7,1,3]] lookup table | 22 syndromes → single-qubit Paulis | ✓ | same | 22-entry Steane [[7,1,3]] lookup table derived from the stabilizer supports (21 single-qubit Paulis + I) |
| 4 | 3 | Detect the injected error | syndrome 001001 → Y3 | ✓ | same | independent syndrome measurement gives 001001 -> Y3 |
| 4 | 4 | Toric code H<sub>X</sub>, H<sub>Z</sub> | translated weight-4 checks | ✓ | equivalent | toric-code H_X, H_Z: weight-4 checks, commuting (H_X H_Z^T = 0 mod 2), translation invariant on the 6 x 12 torus |
| 4 | 5 | Gross code H<sub>X</sub>, H<sub>Z</sub> | translated weight-6 checks | ✓ | equivalent; the saved notebook relied on two lists from a deleted cell, now defined in place | gross-code H_X, H_Z: weight-6 checks incl. long-range edges, commuting, translation invariant |
| 4 | 6 | Logical qubits k | 144 − rank H<sub>X</sub> − rank H<sub>Z</sub> | ✓ | same | k = n - rank_GF2(H_X) - rank_GF2(H_Z): toric k = 2, gross k = 12 (same 144 physical qubits) |
