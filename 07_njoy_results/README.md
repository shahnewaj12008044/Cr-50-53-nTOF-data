# 07_njoy_results — NJOY library MACS30 + reconstructed cross-section curves

Date: 2026-11-26. Project: n_TOF 50,53Cr(n,gamma) paper (Perez-Maroto et al.
2026, EPJ A 62:5). Full notes: `05_provenance_and_guides/step6-notes.md`
and `step7-notes.md` in the parent package (not in this folder).

## What is NJOY?
NJOY2016 is the standard nuclear-data processing code. The evaluated
libraries store resonance parameters (energies, widths), not curves.
NJOY's RECONR module reconstructs the point-wise cross-section curve
from those parameters; BROADR Doppler-broadens it to a temperature.
The curves here are the 0 K RECONR output. Integrating the (n,gamma)
curve with a Maxwellian spectrum at kT = 30 keV gives MACS30.

## Contents
- `library_macs.csv` — MACS30 (mb) for the 6 libraries x 2 isotopes,
  at 0 K and 300 K. n_TOF reference: 50Cr 35.0(24) mb, 53Cr 30.9(22) mb.
- `curves/` — 54 CSVs, one per library x isotope x channel.
  Columns: E_MeV, xs_mb. Channels: MT1 (total), MT102 (n,gamma),
  MT103 (n,p), MT107 (n,alpha), MT16 (n,2n).
- `tendl_curves/` — 10 CSVs, TENDL-2025, same columns. Channels:
  MT102/103/107/16 plus MT4 (n,inl).

## MACS30 (0 K, mb) — headline
| Library | 50Cr | 53Cr |
|---|---|---|
| ENDF/B-VIII.0 (= JEFF-3.3) | 38.81 | 26.48 |
| ENDF/B-VIII.1 (= JEFF-4.0, INDEN) | 45.80 | 52.73 |
| JENDL-5 | 38.81 | 26.70 |
| CENDL-3.2 | 38.36 | 31.87 |
| TENDL-2025 | 40.19 | 52.40 |

CENDL-3.2 is closest to n_TOF on both isotopes; INDEN/VIII.1 is
furthest (53Cr 1.71x). NJOY values run ~1.2-2.2% high vs the paper's
Table 5/6 uniformly (integration-definition difference).

## Caveats
- TENDL tables cover 0.1-30 MeV only: TENDL's MF3 is exactly zero
  above 30 MeV in the file itself. Use TENDL only to 30 MeV.
- JEFF-3.3 has no MT16/103/107 in MF3 (only MT1 and MT102) — that is
  why its curve set has 4 files, not 10.
- The NJOY PENDF work files (306 MB) are NOT included here; the CSVs
  above are the usable output. Ask if the PENDF files are needed.
