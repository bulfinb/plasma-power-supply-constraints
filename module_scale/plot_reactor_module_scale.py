"""Manuscript figure: largest reported single-module electrical power per reactor type (reforming, CO2 splitting).

Reads the two synthesis CSVs (literature_reforming/0_synthesis/reforming_synthesis.csv,
literature_co2_splitting/0_synthesis/co2_synthesis.csv) and uses explicitly documented source-wide sweep
maxima (SWEEP_MAXIMA below) where a source's short_summary.txt covers more operating points than the
synthesis tables.

These are electrical operating powers, not throughput or industrial size limits.
Reported measurement boundaries differ; no supply-efficiency corrections are made.
Multi-discharge assemblies are excluded rather than assuming equal power sharing.

Writes module_scale/reactor_module_scale.csv (selected bars with their evidence), reactor_module_scale.caption.txt
and figures/reactor_module_scale.png/.svg/.pdf, and copies the pdf/png to manuscript/figures/ when that local
folder exists.
Run from the repository root: ~/.venvs/science/bin/python module_scale/plot_reactor_module_scale.py
"""

import csv
import shutil
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from matplotlib.ticker import FixedLocator, FuncFormatter, NullFormatter


HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
STEM = HERE / "reactor_module_scale"
FIG = HERE / "figures" / "reactor_module_scale"
MS_FIG = ROOT / "manuscript" / "figures"
APPLICATIONS = ("Reforming", "CO2 splitting")
COLORS = {"Reforming": "#4D4D4D", "CO2 splitting": "#1F77B4"}  # dark grey, Tableau blue
CATEGORIES = (
    "DC arc\ntorch", "Microwave\n915 MHz", "Inductively\ncoupled torch",
    "Microwave\n2.45 GHz", "Gliding\narc", "Glow /\nglow-to-arc",
    "Dielectric barrier\ndischarge", "Nanosecond\npulsed",
)
SOURCE_CATEGORY = {
    "Reforming": {
        "SRC007": 0, "SRC008": 1, "SRC010": 1, "SRC009": 2,
        "SRC011": 3, "SRC012": 4, "SRC014": 4, "SRC015": 5, "SRC027": 5,
        "SRC002": 6, "SRC013": 6,
    },
    "CO2 splitting": {
        "SRC018": 1, "SRC016": 3, "SRC017": 3, "SRC019": 4,
        "SRC020": 4, "SRC021": 4, "SRC022": 5, "SRC024": 6,
        "SRC023": 7,
    },
}

# Source-wide experimental ranges, rather than equipment ratings or projections.
# Each override is traceable to an existing short_summary.txt and extraction.
# In particular, Akande's 75 kW generator rating is NOT plotted.
SWEEP_MAXIMA = (
    ("Reforming", "SRC007", "Hrabovsky 2018", 136., "arc", False,
     "Hrabovsky_PCPP_2018_Plasma_SMR",
     "Reported 88-136 kW experimental arc-power range; matched reforming points in synthesis reach 120 kW. Torch electrical input, not jet thermal power."),
    ("Reforming", "SRC008", "Akande 2022", 50., "absorbed MW", False,
     "Akande_IJHE_2022_Plasma_SMR",
     "Reported 15-50 kW absorbed-power range; individually extracted tests reach 47 kW. Product-yield inconsistencies do not validate conversion or energy performance."),
    ("Reforming", "SRC027", "Kaufmann 2026", 1.66, "plasma", False,
     "Kaufmann_JCOU_2026_GlowArc_DRM",
     "Text: highest driver efficiency at 40 mm gap and 1660 W plasma power (supply 400-1750 W); SEI x 6 SLM at the highest-SEI synthesis point gives 1.43 kW (SRC027-C004)."),
    ("CO2 splitting", "SRC022", "Renninger 2022", .220, "plasma", True,
     "Renninger_JCOU_2022_Glow_CO2",
     "Approximate upper end of reported 100-220 W plasma-power range; highest synthesis point 217 W."),
    ("CO2 splitting", "SRC024", "Van Laer 2015", .037, "plasma (implied)", True,
     "VanLaer_EnergyTechnol_2015_DBD_CO2",
     "Approximate upper end of 20-37 W plasma power reconstructed in summary; highest synthesis point 34 W. Not the 100 W applied-power setting."),
    ("CO2 splitting", "SRC023", "Yong 2023", .030, "deposited", False,
     "Yong_PSST_2023_NRP_CO2",
     "1000 microjoules per pulse x 30 kHz = 30 W deposited; batch reactor, not continuous flow. Highest synthesis point 24 W."),
)


def candidates():
    results = []
    for app, folder, power_col in (
        ("Reforming", "literature_reforming", "P_kW"),
        ("CO2 splitting", "literature_co2_splitting", "P_kW_at_boundary"),
    ):
        name = "reforming" if app == "Reforming" else "co2"
        path = ROOT / folder / "0_synthesis" / f"{name}_synthesis.csv"
        with path.open(encoding="utf-8-sig", newline="") as handle:
            for row in csv.DictReader(handle):
                sid = row["source_id"]
                if sid not in SOURCE_CATEGORY[app] or not row[power_col]:
                    continue
                # Do not turn assembly power into a fictitious single discharge.
                if app == "CO2 splitting" and float(row["units"] or 1) != 1:
                    continue
                source = row["row_key"].split(" OP")[0]
                results.append(dict(application=app, category=SOURCE_CATEGORY[app][sid],
                    source_id=sid, source=source, power_kw=float(row[power_col]),
                    boundary=row["power_boundary"], approximate=False,
                    evidence=str(path.relative_to(ROOT)) + ": " + row["row_key"],
                    notes=("Single active node in a five-node housing; approximately 1.48 kW plug input from Fig. 3a. Other nodes still carry gas; not an isolated standalone reactor."
                           if sid == "SRC020" else row.get("notes", ""))))
    for app, sid, source, power, boundary, approx, folder, note in SWEEP_MAXIMA:
        parent = "literature_reforming" if app == "Reforming" else "literature_co2_splitting"
        evidence = Path(parent) / folder / "short_summary.txt"
        if not (ROOT / evidence).is_file():
            raise FileNotFoundError(ROOT / evidence)
        results.append(dict(application=app, category=SOURCE_CATEGORY[app][sid],
            source_id=sid, source=source, power_kw=power, boundary=boundary,
            approximate=approx, evidence=evidence.as_posix(), notes=note))
    return results


def main():
    rows = candidates()
    selected = {}
    for row in rows:
        key = row["application"], row["category"]
        if key not in selected or row["power_kw"] > selected[key]["power_kw"]:
            selected[key] = row

    fields = ["application", "reactor_type", "source", "source_id", "power_kw",
              "boundary", "approximate", "evidence", "notes"]
    with STEM.with_suffix(".csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for (_, index), row in sorted(selected.items()):
            out = {key: row[key] for key in fields if key in row}
            out["reactor_type"] = CATEGORIES[index].replace("\n", " ")
            writer.writerow(out)

    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8.5,
        "axes.edgecolor": "#888888", "xtick.color": "#333333", "ytick.color": "#333333",
        "pdf.fonttype": 42, "ps.fonttype": 42, "svg.fonttype": "none"})
    fig, ax = plt.subplots(figsize=(5.06, 4.6))
    floor = .001   # log axis needs a base; low enough for the source names to fit inside the bars
    width = .4
    for app_index, app in enumerate(APPLICATIONS):
        for index in range(len(CATEGORIES)):
            x = index + (app_index - .5) * .42
            row = selected.get((app, index))
            if row is None:
                continue  # blank means no reviewed example, never zero power
            power = row["power_kw"]
            plug = row["boundary"] == "plug"
            ax.bar(x, power - floor, bottom=floor, width=width,
                   color=COLORS[app], linewidth=0, zorder=3)
            label = ("≈" if row["approximate"] or plug else "") + f"{power:.3g}" + ("†" if plug else "")
            ax.text(x, power * 1.25, label, rotation=90, ha="center", va="bottom",
                    fontsize=7.5, color="#333333")
            source = row["source"].replace("O'Modhrain", "O’Modhrain")
            ax.text(x, floor * 1.35, source, rotation=90, ha="center", va="bottom",
                    fontsize=7, color="white", zorder=4)
    ax.set_yscale("log")
    ax.set_ylim(floor, 1000)
    ax.set_xlim(-.55, len(CATEGORIES) - .45)
    ax.yaxis.set_major_locator(FixedLocator([.001, .01, .1, 1, 10, 100, 1000]))
    ax.yaxis.set_major_formatter(FuncFormatter(lambda value, _: f"{value:g}"))
    ax.yaxis.set_minor_formatter(NullFormatter())
    ax.set_ylabel("Electrical power per module (kW)")
    ax.set_xticks(range(len(CATEGORIES)), [c.replace("\n", " ").replace("Dielectric barrier discharge", "DBD")
                                           .replace("Inductively coupled torch", "ICP torch")
                                           for c in CATEGORIES], rotation=90)
    ax.tick_params(axis="x", length=0, pad=4)
    ax.grid(axis="y", which="major", color="#e4e4e1", linewidth=.6, zorder=0)
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(handles=[Patch(facecolor=COLORS[app], label=app.replace("CO2", "CO₂"))
                       for app in APPLICATIONS], loc="upper right", frameon=False,
              fontsize=7.5, handlelength=1.2, borderaxespad=0)
    fig.tight_layout()
    FIG.parent.mkdir(exist_ok=True)
    for extension in ("png", "pdf", "svg"):
        fig.savefig(FIG.with_suffix("." + extension), dpi=300, facecolor="white", bbox_inches="tight")
    plt.close(fig)
    if MS_FIG.is_dir():
        for extension in ("pdf", "png"):
            shutil.copy(FIG.with_suffix("." + extension), MS_FIG / f"reactor_module_scale.{extension}")

    caption = """Largest reported single-module electrical powers for plasma reforming and CO2 splitting in the reviewed studies. † Plug input for one active gliding-arc node; other bars use the reported arc, microwave or deposited-power boundary. Blank positions: no reviewed example. Bars show the upper reported experimental power for each reactor category and application, using source-wide operating ranges where available rather than only the headline energy/conversion points. Equipment ratings and projected scale-up powers are excluded. DC arc torch: Hrabovsky et al. (2018), 136 kW reported range maximum (matched reforming points reach 120 kW); 915 MHz microwave: Akande and Lee (2022), 50 kW reported range maximum (extracted tests reach 47 kW), and Bongers et al. (2017), 10 kW; ICP: Song et al. (2020), 27 kW; 2.45 GHz microwave: Kelly et al. (2023), 1 kW, and Kiefer et al. (2024)/Hecimovic et al. (2023), 2.7 kW on the same torch; gliding arc: Kwon et al. (2023), 1.672 kW, and O'Modhrain et al. (2024), approximately 1.48 kW plug input with one active node; glow/glow-to-arc: Kaufmann et al. (2026), 1.66 kW plasma power (rotating DC glow-to-arc, power-electronic current control), and Renninger et al. (2022), approximately 220 W; DBD: Andersen et al. (2020), 45 W, and Van Laer and Bogaerts (2015), approximately 37 W reconstructed plasma power; nanosecond pulsed: Yong et al. (2023), 30 W deposited power in a batch reactor.

The one-node gliding-arc point is not the 7.1 kW five-node assembly or the 9.5 kW seven-node assembly; gas still flows through inactive nodes. Multi-node total powers are excluded rather than divided by the number of nodes. The gliding-arc plug boundary includes supply losses and cannot be equated directly to discharge power. Other boundaries also differ: Hrabovsky reports torch electrical input, Song's RF boundary is ambiguous, and Bongers does not specify forward versus absorbed microwave power. Bars are not harmonised to absorbed power or wall-plug power. Approximation signs denote rounded/reconstructed ranges; they are not uncertainty intervals. Blank categories indicate no example in this reviewed collection, not that the technology cannot operate on that reaction. Demonstrated power does not establish useful production rate, efficiency, durability, pressurised operation or a maximum feasible reactor size. Akande's product-yield inconsistencies remain unresolved; its power range is included solely as reported operating scale.
"""
    STEM.with_suffix(".caption.txt").write_text(caption, encoding="utf-8")
    for (app, index), row in sorted(selected.items()):
        print(f"{app:14} {CATEGORIES[index].replace(chr(10), ' '):29} "
              f"{row['power_kw']:8.3g} kW  {row['source']}  [{row['boundary']}]")
    print(f"Saved {FIG.parent.relative_to(ROOT)}/ and {STEM.relative_to(ROOT)}.csv/.caption.txt")


if __name__ == "__main__":
    main()
