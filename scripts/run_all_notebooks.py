"""Execute every notebook in place (or one module) and report failures.

    python scripts/run_all_notebooks.py                 # everything
    python scripts/run_all_notebooks.py --module 04-qml # one module
"""
from __future__ import annotations

import argparse
import sys
import time
from pathlib import Path

import nbformat
from nbclient import NotebookClient

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--module", default=None)
    ap.add_argument("--timeout", type=int, default=1800)
    ap.add_argument("--dry", action="store_true", help="execute without writing outputs back")
    a = ap.parse_args()
    base = ROOT / "notebooks"
    nbs = sorted((base / a.module).glob("*.ipynb") if a.module else base.rglob("*.ipynb"))
    failed = []
    for nb_path in nbs:
        t0 = time.time()
        nb = nbformat.read(nb_path, as_version=4)
        try:
            NotebookClient(nb, timeout=a.timeout, kernel_name="python3",
                           resources={"metadata": {"path": str(nb_path.parent)}}).execute()
            if not a.dry:
                nbformat.write(nb, nb_path)
            print(f"[ok]   {nb_path.relative_to(ROOT)}  ({time.time() - t0:.0f}s)")
        except Exception as exc:  # noqa: BLE001
            failed.append(nb_path)
            print(f"[FAIL] {nb_path.relative_to(ROOT)}: {str(exc).splitlines()[-1][:200]}")
    print(f"\n{len(nbs) - len(failed)}/{len(nbs)} notebooks executed successfully")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
