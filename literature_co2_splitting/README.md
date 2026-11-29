# CO2 splitting

Plasma CO2 splitting (CO2 -> CO + 1/2 O2, +283 kJ/mol at 298 K), with and without carbon beds, compared with solid oxide electrolysis (SOEC) and our PEM electrolysis + RWGS estimate. Results support Fig. 4, Table 2 and Supporting Information 3 of the article. Back to the [repository overview](../README.md).

## Studies

12 sources, one folder each. Every folder holds a summary of the headline results, the full extraction (citation, DOI, reporting quality, gaps, check status and the SHA-256 of the document used), the evidence records (value, page, locator and quote) and, where reviewer calculations were made, the script that reproduces them. Source documents are not distributed.

| ID | Study | Activation | Role | Human check | Records |
|---|---|---|---|---|---|
| SRC016 | [Kiefer et al. 2024, Chem. Eng. J.](Kiefer_CEJ_2024_MW_CO2/) | microwave, 2.45 GHz, 2.7 kW (wall metered) | plasma | headline | [summary](Kiefer_CEJ_2024_MW_CO2/short_summary.txt) · [extraction](Kiefer_CEJ_2024_MW_CO2/outputs/extraction.md) · [evidence](Kiefer_CEJ_2024_MW_CO2/outputs/evidence.csv) · [calculations](Kiefer_CEJ_2024_MW_CO2/outputs/calculations.py) |
| SRC017 | [Hecimovic et al. 2023, J. CO2 Util.](Hecimovic_JCOU_2023_MW_Quench_CO2/) | microwave, 2.45 GHz (same torch as SRC016) | plasma | none | [summary](Hecimovic_JCOU_2023_MW_Quench_CO2/short_summary.txt) · [extraction](Hecimovic_JCOU_2023_MW_Quench_CO2/outputs/extraction.md) · [evidence](Hecimovic_JCOU_2023_MW_Quench_CO2/outputs/evidence.csv) · [calculations](Hecimovic_JCOU_2023_MW_Quench_CO2/outputs/calculations.py) |
| SRC018 | [Bongers et al. 2017, Plasma Process. Polym.](Bongers_PPP_2017_MW_CO2/) | microwave, 915 MHz, 3-10 kW | plasma | headline | [summary](Bongers_PPP_2017_MW_CO2/short_summary.txt) · [extraction](Bongers_PPP_2017_MW_CO2/outputs/extraction.md) · [evidence](Bongers_PPP_2017_MW_CO2/outputs/evidence.csv) · [calculations](Bongers_PPP_2017_MW_CO2/outputs/calculations.py) |
| SRC019 | [Girard-Sahun et al. 2022, Chem. Eng. J.](GirardSahun_CEJ_2022_GA_CarbonBed_CO2/) | AC gliding arc + carbon bed | plasma | headline | [summary](GirardSahun_CEJ_2022_GA_CarbonBed_CO2/short_summary.txt) · [extraction](GirardSahun_CEJ_2022_GA_CarbonBed_CO2/outputs/extraction.md) · [evidence](GirardSahun_CEJ_2022_GA_CarbonBed_CO2/outputs/evidence.csv) · [calculations](GirardSahun_CEJ_2022_GA_CarbonBed_CO2/outputs/calculations.py) |
| SRC020 | [O'Modhrain et al. 2024, ACS Eng. Au](OModhrain_ACSEngAu_2024_MultiGA_CO2/) | five DC gliding arcs, 7.1 kW | plasma | headline | [summary](OModhrain_ACSEngAu_2024_MultiGA_CO2/short_summary.txt) · [extraction](OModhrain_ACSEngAu_2024_MultiGA_CO2/outputs/extraction.md) · [evidence](OModhrain_ACSEngAu_2024_MultiGA_CO2/outputs/evidence.csv) · [calculations](OModhrain_ACSEngAu_2024_MultiGA_CO2/outputs/calculations.py) |
| SRC021 | [Bryssinck et al. 2025, React. Chem. Eng.](Bryssinck_RCE_2025_GA_Pilot_CO2/) | seven DC gliding arcs + carbon bed, 8 kW | plasma | headline | [summary](Bryssinck_RCE_2025_GA_Pilot_CO2/short_summary.txt) · [extraction](Bryssinck_RCE_2025_GA_Pilot_CO2/outputs/extraction.md) · [evidence](Bryssinck_RCE_2025_GA_Pilot_CO2/outputs/evidence.csv) · [calculations](Bryssinck_RCE_2025_GA_Pilot_CO2/outputs/calculations.py) |
| SRC022 | [Renninger et al. 2022, J. CO2 Util.](Renninger_JCOU_2022_Glow_CO2/) | DC glow-to-arc, 0.16 kW | plasma | headline | [summary](Renninger_JCOU_2022_Glow_CO2/short_summary.txt) · [extraction](Renninger_JCOU_2022_Glow_CO2/outputs/extraction.md) · [evidence](Renninger_JCOU_2022_Glow_CO2/outputs/evidence.csv) · [calculations](Renninger_JCOU_2022_Glow_CO2/outputs/calculations.py) |
| SRC023 | [Yong et al. 2023, Plasma Sources Sci. Technol.](Yong_PSST_2023_NRP_CO2/) | nanosecond pulsed (batch) | plasma | none | [summary](Yong_PSST_2023_NRP_CO2/short_summary.txt) · [extraction](Yong_PSST_2023_NRP_CO2/outputs/extraction.md) · [evidence](Yong_PSST_2023_NRP_CO2/outputs/evidence.csv) · [calculations](Yong_PSST_2023_NRP_CO2/outputs/calculations.py) |
| SRC024 | [Van Laer and Bogaerts 2015, Energy Technol.](VanLaer_EnergyTechnol_2015_DBD_CO2/) | packed-bed DBD | plasma | none | [summary](VanLaer_EnergyTechnol_2015_DBD_CO2/short_summary.txt) · [extraction](VanLaer_EnergyTechnol_2015_DBD_CO2/outputs/extraction.md) · [evidence](VanLaer_EnergyTechnol_2015_DBD_CO2/outputs/evidence.csv) · [calculations](VanLaer_EnergyTechnol_2015_DBD_CO2/outputs/calculations.py) |
| SRC028 | [Kim et al. 2014, Plasma Chem. Plasma Process.](Kim_PCPP_2014_GA_CO2/) | three-phase AC gliding arc, 0.6 kW | plasma | partial | [summary](Kim_PCPP_2014_GA_CO2/short_summary.txt) · [extraction](Kim_PCPP_2014_GA_CO2/outputs/extraction.md) · [evidence](Kim_PCPP_2014_GA_CO2/outputs/evidence.csv) · [calculations](Kim_PCPP_2014_GA_CO2/outputs/calculations.py) |
| SRC025 | [Küngas 2020, J. Electrochem. Soc.](Kungas_JES_2020_SOEC_CO2/) | SOEC stack | benchmark | none | [summary](Kungas_JES_2020_SOEC_CO2/short_summary.txt) · [extraction](Kungas_JES_2020_SOEC_CO2/outputs/extraction.md) · [evidence](Kungas_JES_2020_SOEC_CO2/outputs/evidence.csv) · [calculations](Kungas_JES_2020_SOEC_CO2/outputs/calculations.py) |
| SRC026 | [Hecimovic et al. 2024, J. CO2 Util.](Hecimovic_JCOU_2024_MW_vs_Electrolysis/) | SOEC system (design) vs microwave plasma | benchmark | headline | [summary](Hecimovic_JCOU_2024_MW_vs_Electrolysis/short_summary.txt) · [extraction](Hecimovic_JCOU_2024_MW_vs_Electrolysis/outputs/extraction.md) · [evidence](Hecimovic_JCOU_2024_MW_vs_Electrolysis/outputs/evidence.csv) · [calculations](Hecimovic_JCOU_2024_MW_vs_Electrolysis/outputs/calculations.py) |

"Headline" means the operating points used in the manuscript were checked by BB against the source; "partial" means selected records only; "none" means no human check. Details are in [`human_checks/summary.csv`](../human_checks/summary.csv) and in each extraction.

## Method, logs and synthesis

| File | Contents |
|---|---|
| [literature_review_objectives.md](literature_review_objectives.md) | Aims, scope and metrics |
| [literature_search_strategy.md](literature_search_strategy.md) | Search terms, eligibility and screening criteria |
| [workflow.md](workflow.md), [_source_template.md](_source_template.md) | Extraction protocol and template |
| [logs/search_and_selection_log.md](logs/search_and_selection_log.md) | Every search, candidate, and inclusion or exclusion reason |
| [logs/processing_log.md](logs/processing_log.md) | Processing sessions with tool and model versions, checks and judgements |
| [logs/cross_check_log.md](logs/cross_check_log.md) | Independent blind re-extraction by GPT: each difference and its resolution (BB's decisions marked) |
| [logs/plasma_shortlist_2026-11-11.md](logs/plasma_shortlist_2026-11-11.md) | Candidate shortlist |
| [0_synthesis/co2_synthesis.csv](0_synthesis/co2_synthesis.csv) | One row per operating point: route, supply class, conversion, EC_CO at the reported boundary and at the wall, carbon use, evidence IDs |
| [0_synthesis/co2_synthesis_tables.md](0_synthesis/co2_synthesis_tables.md) | The same, as readable tables with notes |
| [0_synthesis/build_synthesis.py](0_synthesis/build_synthesis.py) | Builds the synthesis from the operating points recorded in the study summaries and the supply classes |
| [0_synthesis/rwgs_benchmark.py](0_synthesis/rwgs_benchmark.py) | PEM electrolysis + RWGS benchmark, our estimate ([result](0_synthesis/rwgs_benchmark.csv); needs cantera) |
| [0_synthesis/plot_manuscript_figure.py](0_synthesis/plot_manuscript_figure.py), [0_synthesis/make_latex_table.py](0_synthesis/make_latex_table.py) | Fig. 4 ([png](0_synthesis/figures/manuscript_figure.png)) and Table 2 ([co2_table.tex](0_synthesis/co2_table.tex)) |
| [0_synthesis/plot_x_vs_eta.py](0_synthesis/plot_x_vs_eta.py) | CO2 conversion against LHV efficiency ([png](0_synthesis/figures/co2_x_vs_eta_lhv.png); working figure, not in the manuscript) |
