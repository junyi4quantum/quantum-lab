"""State, measurement-count and tomography helpers (pure NumPy)."""
from __future__ import annotations

import itertools
import numpy as np

I2 = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.array([[1, 0], [0, -1]], dtype=complex)
PAULI = {"I": I2, "X": X, "Y": Y, "Z": Z}


def pauli_matrix(label: str) -> np.ndarray:
    """Matrix of a Pauli string, Qiskit ordering (rightmost char = qubit 0)."""
    m = np.array([[1]], dtype=complex)
    for ch in label:
        m = np.kron(m, PAULI[ch])
    return m


def to_density(state) -> np.ndarray:
    s = np.asarray(getattr(state, "data", state), dtype=complex)
    return np.outer(s, s.conj()) if s.ndim == 1 else s


def bloch_vector(state) -> np.ndarray:
    """Bloch vector (x, y, z) of a single-qubit state or density matrix."""
    rho = to_density(state)
    return np.real([np.trace(rho @ P) for P in (X, Y, Z)])


def fidelity(a, b) -> float:
    """Uhlmann fidelity between two states (vectors or density matrices)."""
    from scipy.linalg import sqrtm
    ra, rb = to_density(a), to_density(b)
    s = sqrtm(ra)
    return float(np.real(np.trace(sqrtm(s @ rb @ s))) ** 2)


def purity(rho) -> float:
    rho = to_density(rho)
    return float(np.real(np.trace(rho @ rho)))


def von_neumann_entropy(rho, base: float = 2) -> float:
    ev = np.linalg.eigvalsh(to_density(rho))
    ev = ev[ev > 1e-12]
    return float(-(ev * np.log(ev)).sum() / np.log(base))


def partial_trace(rho, keep: list[int], n: int) -> np.ndarray:
    """Partial trace keeping qubits `keep` (Qiskit little-endian indexing)."""
    rho = to_density(rho).reshape([2] * (2 * n))
    # axis k (0..n-1) corresponds to qubit n-1-k
    keep_axes = sorted(n - 1 - q for q in keep)
    trace_axes = [a for a in range(n) if a not in keep_axes]
    letters = "abcdefghijklmnopqrstuvwxyz"
    row = list(letters[:n]); col = list(letters[n:2 * n])
    for a in trace_axes:
        col[a] = row[a]
    out = "".join(row[a] for a in keep_axes) + "".join(col[a] for a in keep_axes)
    res = np.einsum("".join(row) + "".join(col) + "->" + out, rho)
    d = 2 ** len(keep)
    return res.reshape(d, d)


def counts_to_probs(counts: dict, n: int | None = None) -> dict:
    tot = sum(counts.values())
    return {k.replace(" ", ""): v / tot for k, v in counts.items()}


def expectation_from_counts(counts: dict, qubits: list[int] | None = None) -> float:
    """<Z...Z> on `qubits` (little-endian positions) estimated from counts."""
    tot = sum(counts.values()); acc = 0.0
    for bits, c in counts.items():
        b = bits.replace(" ", "")
        qs = qubits if qubits is not None else range(len(b))
        parity = sum(int(b[-1 - q]) for q in qs) % 2
        acc += (-1) ** parity * c
    return acc / tot


def hellinger_fidelity(p: dict, q: dict) -> float:
    pn, qn = counts_to_probs(p), counts_to_probs(q)
    keys = set(pn) | set(qn)
    return float(sum(np.sqrt(pn.get(k, 0) * qn.get(k, 0)) for k in keys) ** 2)


def total_variation(p: dict, q: dict) -> float:
    pn, qn = counts_to_probs(p), counts_to_probs(q)
    return 0.5 * sum(abs(pn.get(k, 0) - qn.get(k, 0)) for k in set(pn) | set(qn))


def tomography_bases(n: int):
    """All 3^n measurement settings, e.g. ('X','Z') means qubit1 in X, qubit0 in Z (string order)."""
    return ["".join(t) for t in itertools.product("XYZ", repeat=n)]


def linear_inversion(expectations: dict, n: int) -> np.ndarray:
    """rho = 1/2^n sum_P <P> P   from a dict {pauli_label: expectation} (missing -> 0)."""
    rho = np.zeros((2 ** n, 2 ** n), dtype=complex)
    for lab in ("".join(t) for t in itertools.product("IXYZ", repeat=n)):
        val = 1.0 if set(lab) == {"I"} else expectations.get(lab, 0.0)
        rho += val * pauli_matrix(lab)
    return rho / 2 ** n


def project_to_physical(rho: np.ndarray) -> np.ndarray:
    """Closest physical density matrix (Smolin-Gambetta-Smith 2012 eigenvalue projection)."""
    rho = (rho + rho.conj().T) / 2
    w, v = np.linalg.eigh(rho)
    idx = np.argsort(w)[::-1]; w = w[idx]; v = v[:, idx]
    lam = np.zeros_like(w); acc = 0.0; d = len(w)
    for i in range(d - 1, -1, -1):
        if w[i] + acc / (i + 1) >= 0:
            lam[: i + 1] = w[: i + 1] + acc / (i + 1)
            break
        acc += w[i]
    return (v * lam) @ v.conj().T


def expectations_from_setting(counts: dict, setting: str) -> dict:
    """Every Pauli expectation obtainable from one tomography setting (replace subsets by I)."""
    n = len(setting); out = {}
    for mask in itertools.product([0, 1], repeat=n):
        if not any(mask):
            continue
        lab = "".join(s if m else "I" for s, m in zip(setting, mask))
        qs = [n - 1 - i for i, m in enumerate(mask) if m]
        out[lab] = expectation_from_counts(counts, qs)
    return out
