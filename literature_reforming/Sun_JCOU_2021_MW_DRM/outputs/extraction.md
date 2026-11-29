# Sun, Lee & Bak (2021): dry reforming of methane in a 2 kW, 2.45 GHz atmospheric-pressure microwave plasma

## Source and review

- Source ID / citation / DOI: **SRC029**. Hojoong Sun, Jungwun Lee, Moon Soo Bak, "Experiments and modeling of atmospheric pressure microwave plasma reforming of a methane-carbon dioxide mixture," Journal of CO2 Utilization 46 (2021) 101464. https://doi.org/10.1016/j.jcou.2021.101464. Sungkyunkwan University; Samsung Research Fund; no competing interests declared (E001).
- Source files: [manuscript.pdf](../manuscript.pdf), published version (Elsevier typeset, subscription), 10 pages, printed page = PDF page. SHA-256 `f46f1893285ab70175129e35b3c13ef933ddce24478e112113da2054d4fe0b74`. No supplementary material.
- Retrieval date: 2026-11-29 (downloaded by BB).
- Protocol version: workflow.md 0.9.
- Extractor / date: Claude (AI), 2026-11-29.
- Coverage: experiments (Sections 2-3, Figs. 2-8). Conversions and efficiencies from the text at 10 and 25 slm; 15 and 20 slm read from Fig. 7. The reactor-network model (Sections 4-5) is modelling and is used only as the authors' interpretation.
- Reviewer / date / checks: Claude (AI), 2026-11-29. All quoted records checked against the PDF text on the stated page; conversions and the authors' energy efficiency reproduced from the Fig. 5 composition (C003).
- Review status: ai_checked. Partial human check by BB, 2026-11-29: headline OP001 (E003: 2 kW, 10 slm, 1:1; E011: X_CH4 96.4 %, X_CO2 90.7 %) confirmed; no changes (human_checks/summary.csv). Other records: no human check.
- Selection: record R018 in [search_and_selection_log.md](../../logs/search_and_selection_log.md), found through Kelly et al. 2023 (SRC011), Table 1.

## Electricity supply

**Classification: atmospheric-pressure 2.45 GHz microwave plasma (Surfaguide), electrodeless, no catalyst, no external heating.**

| Quantity | Extraction | Evidence |
|---|---|---|
| Plasma scale | 2 kW microwave power at all operating points ("maintained at 2 kW") | E003 |
| Supply | 2.45 GHz continuous magnetron, 3 kW maximum; isolator, directional coupler with power meter, three-stub tuner, tapered waveguide, sliding short | E002 |
| Power measurement | Forward and reflected power monitored with a power meter; reflected power not reported. The tuner is said to couple the power "fully" to the plasma. P_MW is therefore forward power, close to absorbed power | E002, E003 |
| Total process energy | Microwave power is the only energy input reported (no preheat); magnetron wall-plug efficiency and cooling not reported | E004 |

## Reactor configuration

Quartz tube 27 mm ID / 30 mm OD through the Surfaguide; CH4/CO2 injected through four 2 mm tangential holes angled 15 deg downstream (swirl); plasma ignited with a tungsten rod in helium, then switched to the CH4/CO2 mixture (E004). Gas sampled 0.39 m downstream (E006). No catalyst.

## Operating conditions

All points: 2 kW, atmospheric pressure, CO2:CH4 = 1:1, no diluent (E003, E005). Flow reference conditions ("slm") not stated; 22.414 L/mol reproduces the authors' energy efficiency (C003) and is used. Time on stream not reported.

| OP | Total flow (slm) | CH4 (mol/min, 22.414 L/mol) | Evidence |
|---|---|---|---|
| OP001 | 10 | 0.223 | E003, E011 |
| OP002 | 15 | 0.335 | E003, E012 |
| OP003 | 20 | 0.446 | E003, E013 |
| OP004 | 25 | 0.558 | E003, E014 |

Downstream centreline gas temperature (thermocouple, 0.15-0.39 m): 1108 to 760 K at 10 slm, 842 to 649 K at 25 slm (E007).

## Performance indicators

- Power boundary: microwave power P_MW, forward power from a directional coupler and power meter with the tuner set for full coupling; reflected power not reported (E002, E003).
- External heat: no.
- Conversion (Eqs. 4-5, outlet flows from a forced carbon balance, E010): CH4 96.4 / ~74 / ~56 / 41.3 %, CO2 90.7 / ~59 / ~42 / 30.6 % for 10 / 15 / 20 / 25 slm (E011-E014). Products mainly H2 and CO: among the measured gaseous products (Eqs. 2-3 exclude CH4 and CO2, and water and solid carbon are not measured), H2 carries 97.3 % of the H and CO 95.6 % of the C at 10 slm; 93.4 % and 85.7 % at 25 slm, the rest mainly C2H2 (E015). These are selectivities, not a closure of the converted H and C. H2/CO ~1 at 10 slm, 1.27 at 25 slm (E009). Solid carbon on the tube wall and water produced but not quantified (E016).
- Core metrics (power basis, microwave power; no external heat):

| OP | SEI (kJ/L; eV/molecule) | SEI_CH4 (kJ/mol) | X_CH4 (%) | EC_CH4 (kJ/mol CH4 converted) |
|---|---|---|---|---|
| OP001 | 12.0; 2.79 | 538 | 96.4 | 558 |
| OP002 | 8.0; 1.86 | 359 | ~74 | ~485 |
| OP003 | 6.0; 1.39 | 269 | ~56 | ~480 |
| OP004 | 4.8; 1.12 | 215 | 41.3 | 521 |

  At 24.45 L/mol (25 degC) SEI_CH4 and EC_CH4 are 9 % higher (609 / 529 / 524 / 568 kJ/mol) (C001, C002; E041, E042). The authors do not report SEI numerically.
- Author's efficiency: energy efficiency (Eq. 6) = (LHV of H2 + CO out) / (P_MW + LHV of CH4 converted), 71.3 % at 10 slm to 66.5 % at 25 slm (E010, E011, E014). Reproduced from the Fig. 5 composition at 22.414 L/mol (71.8 % and 67.8 %; C003, E043).

## Reporting quality

| Item | Answer | Reason and evidence IDs |
|---|---|---|
| Q1 Power measurement | partly | forward and reflected power monitored, tuner set for full coupling, but reflected power not reported; P_MW stated as a held value (E002, E003) |
| Q2 Feed definition | partly | 1:1 CO2/CH4 by MFC, no diluent; slm reference conditions and purity not stated (E003, E005) |
| Q3 Product analysis | partly | GC with water removal; calibration not described; volume change handled by forcing the carbon balance rather than a measured outlet flow or internal standard (E006, E010) |
| Q4 Balance closure | no | carbon balance forced, not reported; solid carbon and water not quantified (E010, E016) |
| Q5 Temperature | yes | OES core temperature (C2 Swan) and downstream centreline thermocouple profiles, with locations (E007, E008) |
| Q6 Controls | NA | no catalyst or plasma-off case; the authors compare with a uniform-heating energy balance and a reactor-network model (E017) |
| Q7 Repeatability | no | no repeats or error bars |
| Q8 Stability | no | time on stream and steady-state criterion not stated |
| Q9 Energy completeness | partly | no external heat; magnetron wall-plug power and cooling not reported (E002) |

- Confidence in conversion/product results: **moderate**. The GC composition and the reported conversions are mutually consistent (C003), but the carbon balance is forced and solid carbon is not quantified.
- Confidence in energy results: **lower** (BB decision, 2026-11-29, XR016; was moderate). The 2 kW is a stated forward power with the reflected power not reported, so absorbed power is not confirmed; the flow reference conditions are inferred (22.414 L/mol reproduces the authors' efficiency); no uncertainties are given and the wall-plug boundary is missing.

## Gaps and comparison limits

- Reflected microwave power not reported; P_MW taken as close to absorbed power on the authors' statement of full coupling (unclear).
- slm reference conditions not stated (reviewer assumption 22.414 L/mol, C003; +9 % at 25 degC).
- Conversion relies on a forced carbon balance; solid carbon and water are outside it (E010, E016). Kelly et al. (SRC011) report carbon formation limiting 50/50 operation at 1 kW; here 50/50 runs at 2 kW with wall deposits.
- 15 and 20 slm are figure readings (+/-2 points).
- Time on stream not reported.

## Calculations

All in [calculations.py](calculations.py).

| ID | Inputs | Formula | Result |
|---|---|---|---|
| C001 | E003 | SEI = P x 60 / Q_total (kJ/L); SEI_CH4 = P / F_CH4,in, F_CH4 = Q/2 / Vm | 12.0 / 8.0 / 6.0 / 4.8 kJ/L; 538 / 359 / 269 / 215 kJ/mol CH4 (E041) |
| C002 | C001, E011-E014 | EC_CH4 = SEI_CH4 / X_CH4 | 558 / ~485 / ~480 / 521 kJ/mol CH4 converted (E042) |
| C003 | E009, E010 | forced carbon balance on the Fig. 5 dry composition, then Eq. (6) | 10 slm X_CH4 96.2 %, X_CO2 90.6 %, eta 71.8 %; 25 slm 40.7 %, 29.7 %, 67.8 % (E043) |

## Revisions

- 2026-11-29, after the GPT cross-check (XR017): the H and C selectivities are restricted to the measured gaseous products (Eqs. 2-3), not shares of all converted H and C; wording corrected here, in short_summary.txt and in SI_2. No values change.
- 2026-11-29, XR016 (BB): energy confidence lowered from moderate to lower.

## Plasma characteristics

- Regime: the authors describe the plasma as volumetric and nearly thermal; part of the flow is thought to bypass the plasma and be reformed by mixing downstream (E017).
- Gas temperature: C2 Swan band temperature 5900 K at 10 slm to 5000 K at 25 slm, line of sight at the Surfaguide centre, rotational and vibrational temperatures equal (E008); downstream centreline thermocouple 1108-649 K (E007).
- Other diagnostics: plasma photographs (Fig. 2); reactor-network model (modelling).
