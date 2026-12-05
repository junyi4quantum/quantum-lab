import numpy as np
import pytest
from qiskit.quantum_info import Statevector, Operator
from qiskit.circuit.library import QFTGate
from qiskit_aer import AerSimulator
from qiskit import transpile
from qlab import circuits

SIM = AerSimulator(seed_simulator=11)


def run(qc, shots=2000):
    return SIM.run(transpile(qc, SIM), shots=shots).result().get_counts()


@pytest.mark.parametrize("n", [2, 3, 5])
@pytest.mark.parametrize("linear", [True, False])
def test_ghz(n, linear):
    p = Statevector(circuits.ghz(n, linear)).probabilities_dict()
    assert p == pytest.approx({"0" * n: 0.5, "1" * n: 0.5})


@pytest.mark.parametrize("n", [1, 2, 3, 4])
def test_qft_matches_library(n):
    assert Operator(circuits.qft(n)).equiv(Operator(QFTGate(n)))


def test_grover_finds_marked():
    counts = run(circuits.grover(4, ["1011"]))
    assert max(counts, key=counts.get) == "1011"


@pytest.mark.parametrize("secret", ["1", "101", "110011"])
def test_bernstein_vazirani(secret):
    assert run(circuits.bernstein_vazirani(secret), 200) == {secret: 200}


def test_chsh_reaches_tsirelson_bound():
    counts = [run(c, 20000) for c in circuits.chsh_circuits(np.pi / 4)]
    assert circuits.chsh_value(counts) == pytest.approx(2 * np.sqrt(2), abs=0.06)
