# Chun et al. (2019): dry reforming in a 3 kW, 2.45 GHz CO2 microwave plasma with a downstream Ni catalyst heated by plasma waste heat

## Source and review

- Source ID / citation / DOI: **SRC030**. Se Min Chun, Dong Hun Shin, Suk Hwal Ma, Geon Woo Yang, Yong Cheol Hong, "CO2 Microwave Plasma—Catalytic Reactor for Efficient Reforming of Methane to Syngas," Catalysts 9 (2019) 292. https://doi.org/10.3390/catal9030292. Correction: Catalysts 9 (2019) 543, https://doi.org/10.3390/catal9060543. National Fusion Research Institute, Korea (E001). Open access (CC BY).
- Source files:
  - [manuscript.pdf](../manuscript.pdf), 18 pages, printed page = PDF page; the updated version, whose values are identical to the corrected ones (text layers of the original and corrected pages are both present). SHA-256 `2b190f9873a21a991395b51d1b87558b8ad20556c9b8b7ae74701ca011a1c448`.
  - [correction.pdf](../correction.pdf), 6 pages. SHA-256 `c4dda673c1c4176b06a406825a6bb45fe88f8b5e26929acb0bba3f55eb277fa6`.
- Retrieval date: 2026-11-29 (downloaded by BB).
- Protocol version: workflow.md 0.9.
- Extractor / date: Claude (AI), 2026-11-29.
- Coverage: the reforming experiments (Section 2.4, Section 3, Figs. 6-8) and the correction; OES of the pure CO2 plasma and the catalyst characterisation noted only where relevant. Table 1 (literature comparison) not extracted.
- Reviewer / date / checks: Claude (AI), 2026-11-29. All quoted records checked against the PDF text on the stated page; conversions, balances, the authors' efficiencies and mass rates recalculated from the reported flows (C001-C005).
- Review status: ai_checked. Partial human check by BB, 2026-11-29: headline OP002 (E003: 3 kW, reflected < 1 %; E004: 15 + 15 L/min; E009: outlet flows; E010: X_CH4 81.2 %, X_CO2 69.3 %) confirmed; catalyst temperature from the corrected Fig. 3b agreed as likely more accurate than the text (E006); no changes (human_checks/summary.csv). Other records: no human check.
- Selection: record R019 in [search_and_selection_log.md](../../logs/search_and_selection_log.md), found through Kelly et al. 2023 (SRC011), Table 1.

## Electricity supply

**Classification: atmospheric-pressure 2.45 GHz microwave torch (CO2 plasma with CH4 added), electrodeless; downstream Ni catalyst heated only by plasma waste heat; no external heating.**

| Quantity | Extraction | Evidence |
|---|---|---|
| Plasma scale | 3 kW microwave power at both operating points | E003 |
| Supply | 2.45 GHz magnetron head, isolator, directional coupler, three-stub tuner, WR340 waveguide | E003 |
| Power measurement | Forward and reflected power measured with the directional coupler; reflected power below 1 % of forward, so the forward power is close to the absorbed power | E003 |
| Total process energy | Microwave power is the only energy input; the catalyst is heated by plasma waste heat in an insulated reactor. Magnetron wall-plug efficiency and cooling not reported | E005, E006 |

## Reactor configuration

Quartz tube (30 mm OD, 2 mm wall) through a tapered WR340 waveguide; CO2 injected tangentially (swirl), CH4 added through the swirl holder (E004, E005). The plasma reactor behind the torch has an inner plasma zone and an outer annulus packed with 0.5 L of a commercial Ni reforming catalyst (Clariant HyProGen R-70 rings), GHSV 5160 1/h on the 43 L/min primary syngas; the outer wall is insulated (E005). Thermocouples after about 1 h (E006): the text gives ~650 C inner, ~550 C rear and ~600 C outer, but the corrected Fig. 3b shows the inner (plasma-zone) thermocouples at ~1000-1290 C (D ~700 C) and the outer catalyst zone at ~555-590 C. The figure is used: catalyst zone ~555-590 C.

## Operating conditions

Both points: 3 kW, atmospheric pressure, CO2 15 + CH4 15 L/min (1:1, 99.99 %), no diluent (E003, E004). Flow reference conditions not stated; 22.414 L/mol reproduces the authors' efficiencies (C004). Temperature measured over 1 h; total time on stream not reported.

| OP | Case | CH4 (mol/min, 22.414 L/mol) | Evidence |
|---|---|---|---|
| OP001 | plasma only | 0.669 | E004, E009, E010 |
| OP002 | plasma + Ni catalyst on waste heat | 0.669 | E004, E006, E009, E010 |

## Performance indicators

- Power boundary: forward microwave power, reflected power below 1 % (E003).
- External heat: no. The catalyst is heated only by the plasma (E006).
- Conversion from measured inlet and outlet flows (dry gas flow meter and analysers, E007, E009): X_CH4 42.7 % and X_CO2 32.9 % without the catalyst; 81.2 % and 69.3 % with it (E010). Dry outlet 43.0 and 47.0 L/min; the four species give the same total, so the concentrations and flows are consistent (C001, E041).
- Balances (C002, E041): plasma only C 97.9 %, H 97.0 %, O 102.8 %; with catalyst C 95.1 %, **H 73.9 %**, O 101.1 %. The hydrogen deficit with the catalyst is not explained by water (oxygen closes) and is not discussed by the authors.
- Core metrics (power basis, microwave power; no external heat):

| OP | SEI (kJ/L total feed) | SEI_CH4 (kJ/mol) | X_CH4 (%) | EC_CH4 (kJ/mol CH4 converted) |
|---|---|---|---|---|
| OP001 plasma only | 6.0 | 269 | 42.7 | 630 |
| OP002 with catalyst | 6.0 | 269 | 81.2 | 331 |

  At 24.45 L/mol (25 degC): SEI_CH4 293, EC_CH4 688 and 361 kJ/mol (C003, E042). The authors do not report SEI.
- Author's efficiency (Eq. 6): (LHV of H2 + CO out) / (plasma power + LHV of CH4 injected), 36.8 % without and 62.1 % with the catalyst; reproduced at 22.414 L/mol (36.8 and 62.0 %; C004, E011, E043). The authors note it covers the reactor only.
- Optional: the reported H2 mass rate of 0.177 kg/h and H2 energy yield of 59.1 g/kWh (E012) are about twice the values implied by the reported H2 flow (0.089 kg/h, 29.8 g/kWh; C005). The CO rate (1.58 kg/h) is consistent.
- Solid carbon: a small amount of carbon powder from the plasma, described as negligible and trapped at the exhaust; the spent catalyst lost surface area (E013). Not quantified.

## Reporting quality

| Item | Answer | Reason and evidence IDs |
|---|---|---|
| Q1 Power measurement | yes | forward and reflected power measured with a directional coupler; reflected below 1 % (E003) |
| Q2 Feed definition | partly | flows, ratio and purity stated; flow reference conditions not stated (E004) |
| Q3 Product analysis | partly | dry outlet flow measured and analysers named; calibration not described, C2 hydrocarbons not measured; data re-measured after an analyser error (E002, E007) |
| Q4 Balance closure | no | no balance reported by the authors; reviewer recalculation from the reported flows gives C 95-98 %, O 101-103 %, but H 74 % with the catalyst (C002) |
| Q5 Temperature | partly | reactor thermocouples (Fig. 3b) and OES of the CO2 plasma (6760 K) reported; text and corrected figure disagree; no gas temperature at the operating points (E006, E014) |
| Q6 Controls | partly | plasma-only case at the same power and flow as the hybrid case, but no catalyst-only thermal control at the same temperature (E009, E010) |
| Q7 Repeatability | partly | the correction says the experiments were repeated several times; no error bars or uncertainties (E002) |
| Q8 Stability | partly | temperatures over 1 h; no conversion over time on stream; catalyst lost surface area (E006, E013) |
| Q9 Energy completeness | partly | no external heat; magnetron wall-plug power and cooling not reported (E003) |

- Confidence in conversion/product results: **lower**. Conversions follow from measured flows with good C and O closure, but the data were re-measured after an analyser error, the hydrogen balance closes at only 74 % with the catalyst, and the reported H2 mass rate is about twice the reported H2 flow.
- Confidence in energy results: **lower** (BB decision, 2026-11-29, XR022; was moderate). The power boundary is well defined (reflected below 1 %) and the authors' efficiencies are reproduced, but the flow reference conditions are inferred and EC_CH4 rests on the CH4 outlet flow re-measured after an analyser error.

## Gaps and comparison limits

- Flow reference conditions not stated (reviewer assumption 22.414 L/mol, C004; +9 % at 25 degC).
- The hybrid case depends on plasma waste heat reaching the catalyst; the catalyst zone (~555-590 C in the corrected Fig. 3b) is below the stated optimum of 800 C. The text's ~650 C inner temperature conflicts with the corrected figure (E006).
- Hydrogen balance 74 % with the catalyst; H2 mass rate and energy yield in the paper about twice the reported H2 flow (C002, C005).
- Data replaced by a correction after an analyser error (E002).
- Time on stream not reported beyond the 1 h temperature record.

## Calculations

All in [calculations.py](calculations.py).

| ID | Inputs | Formula | Result |
|---|---|---|---|
| C001 | E004, E008, E009 | X = 1 - F_out / F_in; total outlet = F_i / y_i | X reproduced; outlet 43.0 and 47.0 L/min (E041) |
| C002 | E004, E009 | C, H and O in the outlet flows over the inlet | C 97.9 / 95.1 %, H 97.0 / 73.9 %, O 102.8 / 101.1 % (E041) |
| C003 | E003, E004, E010 | SEI_CH4 = P / F_CH4,in; EC_CH4 = SEI_CH4 / X_CH4 | 269; 630 and 331 kJ/mol (E042) |
| C004 | E009, E011 | Eq. (6) with CH4 injected | 36.8 and 62.0 % at 22.414 L/mol (E043) |
| C005 | E009, E012 | mass rate = F x M | H2 0.064 / 0.089 kg/h, CO 0.80 / 1.58 kg/h (E043) |

## Revisions

- 2026-11-29, after the GPT cross-check (XR020-XR021): catalyst temperature taken from the corrected Fig. 3b (~555-590 C) with the text conflict recorded (E006); Q4 partly -> no; Q6 yes -> partly. No values change.
- 2026-11-29, XR022 (BB): energy confidence lowered from moderate to lower; conversion confidence stays lower.

## Plasma characteristics

- Regime: thermal CO2 microwave plasma torch ("flame") with bright high-temperature and bluish recombination regions; reforming attributed to atomic oxygen and high temperature (authors).
- Gas temperature: C2 Swan rotational temperature 6760 K on the axis of a 3 kW CO2 plasma at 15 L/min, without CH4 (E014); catalyst-zone thermocouples ~550-650 C (E006).
- Other diagnostics: axial OES of species (C, O, CO, C2, O2); BET and XRD of fresh and spent catalyst.
