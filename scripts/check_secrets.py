"""Fail if anything that looks like a credential is committed.

Scans text files and notebook *text* (cell sources and text outputs; images are
skipped) for IBM Cloud / IBM Quantum API keys, instance CRNs, IQM / JWT tokens,
GitHub and AWS keys, and `token=` / `'token': ...` assignments with a literal
value.  Placeholders such as ``"<YOUR_API_KEY>"`` or ``"PASTE_NEW_KEY"`` pass.

    python scripts/check_secrets.py            # scan the repository
    python scripts/check_secrets.py path ...   # scan specific files/folders

Exit status 1 if anything is found (used by CI).
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKIP_DIRS = {".git", ".venv", "venv", "__pycache__", ".ipynb_checkpoints", "node_modules"}
TEXT_EXT = {".py", ".ipynb", ".md", ".txt", ".json", ".yml", ".yaml", ".toml", ".cfg", ".ini", ".env", ".csv", ".sh", ".ps1"}

PLACEHOLDER = re.compile(r"(?i)(your|paste|insert|replace|placeholder|xxxx|<|\.\.\.|example|dummy|token_here|api_key_here|\*\*\*)")

PATTERNS = {
    # IBM Cloud API keys are 44 chars of [A-Za-z0-9_-]; require a key-like context
    "IBM / generic API key assignment": re.compile(
        r"""(?ix)(?:['"]?(?:token|api[_-]?key|apikey|ibm[_-]?token|iqm[_-]?token|secret)['"]?\s*[:=]\s*)
            ['"]([A-Za-z0-9_\-\.]{24,})['"]"""),
    "IBM Cloud instance CRN": re.compile(r"crn:v1:bluemix:public:[a-z\-]+:[a-z\-]*:a/[0-9a-f]{20,}:[0-9a-f\-]{20,}"),
    "JWT / bearer token": re.compile(r"eyJ[A-Za-z0-9_\-]{10,}\.eyJ[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}"),
    "GitHub token": re.compile(r"\b(?:ghp|gho|ghu|ghs|ghr|github_pat)_[A-Za-z0-9_]{20,}"),
    "AWS access key": re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
}


def notebook_text(path: Path) -> str:
    nb = json.loads(path.read_text(encoding="utf-8"))
    chunks = []
    for cell in nb.get("cells", []):
        src = cell.get("source", "")
        chunks.append("".join(src) if isinstance(src, list) else src)
        for out in cell.get("outputs", []):
            text = out.get("text")
            if text is None:
                data = out.get("data", {})
                text = data.get("text/plain", "") or data.get("text/html", "")
            if out.get("output_type") == "error":
                text = "\n".join(out.get("traceback", []))
            chunks.append("".join(text) if isinstance(text, list) else str(text))
    return "\n".join(chunks)


def scan_file(path: Path) -> list[str]:
    try:
        text = notebook_text(path) if path.suffix == ".ipynb" else path.read_text(encoding="utf-8", errors="ignore")
    except (json.JSONDecodeError, UnicodeDecodeError):
        return []
    findings = []
    for name, pat in PATTERNS.items():
        for m in pat.finditer(text):
            value = m.group(1) if m.groups() else m.group(0)
            if PLACEHOLDER.search(value):
                continue
            line = text.count("\n", 0, m.start()) + 1
            shown = value[:4] + "…" + f"({len(value)} chars)"
            findings.append(f"{path.relative_to(ROOT) if path.is_relative_to(ROOT) else path}:{line}: {name}: {shown}")
    return findings


def iter_files(targets: list[Path]):
    for t in targets:
        if t.is_file():
            yield t
            continue
        for p in t.rglob("*"):
            if p.is_file() and p.suffix in TEXT_EXT and not (set(p.parts) & SKIP_DIRS) and p.name != Path(__file__).name:
                yield p


def main(argv: list[str]) -> int:
    targets = [Path(a).resolve() for a in argv] or [ROOT]
    findings = [f for p in iter_files(targets) for f in scan_file(p)]
    for f in findings:
        print("POSSIBLE SECRET  " + f)
    print(f"check_secrets: {len(findings)} finding(s)")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
