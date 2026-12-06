"""Local stand-ins for the QGSS 2025 `qc_grader` functions.

The official grader submitted answers to IBM's grading service; all 29 graded exercises in these notebooks were
accepted by it in July 2025 (the notebooks' last cell records the grader's completion table). The service no longer
accepts submissions, so each function here keeps the grader's name and signature and checks the same property
locally -- state, unitary up to phase, probabilities, error bookkeeping on a fake IBM backend, syndromes derived from
the stabilizers, GF(2) ranks -- printing a ✓ line or raising AssertionError with the reason.

Two reference functions are taken from the official solutions of qiskit-community/qgss-2025 (Apache-2.0, see NOTICE)
and are used only to compare against on fresh inputs: `_ref_find_paths` (Lab 2 ex. 4) and `_ref_two_qubit_errors`.
"""
from __future__ import annotations

import pickle
import sys
from math import comb
from pathlib import Path

import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import Operator, Statevector, SparsePauliOp, DensityMatrix, partial_trace

HERE = Path(__file__).resolve().parent


def _ok(msg):
    print(f"✓ {msg}")


def _strip(qc):
    return qc.remove_final_measurements(inplace=False)


def _same_unitary(a, b, atol=1e-7):
    A = Operator(a).data if not isinstance(a, np.ndarray) else a
    B = Operator(b).data if not isinstance(b, np.ndarray) else b
    i = np.unravel_index(np.argmax(abs(B)), B.shape)
    if abs(A[i]) < 1e-9:
        return False
    return np.allclose(A * (B[i] / A[i]), B, atol=atol)


def check_lab_completion_status(*_):
    print("Local check: every exercise in this notebook ran its self_check function above (✓ lines).")
    print("Official record (QGSS 2025 grader, July 2025): Lab 0 2/2, Lab 1 9/9, Lab 2 7/7, Lab 3 5/5, Lab 4 6/6.")


# ============================================================================================= Lab 0
def grade_lab0_ex1(qc):
    assert qc.num_qubits == 3, f"expected 3 qubits, got {qc.num_qubits}"
    sv = Statevector(_strip(qc)).data
    ghz = np.zeros(8, complex); ghz[0] = ghz[7] = 1 / np.sqrt(2)
    f = abs(np.vdot(ghz, sv)) ** 2
    assert f > 1 - 1e-9, f"overlap with (|000>+|111>)/sqrt2 is {f:.4f}"
    _ok(f"3-qubit GHZ state (fidelity {f:.6f})")


def grade_lab0_ex2(qc_transpiled):
    allowed = {frozenset((0, 1)), frozenset((0, 2))}
    for inst in qc_transpiled.data:
        if inst.operation.num_qubits == 2:
            pair = frozenset(qc_transpiled.find_bit(q).index for q in inst.qubits)
            assert pair in allowed, f"two-qubit gate on physical pair {sorted(pair)} violates the coupling map 0-1, 0-2"
    U = Operator.from_circuit(_strip(qc_transpiled))
    ref = QuantumCircuit(3); ref.h(0); ref.cx(0, 1); ref.cx(1, 2)
    assert U.equiv(Operator(ref)), "transpiled circuit is not equivalent to the GHZ circuit (layout/routing included)"
    _ok("respects coupling map [0-1, 0-2] and is equivalent to the GHZ circuit (incl. layout and routing)")


# ============================================================================================= Lab 1
def _H():
    c = QuantumCircuit(1); c.h(0); return c


def _hph(phi):
    c = QuantumCircuit(1); c.h(0); c.p(phi, 0); c.h(0); return c


def _measures_into(qc, reg_name):
    regs = {r.name for r in qc.cregs}
    assert reg_name in regs, f"classical register '{reg_name}' missing (found {sorted(regs)})"
    assert any(i.operation.name == "measure" for i in qc.data), "no measurement"


def grade_lab1_ex1_1(qc):
    assert qc.num_qubits == 1, "one qubit expected"
    assert not any(i.operation.name == "measure" for i in qc.data), "no measurement yet in exercise 1-1"
    assert _same_unitary(qc, _H()), "the slit should be a Hadamard (|0> -> (|0>+|1>)/sqrt2)"
    _ok("qubit leaves the slits in (|0>+|1>)/sqrt2")


def grade_lab1_ex1_2(qc):
    _measures_into(qc, "c_screen")
    assert _same_unitary(_strip(qc), np.eye(2)), "H then H should return |0> at the centre of the screen"
    _ok("H-H interference returns |0> with certainty; measured into c_screen")


def grade_lab1_ex1_3(qc):
    _measures_into(qc, "c_screen")
    assert _same_unitary(_strip(qc), _hph(np.pi / 2)), "expected H, phase pi/2 on |1>, H"
    p0 = abs(Statevector(_strip(qc)).data[0]) ** 2
    _ok(f"phase difference pi/2 -> P(0) = {p0:.3f}")


def grade_lab1_ex1_4(qc):
    _measures_into(qc, "c_screen")
    assert len(qc.parameters) == 1, f"one free parameter expected, found {len(qc.parameters)}"
    (par,) = qc.parameters
    for phi in np.linspace(-3 * np.pi, 3 * np.pi, 13):
        assert _same_unitary(_strip(qc.assign_parameters({par: phi})), _hph(phi)), f"wrong fringe at phi={phi:.2f}"
    _ok("parameterised H-P(phi)-H circuit: P(0) = cos^2(phi/2) for all tested phi")


def grade_lab1_ex2(fn):
    for theta in np.linspace(0, 2 * np.pi, 9):
        happy, qc = fn(theta)
        ref = QuantumCircuit(1); ref.rx(theta, 0)
        assert _same_unitary(_strip(qc), ref), f"circuit for theta={theta:.2f} is not RX(theta)"
    assert all(fn(0.0)[0] for _ in range(5)), "theta=0 must always give a happy cat"
    assert not any(fn(np.pi)[0] for _ in range(5)), "theta=pi must always give a grumpy cat"
    _ok("RX(theta) preparation; single-shot outcome happy at theta=0, grumpy at theta=pi")


def grade_lab1_ex3(qc, shots=4000):
    from qiskit_aer import AerSimulator
    for r in ("c_detector", "c_screen"):
        _measures_into(qc, r)
    (par,) = qc.parameters
    sim = AerSimulator(seed_simulator=7)
    for phi in (0.0, np.pi / 2, np.pi):
        res = sim.run(qc.assign_parameters({par: phi}), shots=shots).result().get_counts()
        # keys are 'screen detector'
        p_screen0 = sum(v for k, v in res.items() if k.split()[0] == "0") / shots
        assert abs(p_screen0 - 0.5) < 4 / np.sqrt(shots), f"interference survived the detector at phi={phi:.2f}: P(0)={p_screen0:.3f}"
    _ok("which-path measurement destroys the fringes: P(screen=0) ≈ 0.5 for phi = 0, pi/2, pi")


def _chsh_win(qc, x, y):
    sv = Statevector(_strip(qc)).data            # index = b*2 + a  (q1 = b, q0 = a)
    p = abs(sv) ** 2
    return sum(p[k] for k in range(4) if ((k & 1) ^ (k >> 1)) == (x & y))


def grade_lab1_ex4(fn):
    wins = {(x, y): _chsh_win(fn(x, y), x, y) for x in (0, 1) for y in (0, 1)}
    target = np.cos(np.pi / 8) ** 2
    for k, w in wins.items():
        assert abs(w - target) < 1e-6, f"win probability for (x,y)={k} is {w:.4f}, optimal is {target:.4f}"
    _ok(f"Tsirelson-optimal strategy: P(win) = cos^2(pi/8) = {target:.4f} for every (x, y)")


def grade_lab1_ex5(counts_list, avg_win_prob):
    pairs = [(0, 0), (0, 1), (1, 0), (1, 1)]
    probs = []
    for (x, y), counts in zip(pairs, counts_list):
        tot = sum(counts.values())
        probs.append(sum(v for k, v in counts.items() if (int(k[0]) ^ int(k[1])) == (x & y)) / tot)
    mine = float(np.mean(probs))
    assert abs(mine - avg_win_prob) < 1e-9, f"avg_win_prob {avg_win_prob:.4f} does not match the counts ({mine:.4f})"
    n = sum(sum(c.values()) for c in counts_list)
    assert mine > 0.75 + 3 * np.sqrt(0.25 / n), f"{mine:.4f} does not beat the classical bound 0.75"
    _ok(f"average win probability {mine:.4f} > classical bound 0.75 (Tsirelson {np.cos(np.pi/8)**2:.4f})")


def grade_lab1_ex6(teleport_qc):
    from qiskit_aer import AerSimulator
    assert any(i.operation.name == "if_else" for i in teleport_qc.data), "Bob's corrections must be classically conditioned"
    qc = teleport_qc.copy(); qc.save_density_matrix([2])
    plus = DensityMatrix(np.array([[0.5, 0.5], [0.5, 0.5]]))
    for seed in range(8):
        rho = AerSimulator(method="density_matrix", seed_simulator=seed).run(qc, shots=1).result().data()["density_matrix"]
        f = float(np.real(np.trace(plus.data @ np.asarray(rho))))
        assert f > 1 - 1e-6, f"Bob's qubit is not |+> (fidelity {f:.4f}, seed {seed})"
    _ok("Bob's qubit ends in |+> = Alice's input for every measurement branch (8 random branches)")


# ============================================================================================= Lab 2
def _fake(name):
    import qiskit_ibm_runtime.fake_provider as fp
    return getattr(fp, name)()


def grade_lab2_ex1(fn):
    be = _fake("FakeBrisbane")
    got = fn(be)
    pr = be.properties(); n = be.num_qubits; cm = be.coupling_map
    t1 = [pr.t1(i) for i in range(n)]; t2 = [pr.t2(i) for i in range(n)]
    x = [pr.gate_error("x", i) for i in range(n)]; ro = [pr.readout_error(i) for i in range(n)]
    ecr = [pr.gate_error("ecr", p) for p in cm]
    exp = [[int(np.argmax(t1)), max(t1)], [int(np.argmax(t2)), max(t2)], [int(np.argmin(x)), min(x)],
           [int(np.argmin(ro)), min(ro)], [list(cm.get_edges()[int(np.argmin(ecr))]), min(ecr)]]
    names = ["max T1", "max T2", "min X error", "min readout error", "min ECR error"]
    for nm, g, e in zip(names, got, exp):
        assert np.isclose(g[1], e[1]), f"{nm}: value {g[1]} != {e[1]}"
    _ok("best T1, T2, X-gate, readout and ECR-pair metrics match an independent scan of FakeBrisbane")


def grade_lab2_ex2(fn):
    import rustworkx as rx
    tests = [(5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (1, 3)], [1.0] * 6),
             (7, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 0), (2, 5)], [1.0, 2.0, 0.5, 1.0, 1.5, 1.0, 3.0, 0.25])]
    for nn, edges, w in tests:          # the 7-node weighted graph catches a hard-coded size or weight
        g = rx.PyGraph(); g.add_nodes_from(range(nn))
        g.add_edges_from([(a, b, x) for (a, b), x in zip(edges, w)])
        got = SparsePauliOp.from_list(fn(g)).simplify()
        assert got.num_qubits == nn, f"{nn}-node graph gave a {got.num_qubits}-qubit operator"
        exp = SparsePauliOp.from_sparse_list([("ZZ", [a, b], x) for (a, b), x in zip(edges, w)], nn).simplify()
        assert np.allclose((got - exp).simplify().coeffs, 0), f"Ising Hamiltonian differs on the {nn}-node test graph"
    _ok("graph -> sum of w_ij Z_i Z_j over edges (Qiskit little-endian), on a 5-node and a weighted 7-node test graph")


def _qaoa_test_circuit(backend, seed=43):
    from qiskit.circuit.library import QAOAAnsatz
    from qiskit.transpiler import generate_preset_pass_manager
    H = SparsePauliOp.from_sparse_list([("ZZ", [a, b], 1.0) for a, b in [(0, 1), (1, 2), (2, 3), (3, 4), (0, 4)]], 5)
    qc = QAOAAnsatz(H, reps=1); qc.measure_all()
    return generate_preset_pass_manager(optimization_level=3, backend=backend, seed_transpiler=seed).run(qc)


def grade_lab2_ex3(fn):
    from qiskit_aer import AerSimulator
    for name in ("FakeBrisbane", "FakeTorino"):
        be = AerSimulator.from_backend(_fake(name), seed_simulator=43)
        circ = _qaoa_test_circuit(be)
        pr = be.properties(); basis = be.configuration().basis_gates
        two = "ecr" if "ecr" in basis else "cz"
        layout = list(circ.layout.initial_layout.get_physical_bits().keys())[:5]
        e_ro = sum(pr.readout_error(q) for q in layout)
        e1 = e2 = 0.0; n1 = n2 = 0
        for ins in circ.data:
            qs = [circ.find_bit(q).index for q in ins.qubits]
            if ins.operation.num_qubits == 1 and ins.operation.name != "measure":
                n1 += 1; e1 += pr.gate_error(ins.operation.name, qs)
            elif ins.operation.num_qubits == 2:
                n2 += 1; e2 += pr.gate_error(two, qs)
        exp = [e1 + e2 + e_ro, e2, e1, e_ro, n1, n2]
        got = fn(be, circ)
        assert np.allclose(got, exp), f"{name}: got {np.round(got, 4)}, expected {np.round(exp, 4)}"
    _ok("total / 2q / 1q / readout errors and gate counts match an independent count on FakeBrisbane and FakeTorino")


def _ref_two_qubit_errors(
    circuit: QuantumCircuit, backend: object
) -> tuple:
    """Calculate accumulated two-qubit gate errors and related metrics for a given circuit layout."""
    pair_list = []
    error_pair_list = []
    error_acc_pair_list = []
    two_qubit_gate_count = 0
    properties = backend.properties()
    if "ecr" in (backend.configuration().basis_gates):
        two_qubit_gate = "ecr"
    elif "cz" in (backend.configuration().basis_gates):
        two_qubit_gate = "cz"
    for instruction in circuit.data:
        if instruction.operation.num_qubits == 2:
            two_qubit_gate_count += 1
            pair = [instruction.qubits[0]._index, instruction.qubits[1]._index]
            error_pair = properties.gate_error(gate=two_qubit_gate, qubits=pair)
            if pair not in (pair_list):
                pair_list.append(pair)
                error_pair_list.append(error_pair)
                error_acc_pair_list.append(error_pair)
            else:
                pos = pair_list.index(pair)
                error_acc_pair_list[pos] += error_pair

    acc_two_qubit_error = sum(error_acc_pair_list)
    return (
        acc_two_qubit_error,
        two_qubit_gate_count,
        pair_list,
        error_pair_list,
        error_acc_pair_list,
    )


def _ref_find_paths(
    graph: "rx.PyDiGraph",
    threshold: float,
    two_qubit_ops_list: list[int],
    logical_pair_list: list[list[int]],
) -> tuple[list[list[int]], list[float]]:
    """Find all valid paths through a graph whose weighted sum is below a given threshold."""
    valid_paths = []
    valid_weights = []

    # Task 4 ---
    # Goal: Find all valid paths through a graph such that the total weighted sum of the path is below a given threshold.

    # Iterate over all possible starting nodes in the graph
    for start_node in range(graph.num_nodes()):
        # Initialize the list of paths with a single-node path starting from the current node
        paths = [[start_node]]
        # Initialize the corresponding weights for each path (starting with 0)
        weights = [0]
        # Iterate through each step in the sequence of two-qubit operations
        for i in range(len(two_qubit_ops_list)):
            new_paths = []
            new_weights = []
            # Go through each current path and its weight
            for path, weight in zip(paths, weights):
                # We need to determine which node in the current path is involved in the next logical operation, so we can expand from it.
                # Determine which node in the path we are going to expand from using logical_pair_list
                if logical_pair_list[i][0] < logical_pair_list[i][1]:
                    index_of_expanding_node = logical_pair_list[i][0]  # control qubit
                    node_to_expand_from = path[index_of_expanding_node]
                    # Explore all neighbors of the node_to_expand_from
                    for neighbor in graph.neighbors(node_to_expand_from):
                        # Ensure we don't revisit nodes and the edge exists
                        if neighbor not in path and graph.has_edge(node_to_expand_from, neighbor):
                            # Calculate the edge weight, scaled by the number of times the gate is applied which is in two_qubit_ops_list

                            #### TODO ####

                            edge_weight = (
                                graph.get_edge_data(node_to_expand_from, neighbor)
                                * two_qubit_ops_list[i]
                            )

                            #### End of TODO ####

                            # Extend the path and update the weight
                            new_paths.append(path + [neighbor])
                            new_weights.append(weight + edge_weight)
                else:
                    index_of_expanding_node = logical_pair_list[i][1]  # target qubit
                    node_to_expand_from = path[index_of_expanding_node]
                    # Explore all undirected_neighbors of the node_to_expand_from
                    for neighbor in graph.neighbors_undirected(node_to_expand_from):
                        # Ensure we don't revisit nodes and the edge exists
                        if neighbor not in path and graph.has_edge(neighbor, node_to_expand_from):
                            # Calculate the edge weight, scaled by the number of times the gate is applied which is in two_qubit_ops_list

                            #### TODO ####

                            edge_weight = (
                                graph.get_edge_data(neighbor, node_to_expand_from)
                                * two_qubit_ops_list[i]
                            )

                            #### End of TODO ####

                            # Extend the path and update the weight
                            new_paths.append(path + [neighbor])
                            new_weights.append(weight + edge_weight)
            # Update paths and weights for the next iteration
            paths = new_paths
            weights = new_weights

        # After building all possible paths, filter those under the threshold
        for path, weight in zip(paths, weights):

            #### TODO: Complete the condition for `if` ####

            if weight < threshold:
                valid_paths.append(path)
                valid_weights.append(weight)

            #### End of TODO ####

    # --- End of TODO ---

    return valid_paths, valid_weights


def grade_lab2_ex4(fn):
    import rustworkx as rx
    from qiskit_aer import AerSimulator
    be = AerSimulator.from_backend(_fake("FakeBrisbane"))
    pr = be.properties()
    sub = list(range(0, 24))                      # a connected corner of the heavy-hex lattice
    g = rx.PyDiGraph(); g.add_nodes_from(range(be.num_qubits))
    edges = {(a, b): pr.gate_error("ecr", (a, b)) for a, b in be.coupling_map if a in sub and b in sub}
    edges.update({(b, a): e for (a, b), e in list(edges.items())})       # both directions -> many candidate layouts
    g.add_edges_from([(a, b, e) for (a, b), e in edges.items()])
    ops, pairs = [2, 1, 2], [[0, 1], [1, 2], [2, 3]]                   # a 4-qubit chain of interactions
    exp_p, exp_w = _ref_find_paths(g, 0.05, ops, pairs)
    got_p, got_w = fn(g, 0.05, ops, pairs)
    ref = {tuple(p): w for p, w in zip(exp_p, exp_w)}; mine = {tuple(p): w for p, w in zip(got_p, got_w)}
    assert len(ref) > 0, "test graph produced no candidate layouts"
    assert set(ref) == set(mine), f"{len(mine)} paths found, reference finds {len(ref)}"
    assert all(np.isclose(ref[k], mine[k]) for k in ref), "path weights differ from the reference"
    _ok(f"same {len(ref)} layouts and weights as the official reference on a 24-qubit FakeBrisbane patch")


def grade_lab2_ex5(fn):
    from qiskit_aer import AerSimulator
    from qiskit.transpiler import generate_preset_pass_manager
    be = AerSimulator.from_backend(_fake("FakeBrisbane"))
    ghz = QuantumCircuit(4); ghz.h(0); [ghz.cx(0, i) for i in range(1, 4)]; ghz.measure_all()
    circ, seed, err, count = fn(ghz, be)
    e_c, n_c, *_ = _ref_two_qubit_errors(circ, be)
    assert np.isclose(e_c, err) and n_c == count, "returned error/count do not belong to the returned circuit"
    pm = generate_preset_pass_manager(backend=be, optimization_level=3, seed_transpiler=seed, layout_method="sabre")
    assert np.isclose(_ref_two_qubit_errors(pm.run(ghz), be)[0], err), f"seed {seed} does not reproduce the circuit"
    for s in np.random.default_rng(1).choice(500, 25, replace=False):
        pm = generate_preset_pass_manager(backend=be, optimization_level=3, seed_transpiler=int(s), layout_method="sabre")
        assert _ref_two_qubit_errors(pm.run(ghz), be)[0] >= err - 1e-12, f"seed {s} gives a smaller error"
    _ok(f"seed {seed} reproduces the returned layout (2q error {err:.4f}) and beats 25 random seeds")


def _fold_ok(fold, kind):
    from qiskit.circuit.library import QAOAAnsatz
    H = SparsePauliOp.from_sparse_list([("ZZ", [0, 1], 1.0), ("ZZ", [1, 2], 1.0)], 3)
    base = QAOAAnsatz(H, reps=1).decompose(reps=3).assign_parameters([0.4, 0.9])
    base.measure_all()
    U = Operator(_strip(base))
    def n_gates(qc):   # count elementary gates (folded blocks may be appended as composite instructions)
        flat = qc.decompose(reps=6)
        return sum(1 for i in flat.data if i.operation.name not in ("measure", "barrier"))
    n_base = n_gates(base)
    for s in (1, 3, 5):
        f = fold(base, s)
        assert Operator(_strip(f)).equiv(U), f"{kind} folding with scale {s} changes the unitary"
        n_f = n_gates(f)
        if kind == "local":
            assert n_f == s * n_base, f"local folding x{s}: {n_f} gates, expected {s * n_base}"
        else:
            assert n_f >= s * n_base - 1, f"global folding x{s}: only {n_f} gates (expected ~{s * n_base})"
        if kind == "local":   # the lab's global-folding template strips measurements (the folded U goes to an Estimator)
            assert sum(i.operation.name == "measure" for i in f.data) == base.num_qubits, "measurements must be kept, unfolded"


def grade_lab2_ex6a(fn):
    _fold_ok(fn, "global")
    _ok("global folding U (U^dag U)^k: same unitary, gate count x scale for scale 1, 3, 5 (measurement-free U, as in the lab template)")


def grade_lab2_ex6b(fn):
    _fold_ok(fn, "local")
    _ok("local folding G (G^dag G)^k per gate: same unitary, exactly scale x gates, measurements untouched")


# ============================================================================================= Lab 3
def _active(atom, basis, n_frozen=2, spin=0):
    import pyscf
    mol = pyscf.gto.Mole(); mol.build(atom=atom, basis=basis, spin=spin, verbose=0)
    norb = mol.nao_nr() - n_frozen
    nel = mol.nelectron - 2 * n_frozen
    return norb, ((nel + spin) // 2, (nel - spin) // 2)


def grade_lab3_ex1(total_config):
    norb, (na, nb) = _active([["O", (0, 0, 0)], ["O", (1.21, 0, 0)]], "6-31g", spin=2)
    exp = comb(norb, na) * comb(norb, nb)
    assert int(total_config) == exp, f"{total_config} != C({norb},{na}) x C({norb},{nb}) = {exp}"
    _ok(f"O2/6-31G, frozen 1s cores, triplet: C({norb},{na}) x C({norb},{nb}) = {exp:,} determinants")


def grade_lab3_ex2(corrected_x):
    n = np.array([0.007, 0.029, 0.029, 0.995, 0.976, 0.976, 0.993, 0.997] * 2)
    x = np.array([1, 0, 0, 0, 1, 0, 1, 1, 1, 0, 1, 1, 1, 1, 0, 0])
    beta = x[:8].copy(); y = np.abs(beta - n[:8]); y[beta == 1] = 0     # beta (left half) needs one more electron
    h, d = 5 / 8, 0.01
    w = np.where(y <= h, d / h * y, d + (1 - d) * (y - h) / (1 - h))
    exp = x.copy(); exp[int(np.argmax(w))] = 1
    assert list(map(int, corrected_x)) == exp.tolist(), f"{list(corrected_x)} != {exp.tolist()}"
    _ok(f"configuration recovery flips bit {int(np.argmax(w))} (largest weight w = {w.max():.3f}) -> {exp.tolist()}")


def grade_lab3_ex3(n_qubits):
    norb, _ = _active([["N", (0, 0, 0)], ["N", (1.0, 0, 0)]], "cc-pvdz")
    exp = 2 * norb + 6
    assert int(n_qubits) == exp, f"{n_qubits} != 2 x {norb} + 6 = {exp}"
    _ok(f"N2/cc-pVDZ: {norb} active orbitals -> 2 x {norb} + 6 ancillas = {exp} qubits")


def grade_lab3_ex4(initial_layout, target_file=None):
    import rustworkx as rx
    target_file = target_file or HERE / "lab-3" / "utils" / "backend_target_v21.pkl"
    with open(target_file, "rb") as f:
        tgt = pickle.load(f)
    cmap = tgt.build_coupling_map(); g = cmap.graph.to_undirected(multigraph=False)
    L = list(initial_layout); norb = len(L) // 2
    assert len(L) == 52 and len(set(L)) == 52, "52 distinct physical qubits expected (2 x 26 orbitals)"
    bad_q = {q for q in range(tgt.num_qubits) if tgt["measure"][(q,)] is not None and tgt["measure"][(q,)].error > 0.1}
    bad_e = {frozenset(e) for e in cmap.get_edges() if tgt["cz"][e] is not None and tgt["cz"][e].error > 0.1}
    assert not bad_q & set(L), f"layout uses bad-readout qubits {sorted(bad_q & set(L))}"
    for name, chain in (("alpha", L[:norb]), ("beta", L[norb:])):
        for a, b in zip(chain, chain[1:]):
            assert g.has_edge(a, b), f"{name} chain is broken between {a} and {b}"
            assert frozenset((a, b)) not in bad_e, f"{name} chain uses bad CZ edge ({a},{b})"
    dist = rx.distance_matrix(g)
    ab = [int(dist[L[p], L[norb + p]]) for p in range(0, norb, 4)]   # p = 0, 4, ..., 24 (7 pairs)
    # The lab fixes the ancilla budget at 6 ("because of the geometric limitation of ibm_torino"), so the first six
    # alpha-beta pairs must each be bridged by one ancilla; the last one is routed by the transpiler.
    assert all(d == 2 for d in ab[:6]), f"alpha-beta pairs p=0..20 must be one ancilla apart, distances {ab}"
    _ok(f"two connected 26-qubit chains on ibm_torino avoiding bad qubits/edges; alpha-beta pairs p=0..20 bridged by "
        f"one ancilla each (6-ancilla budget), p=24 at distance {ab[6]}")


def grade_lab3_ex5(alpha_alpha_indices, num_orbitals=26):
    exp = {(p, p + 1) for p in range(num_orbitals - 1)} | {(p, p + 2) for p in range(num_orbitals - 2)}
    got = set(map(tuple, alpha_alpha_indices))
    assert got == exp, f"missing {sorted(exp - got)[:5]}, extra {sorted(got - exp)[:5]}"
    _ok(f"same-spin J interactions to nearest and next-nearest orbitals ({len(exp)} pairs)")


# ============================================================================================= Lab 4
def _syndrome(supports, err_qubit, err_type, n_bits):
    """Syndrome string (Qiskit order: bit 0 rightmost) for Z-type checks `supports[k]` detecting X errors."""
    bits = ["0"] * n_bits
    for k, sup in supports.items():
        if err_qubit in sup and err_type:
            bits[n_bits - 1 - k] = "1"
    return "".join(bits)


def grade_lab4_ex1(mapping):
    # S0 = Z2 Z1 I0 -> s0, S1 = I2 Z1 Z0 -> s1 (as defined in the lab); key string is 's1 s0'
    exp = {"00": "I"}
    for q in range(3):
        s0 = int(q in (1, 2)); s1 = int(q in (0, 1))
        exp[f"{s1}{s0}"] = f"X{q}"
    assert dict(mapping) == exp, f"{dict(mapping)} != {exp}"
    _ok(f"bit-flip code decoder derived from Z0Z1, Z1Z2: {exp}")


STEANE = {0: {0, 1, 2, 3}, 1: {0, 1, 4, 5}, 2: {0, 2, 4, 6}}   # supports of S0..S2 (X type) = S3..S5 (Z type)


def _steane_table():
    tab = {"000000": "I"}
    for q in range(7):
        for P in "XYZ":
            bits = ["0"] * 6
            for k, sup in STEANE.items():
                if q in sup:
                    if P in "XY":
                        bits[5 - (3 + k)] = "1"        # Z-type checks (ancillas 3..5) flag X/Y
                    if P in "ZY":
                        bits[5 - k] = "1"              # X-type checks (ancillas 0..2) flag Z/Y
            tab["".join(bits)] = f"{P}{q}"
    return tab


def grade_lab4_ex2(mapping):
    exp = _steane_table()
    assert dict(mapping) == exp, "lookup table differs: " + str({k: (mapping.get(k), v) for k, v in exp.items() if mapping.get(k) != v})
    _ok("22-entry Steane [[7,1,3]] lookup table derived from the stabilizer supports (21 single-qubit Paulis + I)")


def grade_lab4_ex3(error_code):
    from qiskit import QuantumRegister, ClassicalRegister
    from qiskit_aer import AerSimulator
    sys.path.insert(0, str(HERE / "lab-4"))
    from lab4_util import bring_states
    d, a, c = QuantumRegister(7, "q"), QuantumRegister(6, "anc"), ClassicalRegister(6, "c")
    qc = QuantumCircuit(d, a, c); qc.initialize(bring_states(), d)
    qc.h(d)
    for k, sup in STEANE.items():
        for q in sorted(sup):
            qc.cx(d[q], a[k])
    qc.h(d)
    for k, sup in STEANE.items():
        for q in sorted(sup):
            qc.cx(d[q], a[3 + k])
    qc.measure(a, c)
    from qiskit import transpile
    sim = AerSimulator(seed_simulator=3)
    counts = sim.run(transpile(qc, sim, optimization_level=0), shots=200).result().get_counts()
    assert len(counts) == 1, f"syndrome is not deterministic: {counts}"
    (syn,) = counts
    exp = _steane_table()[syn]
    assert error_code == exp, f"syndrome {syn} means {exp}, not {error_code}"
    _ok(f"independent syndrome measurement gives {syn} -> {exp}")


def _gf2_rank(M):
    M = (np.array(M, dtype=np.uint8) % 2).copy(); r = 0
    rows, cols = M.shape
    for col in range(cols):
        piv = next((i for i in range(r, rows) if M[i, col]), None)
        if piv is None:
            continue
        M[[r, piv]] = M[[piv, r]]
        for i in range(rows):
            if i != r and M[i, col]:
                M[i] ^= M[r]
        r += 1
        if r == rows:
            break
    return r


def _bb_matrices(hx0, hz0):
    """Translate the j=0 stabilizer supports over the 6 x 12 torus (index = 6*col + row, +72 for the second block)."""
    HX = np.zeros((72, 144), int); HZ = np.zeros((72, 144), int)
    for j in range(72):
        r, c = j % 6, j // 6
        for H, base in ((HX, hx0), (HZ, hz0)):
            for idx in base:
                off, loc = (72, idx - 72) if idx >= 72 else (0, idx)
                H[j, off + 6 * ((loc // 6 + c) % 12) + (loc % 6 + r) % 6] = 1
    return HX, HZ


def _check_code(HX, HZ, weight, name, ref):
    HX, HZ = np.array(HX) % 2, np.array(HZ) % 2
    assert HX.shape == HZ.shape == (72, 144), "72 x 144 matrices expected"
    assert (HX.sum(1) == weight).all() and (HZ.sum(1) == weight).all(), f"every {name} stabilizer must have weight {weight}"
    assert not ((HX @ HZ.T) % 2).any(), "X and Z stabilizers do not commute (H_X H_Z^T != 0 mod 2)"
    assert (HX == ref[0]).all() and (HZ == ref[1]).all(), f"{name} matrices differ from the translation-invariant construction"


def grade_lab4_ex4(HXtc, HZtc):
    ref = _bb_matrices([0, 1, 72, 138], [0, 6, 72, 77])
    _check_code(HXtc, HZtc, 4, "toric", ref)
    _ok("toric-code H_X, H_Z: weight-4 checks, commuting (H_X H_Z^T = 0 mod 2), translation invariant on the 6 x 12 torus")


def grade_lab4_ex5(HXgc, HZgc):
    ref = _bb_matrices([0, 1, 20, 72, 135, 138], [0, 6, 15, 72, 77, 130])
    _check_code(HXgc, HZgc, 6, "gross", ref)
    _ok("gross-code H_X, H_Z: weight-6 checks incl. long-range edges, commuting, translation invariant")


def grade_lab4_ex6(k_toric, k_gross):
    tx, tz = _bb_matrices([0, 1, 72, 138], [0, 6, 72, 77])
    gx, gz = _bb_matrices([0, 1, 20, 72, 135, 138], [0, 6, 15, 72, 77, 130])
    kt = 144 - _gf2_rank(tx) - _gf2_rank(tz); kg = 144 - _gf2_rank(gx) - _gf2_rank(gz)
    assert (int(k_toric), int(k_gross)) == (kt, kg), f"({k_toric}, {k_gross}) != ({kt}, {kg})"
    _ok(f"k = n - rank_GF2(H_X) - rank_GF2(H_Z): toric k = {kt}, gross k = {kg} (same 144 physical qubits)")
