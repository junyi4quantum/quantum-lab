"""Support code for running QGSS 2026 Lab 3 without a live IBM Quantum session.

Lab 3 needs two things that only exist on hardware:

* ``NoiseLearnerV3`` results (per-layer Pauli-Lindblad noise models), and
* ``Executor`` results for the boxed / mitigated programs.

This module provides

1. ``save_noise_result`` / ``load_noise_result`` and ``save_executor_result`` /
   ``load_executor_result``, so results fetched once from hardware are stored in
   ``qgss-2026/hardware/`` and the notebook re-runs without an account, and
2. a calibration-derived stand-in used when no stored hardware result exists:
   ``pauli_noise_simulator(backend)`` is an Aer simulator whose only noise is
   a two-qubit depolarizing channel on every CZ (strength from the backend's CZ error)
   and a symmetric readout flip (from the backend's measurement error), and
   ``calibration_noise_result(layers, circuit, backend)`` returns a genuine
   ``NoiseLearnerV3Results`` object holding the Pauli-Lindblad model of *that same*
   noise. The "learned" model is therefore exact, which makes the stand-in useful for
   checking that PNA / PEC / SLC remove the bias they are supposed to remove. Real
   learned models differ (crosstalk, non-uniform Pauli rates, drift).

Conversions used
----------------
* Two-qubit depolarizing channel with parameter ``lam`` (rho -> (1-lam) rho + lam I/4):
  every non-identity Pauli fidelity is ``1 - lam``. With equal Lindblad rates ``r`` on all
  15 generators, each non-identity Pauli anticommutes with 8 generators, so
  ``1 - lam = exp(-16 r)``  ->  ``r = -ln(1 - lam) / 16``.
* Average gate infidelity ``e`` of that channel: ``e = 3 lam / 4``  ->  ``lam = 4 e / 3``.
* Readout flip probability ``p`` as an X generator: ``p = (1 - exp(-2 r)) / 2``
  ->  ``r = -ln(1 - 2 p) / 2``.
"""

from __future__ import annotations

import json
from itertools import product
from pathlib import Path

import numpy as np
from qiskit.quantum_info import QubitSparsePauliList
from qiskit_aer import AerSimulator
from qiskit_aer.noise import NoiseModel, ReadoutError, depolarizing_error
from qiskit_ibm_runtime.results.noise_learner_v3 import NoiseLearnerV3Result, NoiseLearnerV3Results

HARDWARE_DIR = Path(__file__).resolve().parent.parent / "hardware"


# ----------------------------------------------------------------------------- calibration
def cz_depolarizing_parameter(backend, a: int, b: int) -> float:
    """Depolarizing parameter of the CZ on (a, b) implied by the backend's reported error."""
    cz = backend.target["cz"]
    for pair in ((a, b), (b, a)):
        props = cz.get(pair)
        if props is not None and props.error is not None:
            return min(4.0 * props.error / 3.0, 0.5)
    return 0.0


def readout_flip_probability(backend, q: int) -> float:
    props = backend.target["measure"].get((q,))
    return float(props.error) if props is not None and props.error is not None else 0.0


def pauli_noise_simulator(backend) -> AerSimulator:
    """Aer simulator with CZ depolarizing + readout noise taken from ``backend`` (Pauli channels only)."""
    nm = NoiseModel(basis_gates=["cz", "rz", "sx", "x", "id"])
    for (a, b) in backend.target["cz"]:
        lam = cz_depolarizing_parameter(backend, a, b)
        if lam > 0:
            nm.add_quantum_error(depolarizing_error(lam, 2), "cz", [a, b])
    for q in range(backend.num_qubits):
        p = readout_flip_probability(backend, q)
        if p > 0:
            nm.add_readout_error(ReadoutError([[1 - p, p], [p, 1 - p]]), [q])
    # "automatic" picks the stabilizer method for Clifford templates and statevector otherwise;
    # Aer drops idle qubits, so only the qubits the circuit touches are simulated.
    return AerSimulator(noise_model=nm)


def _layer_result(instruction, circuit, backend) -> NoiseLearnerV3Result:
    """Exact Pauli-Lindblad model of one box under ``pauli_noise_simulator(backend)``."""
    physical = sorted(circuit.find_bit(q).index for q in instruction.qubits)
    local = {p: i for i, p in enumerate(physical)}
    n = len(physical)
    body = instruction.operation.body
    ops = [
        (inst.operation.name, [circuit.find_bit(instruction.qubits[body.find_bit(q).index]).index for q in inst.qubits])
        for inst in body.data
    ]
    generators, rates = [], []
    if any(name == "measure" for name, _ in ops):
        for p in physical:
            flip = readout_flip_probability(backend, p)
            generators.append(QubitSparsePauliList.from_sparse_list([("X", [local[p]])], n))
            rates.append(-0.5 * np.log(1 - 2 * flip))
    cz_pairs = {tuple(sorted(q)): q for name, q in ops if name == "cz"}
    if cz_pairs:
        # Same generator set NoiseLearnerV3 fits for a gate layer (sparse 2-local model): X, Y, Z on every qubit of the
        # box and all 9 two-qubit Paulis on every coupled pair inside the box. Only terms produced by a CZ's
        # depolarizing channel get a nonzero rate; the others (idle qubits, uncoupled-in-this-layer pairs) are 0.
        rate = {pair: -np.log(1 - cz_depolarizing_parameter(backend, *pair)) / 16 for pair in cz_pairs}
        on_cz = {q: rate[pair] for pair in cz_pairs for q in pair}
        for q in physical:
            for pauli in "XYZ":
                generators.append(QubitSparsePauliList.from_sparse_list([(pauli, [local[q]])], n))
                rates.append(on_cz.get(q, 0.0))
        box_set = set(physical)
        edges = sorted({tuple(sorted(e)) for e in backend.coupling_map.get_edges() if set(e) <= box_set})
        for a, b in edges:
            for pa, pb in product("XYZ", repeat=2):
                generators.append(QubitSparsePauliList.from_sparse_list([(pa + pb, [local[a], local[b]])], n))
                rates.append(rate.get((a, b), 0.0))
    if not generators:  # a box without CZs or measurements: noiseless in this model
        generators, rates = [QubitSparsePauliList.from_sparse_list([("Z", [0])], n)], [0.0]
    return NoiseLearnerV3Result.from_generators(
        generators, rates, metadata={"source": f"calibration stand-in ({backend.name})"}
    )


def calibration_noise_result(unique_layers, circuit, backend) -> NoiseLearnerV3Results:
    """Stand-in for ``NoiseLearnerV3(backend).run(unique_layers).result()``.

    ``circuit`` is the boxed circuit the layers were taken from (used to resolve qubit indices).
    """
    return NoiseLearnerV3Results([_layer_result(inst, circuit, backend) for inst in unique_layers])


# ----------------------------------------------------------------------------- persistence
def save_noise_result(path, result: NoiseLearnerV3Results, **meta) -> None:
    payload = {"meta": meta, "data": []}
    for datum in result:
        payload["data"].append(
            {
                "num_qubits": datum._generators[0].num_qubits,
                "generators": [[[p, list(map(int, q))] for p, q in g.to_sparse_list()] for g in datum._generators],
                "rates": [float(r) for r in datum._rates],
                "rates_std": [float(r) for r in datum._rates_std],
            }
        )
    Path(path).write_text(json.dumps(payload))


def load_noise_result(path) -> tuple[NoiseLearnerV3Results, dict]:
    payload = json.loads(Path(path).read_text())
    data = []
    for d in payload["data"]:
        gens = [QubitSparsePauliList.from_sparse_list([(p, q) for p, q in g], d["num_qubits"]) for g in d["generators"]]
        data.append(NoiseLearnerV3Result.from_generators(gens, d["rates"], d["rates_std"]))
    return NoiseLearnerV3Results(data), payload.get("meta", {})


def save_executor_result(path, result, **meta) -> None:
    arrays = {}
    for i, item in enumerate(result):
        for key in item.keys():
            arrays[f"{i}::{key}"] = np.asarray(item[key])
    np.savez_compressed(path, __meta__=json.dumps(meta), **arrays)


def load_executor_result(path) -> tuple[list[dict], dict]:
    with np.load(path, allow_pickle=False) as f:
        meta = json.loads(str(f["__meta__"]))
        items: dict[int, dict] = {}
        for name in f.files:
            if name == "__meta__":
                continue
            i, key = name.split("::", 1)
            items.setdefault(int(i), {})[key] = f[name]
    return [items[i] for i in sorted(items)], meta


def stored(name: str) -> Path | None:
    """Path of a stored hardware result in ``qgss-2026/hardware`` (or None)."""
    for suffix in (".json", ".npz"):
        p = HARDWARE_DIR / f"{name}{suffix}"
        if p.exists():
            return p
    return None


# ----------------------------------------------------------------------------- process pools
def process_pools_available() -> bool:
    """False in sandboxes where multiprocessing cannot create its pipes (process pools then fail)."""
    import multiprocessing as mp
    try:
        r, w = mp.Pipe(duplex=False)
        r.close(); w.close()
        return True
    except OSError:
        return False


class _AsyncResult:
    """The subset of ``multiprocessing.pool.AsyncResult`` used by the add-ons."""

    def __init__(self, future):
        self._future = future

    def ready(self):
        return self._future.done()

    def get(self, timeout=None):
        return self._future.result(timeout)

    def wait(self, timeout=None):
        import concurrent.futures
        concurrent.futures.wait([self._future], timeout)

    def successful(self):
        return self._future.done() and self._future.exception() is None


class _ThreadExecutorPool:
    """``multiprocessing.Pool`` look-alike on a ``ThreadPoolExecutor`` (no pipes, no child processes).

    ``multiprocessing.pool.ThreadPool`` is not enough: it still creates a pipe-backed queue internally.
    """

    def __init__(self, processes=None, initializer=None, initargs=(), *args, **kwargs):
        import os
        from concurrent.futures import ThreadPoolExecutor
        self._executor = ThreadPoolExecutor(
            max_workers=processes or os.cpu_count(), initializer=initializer, initargs=tuple(initargs)
        )

    def apply_async(self, func, args=(), kwds=None, callback=None, error_callback=None):
        future = self._executor.submit(func, *args, **(kwds or {}))

        def _done(f):
            exc = f.exception()
            if exc is None:
                if callback is not None:
                    callback(f.result())
            elif error_callback is not None:
                error_callback(exc)

        future.add_done_callback(_done)
        return _AsyncResult(future)

    def close(self):
        pass

    def join(self):
        self._executor.shutdown(wait=True)

    def terminate(self):
        self._executor.shutdown(wait=False, cancel_futures=True)

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.terminate()


class _ThreadPoolMultiprocessing:
    """Stand-in for the ``multiprocessing`` module whose ``Pool`` runs on threads (same API, one process)."""

    def __getattr__(self, name):
        import multiprocessing
        return getattr(multiprocessing, name)

    Pool = _ThreadExecutorPool

    def get_context(self, method=None):
        return self


def use_threads_if_no_process_pools() -> bool:
    """Let qiskit-addon-pna / -slc run where process pools are unavailable. No-op on a normal machine."""
    if process_pools_available():
        return False
    import importlib
    for name in ("qiskit_addon_pna.pna", "qiskit_addon_slc.bounds.commutator_bounds"):
        importlib.import_module(name).mp = _ThreadPoolMultiprocessing()
    return True
