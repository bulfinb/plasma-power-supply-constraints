"""Reviewer calculations for SRC029 (Sun, Lee & Bak 2021, J. CO2 Util. 46, 101464).

Run: python3 calculations.py
Inputs (evidence IDs): 2 kW microwave power, CH4:CO2 = 1:1, total 10-25 slm (E003, E005); conversions from the
text at 10 and 25 slm and from Fig. 7a at 15 and 20 slm (E011-E014); author energy efficiency Eq. (6) (E010);
dry outlet mole fractions read from Fig. 5 at 10 and 25 slm (E009, approximate, +/-0.01).
"slm" reference conditions are not stated: 22.414 L/mol (0 degC, 1 atm) reproduces the authors' energy efficiency
(C003) and is used; 24.45 L/mol (25 degC) is shown as a sensitivity.
"""

EV = 96.485                                   # kJ/mol per eV/molecule
P_KW = 2.0                                    # microwave power (E003)
LHV = {"H2": 241.8, "CO": 283.0, "CH4": 802.3}  # kJ/mol

# OP: (label, total slm, X_CH4, X_CO2, author eta %, origin)   (E011-E014)
OPS = [
    ("OP001", 10, 0.964, 0.907, 71.3, "text"),
    ("OP002", 15, 0.74, 0.59, 69.5, "Fig. 7 (approx.)"),
    ("OP003", 20, 0.56, 0.42, 67.5, "Fig. 7 (approx.)"),
    ("OP004", 25, 0.413, 0.306, 66.5, "text"),
]
# Fig. 5 dry mole fractions (approx.) for the balance check (E009)
FIG5 = {10: dict(CO=0.475, H2=0.475, CO2=0.025, CH4=0.010, C2H2=0.010),
        25: dict(CO=0.225, H2=0.287, CO2=0.255, CH4=0.215, C2H2=0.015)}


def core(slm, x_ch4, vm):
    f_ch4 = slm / 2 / vm / 60                     # mol/s CH4 fed (1:1 feed)
    sei_ch4 = P_KW / f_ch4                        # kJ/mol CH4 fed (C001)
    sei_gas = P_KW * 1000 * 60 / (slm * 1000)     # kJ/L of total feed (= J/mL)
    sei_ev = P_KW / (slm / vm / 60) / EV          # eV per molecule of total feed
    return f_ch4, sei_ch4, sei_ch4 / x_ch4, sei_gas, sei_ev   # EC_CH4 (C002)


def fig5_check(slm, vm):
    """C003: conversions and Eq. (6) energy efficiency from the Fig. 5 composition, with the carbon balance forced
    (as the authors did, E010). Per mol CH4 fed: carbon in = 2 (CH4 + CO2)."""
    y = FIG5[slm]
    n_out = 2 / (y["CO"] + y["CO2"] + y["CH4"] + 2 * y["C2H2"])   # dry mol out per mol CH4 fed
    x_co2, x_ch4 = 1 - y["CO2"] * n_out, 1 - y["CH4"] * n_out
    f = slm / 2 / vm / 60
    num = f * n_out * (y["H2"] * LHV["H2"] + y["CO"] * LHV["CO"])
    eta = num / (P_KW + f * x_ch4 * LHV["CH4"])
    return x_ch4, x_co2, eta, y["H2"] / y["CO"]


def run():
    for op, slm, x_ch4, x_co2, eta_a, origin in OPS:
        print(f"{op} {slm} slm, X_CH4 {x_ch4:.1%}, X_CO2 {x_co2:.1%} ({origin}); author eta {eta_a}%")
        for vm in (22.414, 24.45):
            f, sei, ec, sei_gas, sei_ev = core(slm, x_ch4, vm)
            print(f"   Vm {vm}: CH4 {f * 60:.4f} mol/min; SEI {sei_gas:.1f} kJ/L ({sei_ev:.2f} eV/molecule); "
                  f"C001 SEI_CH4 {sei:.0f} kJ/mol; C002 EC_CH4 {ec:.0f} kJ/mol CH4 converted")
    for slm in FIG5:
        for vm in (22.414, 24.45):
            x_ch4, x_co2, eta, h2co = fig5_check(slm, vm)
            print(f"C003 {slm} slm, Vm {vm}: from Fig. 5 X_CH4 {x_ch4:.1%}, X_CO2 {x_co2:.1%}, "
                  f"Eq. (6) eta {eta:.1%}, H2/CO {h2co:.2f}")


if __name__ == "__main__":
    run()
