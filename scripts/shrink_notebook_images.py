"""Shrink oversized PNG images inside notebooks (cell outputs and data-URI images in markdown).

    python scripts/shrink_notebook_images.py path/to/notebook.ipynb [...]

Images wider than MAX_W px are downscaled; images larger than MIN_BYTES are quantized to 256 colours. A replacement is
kept only if it is smaller than the original. Notebook content is otherwise untouched.
"""
from __future__ import annotations

import base64
import io
import json
import re
import sys
from pathlib import Path

from PIL import Image

MAX_W, MIN_BYTES = 1800, 300_000


def shrink_png(raw: bytes) -> bytes:
    im = Image.open(io.BytesIO(raw))
    if im.width <= MAX_W and len(raw) <= MIN_BYTES:
        return raw
    if im.width > MAX_W:
        im = im.resize((MAX_W, max(1, round(im.height * MAX_W / im.width))), Image.LANCZOS)
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA")
        bg = Image.new("RGB", im.size, "white"); bg.paste(im, mask=im.split()[-1]); im = bg
    else:
        im = im.convert("RGB")
    buf = io.BytesIO(); im.quantize(colors=256, method=Image.Quantize.MEDIANCUT).save(buf, "PNG", optimize=True)
    return buf.getvalue() if buf.tell() < len(raw) else raw


DATA_URI = re.compile(r"data:image/png;base64,([A-Za-z0-9+/=\s]+)")


def process(path: Path) -> tuple[int, int]:
    nb = json.loads(path.read_text(encoding="utf-8")); before = path.stat().st_size; n = 0
    for cell in nb["cells"]:
        for out in cell.get("outputs", []):
            data = out.get("data", {})
            if "image/png" in data:
                b64 = data["image/png"]; b64 = "".join(b64) if isinstance(b64, list) else b64
                raw = base64.b64decode(b64); new = shrink_png(raw)
                if new is not raw:
                    data["image/png"] = base64.b64encode(new).decode(); out.get("metadata", {}).pop("image/png", None); n += 1
        if cell["cell_type"] == "markdown":
            src = "".join(cell["source"]) if isinstance(cell["source"], list) else cell["source"]
            def repl(m):
                nonlocal n
                raw = base64.b64decode(re.sub(r"\s", "", m.group(1))); new = shrink_png(raw)
                if new is raw:
                    return m.group(0)
                n += 1
                return "data:image/png;base64," + base64.b64encode(new).decode()
            cell["source"] = DATA_URI.sub(repl, src)
    path.write_text(json.dumps(nb, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return n, before - path.stat().st_size


if __name__ == "__main__":
    for arg in sys.argv[1:]:
        n, saved = process(Path(arg))
        print(f"{arg}: {n} images shrunk, {saved / 1e6:.2f} MB saved")
