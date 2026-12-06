"""Add "Open in Colab / Kaggle / nbviewer" badges and a cloud-setup cell to every notebook.

Idempotent: cells are tagged and skipped if already present. Re-run after rebuilding notebooks:

    python scripts/add_launch_links.py
"""
from __future__ import annotations

import json
from pathlib import Path

REPO = "junyi4quantum/quantum-lab"
BRANCH = "main"
ROOT = Path(__file__).resolve().parents[1]
TAG_BADGES, TAG_SETUP = "launch-badges", "cloud-setup"


def badges(rel: str) -> str:
    gh = f"github.com/{REPO}/blob/{BRANCH}/{rel}"
    return (
        f'<a href="https://colab.research.google.com/{gh.replace("github.com/", "github/", 1)}" target="_blank">'
        '<img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a> '
        f'<a href="https://kaggle.com/kernels/welcome?src=https://{gh}" target="_blank">'
        '<img src="https://kaggle.com/static/images/open-in-kaggle.svg" alt="Open in Kaggle"/></a> '
        f'<a href="https://nbviewer.org/{gh.replace("github.com/", "github/", 1)}" target="_blank">'
        '<img src="https://img.shields.io/badge/render-nbviewer-F37726?logo=jupyter&logoColor=white" alt="View in nbviewer"/></a>'
    )


def setup_code(rel_dir: str, requirements: str) -> str:
    return f"""# Cloud setup: runs only on Google Colab or Kaggle; does nothing in a local clone of the repository.
import os, sys, subprocess
if "google.colab" in sys.modules or "KAGGLE_KERNEL_RUN_TYPE" in os.environ:
    root = "/content/quantum-lab" if "google.colab" in sys.modules else "/kaggle/working/quantum-lab"
    if not os.path.isdir(root):
        subprocess.run(["git", "clone", "-q", "--depth", "1", "https://github.com/{REPO}.git", root], check=True)
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "-r", f"{{root}}/{requirements}"], check=True)
    sys.path.insert(0, f"{{root}}/src")          # the repository's helper package `qlab`
    os.chdir(f"{{root}}/{rel_dir}")
    print("Cloud setup done. If an import fails after the install, use Runtime > Restart session and run again.")"""


def tagged(cell, tag):
    return tag in cell.get("metadata", {}).get("tags", [])


def ensure_ids(nb) -> bool:
    """nbformat >= 4.5 requires a unique id on every cell; add any that are missing."""
    if nb.get("nbformat", 4) != 4 or nb.get("nbformat_minor", 0) < 5:
        return False
    used, fixed = {c.get("id") for c in nb["cells"]}, False
    for i, c in enumerate(nb["cells"]):
        if "id" not in c:
            cid = f"cell-{i}"
            while cid in used:
                cid += "x"
            c["id"] = cid; used.add(cid); fixed = True
    return fixed


def process(nb_path: Path, requirements: str) -> bool:
    nb = json.loads(nb_path.read_text(encoding="utf-8"))
    if any(tagged(c, TAG_BADGES) for c in nb["cells"]):
        if ensure_ids(nb):
            nb_path.write_text(json.dumps(nb, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
            return True
        return False
    rel = nb_path.relative_to(ROOT).as_posix()
    badge_cell = {"cell_type": "markdown", "metadata": {"tags": [TAG_BADGES]}, "source": badges(rel)}
    setup_cell = {"cell_type": "code", "execution_count": None, "metadata": {"tags": [TAG_SETUP]}, "outputs": [],
                  "source": setup_code(nb_path.parent.relative_to(ROOT).as_posix(), requirements)}
    first_code = next((i for i, c in enumerate(nb["cells"]) if c["cell_type"] == "code"), len(nb["cells"]))
    nb["cells"].insert(first_code, setup_cell)
    nb["cells"].insert(0, badge_cell)
    if nb.get("nbformat", 4) == 4 and nb.get("nbformat_minor", 0) >= 5:      # nbformat >= 4.5 requires cell ids
        for c, cid in ((badge_cell, "launch-badges"), (setup_cell, "cloud-setup")):
            c["id"] = cid
    ensure_ids(nb)
    nb_path.write_text(json.dumps(nb, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    return True


def main():
    changed = 0
    for p in sorted((ROOT / "notebooks").glob("*/*.ipynb")):
        changed += process(p, "requirements-colab.txt")
    for p in sorted((ROOT / "qgss-2026").glob("lab-*/*.ipynb")):
        changed += process(p, "qgss-2026/requirements-qgss.txt")
    for p in sorted((ROOT / "qgss-2025").glob("lab-*/*.ipynb")):
        changed += process(p, "qgss-2025/requirements-qgss2025.txt")
    print(f"{changed} notebooks updated")


if __name__ == "__main__":
    main()
