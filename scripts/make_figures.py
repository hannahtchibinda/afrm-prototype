"""Draw the design artefact and report charts into docs/figures.

Usage: pip install matplotlib, then python scripts/make_figures.py
"""

from __future__ import annotations

from pathlib import Path

import matplotlib as mpl

mpl.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch  # noqa: E402

from afrm.config import load_aircraft, load_criteria  # noqa: E402
from afrm.models import FuelStatus  # noqa: E402
from afrm.pipeline import assess_flight  # noqa: E402
from afrm.simulation import generate_dataset  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
FIGURES = ROOT / "docs" / "figures"
INK = "#1f2933"
MUTED = "#616e7c"
EDGE = "#9aa5b1"
FILL = {
    "io": "#e4edf7",
    "core": "#e6f4ea",
    "support": "#f3f4f6",
    "decision": "#fff4dc",
    "stop": "#fbe4e1",
}
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "text.color": INK})


def _box(ax, x, y, w, h, text, kind="core", size=8.5, shape="round,pad=0.02,rounding_size=0.08"):  # type: ignore[no-untyped-def]
    ax.add_patch(
        FancyBboxPatch(
            (x - w / 2, y - h / 2),
            w,
            h,
            boxstyle=shape,
            facecolor=FILL[kind],
            edgecolor=EDGE,
            linewidth=1,
        )
    )
    ax.text(x, y, text, ha="center", va="center", fontsize=size, linespacing=1.25)


def _arrow(ax, start, end, label="", offset=(0.0, 0.0), dashed=False):  # type: ignore[no-untyped-def]
    ax.add_patch(
        FancyArrowPatch(
            start,
            end,
            arrowstyle="-|>",
            mutation_scale=10,
            color=MUTED,
            linewidth=1,
            linestyle="--" if dashed else "-",
            shrinkA=0,
            shrinkB=0,
        )
    )
    if label:
        ax.text(
            (start[0] + end[0]) / 2 + offset[0],
            (start[1] + end[1]) / 2 + offset[1],
            label,
            fontsize=7.5,
            color=MUTED,
            ha="center",
            va="center",
        )


def _curve(ax, start, end, rad):  # type: ignore[no-untyped-def]
    ax.add_patch(
        FancyArrowPatch(
            start,
            end,
            connectionstyle=f"arc3,rad={rad}",
            arrowstyle="-|>",
            mutation_scale=10,
            color=MUTED,
            linewidth=1,
        )
    )


def module_structure() -> None:
    fig, ax = plt.subplots(figsize=(7.2, 3.4))
    ax.set(xlim=(0, 10), ylim=(0, 5.1))
    ax.axis("off")
    _box(ax, 1.15, 3.9, 2.0, 0.8, "cli.py\ngenerate, assess", "io", 8)
    _box(ax, 3.65, 3.9, 2.3, 0.8, "dataio.py\nJSON, CSV streaming", "io", 8)
    _box(ax, 6.2, 3.9, 2.3, 0.8, "config.py\nTOML, range checks", "io", 8)
    _box(ax, 8.8, 3.9, 2.1, 0.8, "defaults/\ncriteria, aircraft", "support", 8)
    _box(ax, 1.15, 2.2, 2.0, 0.8, "simulation.py\nseeded generator", "support", 8)
    _box(ax, 3.65, 2.2, 2.3, 0.8, "pipeline.py\njoin, run flights", "core", 8)
    _box(ax, 6.2, 2.2, 2.3, 0.8, "planning.py\nfuel plan, dispatch", "core", 8)
    _box(ax, 8.8, 2.2, 2.1, 0.8, "monitoring.py\nFlightMonitor", "core", 8)
    _box(ax, 2.4, 0.5, 3.3, 0.7, "models.py\nimmutable types, validation", "core", 8)
    _box(ax, 7.5, 0.5, 3.3, 0.7, "performance.py\npure Breguet functions", "core", 8)

    _arrow(ax, (2.2, 3.9), (2.45, 3.9))
    _arrow(ax, (1.15, 3.45), (1.15, 2.65))
    _arrow(ax, (1.8, 3.45), (3.2, 2.65))
    _arrow(ax, (7.4, 3.9), (7.7, 3.9))
    _curve(ax, (1.15, 4.35), (6.2, 4.35), -0.12)
    _arrow(ax, (4.85, 2.2), (5.0, 2.2))
    _curve(ax, (3.9, 1.75), (8.4, 1.75), 0.16)
    _arrow(ax, (6.75, 1.75), (7.1, 0.9))
    _arrow(ax, (8.8, 1.75), (8.1, 0.9))
    _arrow(ax, (1.6, 1.75), (5.8, 0.75), dashed=True)
    fig.savefig(FIGURES / "module_structure.png", dpi=220, bbox_inches="tight")
    plt.close(fig)


def algorithm_flow() -> None:
    fig, ax = plt.subplots(figsize=(7.2, 7.8))
    ax.set(xlim=(0, 10.4), ylim=(0, 14))
    ax.axis("off")
    cx = 3.5
    w = 5.9
    rx = 8.75
    rw = 3.1

    _box(ax, cx, 13.5, w, 0.7, "Load and validate aircraft, criteria, flight plan", "io")
    _box(
        ax,
        cx,
        12.4,
        w,
        0.8,
        "Reserves, backwards from zero-fuel weight:\nfinal reserve, then alternate",
    )
    _box(
        ax,
        cx,
        11.1,
        w,
        1.1,
        "Fixed-point loop on trip fuel T\nC = max(5 % T, 5 min hold)\n"
        "T = (arrival weight + C)(e^k - 1)",
    )
    _box(
        ax,
        cx,
        9.75,
        w,
        0.8,
        "Required = taxi + T + C + alternate + reserve\nCarriage penalty, margin, protected range",
    )
    _box(ax, cx, 8.6, w, 0.7, "Fuel, capacity and weight limits all met?", "decision")
    _box(ax, rx, 8.6, rw, 0.7, "NO_GO, with reasons", "stop")
    _box(ax, cx, 7.5, w, 0.7, "Usable margin at least 2 % of required?", "decision")
    _box(ax, rx, 7.5, rw, 0.7, "No: MARGINAL. Yes: GO", "decision")
    _box(ax, cx, 6.1, w, 0.7, "Next telemetry sample (for every dispatch status)", "io")
    _box(ax, cx, 5.0, w, 0.7, "Reading plausible against model and limits?", "decision")
    _box(
        ax,
        rx,
        5.0,
        rw,
        1.0,
        "Reject and hold last status.\nTwo in a row: at least\nCAUTION. Next sample.",
        "stop",
        8,
    )
    _box(
        ax,
        cx,
        3.8,
        w,
        0.9,
        "Burn ratio over last 3 segments (no credit)\n"
        "EFOB = FOB - model fuel to destination x ratio",
    )
    _box(
        ax,
        cx,
        2.25,
        w,
        1.75,
        "Classify EFOB\nBelow final reserve: EMERGENCY\n"
        "Below final reserve + 10 min: MINIMUM_FUEL\n"
        "Below alternate + final reserve: CAUTION\nOtherwise: NORMAL",
        "decision",
        8,
    )
    _box(
        ax,
        cx,
        0.65,
        w,
        0.8,
        "Output status, EFOB, burn ratio, range margin,\ndiscrepancy flag (ratio at least 1.08, 2 in a row)",
        "io",
        8,
    )

    for top, bottom in (
        (13.15, 12.8),
        (12.0, 11.65),
        (10.55, 10.15),
        (9.35, 8.95),
        (5.75, 5.35),
        (3.35, 3.125),
        (1.375, 1.05),
    ):
        _arrow(ax, (cx, top), (cx, bottom))
    _arrow(ax, (cx, 8.25), (cx, 7.85), "yes", (0.25, 0))
    _arrow(ax, (cx, 7.15), (cx, 6.45))
    _arrow(ax, (cx, 4.65), (cx, 4.25), "yes", (0.25, 0))
    _arrow(ax, (cx + w / 2, 8.6), (rx - rw / 2, 8.6), "no", (0, 0.16))
    _arrow(ax, (cx + w / 2, 7.5), (rx - rw / 2, 7.5))
    _arrow(ax, (cx + w / 2, 5.0), (rx - rw / 2, 5.0), "no", (0, 0.16))
    ax.plot([0.25, 0.25], [0.65, 6.1], color=MUTED, linewidth=1)
    ax.plot([0.25, cx - w / 2], [0.65, 0.65], color=MUTED, linewidth=1)
    _arrow(ax, (0.25, 6.1), (cx - w / 2, 6.1))
    ax.text(
        0.08, 3.4, "next sample", rotation=90, fontsize=7.5, color=MUTED, va="center", ha="center"
    )
    fig.savefig(FIGURES / "algorithm_flow.png", dpi=220, bbox_inches="tight")
    plt.close(fig)


def status_trace() -> None:
    """EFOB through one nominal and one leaking flight from the same aircraft class."""
    fleet, criteria = load_aircraft(), load_criteria()
    picks: dict[str, tuple] = {}  # type: ignore[type-arg]
    for flight, samples in generate_dataset(2026, 200, fleet, criteria):
        if flight.aircraft_type != "GNB" or flight.scenario in picks:
            continue
        item = assess_flight(flight, samples, fleet, criteria)
        keep = (flight.scenario == "NOMINAL" and flight.distance_nm > 1500) or (
            flight.scenario == "SEVERE_LEAK" and item.worst_status is FuelStatus.EMERGENCY
        )
        if keep:
            picks[flight.scenario] = (flight, samples, item)

    leak_flight, leak_samples, leak = picks["SEVERE_LEAK"]
    nominal_flight, nominal_samples, nominal = picks["NOMINAL"]
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 2.9), sharey=False)
    series = (
        (axes[0], nominal_flight, nominal_samples, nominal),
        (axes[1], leak_flight, leak_samples, leak),
    )
    for ax, flight, samples, item in series:
        plan = item.dispatch.plan
        xs = [
            s.distance_flown_nm
            for s, c in zip(samples, item.checkpoints, strict=True)
            if c.data_valid
        ]
        ys = [c.efob_destination_kg for c in item.checkpoints if c.data_valid]
        ax.plot(xs, ys, color="#2a6fbb", linewidth=2, marker="o", markersize=4, clip_on=False)
        for value, text in (
            (plan.diversion_minimum_kg, "Alternate + final reserve"),
            (plan.final_reserve_kg, "Final reserve"),
        ):
            ax.axhline(value, color=MUTED, linewidth=1, linestyle="--")
            ax.text(xs[0], value, text, fontsize=7, color=MUTED, va="bottom", ha="left")
        ax.set_title(
            f"{flight.flight_id} ({flight.scenario.replace('_', ' ').lower()})",
            fontsize=9,
            loc="left",
        )
        ax.set_xlabel("Distance flown (NM)", fontsize=8)
        ax.tick_params(labelsize=7.5, length=0)
        ax.grid(axis="y", color="#e4e7eb", linewidth=0.8)
        ax.spines[["top", "right", "left"]].set_visible(False)
    axes[0].set_ylabel("Estimated arrival fuel (kg)", fontsize=8)
    fig.tight_layout()
    fig.savefig(FIGURES / "status_trace.png", dpi=220, bbox_inches="tight")
    plt.close(fig)
    print("trace flights:", nominal_flight.flight_id, leak_flight.flight_id)


def main() -> None:
    FIGURES.mkdir(parents=True, exist_ok=True)
    module_structure()
    algorithm_flow()
    status_trace()


if __name__ == "__main__":
    main()
