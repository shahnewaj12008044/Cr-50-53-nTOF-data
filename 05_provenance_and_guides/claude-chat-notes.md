# Claude chat notes — Cr project (from the shared chat, read 2026-11-25)

Source: https://claude.ai/share/33ceafc5-efa0-48b5-bfc0-69206dbf55c2
24 messages (12 user + 12 Claude), Sep 2 – Nov 25, 2026. The two PDFs
attached in the chat (parent paper, NURER_44) are hidden in the shared
view and were NOT re-downloaded from here — Finix already has the parent
paper PDF locally. Two interactive visuals (Sep 20) are also hidden.

## What is new here vs the data-collection guidelines already saved
(Those guidelines are in `claude-data-guidelines.md`.)

- EXFOR entry 23680: entered Feb 2026, updated Aug 2026 (Claude, Sep 2).
  Live EXFOR check 2026-11-25 confirms: 12 reactions, 14 datasets,
  9 subentries; capture yield 1–100 keV (250 + 10,000 pts per isotope),
  resonance parameters, derived MACS at 30 keV.
- D0 rough estimates (Claude, Sep 2, from counting Tables 7/8):
  ~15 keV (50Cr), ~7–8 keV (53Cr).
- Resonance campaigns before n_TOF (Claude, Nov 2): 50Cr — Stieglitz 1971,
  Beer & Spencer 1975, Kenny 1977, Brusegan 1986 (4 old + n_TOF = 5);
  53Cr — those four + Guber 2011 (ORELA) + an unpublished ORELA
  transmission (Harvey) + n_TOF = 6. Old ones mostly thick samples
  (multiple-scattering problems).
- Neighbours (Claude, Nov 2): transferable = smooth trends (strength
  functions, GSF shape, D0/<Γγ> systematics — RIPL-3, Mughabghab;
  52Cr, 54Cr, 55Mn, Fe). NOT transferable = individual resonances.
  **52Cr is NOT a neighbour** (N=28 magic, behaves differently).
  50Cr (even-even) and 53Cr (odd, s-wave J=1 and 2 sequences) differ
  from each other too. Use: neighbours = prior, n_TOF = likelihood
  (Bayesian shrinkage).
- Resonance-region tools beyond TALYS (Claude, Nov 2): SAMMY (ORNL/RSICC;
  check Bangladesh access early), CONRAD (CEA, Bayesian + covariance,
  request access), NJOY2016 (RECONR/BROADR) or openmc.data for
  reconstruction from resonance parameters (NOT fitting — easiest open
  route). Refit needs raw capture yield + covariance; EXFOR 23680 HAS
  yield (verify). Without it, refit = copying the n_TOF team's work.
- 2026 CPC paper: a new evaluation of ALL Cr isotopes from 571 EXFOR
  datasets. (Claude, Nov 2 — find and cite/check it.)
- Nobre's evaluation improved the 50,53Cr s-wave cluster R-matrix
  analysis and used EMPIRE for the fast region.
- Software stack (Claude, Sep 2, priority order): Geant4 first (CERN-native,
  n_TOF's own chain, most transferable for NucPhys/CERN/GSI/GANIL);
  TALYS-2.2 + T6 (TASMAN, TEFAL, TARES); NJOY21 (ENDF → multigroup/ACE);
  Geant4 + ROOT; OpenMC (no export-control barrier from Bangladesh,
  reads NJOY ACE files; k_eff on HEU-COMP-INTER-005 / PU-MET-INTER-002);
  SAMMY (RSICC); FISPACT-II only for activation/transmutation claims.
- NURER_44 warnings (Claude, Sep 2): point-wise TENDL vs EXFOR in the
  resonance region is invalid (resonance misalignment + broadening);
  the −60.6% "underestimation" at 0.249–0.269 MeV is likely ONE misplaced
  resonance; abstract claims "fully analytical, no black-box" but Table 3
  reports Random Forest/XGBoost/GBM/SVR; RMSE quoted in barns without
  stating the channel. Do not inherit any of it.
- 8-step roadmap (Claude, Sep 20 / Oct 7): 1 extract 4 avg params;
  2 compare vs RIPL-3/Mughabghab; 3 TALYS sweep ldmodel 1–6 × strength 1–9
  (54 runs/isotope, 100 keV–60 MeV); 4 constrain (gnorm to <Γγ>, LD params
  to D0); 5 validate vs EXFOR fast region; 6 MACS check (astro y);
  7 ML as parameter inference (optional); 8 write, submit Annals of
  Nuclear Energy, arXiv same day.
- 5 figures (2 panels each, 50Cr + 53Cr): 1 cumulative resonance count
  (D0); 2 reduced neutron widths (S0); 3 model spread + constrained +
  EXFOR, (n,γ); 4 same for (n,p) and (n,2n); 5 MACS30 comparison.
- TALYS output files: (n,γ) xs000000.tot; (n,p) xs010000.tot;
  (n,2n) xs200000.tot. Each run ~10 s, ~100 rows, 2 columns (E, xs).
  54 runs/isotope ≈ 11,000 rows total ≈ 300 KB CSV.
- Journal: Annals of Nuclear Energy (best realistic Q1 target). EPJ A
  strongest prestige but hostile to ML-as-regression. PRC: don't.
  Target was submitted + arXiv by end Oct 2026 — PASSED.
  (For EMJM, submitted + arXiv with manuscript number is enough;
  Q1 review takes 2–6 months, publication before applications impossible.)
- EMJM: NucPhys, coordinator Univ. of Sevilla; Guerrero (corresponding
  author) at Sevilla/CNA, cguerrero4@us.es — email him a short specific
  message ONCE Step-2 numbers are in hand, not before. Cite the CNA
  HiSPANoS activation paper (PLB 2025) properly.
- ENDF/B-VIII.1 extended Cr model calculations 20 → 65 MeV for fusion;
  FENDL adopted those files. NEA HPRL entry that motivated the
  measurement: https://www.oecd-nea.org/jcms/pl_68884/24-cr-53-n-g
- Pérez-Maroto PhD thesis: https://cds.cern.ch/record/2920339
  (covariances, per-detector systematics, intermediate results).
- Claude's own correction (Nov 2): he first said all four average
  parameters were easy to get — that was overstated. 50Cr D0 from 5 levels
  has ~20–25% uncertainty; S0 cannot come from n_TOF alone for 50Cr
  (only ~1 fitted Γn); <Γγ> is fine (most Γγ fitted). He admits this
  was his mistake.
- Out of scope (explicit): point-wise RRR comparison; natural Cr;
  52Cr/54Cr as subjects; transfer learning; ENDF-6 file; criticality
  benchmarks; any 14-MeV fusion claim not computed.
- The Oct 29 + Nov 25 messages repeat the two titles and the memory
  (already saved in MEMORY.md); the Nov 25 data-collection guidelines
  are the ones in `claude-data-guidelines.md`.
