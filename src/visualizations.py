"""Shared figure style and save helper. Every chart goes through `save`."""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

import config  # noqa: E402

C = config.COLORS


def apply_style():
    plt.rcParams.update({
        "figure.facecolor": "white",
        "axes.facecolor": "white",
        "axes.edgecolor": "#CBD5E1",
        "axes.labelcolor": C["navy"],
        "axes.titlesize": 13,
        "axes.titleweight": "bold",
        "axes.titlecolor": C["navy"],
        "axes.labelsize": 11,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.grid": True,
        "grid.color": "#E2E8F0",
        "grid.linewidth": 0.8,
        "xtick.color": "#334155",
        "ytick.color": "#334155",
        "legend.frameon": False,
        "font.size": 10.5,
        "svg.fonttype": "none",
        "svg.hashsalt": "roomsense-ai",
        "savefig.bbox": "tight",
    })


def save(fig, figures_dir, name, svg=True):
    fig.savefig(figures_dir / f"{name}.png", dpi=config.DPI)
    if svg:
        fig.savefig(figures_dir / f"{name}.svg", metadata={"Date": None})
    plt.close(fig)
    return f"{name}.png"


def class_label(c):
    return f"{c} {'person' if c == 1 else 'people'}"
