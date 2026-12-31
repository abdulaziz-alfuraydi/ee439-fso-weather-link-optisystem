# 10 Gbps Free-Space Optics (FSO) Weather-Resilient Link (`OptiSystem 24` + `Python`)

[![EE 439 FSO CI](https://github.com/abdulaziz-alfuraydi/ee439-fso-weather-link-optisystem/actions/workflows/ci.yml/badge.svg)](https://github.com/abdulaziz-alfuraydi/ee439-fso-weather-link-optisystem/actions/workflows/ci.yml)

**Author:** Abdulaziz Mohammed Alfuraydi — B.Sc. Electrical Engineering (Communications & Electronics), Majmaah University (Expected Jan 2027)  
**Stack:** `OptiSystem 24` · `Python 3` · `1550 nm C-Band FSO` · `Link-Budget Physics`

![FSO Link Architecture](docs/figures/01_FSO_Architecture.png)

---

## 1. Engineering Scope

Design, analytical verification, and weather stress-testing of a **`10 Gbps`**, **`1550 nm`**, **`1 km`** Free-Space Optics (FSO) communication link in **OptiSystem 24** (`PRBS → NRZ → CW Laser + MZM → FSO Channel → PIN Photodiode → 7.5 GHz Bessel LPF → 3R Regenerator → BER Analyzer`).

- Verifies geometrical divergence loss (`L_geo = -20 log10(D_r / (D_t + θL))`) plus atmospheric Mie-scattering attenuation to **`0.00 dB` agreement** between Python theory and OptiSystem 24 Optical Power Meters.
- Stress-tests the baseline link (`10 dBm` laser, `15 cm` receiver aperture, `2 mrad` divergence) until `10 dB/km` moderate fog collapses the eye (`Q = 2.09`, `BER = 1.85%`).
- Rescues the link in the exact same `10 dB/km` fog by engineering **`+10.02 dB`** of extra scenario margin (`+4.00 dB` TX power to `14 dBm` at eye-safe `1550 nm` C-band + `+6.02 dB` from doubling receiver diameter `15 cm → 30 cm`), restoring **`Q = 20.08`** against the `Q ≥ 6` design criterion *(simulation-to-theory parity, not outdoor field measurement)*.

---

## 2. Verified Weather Scorecard (`0.00 dB` Theory-to-Simulation Match)

| Scenario Model | Weather Attenuation | Setup (`P_laser / D_r`) | `P_Tx → P_Rx` (`OPM`) | Loss (`Sim / Theory`) | `Max Q-Factor` | Status (`Q ≥ 6`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `models/FSO_1_Clear_Air.osd` | `0.4 dB/km` (Clear Air) | `10 dBm / 15 cm` | `+6.83 → -16.28 dBm` | `23.11 / 23.11 dB` | **`18.32`** | **PASS** |
| `models/FSO_2_Haze_Rain.osd` | `4.0 dB/km` (Haze / Rain) | `10 dBm / 15 cm` | `+6.83 → -19.88 dBm` | `26.71 / 26.71 dB` | **`8.20`** | **PASS** |
| `models/FSO_3_Fog_Fail.osd` | `10.0 dB/km` (Fog) | `10 dBm / 15 cm` | `+6.83 → -25.88 dBm` | `32.71 / 32.71 dB` | **`2.09`** (`BER = 1.85%`) | **FAIL** |
| `models/FSO_4_Fog_Fixed.osd` | `10.0 dB/km` (Fog + Fix) | `14 dBm / 30 cm` | `+10.83 → -15.86 dBm` | `26.69 / 26.69 dB` | **`20.08`** | **RESCUED / PASS** |

---

## 3. Eye-Diagram Comparison & Weather Sweep

![FSO Weather Eye Diagrams](docs/figures/02_FSO_Weather_Eyes_Comparison.png)

![FSO Attenuation Sweep and Mitigation Scorecard](docs/figures/03_FSO_Attenuation_and_Fix_Scorecard.png)

---

## 4. Run Analytical Verification

```bash
python scripts/fso_link_budget.py
python -m unittest discover -s tests -v
```
