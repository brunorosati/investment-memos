"""Rebuild the four figures affected by the Brex closing value and the Decagon ARR dates."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams["text.parse_math"] = False


MEMOS = Path(__file__).resolve().parents[1] / "memos"
BREX = MEMOS / "2026-06-brex"
DECAGON = MEMOS / "2026-09-sierra-decagon"
CLOSE = 1.891 + 2.630  # Capital One, June 10-Q, Note 2, Table 2.1. USD billions.
PEAK = 12.3
INK, TEAL, GRAY = "#183047", "#00776e", "#647682"


def axis(title, unit, height=3.9):
    fig, ax = plt.subplots(figsize=(8.4, height), layout="constrained")
    ax.set_title(title, loc="left", fontweight="bold", color=INK, pad=15)
    ax.set_xlabel(unit)
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.tick_params(axis="y", length=0)
    ax.grid(axis="x", alpha=0.18)
    ax.set_axisbelow(True)
    return fig, ax


def save(fig, path):
    fig.savefig(path, dpi=155, facecolor="white")
    plt.close(fig)


def brex_figures():
    fig, ax = axis("Brex reached $12.3B before closing at $4.521B", "Company valuation or closing consideration (USD billions)")
    values = [0.1, 1.1, 2.6, 7.4, PEAK, CLOSE]
    labels = ["2017", "2018", "2020", "2021", "Jan 2022", "Apr 2026 close"]
    bars = ax.barh(labels, values, color=[GRAY] * 4 + [INK, TEAL], height=0.58)
    ax.bar_label(bars, labels=[f"{v:g}" for v in values], padding=5)
    ax.axvline(CLOSE, color=TEAL, linestyle=":", linewidth=1)
    ax.set_xlim(0, 14)
    ax.invert_yaxis()
    save(fig, BREX / "chart-2-valuation-trajectory.png")

    fig, ax = axis("Brex closing consideration on two revenue definitions", "Revenue (USD millions)")
    bars = ax.barh(["2022 annualized trough", "2025 net revenue target", "Aug 2025 estimated run-rate"],
                   [312, 500, 700], color=[GRAY, INK, TEAL], height=0.5)
    ax.bar_label(bars, labels=["$312M", f"$500M   ·   {CLOSE * 1000 / 500:.2f}×",
                               f"$700M   ·   {CLOSE * 1000 / 700:.2f}×"], padding=6)
    ax.invert_yaxis()
    ax.set_xlim(0, 960)
    fig.text(0.02, -0.045, "Multiples use $4.521B at closing. The $500M figure was a target and the $700M figure was an estimate.",
             fontsize=9, color=GRAY)
    fig.savefig(BREX / "chart-4-revenue-rebuild-exit.png", bbox_inches="tight", dpi=155)
    plt.close(fig)

    fig, ax = axis("Brex exit scenarios at the $12.3B entry mark", "Aggregate valuation (USD billions)")
    ax.scatter([CLOSE], [2], color=TEAL, s=65)
    ax.hlines([1, 0], [3, 15], [4, 18], color=INK, linewidth=6)
    ax.axvline(PEAK, linestyle="--", color=GRAY, label="Entry  $12.3B")
    for y, x, label in [(2, CLOSE, "$4.521B"), (1, 4, "$3–4B"), (0, 18, "$15–18B")]:
        ax.annotate(label, (x, y), xytext=(7, 0), textcoords="offset points", va="center")
    ax.set(yticks=[2, 1, 0], yticklabels=["Bear / actual close", "Base / projected", "Bull / projected"],
           xlim=(0, 22), ylim=(-0.6, 2.6))
    ax.legend(loc="upper right", frameon=False)
    save(fig, BREX / "chart-5-scenario-valuations.png")


def decagon_figure():
    fig, axes = plt.subplots(2, 1, figsize=(8.8, 5.5), sharex=True, layout="constrained")
    panels = [
        ("Revenue proxies near each round", ["Sierra · May estimate", "Sierra · disclosed floor", "Decagon · end-2025 estimate"],
         [15800 / 200, 15800 / 150, 4500 / 44], ["79×", "≤105×", "102×"]),
        ("Decagon after the January round, with the $4.5B mark held fixed",
         ["Northmetric · July 12 ARR model", "Sacra · July annualized revenue"],
         [4500 / 63, 4500 / 100], ["71.4×", "45×"]),
    ]
    for ax, (title, labels, values, annotations) in zip(axes, panels):
        bars = ax.barh(labels, values, color=[TEAL if "Sierra" in label else INK for label in labels], height=0.48)
        ax.bar_label(bars, labels=annotations, padding=6)
        ax.set_title(title, loc="left", fontweight="bold", color=INK, fontsize=12, pad=10)
        ax.invert_yaxis()
        ax.spines[["top", "right", "left"]].set_visible(False)
        ax.grid(axis="x", alpha=0.18)
        ax.set_axisbelow(True)
        ax.tick_params(axis="y", length=0)
    axes[-1].set(xlim=(0, 125), xlabel="Valuation divided by revenue proxy (×)")
    save(fig, DECAGON / "chart-1-multiple-vs-arr.png")


if __name__ == "__main__":
    brex_figures()
    decagon_figure()
