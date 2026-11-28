# 08_figure_data — files behind the manuscript figures

These files lived only in the local work directory (not in folders 01–07).
They are the direct inputs to the paper's figures — see
`figure-list-claude.md` in the work dir for the full figure list
(Claude, 2026-11-28) with data sources per figure.

- `kernel/` — radiative-kernel tables per library (Fig. 2) + `kernel_comparison.csv`
  (medians, match counts). Only the three library families are included
  (VIII.0, VIII.1, CENDL-3.2); the other six files duplicate them.
- `binned_capture.csv` — n_TOF binned-average (n,gamma), 10-keV bins (Fig. 5).
- `wang_screen_50Cr_n2n_ld2str5.csv` — Wang-screened 50Cr (n,2n) EXFOR points
  with TALYS ld2 str5 values (Fig. 3a).
- `talys/sweep/` — TALYS 2.26 sweep outputs used in Figs 3–4:
  xs000000.tot = (n,gamma), xs010000.tot = (n,p), xs200000.tot = (n,2n).
- `talys/constr/` — PSF-constrained primaries, full grid 0.1–60 MeV (Fig. 4).
- `talys/scan/` — gamgamadjust scans on the 1–101 keV grid (Fig. 5 baselines
  and grey lines; 53Cr_ld4_str8_gg1.0/total.tot for Fig. 7b).
- `talys/lowE-constr/` — NEW 2026-11-28: PSF-constrained (n,gamma) on the
  1–101 keV grid, run on local TALYS 2.26 because no constrained curve existed
  below 100 keV (Fig. 5 constrained panels). Inputs copied from `constr/`,
  energy grid changed to 0.001–0.101 MeV.
- `talys/sigtot/` — TALYS total cross sections, total.tot (Fig. 7).
- `exfor_sigtot/` — EXFOR sigma_tot files for Fig. 7 (natCr and 53Cr).

TALYS version: 2.26 (talys.out banner). The "TALYS-2.24" string inside .tot
headers is a data-source tag, not the code version.
