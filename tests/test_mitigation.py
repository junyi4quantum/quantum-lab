import numpy as np
import pytest
from qiskit import QuantumCircuit
from qiskit.quantum_info import Operator
from qlab import mitigation as m


def test_readout_inversion_recovers_ideal_distribution():
    A = m.tensored_matrix([m.assignment_matrix_1q(0.97, 0.92), m.assignment_matrix_1q(0.95, 0.90)])
    ideal = np.array([0.5, 0, 0, 0.5])
    noisy = A @ ideal
    counts = {format(i, "02b"): int(round(1e6 * p)) for i, p in enumerate(noisy)}
    fixed = m.mitigate_readout(counts, A, 2)
    assert fixed.get("00", 0) == pytest.approx(0.5, abs=1e-3)
    assert fixed.get("11", 0) == pytest.approx(0.5, abs=1e-3)


@pytest.mark.parametrize("scale", [1, 3, 5])
def test_folding_preserves_unitary(scale):
    qc = QuantumCircuit(2); qc.h(0); qc.cx(0, 1); qc.rz(0.3, 1)
    folded = m.fold_gates(qc, scale).remove_final_measurements(inplace=False)
    assert Operator(folded).equiv(Operator(qc))
    assert folded.count_ops()["cx"] == scale


def test_extrapolators_exact_on_polynomials():
    s = [1, 3, 5]
    assert m.richardson_extrapolate(s, [1 - 0.1 * x + 0.01 * x * x for x in s]) == pytest.approx(1.0)
    assert m.linear_extrapolate(s, [0.9 - 0.05 * x for x in s]) == pytest.approx(0.9)


def test_tensored_fast_path_matches_full_inversion():
    rng = np.random.default_rng(4)
    mats = [m.assignment_matrix_1q(0.97 - 0.01 * q, 0.93 + 0.005 * q) for q in range(5)]
    A = m.tensored_matrix(mats)
    ideal = rng.dirichlet(np.ones(32))
    counts = {format(i, "05b"): int(round(1e7 * p)) for i, p in enumerate(A @ ideal)}
    fast = m.mitigate_tensored(counts, mats, 5, project=False)
    slow = m.mitigate_readout(counts, A, 5, method="inverse")
    for k in set(fast) | set(slow):
        assert fast.get(k, 0) == pytest.approx(slow.get(k, 0), abs=1e-6)


def test_simplex_projection():
    q = m.project_to_simplex(np.array([0.7, 0.4, -0.1]))
    assert q.min() >= 0 and q.sum() == pytest.approx(1.0)
