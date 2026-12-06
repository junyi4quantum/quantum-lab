"""Backend access for the QGSS 2025 notebooks.

`get_service(RUN_ON_HARDWARE)` returns the real `QiskitRuntimeService` when the flag is on (it uses the account saved
under the name "qgss-2025", or the default saved account), and otherwise a small local stand-in that hands out the
fake versions of the backends the labs ask for (ibm_brisbane, ibm_sherbrooke, ibm_torino: same coupling maps and
calibration snapshots, noisy Aer simulation). Primitives run in Qiskit Runtime local mode on these fakes; Runtime
error-mitigation options (DD, twirling, TREX, ZNE) are ignored there and Runtime prints a warning saying so.
"""
from __future__ import annotations

import qiskit_ibm_runtime.fake_provider as _fp

FAKES = {"ibm_brisbane": "FakeBrisbane", "ibm_sherbrooke": "FakeSherbrooke", "ibm_torino": "FakeTorino"}


class LocalService:
    """The subset of QiskitRuntimeService the labs use, backed by fake backends."""

    def backend(self, name="ibm_torino"):
        return getattr(_fp, FAKES[name])()

    def backends(self, **_):
        return [self.backend(n) for n in FAKES]

    def least_busy(self, **_):
        return self.backend("ibm_torino")

    def job(self, job_id):
        raise RuntimeError("RUN_ON_HARDWARE = False: there is no IBM job to retrieve")

    def __repr__(self):
        return "LocalService(fake backends: " + ", ".join(FAKES) + ")"


def get_service(run_on_hardware: bool):
    if not run_on_hardware:
        svc = LocalService()
        print(f"RUN_ON_HARDWARE = False -> {svc!r}")
        return svc
    from qiskit_ibm_runtime import QiskitRuntimeService
    try:
        svc = QiskitRuntimeService(name="qgss-2025")
    except Exception:
        svc = QiskitRuntimeService()
    print("RUN_ON_HARDWARE = True -> IBM Quantum account loaded (key not printed)")
    return svc


# ---------------------------------------------------------------------------------------------------------------
# Graphviz-free gate map. Qiskit 2.1's plot_gate_map needs the Graphviz program for 133-qubit Heron devices; the
# notebooks call plot_gate_map first and fall back to this matplotlib version when Graphviz is not installed.
def heavy_hex_coordinates(backend):
    """[row, col] for each qubit of an IBM heavy-hex device, derived from the coupling map alone.

    IBM numbering runs along rows (|a - b| = 1 within a row); every other edge is a vertical link.
    """
    from collections import deque
    n = backend.num_qubits
    adj = {q: set() for q in range(n)}
    for a, b in backend.coupling_map.get_edges():
        adj[a].add(b); adj[b].add(a)
    pos = {0: (0, 0)}; todo = deque([0])
    while todo:
        a = todo.popleft(); ra, ca = pos[a]
        for b in sorted(adj[a]):
            if b not in pos:
                pos[b] = (ra, ca + (b - a)) if abs(a - b) == 1 else (ra + (1 if b > a else -1), ca)
                todo.append(b)
    r0 = min(r for r, _ in pos.values()); c0 = min(c for _, c in pos.values())
    return [[pos[q][0] - r0, pos[q][1] - c0] for q in range(n)]


def draw_gate_map(backend, qubit_color=None, line_color=None, qubit_size=50, font_size=25, figsize=(14, 14), **_):
    """Matplotlib drawing with plot_gate_map's colour arguments (one colour per qubit / per directed edge)."""
    import matplotlib.pyplot as plt
    co = heavy_hex_coordinates(backend)
    edges = backend.coupling_map.get_edges()
    qubit_color = qubit_color or ["#648fff"] * backend.num_qubits
    line_color = line_color or ["#888888"] * len(edges)
    fig, ax = plt.subplots(figsize=figsize)
    for (a, b), col in zip(edges, line_color):
        ax.plot([co[a][1], co[b][1]], [-co[a][0], -co[b][0]], color=col, lw=4, zorder=1, solid_capstyle="round")
    s = (qubit_size / 50) * 900
    for q, (r, c) in enumerate(co):
        ax.scatter(c, -r, s=s, color=qubit_color[q], zorder=2, edgecolors="none")
        ax.text(c, -r, str(q), ha="center", va="center", fontsize=font_size * 0.45, color="white", zorder=3)
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_title(f"{backend.name} ({backend.num_qubits} qubits) - drawn without Graphviz", fontsize=12)
    return fig
