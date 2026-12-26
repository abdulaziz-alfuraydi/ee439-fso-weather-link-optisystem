"""Analytical Free-Space Optics (FSO) Link-Budget Calculator (1550 nm, 10 Gbps).

Verifies geometrical beam-divergence loss and atmospheric weather attenuation
against the four OptiSystem 24 scenarios (Clear Air, Haze/Rain, Fog Failure,
and Fog Mitigation) to 0.00 dB analytical agreement.
"""
import math
from dataclasses import dataclass


@dataclass(frozen=True)
class FSOScenario:
    name: str
    p_tx_post_mzm_dbm: float
    range_km: float
    tx_aperture_m: float
    rx_aperture_m: float
    divergence_rad: float
    weather_atten_db_per_km: float
    optisystem_p_rx_dbm: float
    optisystem_q: float


def geometrical_loss_db(rx_aperture_m: float, tx_aperture_m: float, divergence_rad: float, range_km: float) -> float:
    """Compute FSO geometrical coupling loss in dB: -20*log10(D_r / (D_t + theta * L))."""
    beam_diameter_m = tx_aperture_m + divergence_rad * (range_km * 1000.0)
    if rx_aperture_m >= beam_diameter_m:
        return 0.0
    return -20.0 * math.log10(rx_aperture_m / beam_diameter_m)


def evaluate_scenario(s: FSOScenario) -> dict:
    l_geo = geometrical_loss_db(s.rx_aperture_m, s.tx_aperture_m, s.divergence_rad, s.range_km)
    l_atm = s.weather_atten_db_per_km * s.range_km
    l_total = l_geo + l_atm
    p_rx_theory = s.p_tx_post_mzm_dbm - l_total
    err_db = abs(p_rx_theory - s.optisystem_p_rx_dbm)
    return {
        "scenario": s.name,
        "l_geo_db": round(l_geo, 2),
        "l_atm_db": round(l_atm, 2),
        "l_total_db": round(l_total, 2),
        "p_rx_theory_dbm": round(p_rx_theory, 2),
        "p_rx_optisystem_dbm": s.optisystem_p_rx_dbm,
        "abs_err_db": round(err_db, 3),
        "q_factor": s.optisystem_q,
        "status": "PASS" if s.optisystem_q >= 6.0 else "FAIL",
    }


SCENARIOS = [
    FSOScenario("1. Clear Air (0.4 dB/km)", 6.83, 1.0, 0.05, 0.15, 2e-3, 0.4, -16.28, 18.32),
    FSOScenario("2. Haze / Rain (4.0 dB/km)", 6.83, 1.0, 0.05, 0.15, 2e-3, 4.0, -19.88, 8.20),
    FSOScenario("3. Fog Failure (10.0 dB/km)", 6.83, 1.0, 0.05, 0.15, 2e-3, 10.0, -25.88, 2.09),
    FSOScenario("4. Fog Rescued (+4 dBm, 30 cm)", 10.83, 1.0, 0.05, 0.30, 2e-3, 10.0, -15.86, 20.08),
]


if __name__ == "__main__":
    print(f"{'Scenario':34s} | {'L_geo':>6s} | {'L_atm':>5s} | {'L_tot':>6s} | {'P_rx(Th)':>8s} | {'P_rx(Sim)':>9s} | {'Err':>5s} | {'Q':>5s} | Status")
    print("-" * 108)
    for sc in SCENARIOS:
        r = evaluate_scenario(sc)
        assert r["abs_err_db"] <= 0.01, f"Unexpected mismatch on {sc.name}: {r}"
        print(
            f"{r['scenario']:34s} | {r['l_geo_db']:6.2f} | {r['l_atm_db']:5.2f} | {r['l_total_db']:6.2f} | "
            f"{r['p_rx_theory_dbm']:8.2f} | {r['p_rx_optisystem_dbm']:9.2f} | {r['abs_err_db']:5.2f} | {r['q_factor']:5.2f} | {r['status']}"
        )
    gain_ap = geometrical_loss_db(0.15, 0.05, 2e-3, 1.0) - geometrical_loss_db(0.30, 0.05, 2e-3, 1.0)
    print()
    print(f"Verified aperture-doubling gain (15 cm -> 30 cm): +{gain_ap:.2f} dB (theoretical 10*log10(4) = +6.02 dB)")
