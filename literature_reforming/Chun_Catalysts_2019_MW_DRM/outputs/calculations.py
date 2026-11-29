"""Reviewer calculations for SRC030 (Chun, Shin, Ma, Yang & Hong 2019, Catalysts 9, 292; corrected in Catalysts 9, 543).

Run: python3 calculations.py
Inputs (evidence IDs): 3 kW microwave power, reflected < 1% (E003); CO2 15 + CH4 15 L/min (E004); measured outlet
flows of CO2, CH4, H2 and CO without and with the catalyst (E009); reported conversions, efficiency and mass rates
(E010-E012). Flow reference conditions are not stated: 22.414 L/mol (0 degC, 1 atm) reproduces the authors'
efficiencies (C004) and is used; 24.45 L/mol (25 degC) is shown as a sensitivity.
"""

P_KW = 3.0
Q_IN = {"CO2": 15.0, "CH4": 15.0}                    # L/min (E004)
LHV = {"H2": 241.8, "CO": 283.0, "CH4": 802.3}         # kJ/mol
M = {"H2": 2.016, "CO": 28.010}                        # g/mol

# OP: label, outlet flows L/min (E009), reported X_CO2, X_CH4, eta (E010, E011)
OPS = {
    "OP001 plasma only": (dict(CO2=10.06, CH4=8.6, H2=11.91, CO=10.71), 32.9, 42.7, 36.8),
    "OP002 plasma + Ni catalyst": (dict(CO2=4.61, CH4=2.82, H2=16.54, CO=21.1), 69.3, 81.2, 62.1),
}
CONC = {"OP001 plasma only": dict(CO2=0.234, CH4=0.20, H2=0.277, CO=0.249),     # dry outlet fractions (E008)
        "OP002 plasma + Ni catalyst": dict(CO2=0.098, CH4=0.06, H2=0.352, CO=0.449)}


def run():
    for op, (out, x_co2_r, x_ch4_r, eta_r) in OPS.items():
        x_co2 = 1 - out["CO2"] / Q_IN["CO2"]                        # C001
        x_ch4 = 1 - out["CH4"] / Q_IN["CH4"]
        c_bal = (out["CO2"] + out["CH4"] + out["CO"]) / (Q_IN["CO2"] + Q_IN["CH4"])          # C002
        h_bal = (2 * out["H2"] + 4 * out["CH4"]) / (4 * Q_IN["CH4"])
        o_bal = (2 * out["CO2"] + out["CO"]) / (2 * Q_IN["CO2"])
        q_out = [out[s] / CONC[op][s] for s in out]                  # total dry outlet flow implied by each species
        print(f"{op}: C001 X_CO2 {x_co2:.1%} (rep. {x_co2_r}), X_CH4 {x_ch4:.1%} (rep. {x_ch4_r}); "
              f"C002 balances C {c_bal:.1%}, H {h_bal:.1%}, O {o_bal:.1%}; "
              f"outlet {min(q_out):.1f}-{max(q_out):.1f} L/min from the four species")
        for vm in (22.414, 24.45):
            f = {s: v / vm / 60 for s, v in out.items()}             # mol/s out
            f_ch4_in = Q_IN["CH4"] / vm / 60
            sei = P_KW / f_ch4_in                                    # kJ/mol CH4 fed (C003)
            ec = sei / x_ch4                                         # kJ/mol CH4 converted (C003)
            eta = (f["H2"] * LHV["H2"] + f["CO"] * LHV["CO"]) / (P_KW + f_ch4_in * LHV["CH4"])   # Eq. (6), CH4 injected (C004)
            h2_kg_h = f["H2"] * 3600 * M["H2"] / 1000                  # C005
            co_kg_h = f["CO"] * 3600 * M["CO"] / 1000
            print(f"   Vm {vm}: SEI {P_KW * 60 / 30:.1f} kJ/L; C003 SEI_CH4 {sei:.0f} kJ/mol, EC_CH4 {ec:.0f} kJ/mol CH4 "
                  f"converted; C004 Eq. 6 eta {eta:.1%} (rep. {eta_r}%); C005 H2 {h2_kg_h:.3f} kg/h "
                  f"({h2_kg_h * 1000 / P_KW:.1f} g/kWh), CO {co_kg_h:.2f} kg/h")


if __name__ == "__main__":
    run()
