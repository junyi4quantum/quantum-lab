"""Tests for the local QGSS grader replacements in qgss-2026/self_check.py (Qiskit + Aer only)."""
import sys
from pathlib import Path

import numpy as np
import pytest

pytest.importorskip("qiskit_aer")
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "qgss-2026"))
import self_check as sc  # noqa: E402
from qiskit import QuantumCircuit  # noqa: E402


def ghz(n):
    qc = QuantumCircuit(n); qc.h(0)
    for i in range(n - 1):
        qc.cx(i, i + 1)
    return qc


def test_ghz_fidelity_and_stabilizers():
    assert sc._ghz_fidelity(ghz(5)) == pytest.approx(1.0)
    sc._ghz_stabilizer_check(ghz(40))            # stabilizer path, no 2^40 vectors
    bad = ghz(5); bad.z(2)                       # (|0…0⟩ − |1…1⟩)/√2: X…X stabilizer has eigenvalue −1
    with pytest.raises(AssertionError):
        sc._ghz_stabilizer_check(bad)


def test_same_unitary_ignores_global_phase_and_catches_differences():
    a = QuantumCircuit(2); a.h(0); a.cx(0, 1)
    b = a.copy(); b.global_phase = 0.7
    assert sc._same_unitary(a, b)
    c = a.copy(); c.s(1)
    assert not sc._same_unitary(a, c)


def test_same_unitary_large_register_path():
    a = ghz(12); b = ghz(12); b.global_phase = 1.1
    assert sc._same_unitary(a, b)
    c = ghz(12); c.x(3)
    assert not sc._same_unitary(a, c)


@pytest.mark.parametrize("n, q", [(3, 2), (10, 4), (160, 11), (1600, 34)])
def test_min_pce_qubits(n, q):
    # pauli correlation encoding: 3 · C(q, 2) two-body correlators must cover n nodes
    assert sc._min_pce_qubits(n) == q
    assert 3 * q * (q - 1) // 2 >= n > 3 * (q - 1) * (q - 2) // 2


def test_lab1_ex1_grader():
    qc = QuantumCircuit(2); qc.h(0); qc.x(1); qc.cx(0, 1)
    sc.grade_lab1_ex1(qc)
    with pytest.raises(AssertionError):
        sc.grade_lab1_ex1(ghz(2))
