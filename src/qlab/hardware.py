"""Load/save measurement results from real-QPU runs stored under data/hardware/."""
from __future__ import annotations

import json
from pathlib import Path
from .viz import repo_root


def data_dir() -> Path:
    d = repo_root() / "data" / "hardware"
    d.mkdir(parents=True, exist_ok=True)
    return d


def available() -> list[str]:
    return sorted(p.stem for p in data_dir().glob("*.json"))


def load(name: str) -> dict | None:
    """Return the stored result dict, or None if that experiment has not been run on hardware."""
    p = data_dir() / f"{name}.json"
    return json.loads(p.read_text()) if p.exists() else None


def save(name: str, payload: dict) -> Path:
    p = data_dir() / f"{name}.json"
    p.write_text(json.dumps(payload, indent=1))
    return p
