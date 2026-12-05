"""Reusable Qiskit circuit builders shared between notebooks and tests."""
from __future__ import annotations

import numpy as np
from qiskit import QuantumCircuit


def bell_pair(kind: str = "phi+") -> QuantumCircuit:
    qc = QuantumCircuit(2, name=kind)
    if kind in ("psi+", "psi-"):
        qc.x(1)
    if kind in ("phi-", "psi-"):
        qc.x(0)
    qc.h(0); qc.cx(0, 1)
    return qc


def ghz(n: int, linear: bool = True) -> QuantumCircuit:
    """GHZ state; `linear=False` uses a log-depth fan-out tree."""
    qc = QuantumCircuit(n, name=f"GHZ{n}")
    qc.h(0)
    if linear:
        for i in range(n - 1):
            qc.cx(i, i + 1)
    else:
        have = [0]
        while len(have) < n:
            new = []
            for q in have:
                t = len(have) + len(new)
                if t < n:
                    qc.cx(q, t); new.append(t)
            have += new
    return qc


def qft(n: int, swaps: bool = True, inverse: bool = False) -> QuantumCircuit:
    qc = QuantumCircuit(n, name="QFT" if not inverse else "IQFT")
    for j in reversed(range(n)):
        qc.h(j)
        for k in reversed(range(j)):
            qc.cp(np.pi / 2 ** (j - k), k, j)
    if swaps:
        for i in range(n // 2):
            qc.swap(i, n - 1 - i)
    return qc.inverse() if inverse else qc


def phase_oracle(n: int, marked: list[str]) -> QuantumCircuit:
    """Flip the phase of each marked bitstring (string order: q_{n-1}...q_0)."""
    qc = QuantumCircuit(n, name="Oracle")
    for m in marked:
        zeros = [n - 1 - i for i, b in enumerate(m) if b == "0"]
        if zeros:
            qc.x(zeros)
        qc.h(n - 1); qc.mcx(list(range(n - 1)), n - 1); qc.h(n - 1)
        if zeros:
            qc.x(zeros)
    return qc


def diffuser(n: int) -> QuantumCircuit:
    qc = QuantumCircuit(n, name="Diffuser")
    qc.h(range(n)); qc.x(range(n))
    qc.h(n - 1); qc.mcx(list(range(n - 1)), n - 1); qc.h(n - 1)
    qc.x(range(n)); qc.h(range(n))
    return qc


def grover(n: int, marked: list[str], iterations: int | None = None, measure: bool = True) -> QuantumCircuit:
    N = 2 ** n
    k = iterations if iterations is not None else int(np.floor(np.pi / 4 * np.sqrt(N / len(marked))))
    qc = QuantumCircuit(n)
    qc.h(range(n))
    oracle, diff = phase_oracle(n, marked), diffuser(n)
    for _ in range(k):
        qc.compose(oracle, inplace=True); qc.compose(diff, inplace=True)
    if measure:
        qc.measure_all()
    return qc


def bernstein_vazirani(secret: str) -> QuantumCircuit:
    n = len(secret)
    qc = QuantumCircuit(n + 1, n)
    qc.x(n); qc.h(range(n + 1))
    for i, b in enumerate(reversed(secret)):
        if b == "1":
            qc.cx(i, n)
    qc.h(range(n)); qc.measure(range(n), range(n))
    return qc


def chsh_circuits(theta: float) -> list[QuantumCircuit]:
    """Four CHSH settings for Bell state |Phi+> with Bob's basis rotated by theta.
    Order: (A0,B0), (A0,B1), (A1,B0), (A1,B1) with A0=Z, A1=X, B0=R(theta), B1=R(theta+pi/2)."""
    out = []
    for a in (0.0, np.pi / 2):
        for b in (theta, theta + np.pi / 2):
            qc = bell_pair("phi+")
            qc.ry(-a, 0); qc.ry(-b, 1)
            qc.measure_all()
            out.append(qc)
    return out


def chsh_value(counts_list) -> float:
    from .states import expectation_from_counts as E
    e = [E(c, [0, 1]) for c in counts_list]
    return e[0] - e[1] + e[2] + e[3]
