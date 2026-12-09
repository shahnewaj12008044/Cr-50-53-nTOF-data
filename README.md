# Chromium-50/53 neutron data — re-analysis of the n_TOF measurement

Data package for the paper "Neutron capture on 50Cr and 53Cr from the n_TOF
resonance parameters: library comparison, average parameters,
statistical-model limits and a test evaluation", a re-analysis of the
n_TOF 50,53Cr(n,γ) resonance measurement of Pérez-Maroto et al. 2026,
*European Physical Journal A* 62:5
(doi:10.1140/epja/s10050-025-01767-3).

Prepared for Md Shahnewaj Al Hasan, Department of Physics,
University of Chittagong, Bangladesh. Data collected November 2026;
figure data added November–December 2026.

## What this package is

The digitised n_TOF resonance tables (Tables 7 and 8 of the parent
paper) cross-checked against EXFOR, resonance lists from six evaluated
libraries, EXFOR fast-region data, RIPL-3 reference values, provenance
notes, the scripts that built the tables, NJOY reconstructions and
MACS30 values, and the files behind the paper's figures (TALYS runs,
kernel and binned-capture tables).

The paper re-analyses the n_TOF resonance parameters, compares them
with the evaluated libraries, tests TALYS statistical-model calculations
against the data, and builds a test evaluation from the resonance
parameters. Its re-analysis finds six radiative-kernel entries in the
published tables that are inconsistent with the tabulated resonance
widths; the corrected values are given in the paper. (The test
evaluation files themselves are not in this repository yet; they will
be added before publication.)

## Licence

Code and scripts: MIT License (see `LICENSE`).
Data files: Creative Commons Attribution 4.0 International (CC BY 4.0)
(see `LICENSE-DATA-CC-BY-4.0.txt`).

## Folder map

| Folder | Contents |
|---|---|
| `01_ntof_tables/` | The n_TOF resonance tables digitised from the parent paper (Tables 7 and 8), the EXFOR cross-check table, plus the extracted text of the parent paper (`paper.txt`) |
| `02_evaluated_libraries/` | Resonance lists (MF2/MT151) for 50Cr and 53Cr from 6 evaluated libraries |
| `03_exfor/` | EXFOR fast-region (>100 keV) experimental data for 50Cr and 53Cr, plus the inventory table |
| `04_ripl3/` | RIPL-3 reference average resonance parameters (D0, S0, S1, <Γγ>) for 50Cr, 53Cr and neighbours |
| `05_provenance_and_guides/` | Provenance notes for every step (source, version, retrieval date, method, caveats) and the EXFOR selection rules |
| `06_scripts/` | The Python scripts used to build the CSVs — reuse or adapt them |
| `07_njoy_results/` | NJOY library MACS30 values and reconstructed cross-section curves |
| `08_figure_data/` | Files behind the paper's figures: kernel tables, binned capture, TALYS runs, total cross sections |
| `09_figures/` | Figure captions and the figure-plotting script |

---

## 01 — n_TOF tables (the anchor data)

- `table7_50Cr_resonances.csv` — 33 resonances of 50Cr (1–100 keV)
- `table8_53Cr_resonances.csv` — 51 resonances of 53Cr (1–100 keV)
- `exfor23680_resonances.csv` — the same 84 resonances as stored in
  EXFOR entry 23680 (subentries 23680006/23680007), parsed from the
  entry text. Digitisation verified: 0 errors in 84 rows on energy,
  dE, J, l, Γγ value, Γn value, and the fitted-vs-adopted flag.
- `paper.txt` — plain-text extraction of the parent paper (the PDF itself is open access at doi:10.1140/epja/s10050-025-01767-3 and is not stored in this repo)

**CSV columns:** E_keV, E_unc_keV, J, l, Gamma_g_eV, Gamma_g_unc_eV,
Gamma_g_status, Gamma_n_eV, Gamma_n_unc_eV, Gamma_n_status, Corr_pct,
Kgamma_eV, Kgamma_unc_eV, footnote_markers, footnote_meaning.

**CRITICAL — fitted vs adopted:** a width with NO uncertainty was NOT
fitted by n_TOF — it was adopted from an evaluated library (footnotes:
+ = JEFF-3.3, @ = CENDL-3.2, † = JEFF-3.1 / INDEN). The `*_status`
columns say `fitted` or `adopted`. **Compute S0 only from fitted Γn,
and say so in the paper.** Counts: 50Cr Γn fitted 5/33, Γγ fitted 29/33;
53Cr Γn fitted 10/51, Γγ fitted 44/51. s-wave (l=0): 50Cr = 5 levels,
53Cr = 14 levels. s-wave fitted Γn: only 1/5 (50Cr) and 4/14 (53Cr) —
so a fitted-only S0 for 50Cr rests on ONE level.

---

## 02 — Evaluated libraries (MF2/MT151 resonance lists)

One CSV per library per isotope (12 files). **Columns:** E_eV, E_keV, J,
l, Gamma_n_eV, Gamma_g_eV, GT_eV, GF_eV, GFA_eV, GFB_eV.

Libraries: ENDF/B-VIII.0, ENDF/B-VIII.1, JEFF-3.3, JEFF-4.0, JENDL-5,
CENDL-3.2. (INDEN is not a separate file — its Cr evaluation is adopted
into ENDF/B-VIII.1 and JEFF-4.0, verified by exact identity.)

**Key facts (see `step2-provenance.md` for the full analysis):**
- In-resonance-region s-wave levels: 50Cr = 62, 53Cr = 91. NO library
  adds a positive-energy s-wave level below 1 keV — the enlargement
  comes entirely from levels above 100 keV.
- Resonance-region upper limits: 50Cr 783 keV, 53Cr 564 keV (Reich-Moore
  files); CENDL-3.2 much lower (300 / 120 keV).
- Identities: VIII.1 == JEFF-4.0 (exact); VIII.0 == JENDL-5 (exact);
  VIII.0 == JEFF-3.3 for 53Cr. CENDL-3.2 is distinct.
- **Headline finding #1:** n_TOF measured Γγ = 3.226(15) eV for the
  5.581 keV s-wave level of 50Cr. This supports ENDF/B-VIII.0 / JEFF-3.3 /
  JENDL-5 (Γγ = 3.25 eV), NOT the INDEN value in VIII.1 / JEFF-4.0
  (Γγ = 4.56 eV, +40%).
- **Caveats:** 53Cr J values — 166 of 351 rows store a NEGATIVE spin
  (plausibly a tentative-spin flag; meaning NOT verified against the
  ENDF-6 manual — do not use 53Cr J values until checked). 50Cr Γγ —
  45 of 68 s-wave levels carry Γγ = 1.13 eV exactly (an adopted average,
  not fitted). Two level-assignment disagreements vs n_TOF are flagged
  in the provenance file (50Cr ~28.4 keV: s-wave in libraries, p-wave
  in n_TOF; 53Cr 72.4 keV s-wave level present only in VIII.1/JEFF-4.0).

---

## 03 — EXFOR fast-region data (above 100 keV)

- `inventory.csv` — **start here.** One row per dataset: isotope,
  reaction (MT), author, year, EXFOR entry/subentry, energy range,
  number of points, points above 100 keV.
- `Cr050_<MT>/` and `Cr053_<MT>/` — the raw EXFORTABLES data files
  (73 files). **Folder naming:** each subfolder is named
  `<isotope>_<MT>_<channel>` so the reaction is readable at a glance,
  e.g. `Cr050_102_n_gamma` = 50Cr (n,γ), `Cr050_016_n_2n` = 50Cr (n,2n),
  `Cr053_103_n_p` = 53Cr (n,p), `Cr050_107_n_alpha` = 50Cr (n,α),
  `Cr050_004_n_inl` = 50Cr (n,inl). (The original EXFORTABLES layout
  used bare `Cr050_<MT>` names; the channel suffix was added for
  readability. File names inside still carry the original MT codes.)
  File name format: `n-<target>-MT<mt>-<Author>-<entry><subentry>.<year>`.
  Each file: header comments (author, year, subentry, source) + columns
  E [MeV], dE, xs [mb], dxs, Normalisation.
- `n-Cr050.list`, `n-Cr053.list` — per-target file lists.

**Counts (distinct subentries with data above 100 keV; live-EXFOR
verified 2026-11-25, database version 2026-11-24):**

| Channel | 50Cr | 53Cr |
|---|---|---|
| (n,γ) MT102 | 4 (+ n_TOF entry 23680, + Losa 2024 entry 31872) | 4 (+ n_TOF entry 23680) |
| (n,p) MT103 | 0 plain SIG cross sections (6 datasets exist but only derived/angular/ratio data) | 18 |
| (n,α) MT107 | 1 | 1 (+ 1 old angular point, Foroughi 1972) |
| (n,2n) MT16 | 25 | 0 (confirmed) |
| (n,inl) MT4 total | 1 (Vanpatter 1962) | 1 (Vanpatter 1962) |

**Usable for TALYS validation:** 50Cr (n,γ) + (n,2n); 53Cr (n,γ) + (n,p).
**Single-source (drop or flag):** both (n,α), both (n,inl) total.
**No data:** 50Cr (n,p), 53Cr (n,2n).
**Note:** partial-level inelastic data (MT51/52) DOES exist — 50Cr 11
datasets, 53Cr 20 datasets — but was not inventoried here; inventory it
separately if the validation uses level data instead of total (n,inl).

**Caveats:** the EXFORTABLES snapshot is EXFOR as of **August 2023** —
post-2023 data is missing from the raw files (the live check above
fills the gap). **The files named "Kadonis"/"Gamgam" are TALYS-2.03
CALCULATIONS, not the KADoNiS database — never quote them as KADoNiS.**
One subentry = one dataset; files ending in `A001` are a second table
of the SAME subentry (do not double-count). **Entry 23680 is the n_TOF
2026 data** (both isotopes; capture yield 1–100 keV, 250 + 10,000 points
per isotope; resonance parameters; MACS at 30 keV; entered 2026-02-07,
updated 2026-08-27) — use it to cross-check Tables 7/8.

**Selection rules** (decided BEFORE looking at results — see
`exfor-selection-rules.md`): only enriched 50Cr/53Cr data validates a
single isotope; natural-Cr or 52Cr data cannot. Superseded/discrepant
entries to be dropped must be decided and recorded before the
validation, not after.

---

## 04 — RIPL-3 reference values

- `resonances0.dat` — s-wave average parameters (296 nuclides)
- `resonances1.dat` — p-wave average parameters (82 nuclides)
- Format per file header: Z, El, A, Io, Bn [MeV], D [keV], dD, S [1e-4],
  dS, <Γγ> [meV], dΓγ, Ref. D0/S0/<Γγ> are in `resonances0.dat`;
  D1/S1/<Γγ> in `resonances1.dat`. Values were re-parsed from these
  files and match the online table exactly.

| Quantity | 50Cr | 53Cr |
|---|---|---|
| D0 [keV] | 12.5 ± 1.20 | 6.70 ± 0.60 |
| S0 [1e-4] | 3.80 ± 0.40 | 5.10 ± 1.00 |
| <Γγ> s-wave [meV] | 1100 ± 400 | 1400 ± 500 |
| D1 [keV] | 3.70 ± 0.30 | 3.06 ± 0.20 |
| S1 [1e-4] | 0.68 ± 0.12 | 0.49 ± 0.09 |
| <Γγ> p-wave [meV] | 970 ± 300 | 560 ± 160 |

Neighbour values (Ti, V, Mn, Fe, Ni, A≈46–64) are in the same files —
see `step4-provenance.md` for the full neighbour table. **Thermal
capture cross section is NOT in RIPL-3** — take it from Mughabghab's
Atlas (book, via institution) or an evaluated library.

**Step-2 comparison (our numbers vs RIPL-3 — the paper's first result):**
D0 is consistent everywhere (n_TOF 53Cr D0 = 6.96 keV vs RIPL 6.70±0.60;
MF2 50Cr D0 = 12.71 vs RIPL 12.5±1.2). **Headline finding #2:** n_TOF
<Γγ> for 53Cr s-wave = 1.245 eV (14 levels, all fitted) matches RIPL
1.400±0.500 eV — but the ENDF/B-VIII.1 MF2 mean is 2.473 eV, ~75% ABOVE
the n_TOF value. VIII.1's wholesale Γγ revision for 53Cr is not
supported by the new measurement (same story as finding #1).
**S0 is the shakiest number:** means run high because a few very wide
levels dominate (53Cr MF2 top reduced widths 90, 69, 56, 52 eV; median
3.03e-4 is BELOW RIPL's 5.10e-4). Report S0 with the median and the
small-n caveat, never the mean alone.

**MACS30 references (also in `step4-provenance.md`):** n_TOF 35.0(24) mb
(50Cr) / 30.9(22) mb (53Cr); CNA activation 37.1(20) mb (50Cr);
JEFF-3.3 38.2 / 25.9; CENDL-3.2 37.7 / 31.5; INDEN 45.0 / 51.7;
KADoNiS v0.3 (real database, exp-astro.de/kadonis) 49±13 / 58±10 mb.

---

## 05 — Provenance and guides (READ THESE FIRST, after this README)

- `step1-provenance.md` — Table 7/8 digitisation: method, verified
  counts, fitted/adopted rule, footnote legends, ambiguities.
- `step2-provenance.md` — MF2 pulls: sources, download method
  (IAEA download-endf service, User-Agent "KIKA/1.0"), parser bug and
  fix, identity checks, RRR limits, all counts.
- `step3-provenance.md` — EXFOR inventory: source, counting rule,
  snapshot-age caveat, live-EXFOR verification and corrections.
- `step4-provenance.md` — MACS references, MF2-derived averages,
  RIPL-3 values, neighbour table, Step-2 comparison table.
- `exfor-selection-rules.md` — EXFOR inclusion/exclusion rules,
  decided before the inventory results were examined.

---

## 06 — Scripts (Python 3)

- `digitize_tables.py` — parses the paper PDF text into Tables 7/8 CSVs.
- `extract_mf2.py` + `run_mf2_all.py` — parse ENDF MF2/MT151 into CSVs
  (uses the `endf` PyPI package; handles Reich-Moore LRF=3 and
  MLBW/SLBW LRF=1/2 key differences).
- `parse_exfor_inventory.py` — builds `inventory.csv` from the
  EXFORTABLES files.
- `verify_ripl3.py` — parses `resonances0/1.dat` and recomputes the
  MF2-derived D0/S0/<Γγ> for cross-checking.
- `diff_exfor23680.py` — parses EXFOR entry 23680 and compares it
  with the digitised Tables 7/8.

---

## 07 — NJOY results

NJOY2016 reconstructions (RECONR, 0 K) and MACS30 values for the six
libraries — see `07_njoy_results/README.md` for the full notes.

- `library_macs.csv` — MACS30 (mb) for the 6 libraries x 2 isotopes,
  at 0 K and 300 K. n_TOF reference: 50Cr 35.0(24) mb, 53Cr 30.9(22) mb.
- `curves/` — 54 CSVs, one per library x isotope x channel
  (MT1 total, MT102 (n,γ), MT103 (n,p), MT107 (n,α), MT16 (n,2n)).
- `tendl_curves/` — 10 CSVs, TENDL-2025, same columns, plus MT4 (n,inl).

Headline: CENDL-3.2 is closest to n_TOF on both isotopes; INDEN /
ENDF/B-VIII.1 is furthest (53Cr 1.71x). NJOY values run ~1.2–2.2% high
vs the parent paper's Tables 5/6 uniformly (integration-definition
difference). The NJOY PENDF work files (306 MB) are NOT included here.

---

## 08 — Figure data

Files behind the paper's figures — see `08_figure_data/README.md`.

- `kernel/` — radiative-kernel tables per library and
  `kernel_comparison.csv` (medians, match counts).
- `binned_capture.csv` — n_TOF binned-average (n,γ), 10-keV bins.
- `wang_screen_50Cr_n2n_ld2str5.csv` — Wang-screened 50Cr (n,2n)
  EXFOR points with TALYS values.
- `talys/sweep/` — TALYS sweep outputs (100 keV–60 MeV grid).
- `talys/constr/` — photon-strength-constrained primaries, full grid
  0.1–60 MeV.
- `talys/scan/` — gamma-width adjustment scans on the 1–101 keV grid.
- `talys/lowE-constr/` and `talys/lowE-constr-dense/` — constrained
  (n,γ) on the 1–101 keV grid, run on local TALYS 2.26.
- `talys/sigtot/` — TALYS total cross sections.
- `exfor_sigtot/` — EXFOR total cross-section files.

TALYS version: 2.26 (talys.out banner). The "TALYS-2.24" string inside
.tot headers is a data-source tag, not the code version.

---

## 09 — Figures

- `captions_v3.txt` — captions for the paper's figures.
- `plot_figures_v3.py` — the script that draws the figures from the
  files in `08_figure_data/`.

---

## Status

Done: steps 1–4 of the data collection (tables, libraries, EXFOR
inventory, RIPL-3), the TALYS sweep and constrained runs, the NJOY
reconstructions and MACS30 values, and the figure data.

Still to be added before publication: the test evaluation files built
from the corrected resonance parameters, and the 54-combination
low-energy TALYS sweep data (1–101 keV grid) behind the paper's
model-dependence check.

**Explicitly out of scope for this package:** point-wise comparison in
the resonance region; natural chromium; 52Cr/54Cr as subjects;
transfer learning; criticality benchmarks; any 14-MeV fusion claim
not computed. **Never compare point-wise against evaluations in the
resonance region** — use kernels, resonance integrals, MACS, or
group-averaged cross sections.

---

## Sources and retrieval dates (all 25 Nov 2026 unless noted)

- Parent paper: link.springer.com (open access), arXiv:2506.17161.
- MF2 files: NNDC ENDF/B-VIII.0/VIII.1 tarballs/zip; IAEA NDS
  download-endf service for JEFF-3.3/4.0, JENDL-5, CENDL-3.2.
- EXFOR snapshot: EXFORTABLES (Koning), GitHub main, database version
  2023-08-08. Live check: www-nds.iaea.org/exfor, database v2026-11-24.
- RIPL-3: www-nds.iaea.org/RIPL-3, RESONANCES segment, files dated 2009.
- MACS/KADoNiS: exp-astro.de/kadonis (v0.3), retrieved 2026-11-25.
- Figure data: TALYS runs and NJOY outputs, November–December 2026.
