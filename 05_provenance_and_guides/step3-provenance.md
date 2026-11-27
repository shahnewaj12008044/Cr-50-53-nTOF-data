# Cr paper — Step 3 provenance (EXFOR fast-region inventory)

Date: 2026-11-25. Source: EXFORTABLES (Arjan Koning's EXFOR-derived
tabular database), GitHub main branch, fetched 2026-11-25.
Files in `exfor/<ISO>_<MT>/` (73 files); parsed by
`parse_exfor_inventory.py` -> `exfor/inventory.csv`.
EXFORTABLES layout (from its tutorial): `n/<Element><Mass>/xs/<MT>/`,
one file per EXFOR data table, named
`n-<target>-MT<mt>-<Author>-<entry><subentry>.<year>`.

## Caveat — snapshot age (important)
Every measurement file says `X4 source: IAEA-NDS C5 file, database
version 2023-08-08`. The inventory is therefore complete only through
**August 2023**. Any EXFOR data compiled after that date is MISSING here
— including the n_TOF 2026 data (EXFOR entry 23680) and any 2024-2026
entries. A live-EXFOR check (browser) is needed to catch post-2023 data.
The `Kadonis` and `Gamgam` files carry no X4 source version and say
`source: TALYS-2.03`: they are TALYS-2.03 calculations stored under
pseudo-author names, NOT measurements and NOT the KADoNiS database.
(The 20-point "Kadonis" curve gives 43.2 mb at kT=30 keV for 50Cr and
53.9 mb for 53Cr; the real KADoNiS v0.3 recommended MACS30 are 49±13 mb
and 58±10 mb — see step4-provenance.md.)

## What "dataset" means here
One EXFOR subentry = one dataset. Files with an `A001` suffix are a
second table of the SAME subentry (same data point repeated), so they are
NOT counted twice. Counts below are distinct subentries; distinct
EXFOR entries are given in brackets.

## Inventory — fast region (>100 keV = 0.1 MeV)

| Isotope | (n,g) MT102 | (n,p) MT103 | (n,a) MT107 | (n,2n) MT16 | (n,inl) MT4 |
|---|---|---|---|---|---|
| 50Cr | **4** fast datasets [4 entries] (+6 below-100-keV-only measurements) | **0** — no data | **1** — Khromyleva 2018 | **25** fast [23 entries] | **1** — Vanpatter 1962 |
| 53Cr | **4** fast datasets [4 entries] (+1 below-only measurement) | **18** fast [17 entries] | **1** — Khromyleva 2018 | **0** — no data | **1** — Vanpatter 1962 |

## Per-channel detail

### 50Cr (n,g) — 4 fast datasets
- Stieglitz 1971, sub 10074044: 5002 pts, 39.6 eV – 771 keV, 121 pts >100 keV.
  The resonance-region dataset (fine structure).
- Stieglitz 1971, sub 10074056: 11 pts, 15–175 keV, 2 pts >100 keV.
- Kenny 1977, sub 30393006: 13 pts, 5.5–175 keV, 2 pts >100 keV.
- YIJUNXIAA (Xia) 2002, sub 32648002: 6 pts, 50 keV – 1.05 MeV, 5 pts >100 keV.
- Below 100 keV only: Kapchigashev 1964 (44+16 pts, 29 eV–57 keV);
  Decorte 1988, Farina/Arbocco 2014 (x2), Simonits 1984 (single thermal
  points, 0.0253 eV). TALYS-2.03 calculations (not measurements, not
  KADoNiS): "Kadonis" 2024 curve (5–100 keV) and "Gamgam" 2024 (5–10 keV).

### 53Cr (n,g) — 4 fast datasets
- Guber 2011 (ORELA), sub 14324006: 20932 pts, 100 eV – 600 keV,
  4095 pts >100 keV. The dominant fast-region dataset.
- Stieglitz 1971, sub 10074048: 4728 pts, 39.6 eV – 198 keV, 55 pts >100 keV.
- Stieglitz 1971, sub 10074058: 11 pts, 15–175 keV, 2 pts >100 keV.
- Kenny 1977, sub 30393018: 16 pts, 4.5–225 keV, 3 pts >100 keV.
- Below 100 keV only: Kapchigashev 1964 (35 pts, 29 eV–57 keV).
  TALYS-2.03 calculations: "Kadonis" 2024, "Gamgam" 2024.

### 50Cr (n,p) — 0 datasets
No MT103 directory exists for 50Cr in EXFORTABLES. (To confirm against
live EXFOR — the (n,p) channel may exist only on natural Cr.)

### 53Cr (n,p) — 18 fast datasets [17 entries]
All above 100 keV (threshold ~4.8 MeV). Mostly single 14-MeV activation
points. Energy-dependent datasets: Fessler 1998 (19 pts, 11.6–21.1 MeV),
Smith 1981 (23 pts, 4.82–9.34 MeV — the only one covering the threshold
region), Kasugai 1998 (6 pts, 13.4–14.9 MeV), Viennot 1991 (4 pts).

### 50Cr (n,2n) — 25 fast datasets [23 entries]
All at 13.5–38.5 MeV (threshold ~13.5 MeV). Mostly single 14-MeV points.
Energy-dependent: Bormann 1965 (9 pts, 13.6–19.6 MeV), Ikeda 1988
(7 pts), Ghorai 1987 (5 pts), Uwamino 1992 (25 pts, 14.5–38.5 MeV),
Zhou 2005 (4 pts).

### 53Cr (n,2n) — 0 datasets
No MT16 directory exists for 53Cr in EXFORTABLES. (To confirm against
live EXFOR.)

### (n,a) — 1 dataset each isotope
Khromyleva 2018: 50Cr 14 pts, 4.7–7.2 MeV; 53Cr 7 pts, 4.5–7.15 MeV.
Single dataset per isotope — per Claude's rule, drop from the claims
unless live EXFOR finds more.

### (n,inl) MT4 — 1 dataset each isotope
Vanpatter 1962: 10 pts, 0.98–3.31 MeV (both isotopes). Single dataset,
1962 — per Claude's rule, drop from the claims unless live EXFOR finds
more. (Note: MT51/52 level-specific inelastic data also exist — 50Cr
MT51, 53Cr MT51+MT52 — not inventoried here; the paper's TALYS
validation should state whether it uses MT4 or the level data.)

## Verdict for the paper (Claude's check #2)
- Usable fast-region channels: 50Cr (n,g) [4], 50Cr (n,2n) [25],
  53Cr (n,g) [4], 53Cr (n,p) [18].
- Drop or flag as single-source: 50Cr (n,a) [1], 53Cr (n,a) [1],
  50Cr (n,inl) [1], 53Cr (n,inl) [1].
- No data: 50Cr (n,p) [0], 53Cr (n,2n) [0].
- The (n,g) fast-region validation rests on very few datasets: for 50Cr
  essentially Stieglitz 1971 (+ Xia 2002 above 0.5 MeV); for 53Cr
  essentially Guber 2011 (+ Stieglitz 1971).
- All of the above is EXFOR-as-of-Aug-2023. Post-2023 data (incl. the
  n_TOF entry 23680) must be added from the live database.

## Entry 23680 — NOT in EXFORTABLES
No file in any of the 8 MT directories carries subentry 23680xxxx.
It must be checked in the live EXFOR database (browser task pending).
Claude's guideline says entry 23680 holds the n_TOF Tables 7/8 data.

## Live EXFOR verification (2026-11-25, database version 2026-11-24)
Live searches at www-nds.iaea.org/exfor (X4sSearch5). Corrections and
additions to the snapshot inventory above:

### Entry 23680 — CONFIRMED as the n_TOF 2026 measurement
- Targets 50Cr AND 53Cr; first author P. Pérez-Maroto et al.; EPJ A 62:5
  (2026), doi:10.1140/epja/s10050-025-01767-3. Entered 2026-02-07,
  updated 2026-08-27.
- Holds BOTH resonance parameters and cross sections: capture yield
  (RYL) 1–100 keV (50Cr: 250 pts + 10,000 pts; 53Cr: 251 pts + 10,000 pts),
  resonance parameters (50Cr 4 datasets, 53Cr 4 datasets), derived MACS
  at 30 keV (1 pt each). 12 reactions, 14 datasets, 9 subentries
  (001 common + 002–009). The 10,000-pt yield files are the raw capture
  yield — the refit material Claude asked to verify.
- So the n_TOF data IS in EXFOR and machine-readable; the Tables 7/8
  digitization can be cross-checked against subentries 23680006/23680007.

### 50Cr (n,p) — 6 datasets, but NO plain SIG cross section
Entries 41118 (Klochkova 1994, DERIV SIG 1 pt + DA DERIV 6 pts, 14.1 MeV),
20004 (Allan 1961, DA 2×1 pt + (N,N+P)/(N,P) ratio, 14.0 MeV),
41780 (Kopatch 2024, (N,P) spectrum ratio, 14.1 MeV). For TALYS SIG
validation the snapshot's "0" still stands.

### 53Cr (n,2n) — confirmed ZERO datasets.

### (n,α) — 53Cr has a 2nd dataset the snapshot missed
Foroughi 1972, entry 20832, sub 20832014, (N,A) DA, 1 pt at 5.85 MeV.
50Cr still 1 dataset (Khromyleva 2018 SIG). For SIG validation both
isotopes remain effectively single-source (Khromyleva only).

### (n,inl) — total SIG is Vanpatter-only, BUT partial-level data exists
- Total (N,INL),,SIG: Vanpatter 1962 only (both isotopes, 10 pts,
  0.98–3.31 MeV) — snapshot correct for the total.
- Broader (n,inl) search (incl. partial-level/angle/gamma data):
  50Cr 11 datasets / 7 entries (Korzh 1975, Fedorov 1973, Karatzas 1978,
  Tessler 1975, Coles 1971, Voss 1975 SIG,G 1,778 pts); 53Cr 20 datasets /
  8 entries (incl. Larson 1989, nine gamma-production datasets).
- Revised verdict: total-(n,inl) validation rests on one 1962 dataset,
  but level-specific inelastic data (MT51/52) exists and should be
  inventoried separately before the TALYS validation step.

### (n,γ) post-Aug-2023 additions
- 50Cr: entry 23680 (5 datasets) + Losa 2024, entry 31872 (2 datasets,
  spectrum-averaged SIG at 1 MeV, LR-0 field).
- 53Cr: entry 23680 only (5 datasets).
- No other 2024–2026 (n,γ) datasets for either isotope.
