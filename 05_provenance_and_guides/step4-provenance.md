# Cr paper — Step 4 provenance (RIPL-3 neighbours + MACS references)

Date: 2026-11-25.

## MACS30 references (complete)

| Source | 50Cr MACS30 (mb) | 53Cr MACS30 (mb) |
|---|---|---|
| n_TOF, this work (Pérez-Maroto et al. 2026, Table 6) | 35.0(24) | 30.9(22) |
| Activation @ CNA HiSPANoS (Pérez-Maroto et al. 2025, Phys. Lett. B, doi:10.1016/j.physletb.2025.139360; paper Table 6 + ref [23]) | 37.1(20) | – |
| JEFF-3.3 (paper Table 6) | 38.2 | 25.9 |
| CENDL-3.2 (paper Table 6) | 37.7 | 31.5 |
| INDEN (paper Table 6) | 45.0 | 51.7 |
| KADoNiS v0.3 recommended (exp-astro.de/kadonis, MACS table, retrieved 2026-11-25) | 49 ± 13 | 58 ± 10 |

Notes:
- The n_TOF MACS30 uses the measured cross section below 100 keV plus an
  extrapolation to 300 keV with JEFF-3.3 (50Cr: 34.3 mb) or CENDL-3.2
  (50Cr: 35.6 mb) — paper text p. 12–13.
- KADoNiS v0.3 (2009, Dillmann et al.) is the version served at
  exp-astro.de/kadonis. Its 50Cr/53Cr values (49±13, 58±10 mb) are
  HIGHER than the new n_TOF values and higher than all the libraries
  except INDEN for 53Cr.
- The EXFORTABLES files labelled "Kadonis" (20-pt curves, 5–100 keV)
  are TALYS-2.03 calculations, NOT the KADoNiS database: they give
  43.2 mb (50Cr) and 53.9 mb (53Cr) at kT=30 keV. Do NOT quote them as
  KADoNiS. Same for the "Gamgam" files (2-pt TALYS curves).
- 53Cr context from the paper (p. 14–15): the n_TOF cross section is on
  average 35% larger than JEFF-3.3 (thus VIII.0, JENDL-5), 10% lower
  than CENDL-3.2, 60% lower than INDEN (thus VIII.1); MACS30 agrees
  with CENDL-3.2 and is 70% larger than INDEN's.

## Average parameters from the MF2 lists (computed 2026-11-25)
Method: ENDF/B-VIII.1 MF2 s-wave levels inside the RRR
(50Cr: 62 levels, 5.6–780.7 keV; 53Cr: 91 levels, 4.1–549.9 keV).
D0 = (E_last − E_first)/(N−1); S0 = <Gamma_n^0>/D0 with
Gamma_n^0 = Gamma_n/sqrt(E); <Gamma_g> = mean Gamma_g of s-wave levels.
These are EVALUATED-library values, not independent references — the
paper's comparison targets are the RIPL-3 / Mughabghab values below.

| Quantity | 50Cr | 53Cr |
|---|---|---|
| D0, whole RRR | 12.71 keV | 6.06 keV |
| D0, 1–100 keV only | 17.86 keV (n=6) | 6.46 keV (n=15) |
| D0 per J | J=0.5: 12.71 keV (n=62) | J=1: 14.48 keV (n=38); J=2: 10.47 keV (n=53) |
| S0 | 2.98e-4 | 1.217e-3 |
| <Gamma_g> s-wave | 1.112 eV | 2.473 eV |

Caveats:
- 50Cr <Gamma_g> is dominated by the adopted value: 43 of the 62
  in-RRR s-wave levels carry Gamma_g = 1.13 eV exactly. It is an
  adopted average, not a measured mean.
- 53Cr J values: 38 rows store J = −1 (presumably tentative J=1);
  per-J D0 for J=1 uses |J|. The negative-sign meaning is unverified
  against the ENDF-6 manual.
- D0 is energy-dependent (50Cr: 17.9 keV in 1–100 keV vs 12.7 keV over
  the whole RRR) — the paper should quote D0 in energy bins or state
  the range, not a single number over 0–783 keV.

## RIPL-3 reference values — DONE 2026-11-25 (retrieval date 2026-11-25)
Source: IAEA RIPL-3, RESONANCES segment, https://www-nds.iaea.org/RIPL-3/
Files (copied to `ripl3/`): `resonances0.dat` (22 KB, s-wave, 2009-08-09),
`resonances1.dat` (9.4 KB, p-wave, 2009-02-15). Values below were read
from the online retrieval table AND re-parsed by Finix from the .dat
files themselves — they agree exactly. Format per resonances.readme:
Z, El, A, Io, Bn [MeV], D [keV], dD, S [1e-4], dS, <Γγ> [meV], dΓγ, Ref.

### 50Cr / 53Cr (RIPL-3)
| Quantity | 50Cr | 53Cr |
|---|---|---|
| Bn [MeV] | 9.261 | 9.719 |
| D0 [keV] | 12.5 ± 1.20 | 6.70 ± 0.60 |
| S0 [1e-4] | 3.80 ± 0.40 | 5.10 ± 1.00 |
| <Γγ> s-wave [meV] | 1100 ± 400 | 1400 ± 500 |
| D1 [keV] | 3.70 ± 0.30 | 3.06 ± 0.20 |
| S1 [1e-4] | 0.68 ± 0.12 | 0.49 ± 0.09 |
| <Γγ> p-wave [meV] | 970 ± 300 | 560 ± 160 |
| Refs | s: 07I, p: 06M | s: 07I, p: 06M |

### Neighbours (s-wave D0 / S0 / <Γγ>; p-wave D1 / S1 / <Γγ>)
- 46Ti: 25.0±4.00 / 2.60±0.60 / 1400±400; p —. 47Ti: 1.75±0.25 /
  2.80±0.60 / 1200±400; p —. 48Ti: 2.08±0.25 / 4.00±1.30 / 2300±140;
  p 8.70±0.87 / 1.21±0.34 / 430±210. 49Ti: 4.00±0.80 / 3.00±0.50 /
  810±240; p —. 50Ti: 24.9±1.60 / 0.00±0.00 / — (D0 estimated from D1);
  p 8.30±0.53 / 0.54±0.10 / 270±90.
- 50V: 2.00±0.10 / 4.50±0.80 / 600±200; p —. 51V: 4.00±0.60 /
  7.10±1.50 / 1500±300; p 1.70±0.14 / 1.3±0.3 / 490±130.
- 55Mn: 2.30±0.40 / 4.40±0.60 / 750±150; p 1.20±0.15 / 0.3±0.10 / 400±100.
- 54Fe: 20.5±1.40 / 6.60±1.00 / 1600±700; p 5.00±0.50 / 0.42±0.08 /
  500±100. 56Fe: 25.4±2.20 / 2.30±0.60 / 920±410; p 7.70±0.50 /
  0.41±0.06 / 500±150. 57Fe: 7.05±0.70 / 5.00±0.70 / 1850±500;
  p 2.40±0.40 / 0.42±0.08 / 750±250. 58Fe: 21.6±2.60 / 3.65±1.25 /
  1130±110; p 5.03±0.30 / 0.85±0.14 / 365±105.
- 58Ni: 13.4±0.90 / 3.20±0.60 / 2030±800; p 3.20±0.37 / 0.48±0.06 /
  690±300. 60Ni: 13.8±0.90 / 2.40±0.50 / 1120±200; p 3.85±0.31 /
  0.63±0.07 / 680±60. 61Ni: 2.10±0.15 / 2.75±0.55 / 2000±500; p —.
  62Ni: 16.0±3.00 / 2.70±0.60 / 910±270; p —. 64Ni: 23.6±3.00 /
  3.00±0.80 / 1400±700; p 6.50±0.90 / 0.70±0.15 / —.
- Also in the Cr query (NOT neighbours per Claude — 52Cr is N=28 magic):
  52Cr s: 32.0±3.50 / 3.30±0.50 / 2000±500; p: 10.3±0.60 / 0.43±0.06 /
  700±300. 54Cr s: 50.0±8.00 / 2.30±0.70 / 1500±500; p: 10.5±0.50 /
  0.75±0.12 / 600±200.
- **Thermal capture cross section is NOT in RIPL-3** (no such column in
  either file) — take it from Mughabghab's Atlas or an evaluated library,
  do not invent it.

### Step-2 comparison: our numbers vs RIPL-3 (the paper's first result)
n_TOF-derived values computed by Finix from Tables 7/8 CSVs (2026-11-25);
MF2-derived from ENDF/B-VIII.1 s-wave lists inside the RRR.

| Quantity | n_TOF (this work) | MF2 VIII.1 (evaluated) | RIPL-3 | Verdict |
|---|---|---|---|---|
| 50Cr D0 | 22.3 keV (n=5, noisy) | 12.71 keV (n=62) | 12.5 ± 1.2 | MF2 matches RIPL; n_TOF alone too noisy |
| 50Cr S0 | 9.8e-4 (n=1 fitted, meaningless) | 2.98e-4 mean; 3.93e-4 below 100 keV | 3.80 ± 0.40e-4 | MF2 below-100-keV matches RIPL |
| 50Cr <Γγ> s | 1.609 eV fitted (n=4) | 1.112 eV | 1.100 ± 0.400 eV | n_TOF a bit high — driven by the 3.226 eV level; without it 1.05 eV, matches |
| 53Cr D0 | 6.96 keV (n=14) | 6.06 keV (n=91) | 6.70 ± 0.60 | all three consistent |
| 53Cr S0 | 1.65e-3 fitted (n=4, noisy) | 1.217e-3 mean; median 3.03e-4 | 5.10 ± 1.00e-4 | means run high — a few very wide levels dominate (Γn^0 up to 90 eV in MF2); median below RIPL. S0 is the shakiest number — report with care |
| 53Cr <Γγ> s | **1.245 eV (n=14, all fitted)** | **2.473 eV** | **1.400 ± 0.500 eV** | **n_TOF matches RIPL; VIII.1 is ~75% ABOVE the n_TOF value — headline finding #2 (same story as 50Cr's 5.581 keV level: VIII.1's wholesale Γγ revision is not supported by the new measurement)** |

Note on 53Cr S0: the MF2 mean is pulled up by a handful of very broad
levels (top Γn^0: 90.1, 69.4, 55.6, 52.4 eV). The median (3.03e-4) sits
below RIPL. Do not quote the mean alone in the paper without this caveat.
The 50Cr <Γγ> story is the same pattern in miniature: one dominant level
(5.581 keV, Γγ=3.226 eV) lifts the 5-level mean; the other four average
1.05 eV.
