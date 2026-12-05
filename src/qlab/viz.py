"""Plot style and reusable figures (Okabe-Ito palette, colour-blind safe)."""
from __future__ import annotations

from pathlib import Path
import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt

PALETTE = {
    "blue": "#0072B2", "orange": "#E69F00", "green": "#009E73", "red": "#D55E00",
    "sky": "#56B4E9", "pink": "#CC79A7", "yellow": "#F0E442", "grey": "#7F7F7F", "black": "#000000",
}
CYCLE = [PALETTE[k] for k in ("blue", "orange", "green", "red", "sky", "pink", "grey")]


def set_style(base: int = 11) -> None:
    """Apply the repo-wide matplotlib style."""
    mpl.rcParams.update({
        "figure.dpi": 110, "savefig.dpi": 160, "savefig.bbox": "tight",
        "font.size": base, "axes.titlesize": base, "axes.labelsize": base,
        "legend.fontsize": base - 1, "xtick.labelsize": base - 2, "ytick.labelsize": base - 2,
        "axes.titlelocation": "left", "axes.spines.top": False, "axes.spines.right": False,
        "axes.prop_cycle": mpl.cycler(color=CYCLE), "legend.frameon": False,
        "axes.grid": True, "grid.alpha": 0.25, "lines.linewidth": 1.8, "lines.markersize": 5,
        "image.cmap": "viridis",
    })


def repo_root(start: Path | None = None) -> Path:
    p = Path(start or Path.cwd()).resolve()
    for cand in [p, *p.parents]:
        if (cand / "pyproject.toml").exists() and (cand / "src" / "qlab").exists():
            return cand
    return Path.cwd()


def savefig(fig, name: str) -> Path:
    """Save a figure into <repo>/figures/<name>.png (used by the README gallery)."""
    out = repo_root() / "figures" / f"{name}.png"
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out)
    return out


def plot_distribution(ax, dists: dict, title: str = "", top: int | None = None, colors=None):
    """Grouped bar chart of several probability distributions {label: {bitstring: p}}."""
    keys = sorted(set().union(*[d.keys() for d in dists.values()]))
    if top:
        tot = {k: sum(d.get(k, 0) for d in dists.values()) for k in keys}
        keys = sorted(sorted(keys, key=lambda k: -tot[k])[:top])
    n = len(dists); w = 0.8 / n; x = np.arange(len(keys))
    colors = colors or CYCLE
    for i, (lab, d) in enumerate(dists.items()):
        tot = sum(d.values()) or 1
        ax.bar(x + (i - (n - 1) / 2) * w, [d.get(k, 0) / tot for k in keys], w, label=lab, color=colors[i % len(colors)])
    ax.set_xticks(x, keys, rotation=90 if len(keys) > 8 else 0, family="monospace")
    ax.set_ylabel("probability"); ax.set_title(title)
    if n > 1:
        ax.legend()
    return ax


def bloch_axes(ax, title: str = ""):
    """Draw a wireframe Bloch sphere on a 3-D axis."""
    u, v = np.mgrid[0:2 * np.pi:40j, 0:np.pi:20j]
    ax.plot_wireframe(np.cos(u) * np.sin(v), np.sin(u) * np.sin(v), np.cos(v), color="0.85", lw=0.4)
    for vec, lab in [((1.25, 0, 0), "x"), ((0, 1.25, 0), "y"), ((0, 0, 1.25), "|0>")]:
        ax.plot([0, vec[0]], [0, vec[1]], [0, vec[2]], color="0.5", lw=0.8)
        ax.text(*vec, lab, color="0.3")
    ax.text(0, 0, -1.35, "|1>", color="0.3")
    ax.set_box_aspect((1, 1, 1)); ax.set_axis_off(); ax.set_title(title)
    lim = 1.1
    ax.set_xlim(-lim, lim); ax.set_ylim(-lim, lim); ax.set_zlim(-lim, lim)
    return ax


def bloch_plot(ax, vectors, labels=None, colors=None, trajectory=None, traj_color=None):
    """Arrows for Bloch vectors and an optional trajectory (N x 3 array)."""
    colors = colors or CYCLE
    for i, v in enumerate(vectors):
        c = colors[i % len(colors)]
        ax.quiver(0, 0, 0, *v, color=c, lw=2, arrow_length_ratio=0.12)
        if labels:
            ax.text(*(np.asarray(v) * 1.15), labels[i], color=c)
    if trajectory is not None:
        t = np.asarray(trajectory)
        ax.plot(t[:, 0], t[:, 1], t[:, 2], color=traj_color or PALETTE["red"], lw=1.5)
    return ax


def density_heatmaps(rho, axes, labels=None, vmax=None, title=""):
    """Real/imaginary heatmaps of a density matrix with annotated cells (small matrices)."""
    rho = np.asarray(rho)
    d = rho.shape[0]
    nq = int(np.log2(d))
    labels = labels or [format(i, f"0{nq}b") for i in range(d)]
    vmax = vmax or max(np.abs(rho).max(), 1e-9)
    for ax, part, name in zip(axes, (rho.real, rho.imag), ("Re", "Im")):
        im = ax.imshow(part, cmap="RdBu_r", vmin=-vmax, vmax=vmax)
        ax.set_xticks(range(d), labels, family="monospace", rotation=90 if d > 4 else 0)
        ax.set_yticks(range(d), labels, family="monospace"); ax.grid(False)
        ax.set_title(f"{title} {name}(rho)".strip())
        if d <= 8:
            for i in range(d):
                for j in range(d):
                    ax.text(j, i, f"{part[i, j]:.2f}", ha="center", va="center", fontsize=7,
                            color="white" if abs(part[i, j]) > 0.6 * vmax else "black")
    return im
