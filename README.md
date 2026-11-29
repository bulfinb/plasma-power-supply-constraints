# Power-supply constraints in plasma-driven methane reforming and CO2 splitting: evidence base

Brendan Bulfin, University College Cork.

Evidence base for an analysis of plasma reactors for two strongly endothermic gas-phase conversions, methane reforming and CO2 splitting, and of the power supplies needed to run them, compared with fired, Joule-heated and electrochemical benchmarks (B. Bulfin, manuscript in preparation). Every number used in the review can be traced from the manuscript figures to the synthesis tables, to an evidence record, and to a page of the source document.

| Topic | Reaction (298 K) | Benchmarks | Folder | Sources |
|---|---|---|---|---|
| Methane reforming | SMR +206, DRM +247 kJ/mol CH4 | Joule-heated eSMR pilot; fired SMR design studies | [literature_reforming/](literature_reforming/) | 11 plasma studies, 5 benchmark sources |
| CO2 splitting | CO2 -> CO + 1/2 O2, +283 kJ/mol | Solid oxide electrolysis (SOEC) | [literature_co2_splitting/](literature_co2_splitting/) | 10 plasma studies, 2 SOEC sources |
| Power supplies | - | Industrial supplies by technology class | [power_systems/](power_systems/) | 51 supply sources, 208 values |

## Guide to the paper

| If you are reading | Figure and data | Assumptions and records | Sources |
|---|---|---|---|
| **Fig. 2, SI 1**: power supplies | [figure](power_systems/results/figures/manuscript_figure.png), [plotting script](power_systems/results/plot_manuscript_figure.py) | [supply classes](power_systems/results/supply_classes.csv) (efficiency ranges and the values behind them), [value records](power_systems/results/supply_values.csv) | [source register](power_systems/results/source_register.csv), [folder guide](power_systems/README.md) |
| **Fig. 3, Table 1, SI 2**: methane reforming | [figure](literature_reforming/0_synthesis/figures/manuscript_figure.png), [synthesis table](literature_reforming/0_synthesis/reforming_synthesis.csv), [readable tables](literature_reforming/0_synthesis/reforming_synthesis_tables.md) | [build script](literature_reforming/0_synthesis/build_synthesis.py), [wall-basis estimates](power_systems/results/scaleup_wall_basis.csv) | one folder per study in [literature_reforming/](literature_reforming/); list [below](#sources) |
| **Fig. 4, Table 2, SI 3**: CO2 splitting | [figure](literature_co2_splitting/0_synthesis/figures/manuscript_figure.png), [synthesis table](literature_co2_splitting/0_synthesis/co2_synthesis.csv), [readable tables](literature_co2_splitting/0_synthesis/co2_synthesis_tables.md), [efficiency view](literature_co2_splitting/0_synthesis/figures/co2_x_vs_eta_lhv.png) | [build script](literature_co2_splitting/0_synthesis/build_synthesis.py), [PEM + RWGS benchmark](literature_co2_splitting/0_synthesis/rwgs_benchmark.py) ([result](literature_co2_splitting/0_synthesis/rwgs_benchmark.csv)) | one folder per study in [literature_co2_splitting/](literature_co2_splitting/); list [below](#sources) |
| **Fig. 5**: reactor module scale | [figure](module_scale/figures/reactor_module_scale.png), [bar data with evidence](module_scale/reactor_module_scale.csv) | [plotting script](module_scale/plot_reactor_module_scale.py), [caption and boundary notes](module_scale/reactor_module_scale.caption.txt) | reads the two synthesis tables |
| **Methods**: how the evidence was found and checked | | extraction rules: [reforming](literature_reforming/workflow.md), [CO2](literature_co2_splitting/workflow.md), [power supplies](power_systems/workflow.md); search and selection: [reforming](literature_reforming/logs/search_and_selection_log.md), [CO2](literature_co2_splitting/logs/search_and_selection_log.md) | AI cross-checks: [reforming](literature_reforming/logs/cross_check_log.md), [CO2](literature_co2_splitting/logs/cross_check_log.md), [power supplies](power_systems/logs/cross_check_log.md); [human checks](human_checks/) |

Fig. 1 is a schematic and has no data.

### Worked example: one point in Fig. 4

The 2.45 GHz microwave point of Kiefer et al. (2024), one of the few plasma results with electricity measured at the wall, can be followed back to the page of the paper:

1. **Figure to synthesis.** In [`co2_synthesis.csv`](literature_co2_splitting/0_synthesis/co2_synthesis.csv?plain=1#L2), row `Kiefer 2024 OP001` gives 34.4 % conversion at 2.7 kW absorbed microwave power and 19.6 kWh/Nm3 CO measured at the wall, with evidence `SRC016-E011, E018, E019, E044`.
2. **Synthesis to evidence.** In the study's [`evidence.csv`](literature_co2_splitting/Kiefer_CEJ_2024_MW_CO2/outputs/evidence.csv?plain=1#L20), `SRC016-E019` records the reported 19.6 kWh/Nm3 CO with its location (Section 4.3, Fig. 14, printed p. 10) and the quoted sentence; `SRC016-E018` (p. 8) gives the wall-plug efficiency of 17.9 % at that conversion. Both were checked by BB against the paper.
3. **Evidence to calculation.** [`calculations.py`](literature_co2_splitting/Kiefer_CEJ_2024_MW_CO2/outputs/calculations.py) reproduces 19.6 kWh/Nm3 from the reported flow, absorbed power, conversion and efficiency (`SRC016-E046`), and the [extraction](literature_co2_splitting/Kiefer_CEJ_2024_MW_CO2/outputs/extraction.md) gives the DOI and the SHA-256 of the PDF used.

The same path works for every plotted point: the `evidence` column of each synthesis table names the records, and each record names its page.

## The angle of this analysis

Plasma studies usually report energy at the discharge, measured with laboratory supplies and with no heat recovery. This analysis first puts the demonstrated results on a common basis (conversion against electricity per mole of methane converted, or per Nm3 of CO), then asks a scale-up question:

> If each reactor type were built with representative, industrially available power supplies, what would its electricity demand at the wall be, compared with Joule-heated, fired and electrochemical routes?

Each supply technology (DC rectifier, kHz inverter, RF generator, 915 MHz or 2.45 GHz microwave source, pulsed supply) comes in a limited range of unit powers, with a characteristic wall-plug efficiency, cost and lifetime. Applying these to the reactor results shows how much electricity is lost before it reaches the plasma, and which combinations of plasma type, frequency and scale are realistic. Heat integration (steam raising, product heat, quenching) and product separation are the other terms that separate a laboratory result from a process; they are discussed but mostly not reported in the sources.

## Repository layout

| Folder | Contents |
|---|---|
| [literature_reforming/](literature_reforming/) | Methane reforming: [objectives](literature_reforming/literature_review_objectives.md), [search strategy](literature_reforming/literature_search_strategy.md), [extraction workflow](literature_reforming/workflow.md), [logs](literature_reforming/logs/) (processing, search and selection, cross-check), [0_synthesis/](literature_reforming/0_synthesis/) (synthesis table, LaTeX table, scripts, figures) and one folder per study |
| [literature_co2_splitting/](literature_co2_splitting/) | CO2 splitting, same layout ([0_synthesis/](literature_co2_splitting/0_synthesis/) also holds the PEM + RWGS benchmark) |
| [power_systems/](power_systems/) | Industrial power-supply data, mainly manufacturer, patent and tender sources with peer-reviewed support: [results/](power_systems/results/) (source register, value records, supply classes, discharge-to-supply map, scripts, figures), [logs/](power_systems/logs/), [notes/](power_systems/notes/) (scale-up assessment, supply maturity, reactor matching); see its [README](power_systems/README.md) |
| [module_scale/](module_scale/) | Largest single-module power per reactor type (Fig. 5) |
| [human_checks/](human_checks/) | Author checks against the sources ([summary](human_checks/summary.csv)) and the one error found ([findings](human_checks/findings.csv)) |
| [literature_reviews/](literature_reviews/) | [Review papers](literature_reviews/reviews_shortlist.md) used to locate studies and conventions (not extracted) |

Each study folder (for example [Kiefer_CEJ_2024_MW_CO2](literature_co2_splitting/Kiefer_CEJ_2024_MW_CO2/)) holds the same four records:

| File | Contents |
|---|---|
| `short_summary.txt` | Headline results and the standard comparison tables |
| `outputs/extraction.md` | Citation, full extraction, reporting quality, gaps, calculations and check status |
| `outputs/evidence.csv` | Every value used, with document, page, locator and quote |
| `outputs/calculations.py` | Reviewer calculations, reproducing the values in `extraction.md` (all studies except the Wismann 2019 context source) |

Source documents (PDFs) and local copies of web sources are not distributed. Each `extraction.md` and `power_systems/results/source_register.csv` records SHA-256 hashes so that readers can confirm they hold the same versions.

## Reproduce the synthesis and figures

From the repository root, with Python 3 and matplotlib:

```text
python3 literature_reforming/0_synthesis/build_synthesis.py
python3 literature_reforming/0_synthesis/plot_manuscript_figure.py
python3 literature_co2_splitting/0_synthesis/build_synthesis.py
python3 literature_co2_splitting/0_synthesis/rwgs_benchmark.py   # PEM electrolysis + RWGS benchmark (our estimate; needs cantera)
python3 literature_co2_splitting/0_synthesis/plot_manuscript_figure.py
python3 literature_co2_splitting/0_synthesis/plot_x_vs_eta.py           # CO2 conversion vs eta_LHV (working figure)
python3 module_scale/plot_reactor_module_scale.py
cd power_systems/results && python3 scaleup_wall_basis.py && python3 plot_supply_values.py && python3 plot_manuscript_figure.py && python3 plot_icp_frequency_scale.py
```

The synthesis builds read the supply-class efficiencies from `power_systems/results/supply_classes.csv`. Each source's reviewer calculations are reproduced by its `outputs/calculations.py`.

## Method and provenance

- **Extraction.** Each source is extracted under its topic's `workflow.md`: every value carries an evidence ID (e.g. SRC028-E012) with document, page and locator; reviewer calculations (e.g. SRC028-C002) are kept separate from reported values and are reproduced by script. Power is always given with its boundary (wall, supply output, absorbed or plasma power).
- **AI assistance.** Extractions were prepared by an AI (Claude Code with Claude Opus; two early sources with Codex) and checked by the same AI against the source (status `ai_checked`). Tool and model versions per source are in each topic's `logs/processing_log.md`.
- **Independent cross-check.** Every source was extracted a second time, blind, by a different AI (GPT), and each difference was checked against the source; differences and actions are in each topic's `logs/cross_check_log.md`.
- **Human checks.** BB checked the headline operating points of most sources against the source documents (`human_checks/summary.csv`); no errors were found. These are partial checks of the points used in the manuscript, not of the full papers. Each extraction states which records were checked; "Human check: none" means none was made. For the power supplies, BB checked the values behind every adopted efficiency range and the largest units and highest efficiencies in the manuscript power-supply figure (47 values, status `human_verified` in `power_systems/results/supply_values.csv`); one boundary description was corrected (`human_checks/findings.csv`, HC001), and no value changed.
- **Literature search and selection.** Selective, not comprehensive: candidates were located through recent reviews and targeted web searches (not Scopus or Web of Science), with a final check for recent publications; 52 searches and about 60 candidate studies are recorded. Plasma studies were selected for (i) kW-scale or integrated operation, (ii) power reported at a stated boundary with conversion at the same operating condition, so that electricity per unit product can be calculated, and (iii) coverage of each reaction route and the main discharge types, including the best reported lower-power result for a discharge type. The selection represents the best-documented results at scale, not the whole field. Each search, candidate and inclusion or exclusion reason is in the topic's `logs/search_and_selection_log.md`; the criteria are in `literature_search_strategy.md`.

## Sources

| ID | Source | Topic / route | Activation | Role | Human check |
|---|---|---|---|---|---|
| SRC001 | Wismann et al. 2019, Science | SMR | Joule heating (lab) | context (not plotted) | none |
| SRC002 | Geng et al. 2022, Appl. Catal. A | SMR | DBD + Ni catalyst | plasma | partial (feed) |
| SRC003 | Lewis et al. 2022, NETL report | SMR | fired | benchmark (design) | headline |
| SRC004 | Collodi et al. 2017, IEAGHG report | SMR | fired | benchmark (design) | none |
| SRC005 | From et al. 2024, Chem. Eng. J. | mixed (biogas) | Joule heating (pilot) | benchmark | none |
| SRC006 | From et al. 2025, Chem. Eng. J. | mixed (biogas) | Joule heating (pilot) | benchmark (durability) | none |
| SRC007 | Hrabovsky et al. 2018, Plasma Chem. Plasma Process. | SMR, mixed | DC arc torch, ~120 kW | plasma | headline |
| SRC008 | Akande and Lee 2022, Int. J. Hydrogen Energy | SMR | microwave torch, 915 MHz, 15-50 kW | plasma | headline |
| SRC009 | Song et al. 2020, Curr. Appl. Phys. | DRM | RF ICP torch, 22-27 kW | plasma | headline |
| SRC010 | Hrycak et al. 2023, Sci. Rep. | SMR, mixed | microwave, 915 MHz, 6.5 kW | plasma | headline |
| SRC011 | Kelly et al. 2023, J. CO2 Util. | DRM | microwave, 2.45 GHz, 1 kW | plasma | headline |
| SRC012 | Zhu et al. 2019, Catal. Today | SMR | gliding arc + Ni catalyst, 0.25 kW | plasma | headline |
| SRC013 | Andersen et al. 2020, Chem. Eng. J. | DRM | packed-bed DBD, 45 W | plasma | none |
| SRC014 | Kwon et al. 2023, J. CO2 Util. | DRM | rotating gliding arc, 1.7 kW | plasma | none |
| SRC015 | Wanten et al. 2022, J. CO2 Util. | DRM | confined DC glow, 0.15 kW | plasma | headline |
| SRC027 | Kaufmann et al. 2026, J. CO2 Util. | DRM | rotating DC glow-to-arc, 0.5-1.4 kW | plasma | headline |
| SRC016 | Kiefer et al. 2024, Chem. Eng. J. | CO2 splitting | microwave, 2.45 GHz, 2.7 kW (wall metered) | plasma | headline |
| SRC017 | Hecimovic et al. 2023, J. CO2 Util. | CO2 splitting | microwave, 2.45 GHz (same torch as SRC016) | plasma | none |
| SRC018 | Bongers et al. 2017, Plasma Process. Polym. | CO2 splitting | microwave, 915 MHz, 3-10 kW | plasma | headline |
| SRC019 | Girard-Sahun et al. 2022, Chem. Eng. J. | CO2 splitting | AC gliding arc + carbon bed | plasma | headline |
| SRC020 | O'Modhrain et al. 2024, ACS Eng. Au | CO2 splitting | five DC gliding arcs, 7.1 kW | plasma | headline |
| SRC021 | Bryssinck et al. 2025, React. Chem. Eng. | CO2 splitting | seven DC gliding arcs + carbon bed, 8 kW | plasma | headline |
| SRC022 | Renninger et al. 2022, J. CO2 Util. | CO2 splitting | DC glow-to-arc, 0.16 kW | plasma | headline |
| SRC023 | Yong et al. 2023, Plasma Sources Sci. Technol. | CO2 splitting | nanosecond pulsed (batch) | plasma | none |
| SRC024 | Van Laer and Bogaerts 2015, Energy Technol. | CO2 splitting | packed-bed DBD | plasma | none |
| SRC028 | Kim et al. 2014, Plasma Chem. Plasma Process. | CO2 splitting | three-phase AC gliding arc, 0.6 kW | plasma | partial |
| SRC025 | Küngas 2020, J. Electrochem. Soc. | CO2 splitting | SOEC stack | benchmark | none |
| SRC026 | Hecimovic et al. 2024, J. CO2 Util. | CO2 splitting | SOEC system (design) vs microwave plasma | benchmark | headline |

"Headline" means the operating points used in the manuscript were checked against the source; "partial" means selected records only. Details are in `human_checks/summary.csv` and in each extraction. For the power-supply values (`power_systems/`), the headline values (adopted efficiency ranges and figure extremes) have a human check; the remaining values are AI-checked.

## Licence

The code (Python scripts) is released under the MIT licence (`LICENSE`); the data and text (evidence records, synthesis tables, logs, notes and figures) under CC BY 4.0 (`LICENSE-DATA.md`). Source documents are not included and remain under their own copyright.

## How to cite

Please cite the archived release of this repository, Bulfin, B. (2026), *Power-supply constraints in plasma-driven methane reforming and CO2 splitting: evidence base*, v1.0.0, Zenodo, https://doi.org/10.5281/zenodo.24597481 (see `CITATION.cff`), and the accompanying article (in preparation).
