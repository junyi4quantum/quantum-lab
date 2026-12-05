"""Error-mitigation helpers: tensored readout correction and zero-noise extrapolation."""
from __future__ import annotations

from functools import reduce
import numpy as np
from qiskit import QuantumCircuit


def assignment_matrix_1q(p0_given0: float, p1_given1: float) -> np.ndarray:
    """A[i, j] = P(measure i | prepared j)."""
    return np.array([[p0_given0, 1 - p1_given1], [1 - p0_given0, p1_given1]])


def tensored_matrix(mats: list[np.ndarray]) -> np.ndarray:
    """Full assignment matrix from per-qubit matrices given in order [q0, q1, ...]."""
    return reduce(np.kron, list(reversed(mats)))


def counts_vector(counts: dict, n: int) -> np.ndarray:
    v = np.zeros(2 ** n)
    for k, c in counts.items():
        v[int(k.replace(" ", ""), 2)] += c
    return v / v.sum()


def mitigate_readout(counts: dict, A: np.ndarray, n: int, method: str = "lstsq") -> dict:
    """Invert the assignment matrix; 'lstsq' = constrained least squares on the simplex."""
    p = counts_vector(counts, n)
    if method == "inverse":
        q = np.linalg.solve(A, p)
    else:
        from scipy.optimize import minimize
        q0 = np.clip(np.linalg.solve(A, p), 0, None); q0 /= q0.sum()
        cons = ({"type": "eq", "fun": lambda x: x.sum() - 1},)
        res = minimize(lambda x: np.sum((A @ x - p) ** 2), q0, bounds=[(0, 1)] * len(p),
                       constraints=cons, method="SLSQP")
        q = res.x
    return {format(i, f"0{n}b"): float(v) for i, v in enumerate(q) if abs(v) > 1e-12}


def project_to_simplex(q: np.ndarray) -> np.ndarray:
    """Closest probability vector in the 2-norm (Smolin, Gambetta & Smith 2012 procedure)."""
    order = np.argsort(q)[::-1]; w = q[order].astype(float); out = np.zeros_like(w); acc = 0.0
    for i in range(len(w) - 1, -1, -1):
        if w[i] + acc / (i + 1) >= 0:
            out[: i + 1] = w[: i + 1] + acc / (i + 1)
            break
        acc += w[i]
    res = np.empty_like(out); res[order] = out
    return res


def mitigate_tensored(counts: dict, mats: list[np.ndarray], n: int, project: bool = True) -> dict:
    """Readout correction with per-qubit 2x2 matrices [q0, q1, ...] in O(n 2^n): apply A_q^{-1} along each axis."""
    t = counts_vector(counts, n).reshape([2] * n)             # axis k <-> qubit n-1-k (big-endian reshape)
    for q, A in enumerate(mats[:n]):
        t = np.moveaxis(np.tensordot(np.linalg.inv(A), t, axes=([1], [n - 1 - q])), 0, n - 1 - q)
    q = t.reshape(-1)
    if project:
        q = project_to_simplex(q)
    return {format(i, f"0{n}b"): float(v) for i, v in enumerate(q) if abs(v) > 1e-12}


def fold_gates(qc: QuantumCircuit, scale: int) -> QuantumCircuit:
    """Global unitary folding U -> U (U^dag U)^k with scale = 2k+1 (measurements stripped & re-added)."""
    if scale < 1 or scale % 2 == 0:
        raise ValueError("scale must be an odd positive integer")
    base = qc.remove_final_measurements(inplace=False)
    out = base.copy()
    for _ in range((scale - 1) // 2):
        out.barrier(); out.compose(base.inverse(), inplace=True)
        out.barrier(); out.compose(base, inplace=True)
    out.measure_all()
    return out


def richardson_extrapolate(scales, values) -> float:
    """Zero-noise value of the unique polynomial through all (scale, value) points."""
    scales = np.asarray(scales, float); values = np.asarray(values, float)
    coeffs = np.polyfit(scales, values, len(scales) - 1)
    return float(np.polyval(coeffs, 0.0))


def linear_extrapolate(scales, values) -> float:
    c = np.polyfit(np.asarray(scales, float), np.asarray(values, float), 1)
    return float(np.polyval(c, 0.0))


def exponential_extrapolate(scales, values, asymptote: float = 0.0) -> float:
    """Fit v = a*exp(-b*s) + asymptote and return a + asymptote."""
    s = np.asarray(scales, float); v = np.asarray(values, float) - asymptote
    sign = np.sign(v.mean()) or 1
    b, loga = np.polyfit(s, np.log(np.abs(v) + 1e-12), 1)
    return float(sign * np.exp(loga) + asymptote)
