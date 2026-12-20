"""Rysunki do głównego przykładu: python tools/plot_rate_portfolio.py (wymaga matplotlib)."""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

from qofn_gas.rate_portfolio_benchmark import (  # noqa: E402
    BUDGET,
    FAMILIES,
    LABELS,
    PROJECTS,
    advantage_map,
    capital_profile,
)

SURFACE, INK, MUTED, GRID = "#ffffff", "#191919", "#666666", "#e6e6e6"
BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"
plt.rcParams.update(
    {
        "font.size": 10,
        "text.color": INK,
        "axes.labelcolor": MUTED,
        "xtick.color": MUTED,
        "ytick.color": MUTED,
        "axes.edgecolor": GRID,
        "figure.facecolor": SURFACE,
        "axes.facecolor": SURFACE,
        "axes.spines.top": False,
        "axes.spines.right": False,
    }
)


def capital_figure(path: Path) -> None:
    shifts = np.linspace(-3, 3, 601)
    panels = [
        ("A+C", "Grover, wagi nominalne", "zysk 26, ryzyko 50%"),
        ("B+C", "Grover, wagi średnie", "zysk 25, ryzyko 37%"),
        ("C+D", "qOFN, K=2", "zysk 24, ryzyko 37,5%"),
        ("A+B", "qOFN, K=4", "zysk 23, ryzyko 0%"),
    ]
    fig, axes = plt.subplots(1, 4, figsize=(12, 3.7), sharey=True)
    for ax, (label, method, outcome) in zip(axes, panels):
        total = sum(
            capital_profile(p, shifts) for p, name in zip(PROJECTS, LABELS) if name in label
        )
        ax.fill_between(shifts, BUDGET, total, where=total > BUDGET, color=ORANGE, alpha=0.3, lw=0)
        ax.axhline(BUDGET, color=MUTED, lw=1)
        ax.plot(shifts, total, color=BLUE, lw=2)
        ax.set_title(f"{method}: {label}\n{outcome}", fontsize=10, loc="left")
        ax.set_xlabel("zmiana stopy (pp)")
        ax.set_xticks(range(-3, 4))
        ax.grid(axis="y", color=GRID, lw=0.8)
        ax.set_axisbelow(True)
        ax.set_ylim(8, 20)
    axes[0].set_ylabel("potrzebny kapitał (mln zł)")
    axes[0].text(-2.95, BUDGET + 0.2, "budżet 13", color=MUTED, fontsize=9)
    axes[0].text(1.1, 17.6, "przekroczenie", color=INK, fontsize=9, ha="right")
    fig.suptitle(
        "Tylko K=4 wybiera portfel bezpieczny przy każdej zmianie stopy", x=0.01, ha="left"
    )
    fig.tight_layout()
    fig.savefig(path, dpi=160)


def map_figure(path: Path) -> None:
    rows = advantage_map()
    fig, axes = plt.subplots(1, 3, figsize=(12, 4.2), sharey=True)
    series = [
        ("nominal", "Grover, wagi nominalne", BLUE, "o"),
        ("mean", "Grover, wagi średnie", ORANGE, "s"),
        ("K2", "qOFN, K=2", AQUA, "^"),
    ]
    for ax, family in zip(axes, FAMILIES):
        data = [r for r in rows if r["family"] == family]
        x = [100 * r["correlation"] for r in data]
        ax.axhspan(0, 10, color="#f4f4f4", lw=0)
        ax.axhline(0, color=MUTED, lw=1)
        for name, label, color, marker in series:
            y = [r[f"gain_vs_{name}"] for r in data]
            lo, hi = zip(*[r[f"ci_vs_{name}"] for r in data])
            ax.fill_between(x, lo, hi, color=color, alpha=0.13, lw=0)
            ax.plot(x, y, color=color, lw=2, marker=marker, ms=8, mec=SURFACE, mew=1.5, label=label)
        ax.set_title(family[:1].upper() + family[1:], fontsize=10, loc="left")
        ax.set_xlabel("udział wspólnej zmiany stopy (%)")
        ax.set_xticks(x)
        ax.set_ylim(-5, 10)
        ax.grid(axis="y", color=GRID, lw=0.8)
        ax.set_axisbelow(True)
    axes[0].set_ylabel("przewaga zysku qOFN K=4 (%)")
    for ax in axes[:2]:
        ax.text(100, -4.6, "nominalne = średnie (linie się pokrywają)", fontsize=8, ha="right")
    axes[0].text(0, 9, "K=4 lepsze", color=MUTED, fontsize=9)
    axes[0].text(0, -3.9, "K=4 gorsze", color=MUTED, fontsize=9)
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(
        handles, labels, loc="lower center", ncol=3, frameon=False, title="K=4 w porównaniu z:"
    )
    fig.suptitle(
        "qOFN-GAS wygrywa z Groverem, gdy projekty zależą głównie od wspólnej stopy "
        "(ryzyko 5%, pasma: 95% CI)",
        x=0.01,
        ha="left",
    )
    fig.tight_layout(rect=(0, 0.12, 1, 1))
    fig.savefig(path, dpi=160)


if __name__ == "__main__":
    out = ROOT / "docs" / "img"
    out.mkdir(parents=True, exist_ok=True)
    capital_figure(out / "rate_portfolio_capital.png")
    map_figure(out / "rate_portfolio_map.png")
