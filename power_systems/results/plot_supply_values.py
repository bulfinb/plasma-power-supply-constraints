"""Supporting Information 1 figure from supply_values.csv (no data values in this script).

figures/SI1_supply_power_efficiency_frequency.png/.pdf: (a) unit power and (b) efficiency against output frequency,
coloured and shaped by what the efficiency refers to. Sources marked dropped in source_register.csv are not plotted.

Run from power_systems/results/: python3 plot_supply_values.py
"""
import csv
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker
from matplotlib.lines import Line2D

ROOT = Path(__file__).resolve().parent   # power_systems/results: data, scripts; figures/ below
OUT = ROOT / "figures"
OUT.mkdir(exist_ok=True)
rows = list(csv.DictReader(open(ROOT / "supply_values.csv", encoding="utf-8")))
DROPPED = {r["source_id"] for r in csv.DictReader(open(ROOT / "source_register.csv", encoding="utf-8")) if r["status"] == "dropped"}
rows = [r for r in rows if r["source_id"] not in DROPPED]   # dropped sources keep their rows for the record, not plotted

# Reference categorical palette (dataviz skill, light mode), slots in fixed order.
SLOT = ["#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#e87ba4"]
INK, MUTED, GRID = "#1f1f1e", "#6b6a64", "#e4e3de"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "axes.edgecolor": MUTED,
                     "axes.labelcolor": INK, "xtick.color": MUTED, "ytick.color": MUTED,
                     "axes.spines.top": False, "axes.spines.right": False,
                     "svg.fonttype": "none", "savefig.facecolor": "white"})
ONE_SIDED = {">", ">=", "<", "<=", "up_to", "approaching"}


def num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


# ---------- unit power and efficiency vs frequency ----------
BASIS = {  # what the efficiency refers to -> (label, colour, marker)
    "generator": ("generator (mains in to rated output)", SLOT[0], "o"),
    "device": ("tube or transistor only", SLOT[1], "s"),
    "amplifier_or_head": ("amplifier / head only", SLOT[2], "D"),
    "into_load": ("measured into a load", SLOT[3], "^"),
    "not_stated": ("boundary not stated", SLOT[4], "v"),
}


DC_X = 10.0  # DC values are drawn in a separate band at this x position, labelled "DC"
DC_SHIFT = {"A1": 0.6, "D1": 1.6}  # DC classes side by side within the band (J1 and context at DC_X)


def fmid(r):
    a, b = num(r["freq_low_hz"]), num(r["freq_high_hz"])
    if a is None and b is None:
        return None, None, None
    if a == 0 and (b is None or b == 0):
        x = DC_X * DC_SHIFT.get(r["supply_class"], 1.0)
        return x, x, x
    a = a if a else b
    b = b if b else a
    if r["supply_class"] == "M3":   # same 2.45 GHz band as M2: drawn just right of it
        a, b = a * 1.35, b * 1.35
    if not a or a <= 0:
        return None, None, None
    return a, b, math.sqrt(a * b)


fig, (axp, axe) = plt.subplots(2, 1, figsize=(7.2, 7.6), sharex=True)
fig.subplots_adjust(hspace=0.12)
# power panel: rated or family maximum output power per unit (kW)
ptop = {}
for r in rows:
    if r["quantity"] not in ("output_power", "average_power") or r["supply_class"] == "context":
        continue
    v = num(r["value_high"]) or num(r["value_low"])
    if not v or r["unit"] != "kW":
        continue
    a, b, x = fmid(r)
    if x is None:
        continue
    if b > a:
        axp.plot([a, b], [v, v], color=MUTED, lw=1.5, solid_capstyle="round", zorder=1)
    inst = r["basis"] == "installed"
    axp.plot(x, v, "s" if inst else "o", ms=6, color=INK, mfc="white" if inst or r["status"] == "unverified" else INK,
             mew=1.5, zorder=2)
    if v > ptop.get(r["supply_class"], (0,))[0]:
        ptop[r["supply_class"]] = (v, x)
for c, (v, x) in ptop.items():   # one label per class, at its largest value
    axp.annotate(c, (x, v), xytext=(4, 3), textcoords="offset points", fontsize=7, color=MUTED)
axp.legend(handles=[Line2D([], [], marker="o", color=INK, ls="", ms=6, label="single unit or product family"),
                    Line2D([], [], marker="s", color=INK, mfc="white", mew=1.5, ls="", ms=6,
                           label="installed system (several units)")],
           loc="lower left", bbox_to_anchor=(0.06, 1.0), ncol=2, frameon=False, fontsize=7.5)
axp.set_yscale("log")
axp.set_ylabel("Output power: unit / installed (kW, log)")
axp.grid(which="major", color=GRID, lw=0.8)
# efficiency panel
used = set()
labelled = []
for r in rows:
    if r["quantity"] != "efficiency" or r["basis"] in ("power_supply_stage", "system") or r["data_type"] == "projection":
        continue  # supply-stage-only efficiencies are not comparable with the other boundaries; projections omitted
    if r["supply_class"] == "A1" and r["basis"] == "into_load":
        continue  # torch thermal efficiency: downstream of the supply
    lo, hi = num(r["value_low"]), num(r["value_high"]) or num(r["value_low"])
    a, b, x = fmid(r)
    if x is None or lo is None:
        continue
    lab, col, mk = BASIS.get(r["basis"], BASIS["not_stated"])
    used.add(r["basis"] if r["basis"] in BASIS else "not_stated")
    if b > a:
        axe.plot([a, b], [lo * 100, lo * 100], color=col, lw=1.5, alpha=0.6, zorder=1)
    if hi > lo:
        axe.plot([x, x], [lo * 100, hi * 100], color=col, lw=2, zorder=1)
    hollow = r["qualifier"] in ONE_SIDED or r["status"] == "unverified" or r["data_type"] == "reviewer_calc"
    axe.plot(x, (lo + hi) / 2 * 100, marker=mk, ms=7, color=col, mfc="white" if hollow else col, mew=2, zorder=3)
    yl = (lo + hi) / 2 * 100
    if r["supply_class"] != "context":
        labelled.append((r["supply_class"], x, yl))
LOWEST = {"M3", "H1"}
OFFSET = {"J1": (-6, 2, "right"), "K1": (0, 9, "center")}
for c in sorted({c for c, _, _ in labelled}):
    pts = [(yy, xx) for cc, xx, yy in labelled if cc == c]
    yy, xx = min(pts) if c in LOWEST else max(pts)
    dx, dy, ha = OFFSET.get(c, (6, -3, "left"))
    axe.annotate(c, (xx, yy), xytext=(dx, dy), textcoords="offset points", fontsize=7.5, color=MUTED, ha=ha)
axe.set_xscale("log")
axe.set_xlim(4, 4e11)
axe.set_ylim(35, 100)
ticks = [DC_X] + [10.0 ** k for k in range(2, 12, 2)]
axe.set_xticks(ticks)
axe.set_xticklabels(["DC"] + [f"$10^{{{k}}}$" for k in range(2, 12, 2)])
axe.xaxis.set_minor_locator(matplotlib.ticker.NullLocator())
for a in (axp, axe):  # separate the DC band from the frequency axis
    a.axvspan(4, 30, color=GRID, alpha=0.35, lw=0, zorder=0)
    a.axvline(30, color=MUTED, lw=0.8, ls=(0, (2, 2)), zorder=0)
axe.set_ylabel("Efficiency (%)")
axe.set_xlabel("Output frequency (Hz, log)")
axe.grid(which="major", color=GRID, lw=0.8)
handles = [Line2D([], [], marker=BASIS[k][2], color=BASIS[k][1], ls="", ms=7, mew=2, label=BASIS[k][0]) for k in BASIS if k in used]
handles.append(Line2D([], [], marker="o", color=MUTED, mfc="white", ls="", ms=7, mew=2, label="one-sided, calculated or unverified"))
axe.legend(handles=handles, loc="upper left", bbox_to_anchor=(-0.02, -0.13), frameon=False, fontsize=7.5, ncol=3)
# No title or footnote (both are in the SI caption); panel labels.
for a, lab in ((axp, "(a)"), (axe, "(b)")):
    a.text(-0.1, 1.0, lab, transform=a.transAxes, fontsize=9, color=INK, fontweight="bold")
for ext in ("png", "pdf"):
    fig.savefig(OUT / f"SI1_supply_power_efficiency_frequency.{ext}", dpi=300, bbox_inches="tight")
print("wrote", OUT / "SI1_supply_power_efficiency_frequency.png")
plt.close(fig)
