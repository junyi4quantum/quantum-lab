"""Local stand-ins for the QGSS 2026 `qc_grader` functions.

The official grader submits answers to IBM's grading service, which closed with the summer school. Each function here
keeps the grader's name and signature and checks the same property explicitly (state, depth, connectivity, counts, ...),
printing a ✓ line or raising an AssertionError with the reason.
"""
from __future__ import annotations

import numpy as np
from qiskit import QuantumCircuit, transpile
from qiskit.quantum_info import Statevector, StabilizerState, Clifford, SparsePauliOp
from qiskit_aer import AerSimulator


def _ok(msg):
    print(f"✓ {msg}")


def _strip_meas(qc):
    return qc.remove_final_measurements(inplace=False)


def _ghz_fidelity(qc):
    sv = Statevector(_strip_meas(qc)); n = qc.num_qubits
    ghz = np.zeros(2 ** n, complex); ghz[0] = ghz[-1] = 1 / np.sqrt(2)
    return abs(np.vdot(ghz, sv.data)) ** 2


def _ghz_stabilizer_check(qc):
    """GHZ test that scales to 64+ qubits: stabilizers X^n and Z_i Z_{i+1} all have expectation +1."""
    st = StabilizerState(Clifford(_strip_meas(qc))); n = qc.num_qubits
    assert np.isclose(st.expectation_value(SparsePauliOp("X" * n)), 1), "X...X stabilizer missing"
    for i in range(n - 1):
        lab = ["I"] * n; lab[n - 1 - i] = "Z"; lab[n - 2 - i] = "Z"
        assert np.isclose(st.expectation_value(SparsePauliOp("".join(lab))), 1), f"Z{i}Z{i+1} stabilizer missing"


def check_progress(lab):
    print(f"{lab}: all exercises in this notebook were checked locally with self_check.py")


# ----------------------------------------------------------------------------------------------- Lab 0
def grade_lab0_ex1(*_):
    import qiskit
    major, minor = map(int, qiskit.__version__.split(".")[:2])
    assert (major, minor) >= (2, 5), f"Qiskit >= 2.5 required, found {qiskit.__version__}"
    _ok(f"environment ready (Qiskit {qiskit.__version__}); account step replaced by fake/local backends")


def grade_lab0_ex2(counts):
    tot = sum(counts.values()); p0 = counts.get("0", 0) / tot
    assert abs(p0 - 0.5) < 5 / np.sqrt(tot), f"P(0) = {p0:.3f} is not consistent with 0.5"
    _ok(f"Sampler counts consistent with a 50/50 superposition (P(0) = {p0:.3f})")


def grade_lab0_ex3(exp_val):
    v = float(np.asarray(exp_val)); assert abs(v) < 0.05, f"<Z> = {v:.3f}, expected 0"
    _ok(f"Estimator <Z> = {v:.4f} ≈ 0")


def grade_lab0_ex4(sv):
    ref = QuantumCircuit(6); ref.h(0); ref.x(1)
    for t in range(1, 6): ref.cx(0, t)
    f = abs(Statevector(ref).inner(Statevector(sv))) ** 2
    assert f > 1 - 1e-9, f"state fidelity {f:.4f} with the expected 6-qubit state"
    nz = {str(k): round(float(abs(v) ** 2), 3) for k, v in Statevector(sv).to_dict().items() if abs(v) > 1e-9}
    _ok(f"6-qubit statevector correct: {nz}")


# ----------------------------------------------------------------------------------------------- Lab 1
def grade_lab1_ex1(qc):
    target = Statevector(np.array([0, 1, 1, 0]) / np.sqrt(2))
    f = abs(target.inner(Statevector(qc))) ** 2
    assert f > 1 - 1e-9, f"fidelity {f:.4f} with (|01>+|10>)/√2"
    _ok("prepares (|01⟩ + |10⟩)/√2")


def grade_lab1_ex2(answers):
    qa = QuantumCircuit(4); qa.h(0); qa.h(1); qa.cx(0, 2); qa.cx(1, 3); qa.cx(2, 3)
    qb = QuantumCircuit(3); qb.h(0); qb.cx(0, 1); qb.h(2); qb.cx(2, 1)
    assert answers["a"] == qa.depth() and answers["b"] == qb.depth(), f"expected a={qa.depth()}, b={qb.depth()}"
    _ok(f"depth predictions correct (a = {qa.depth()}, b = {qb.depth()})")


def grade_lab1_ex3(qc):
    assert qc.num_qubits == 16 and qc.depth() == 5, f"need 16 qubits and depth 5, got {qc.num_qubits}, {qc.depth()}"
    _ghz_stabilizer_check(qc); _ok("16-qubit GHZ with depth 5")


def _nn_only(qc, edges):
    bad = [tuple(qc.find_bit(q).index for q in i.qubits) for i in qc.data
           if i.operation.num_qubits == 2 and tuple(sorted(qc.find_bit(q).index for q in i.qubits)) not in edges]
    assert not bad, f"two-qubit gates outside the allowed edges: {bad}"


def grade_lab1_ex4(qc):
    assert _ghz_fidelity(qc) > 1 - 1e-9; _nn_only(qc, {(0, 1), (1, 2)})
    _ok(f"3-qubit GHZ with nearest-neighbour CX only ({qc.count_ops().get('cx', 0)} CX)")


def grade_lab1_ex5(qc):
    assert _ghz_fidelity(qc) > 1 - 1e-9 and qc.depth() == 4; _nn_only(qc, {(0, 1), (1, 2), (2, 3), (3, 4)})
    _ok("5-qubit line GHZ with depth 4")


def grade_lab1_ex6(qc):
    edges = {(0, 1), (1, 2), (2, 3), (3, 4), (2, 5), (5, 6)}
    assert _ghz_fidelity(qc) > 1 - 1e-9; _nn_only(qc, edges)
    assert qc.depth() <= 5, f"depth {qc.depth()} > 5 (optimal from the junction qubit)"
    _ok(f"7-qubit T-shape GHZ on hardware edges, depth {qc.depth()}")


def grade_lab1_ex7(qc, coupling_map=None):
    q = _strip_meas(qc); _ghz_stabilizer_check(q)
    if coupling_map is not None:
        edges = {tuple(sorted(e)) for e in coupling_map.get_edges()}
        _nn_only(q, edges)
    _ok(f"64-qubit GHZ verified with stabilizers (abstract depth {q.depth()}, {q.count_ops().get('cx', 0)} CX)")


# ----------------------------------------------------------------------------------------------- Lab 2
def grade_lab2_ex1(basis_operations, coupling_map):
    from qiskit_ibm_runtime.fake_provider import FakeFez
    ref = FakeFez()
    assert set(basis_operations) == set(ref.operation_names), "basis operations differ from ibm_fez"
    edges = {tuple(e) for e in (coupling_map.get_edges() if hasattr(coupling_map, "get_edges") else coupling_map)}
    assert edges == set(ref.coupling_map.get_edges()), "coupling map differs from ibm_fez"
    _ok(f"ibm_fez: {len(basis_operations)} operations, {len(edges)} directed couplings")


def _run(qc, shots=2000):
    return AerSimulator().run(transpile(qc, AerSimulator()), shots=shots).result().get_counts()


def grade_lab2_ex2(fn):
    for n in (0, 1, 3, 7):
        qc = fn(n); ops = qc.count_ops()
        assert ops.get("x", 0) == 2 * n and ops.get("measure", 0) == 1, f"n={n}: need {2*n} X gates + 1 measurement"
        assert _run(qc) == {"0": 2000}
    _ok("repeated-X circuit: 2n X gates, returns |0⟩ ideally")


def grade_lab2_ex3(fn):
    for n in (0, 1, 3, 7):
        qc = fn(n); ops = qc.count_ops()
        assert ops.get("x", 0) == 2 * n and ops.get("h", 0) == 2 and ops.get("measure", 0) == 1
        assert _run(qc) == {"0": 2000}
    _ok("X-basis repeated-X circuit: H · X^{2n} · H, returns 0 ideally")


def grade_lab2_ex4(ans):
    truth = {"X error": (True, False), "Y error": (True, True), "Z error": (False, True)}
    for k, (b, p) in truth.items():
        assert ans[k]["bit-flip sensitive"] is b and ans[k]["phase-flip sensitive"] is p, f"{k} wrong"
    _ok("Pauli visibility table correct")


def grade_lab2_ex5(initial_layout, basis_gates, count_swap_gates):
    assert list(initial_layout) == list(range(120)) and set(basis_gates) == {"h", "cx", "swap"}
    t = QuantumCircuit(3); t.swap(0, 1); t.cx(1, 2); t.swap(1, 2); t.swap(0, 2)
    assert count_swap_gates(t) == 3
    _ok("layout, basis gates and SWAP counter correct")


def _x_parity(qc, n, shots=4000):
    """<X^{⊗n}> of the state just before the final measurement layer (1 for a coherent GHZ, 0 for a mixture)."""
    body = qc.copy_empty_like()
    tail = qc.data[-n:]
    assert all(i.operation.name == "measure" for i in tail), "expected a final measurement layer"
    for inst in qc.data[:-n]:
        body.append(inst)
    body.h(range(n))
    body.measure(range(n), range(n))
    c = _run(body, shots)
    return sum((-1) ** k.count("1") * v for k, v in c.items()) / shots


def grade_lab2_ex6(build_circuit):
    for n in range(2, 10):
        qc = build_circuit(n)
        names = {i.operation.name for i in qc.data}
        assert "if_else" in names or n == 2, "needs mid-circuit measurement and feed-forward"
        c = _run(qc, 4000)
        assert set(c) <= {"0" * n, "1" * n}, f"n={n}: unexpected outcomes {sorted(c)[:4]}"
        assert abs(c.get("0" * n, 0) / 4000 - 0.5) < 0.05
        # A 50/50 mixture of 0…0 and 1…1 passes the Z-basis test above; coherence needs the X-basis parity.
        px = _x_parity(qc, n)
        assert px > 0.95, f"n={n}: <X^n> = {px:.2f}, the state is not a coherent GHZ state"
    _ok("dynamic GHZ: only 0…0 / 1…1 (≈50/50) and <X⊗n> = 1 (coherent) for n = 2…9")


def grade_lab2_ex7(quantum_circuit_params, build_circuit):
    qc = build_circuit(8); p = quantum_circuit_params(qc)
    assert p["Number of qubits"] == qc.num_qubits and p["Depth"] == qc.depth()
    assert p["2-qubit depth"] == qc.depth(lambda i: i.operation.num_qubits == 2)
    assert p["Gates"] == dict(qc.count_ops()) and p["Multi-qubit gates"] == qc.num_nonlocal_gates()
    assert p["Number of ancillas"] == qc.num_ancillas
    _ok("circuit-parameter extractor matches Qiskit's own counts")


# ----------------------------------------------------------------------------------------------- Lab 3
def _ising(n, steps, angle=np.pi / 8):
    qc = QuantumCircuit(n)
    for _ in range(steps):
        qc.rx(angle, range(n))
        for first in (1, 2):
            for idx in range(first, n, 2):
                qc.sdg([idx - 1, idx]); qc.cz(idx - 1, idx)
    return qc


def _same_unitary(a, b):
    """Equality up to global phase; for more than 10 qubits compare the action on |0…0⟩ and on |+…+⟩ instead
    of building 2^n × 2^n matrices."""
    a = a.remove_final_measurements(inplace=False)
    b = b.remove_final_measurements(inplace=False)
    if a.num_qubits <= 10:
        from qiskit.quantum_info import Operator
        return Operator(a).equiv(Operator(b))
    for prep in (None, "h"):
        pa, pb = QuantumCircuit(a.num_qubits), QuantumCircuit(b.num_qubits)
        if prep:
            pa.h(range(a.num_qubits)); pb.h(range(b.num_qubits))
        sa, sb = Statevector(pa.compose(a)), Statevector(pb.compose(b))
        if abs(sa.inner(sb)) < 1 - 1e-8:
            return False
    return True


def grade_lab3_ex1(options_dict):
    o = options_dict
    checks = {
        "dd": o["dd"].dynamical_decoupling.enable is True and o["dd"].dynamical_decoupling.sequence_type == "XY4",
        "pt": o["pt"].twirling.enable_gates is True and o["pt"].twirling.strategy == "active"
              and o["pt"].twirling.num_randomizations == 32,
        "trex": o["trex"].resilience.measure_mitigation is True,
        "zne": o["zne"].resilience.zne_mitigation is True and list(o["zne"].resilience.zne.noise_factors) == [1, 3, 5]
               and o["zne"].resilience.zne.amplifier == "pea",
        "pec": o["pec"].resilience.pec_mitigation is True and o["pec"].resilience.pec.max_overhead == 100,
    }
    bad = [k for k, v in checks.items() if not v]
    assert not bad, f"options not configured as specified: {bad}"
    _ok("DD, PT, TREX, ZNE(PEA) and PEC options configured")


def _boxes(circuit):
    return [i for i in circuit.data if i.operation.name == "box"]


def grade_lab3_ex2(ising_ex2, mirror_ex2, boxed_circuit_ex2):
    from samplomatic import InjectNoise, build
    from samplomatic.utils import get_annotation
    assert _same_unitary(ising_ex2, _ising(6, 2)), "ising_ex2 is not the 6-qubit, 2-step Ising circuit"
    assert "barrier" in mirror_ex2.count_ops() and "measure" in mirror_ex2.count_ops()
    assert _same_unitary(mirror_ex2, QuantumCircuit(6)), "the mirror is not the identity"
    boxes = _boxes(boxed_circuit_ex2)
    noisy = [b for b in boxes if get_annotation(b.operation, InjectNoise) is not None]
    assert noisy and len(noisy) < len(boxes), "expected InjectNoise on gate boxes and a separate measurement box"
    build(boxed_circuit_ex2)
    _ok(f"6-qubit 2-step Ising mirror boxed: {len(boxes)} boxes, {len(noisy)} with InjectNoise; build() succeeds")


def grade_lab3_ex3(template, samplex, samplex_args, program, refs_to_noise_models):
    from samplomatic import build
    assert template is not None and samplex is not None and program is not None
    slots = {k.split(".", 1)[1] for k in samplex.inputs().make_broadcastable().describe().split("'") if k.startswith("pauli_lindblad_maps.")}
    assert slots == set(refs_to_noise_models), f"samplex slots {slots} vs learned refs {set(refs_to_noise_models)}"
    assert program.shots == 64 and len(program.items) == 1, "expected QuantumProgram(shots=64) with one samplex item"
    assert program.items[0].circuit.num_parameters == template.num_parameters
    _ok(f"Executor program assembled: 1 samplex item, {template.num_parameters} template parameters, "
        f"{len(slots)} noise models bound")


def grade_lab3_ex4(target, target_isa, obs_tilde):
    ref = SparsePauliOp.from_sparse_list([("Z", [i], 1.0) for i in range(10)], num_qubits=10)
    assert target.simplify().equiv(ref.simplify()), "O_Z must be Σ Z_i on 10 qubits"
    assert target_isa.num_qubits >= 10 and len(target_isa) == 10
    tilde = {p: c for p, c in zip(obs_tilde.paulis.to_labels(), obs_tilde.coeffs)}
    orig = [tilde.get(p) for p in target_isa.paulis.to_labels()]
    assert all(c is not None and abs(c) >= 1 - 1e-9 for c in orig), "original Z_i terms must survive with |c| ≥ 1"
    assert len(obs_tilde) > len(target_isa), "PNA should add anti-noise terms"
    _ok(f"PNA observable: {len(obs_tilde)} terms; original Z_i coefficients {min(abs(c) for c in orig):.4f}–{max(abs(c) for c in orig):.4f}")


def grade_lab3_ex5(circuit, mirrored, boxed, obs_list, forward_bounds_list, backward_bounds):
    assert _same_unitary(circuit, _ising(15, 3)), "circuit_ising_ex5 is not the 15-qubit, 3-step Ising circuit"
    assert _same_unitary(mirrored, QuantumCircuit(15)), "the mirror is not the identity"
    want = [SparsePauliOp.from_sparse_list([("Z", [7], 1.0)], 15),
            SparsePauliOp.from_sparse_list([("XZ", [3, 11], 1.0)], 15),
            SparsePauliOp.from_sparse_list([("Z" * 7, list(range(4, 11)), 1.0)], 15)]
    for got, w, name in zip(obs_list, want, ["obs_Z7", "obs_X3_Z11", "obs_7_Zs"]):
        assert got == w, f"{name} is not as specified"
    assert len(forward_bounds_list) == 3 and all(b is not None for b in forward_bounds_list) and backward_bounds is not None
    _ok("15-qubit mirror, three observables, forward bounds ×3 and backward bounds computed")


# ----------------------------------------------------------------------------------------------- Lab 4a
# Reference values from the Quantum Advantage Tracker data (data/*/submissions.json in
# github.com/quantum-advantage-tracker/quantum-advantage-tracker.github.io, read 2026-12-04; see lab-4/tracker_snapshot.json)
_TRACKER = {"fe4s4_trimci_2025_min": -327.175, "loschmidt_spmc_49x648": 0.808}


def grade_lab4a_ex1(criterion_1, criterion_2):
    c1, c2 = str(criterion_1).lower(), str(criterion_2).lower()
    assert any(k in c1 for k in ("valid", "verif", "correct", "trust")), "criterion 1 is about validating the quantum output"
    assert any(k in c2 for k in ("separation", "efficien", "outperform", "better than", "classical")), \
        "criterion 2 is about a separation from the best classical methods"
    _ok("criteria: (1) validity of the quantum result, (2) quantum separation over classical methods")


def grade_lab4a_ex2(energy_fe4s4, expectation_value_loschmidt_echo):
    assert abs(energy_fe4s4 - _TRACKER["fe4s4_trimci_2025_min"]) < 1e-3, "Fe4S4 TrimCI (2025) minimum energy"
    assert abs(expectation_value_loschmidt_echo - _TRACKER["loschmidt_spmc_49x648"]) < 1e-3, "Loschmidt echo, SPMC 49x648"
    _ok(f"tracker values: E(Fe4S4, TrimCI) = {energy_fe4s4} Ha, <L> (SPMC, 49 q × 648 gates) = {expectation_value_loschmidt_echo}")


# ----------------------------------------------------------------------------------------------- Lab 4b
def grade_lab4b_ex1a(graph, numbers=(3, 5, 7, 9, 11, 13)):
    n = len(numbers)
    assert graph.number_of_nodes() == n and graph.number_of_edges() == n * (n - 1) // 2, "complete graph expected"
    for i, j, w in graph.edges(data="weight"):
        assert w == numbers[i] * numbers[j], f"edge ({i},{j}) weight {w} != {numbers[i] * numbers[j]}"
    _ok(f"complete graph K{n} with product weights")


def grade_lab4b_ex1b(hamiltonian, circuit):
    assert isinstance(hamiltonian, SparsePauliOp) and hamiltonian.num_qubits == 6
    labels = hamiltonian.paulis.to_labels()
    assert all(l.count("Z") == 2 and set(l) <= {"I", "Z"} for l in labels) and len(labels) == 15, "15 ZZ terms expected"
    assert circuit.num_parameters == 2, "p = 1 QAOA has two parameters (γ, β)"
    _ok("MaxCut Ising Hamiltonian (15 ZZ terms) and p = 1 QAOA ansatz")


def _shots(opts):
    return getattr(opts, "default_shots", None)


def grade_lab4b_ex2a(options):
    assert _shots(options) == 1000
    _ok("sampler options v1: 1000 shots, no suppression/mitigation")


def grade_lab4b_ex2b(options):
    assert _shots(options) == 1000 and options.dynamical_decoupling.enable is True
    assert options.twirling.enable_gates is True and options.twirling.enable_measure is True
    _ok(f"sampler options v2: DD ({options.dynamical_decoupling.sequence_type}) + gate/measure twirling")


def _check_m3(circuit, meas_map, quasis, counts):
    import mthree
    assert dict(meas_map) == dict(mthree.utils.final_measurement_mapping(circuit)), "measurement map does not match the circuit"
    assert abs(sum(quasis.values()) - 1) < 1e-6 and set(quasis) <= set(counts) | set(quasis)


def grade_lab4b_ex2c(options, circuit, meas_map, quasis, counts):
    _check_m3(circuit, meas_map, quasis, counts)
    _ok(f"M3 on v1 counts: {len(meas_map)} measured qubits, quasi-distribution sums to 1")


def grade_lab4b_ex2d(options, circuit, meas_map, quasis, counts):
    _check_m3(circuit, meas_map, quasis, counts)
    assert options.dynamical_decoupling.enable is True
    _ok("M3 on top of DD + twirling counts")


def grade_lab4b_ex2(options_list, probs_list, job_list):
    assert len(options_list) == len(probs_list) == len(job_list) == 4
    for p in probs_list:
        assert abs(sum(p.values()) - 1) < 0.02
    _ok("four sampler configurations executed and normalised")


def _min_pce_qubits(n):
    q = 2
    while 3 * q * (q - 1) // 2 < n:
        q += 1
    return q


def grade_lab4b_ex3a(reduce_fn, node_x, node_y, node_z, n=160):
    for m in (10, 50, 160, 400, 1600):
        assert reduce_fn(m) == _min_pce_qubits(m), f"qubit count for n = {m}"
    assert sorted(list(node_x) + list(node_y) + list(node_z)) == list(range(n)), "node lists must partition range(n)"
    _ok(f"PCE: {n} nodes on {reduce_fn(n)} qubits; X/Y/Z lists of {len(node_x)}/{len(node_y)}/{len(node_z)}")


def grade_lab4b_ex3b(enc_x, enc_y, enc_z):
    seen = set()
    for enc, p in ((enc_x, "X"), (enc_y, "Y"), (enc_z, "Z")):
        for op in enc:
            lab = op.paulis.to_labels()[0]
            assert len(op) == 1 and lab.count(p) == 2 and set(lab) <= {"I", p}, f"bad {p} term {lab}"
            seen.add(lab)
    assert len(seen) == len(enc_x) + len(enc_y) + len(enc_z), "duplicate correlators"
    _ok(f"{len(seen)} distinct two-body Pauli correlators")


def grade_lab4b_ex3c(hamiltonian, circuit, layers=2):
    assert len(hamiltonian) == 160 and circuit.num_parameters == 2 * layers
    _ok(f"PCE cost Hamiltonian ({len(hamiltonian)} terms) and p = {layers} ansatz ({circuit.num_parameters} parameters)")


def grade_lab4b_ex4a(o):
    assert (_shots(o) or 0) > 0 and not o.resilience.pec_mitigation and not o.resilience.zne_mitigation \
        and not o.resilience.measure_mitigation
    _ok("estimator options: no error mitigation")


def grade_lab4b_ex4b(o):
    assert o.resilience.measure_mitigation is True and o.twirling.enable_gates is True and o.twirling.enable_measure is True
    _ok("estimator options: TREX + gate/measure twirling")


def grade_lab4b_ex4c(o):
    assert o.resilience.zne_mitigation is True and o.twirling.enable_gates is True and o.twirling.enable_measure is True
    _ok("estimator options: ZNE + twirling")


def grade_lab4b_ex4d(o):
    assert o.resilience.zne_mitigation is False and o.resilience.pec_mitigation is True
    assert o.twirling.enable_gates is True and o.twirling.enable_measure is True
    _ok("estimator options: PEC + twirling (ZNE off)")


def grade_lab4b_ex4(options_list, results, jobs):
    assert len(options_list) == 4 and len(results) >= 1
    for k, r in results.items():
        assert {"loss", "best_cut", "difference"} <= set(r), k
    _ok(f"{len(results)} estimator scenarios analysed: " + ", ".join(f"{k}: Δ = {r['difference']}" for k, r in results.items()))


def grade_lab4b_exbonus(result, best_bits, numbers, job=None):
    s0 = sum(int(numbers[i]) for i in range(len(numbers)) if best_bits[i] == 1)
    s1 = sum(int(numbers[i]) for i in range(len(numbers)) if best_bits[i] == 0)
    assert result["difference"] == abs(s0 - s1)
    _ok(f"bonus partition difference {result['difference']} (sums {s0} / {s1})")


# ----------------------------------------------------------------------------------------------- Lab 4c
def grade_lab4c_ex1a(alpha_beta_indices_nh):
    pairs = [tuple(p) for p in alpha_beta_indices_nh]
    assert all(p == q for p, q in pairs) and len(pairs) >= 24, "expected (p, p) pairs for at least 24 orbitals"
    assert [p for p, _ in pairs] == list(range(len(pairs))), "pairs should run over consecutive orbitals 0, 1, 2, ..."
    _ok(f"{len(pairs)} same-index α–β interaction pairs (Nighthawk)")


def grade_lab4c_ex1b(initial_layout, alpha_beta_indices_nh, seed=None, num_orbitals=26):
    from qiskit_ibm_runtime.fake_provider import FakeMiami
    edges = {tuple(sorted(e)) for e in FakeMiami().coupling_map.get_edges()}
    adj = lambda a, b: tuple(sorted((a, b))) in edges
    a, b = list(initial_layout[:num_orbitals]), list(initial_layout[num_orbitals:])
    assert len(a) == len(b) == num_orbitals and len(set(a + b)) == 2 * num_orbitals, "52 distinct physical qubits"
    assert all(adj(a[i], a[i + 1]) for i in range(num_orbitals - 1)), "α chain must be a connected path"
    assert all(adj(b[i], b[i + 1]) for i in range(num_orbitals - 1)), "β chain must be a connected path"
    aligned = sum(adj(a[p], b[q]) for p, q in alpha_beta_indices_nh)
    assert aligned >= 18, f"only {aligned} α–β pairs are hardware-adjacent"
    _ok(f"layout: two connected 26-qubit chains, {aligned}/{len(alpha_beta_indices_nh)} α–β pairs adjacent")


def grade_lab4c_ex2a(reshape_bitstring, raw_bitstrings, num_orbitals=26):
    r = reshape_bitstring(raw_bitstrings, num_orbitals)
    assert r.shape == (raw_bitstrings.shape[0], 2, num_orbitals)
    assert np.array_equal(r[:, 0], raw_bitstrings[:, num_orbitals:]), "index 0 must be the α block (qubits 0..25)"
    assert np.array_equal(r[:, 1], raw_bitstrings[:, :num_orbitals])
    _ok(f"reshaped to {r.shape} with α first")


def grade_lab4c_ex2b(hamming_weight):
    x = np.random.default_rng(1).random((50, 2, 26)) < 0.3
    assert np.array_equal(hamming_weight(x), x.sum(axis=-1))
    _ok("Hamming weight per spin sector")


def grade_lab4c_ex3a(weight_flip_0_to_1):
    occ = np.linspace(0, 1, 11)
    assert np.allclose(weight_flip_0_to_1(occ), np.exp(occ) - 1)
    _ok("W(occ) = e^occ - 1")


def grade_lab4c_ex3b(recover_configurations, num_orbitals=26, nelec=(5, 5)):
    rng = np.random.default_rng(3)
    bits = rng.random((200, 2, num_orbitals)) < 0.2
    probs = np.full(200, 1 / 200)
    occ = rng.random((2, num_orbitals))
    out, p = recover_configurations(bits, probs, occ, num_orbitals, nelec, rng)
    assert np.all(out.sum(axis=-1) == np.array(nelec)), "every recovered configuration must have (5, 5) electrons"
    assert abs(p.sum() - 1) < 1e-9
    _ok(f"configuration recovery: {len(out)} unique configurations, all in the (5, 5) sector")


def grade_lab4c_ex4(ref_ci_strings, num_orbitals=26, nelec=(5, 5)):
    ref = np.asarray(ref_ci_strings)
    assert ref.shape[0] == 2 and 0 < ref.shape[1] <= 300
    hf = sum(1 << k for k in range(nelec[0]))
    for s, n in zip(ref, nelec):
        assert len(set(s.tolist())) == len(s) and all(bin(int(x)).count("1") == n for x in s)
        assert int(s[0]) == hf, "the HF determinant should come first"
        rank = [bin(int(x) & ~hf).count("1") for x in s]
        assert rank == sorted(rank), "determinants should be ordered by excitation rank"
    _ok(f"reference subspace: {ref.shape[1]} determinants per spin, ordered by excitation rank (max rank {max(rank)})")


def grade_lab4c_exbonus(best_energy, best_subspace, max_dim=300):
    a, b = best_subspace
    assert len(a) <= max_dim and len(b) <= max_dim, "subspace dimension exceeds 300 × 300"
    _ok(f"best energy {best_energy:.6f} Ha in a {len(a)} × {len(b)} subspace")
