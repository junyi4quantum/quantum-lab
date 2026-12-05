import numpy as np
import pytest
from qiskit.quantum_info import Statevector, DensityMatrix, random_density_matrix
from qlab import states, circuits


@pytest.mark.parametrize("label,vec", [("0", (0, 0, 1)), ("1", (0, 0, -1)), ("+", (1, 0, 0)),
                                       ("-", (-1, 0, 0)), ("r", (0, 1, 0)), ("l", (0, -1, 0))])
def test_bloch_vectors_of_cardinal_states(label, vec):
    assert np.allclose(states.bloch_vector(Statevector.from_label(label)), vec)


def test_bell_state_reduced_state_is_maximally_mixed():
    sv = Statevector(circuits.bell_pair("phi+"))
    red = states.partial_trace(sv.data, keep=[0], n=2)
    assert np.allclose(red, np.eye(2) / 2)
    assert states.von_neumann_entropy(red) == pytest.approx(1.0)


def test_partial_trace_matches_qiskit():
    rho = random_density_matrix(8, seed=7)
    from qiskit.quantum_info import partial_trace
    ours = states.partial_trace(rho.data, keep=[0, 2], n=3)
    theirs = partial_trace(rho, [1]).data
    assert np.allclose(ours, theirs)


def test_linear_inversion_recovers_state_from_exact_expectations():
    rho = random_density_matrix(4, seed=3)
    exps = {}
    import itertools
    for lab in ("".join(t) for t in itertools.product("IXYZ", repeat=2)):
        if lab != "II":
            exps[lab] = float(np.real(np.trace(rho.data @ states.pauli_matrix(lab))))
    assert np.allclose(states.linear_inversion(exps, 2), rho.data)


def test_projection_gives_physical_state():
    bad = np.diag([0.7, 0.4, -0.1]).astype(complex)
    phys = states.project_to_physical(bad)
    assert np.all(np.linalg.eigvalsh(phys) >= -1e-12)
    assert np.trace(phys).real == pytest.approx(1.0)


def test_expectation_from_counts():
    counts = {"00": 50, "11": 50}
    assert states.expectation_from_counts(counts, [0, 1]) == pytest.approx(1.0)
    assert states.expectation_from_counts(counts, [0]) == pytest.approx(0.0)
