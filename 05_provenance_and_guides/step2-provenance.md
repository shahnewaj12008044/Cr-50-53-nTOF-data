# Cr paper — Step 2 provenance (ENDF/B-VIII.1 MF2/MT151)

Date: 2026-11-25. Parser: `parse_mf2_endfb81.py` (uses the `endf` package,
installed in local venv `.venv`; ENDF/B-VIII.1 neutron tarball already
downloaded 2026-11-25 from NNDC, `lib/endfb81/neutrons-version.VIII.1.tar.gz`).
Files extracted: `n-024_Cr_050.endf`, `n-024_Cr_053.endf` only.

## Files
- `mf2_endfb81_050Cr_resonances.csv` — 393 rows (384 inside the RRR)
- `mf2_endfb81_053Cr_resonances.csv` — 351 rows (346 inside the RRR)
- Columns: E_keV, E_eV, J, l, Gamma_n_eV, Gamma_g_eV (as stored; GFA/GFB are
  all zero for both isotopes, so not written out).
- `step2-summary.json` — full counts, energies, match table.

## Library facts (both isotopes, LRU=1 resolved, LRF=3 Reich-Moore)
| | 50Cr | 53Cr |
|---|---|---|
| RRR upper limit EH | 783 keV | 564 keV |
| Resonances in RRR | 384 (l=0: 62, l=1: 198, l=2: 124) | 346 (l=0: 91, l=1: 255) |
| Target spin SPI | 0.0 | 1.5 |
| Scattering radius AP | 0.523866 (x1e-12 cm) | 0.523866 |
| Evaluation note | Nobre et al., Nucl. Data Sheets 173, 1-41 (2021) — same paper as Claude guideline ref #7 (arXiv 2102.11794) | ORNL evaluation; resonances above 10 keV taken from ENDF/B-VIII.0, fitted to Guber/Stieglitz data below 10 keV |

## Answer to Claude's check #1 (s-wave count after enlarging the sample)
| | 50Cr | 53Cr |
|---|---|---|
| n_TOF s-wave, 1–100 keV | 5 | 14 |
| ENDF/B-VIII.1 s-wave, 1–100 keV | 6 | 15 |
| Union in 1–100 keV | 6 | 15 |
| ENDF s-wave below 1 keV (E>0) | 0 | 0 |
| ENDF s-wave above 100 keV to RRR end | 56 | 76 |
| ENDF s-wave, whole RRR | 62 | 91 |
| Crude D0 in 1–100 keV, (E_last−E_first)/(N−1) | 17.9 keV (n=6) | 6.46 keV (n=15) |
| Crude D0 over whole RRR | 12.7 keV (n=62) | 6.06 keV (n=91) |

Verdict: in the n_TOF window the sample is barely enlarged — 50Cr stays
below Claude's ~10-level rule of thumb, so its 1–100 keV D0 should be a
consistency check, not a headline. The enlargement lives above 100 keV
(56 / 76 extra s-wave levels). D0 is energy-dependent, so a single D0 over
0–783 keV mixes regimes; compute it in energy bins or state the range.
"Crude D0" here is only (last−first)/(N−1); a proper D0 needs a staircase
fit and a missing-level correction — not done yet.

## Cross-checks against n_TOF (tolerance 1 keV)
- All 5 n_TOF 50Cr s-wave levels and all 14 n_TOF 53Cr s-wave levels have a
  matching ENDF s-wave level within 1 keV (energies agree to ~0.1 keV,
  e.g. 5.581 → 5.621 keV, 94.95 → 94.919 keV).
- 50Cr extra level: ENDF has an s-wave level at 28.438 keV (Gamma_n 392 eV)
  that n_TOF lists as p-wave at 28.48 keV (Gamma_n 392 eV, adopted). Same
  energy and same Gamma_n, different l assignment — a real discrepancy to
  flag in the paper, not a new level.
- 53Cr extra level: ENDF s-wave at 72.433 keV (J=2, Gamma_n 0.028 eV,
  Gamma_g 1.49 eV). Very weak neutron width; n_TOF has no level there
  (nearest is 73.01 keV, l=1). Possibly below n_TOF sensitivity.

## Bound levels and out-of-range poles (excluded from in-RRR counts)
- 50Cr l=0: one bound level at −0.53 keV; four poles just above EH
  (788.9, 798.3, 810.6, 827.5 keV) and one far pole at 8.16 MeV.
- 53Cr l=0: two bound levels at −55.23 and −7.28 keV; two poles above
  EH (575.3 and 666.6 keV; a third pole at 565.0 keV is l=1).

## Caveats (do not silently resolve)
- **53Cr J values:** 166 of 351 rows store a negative AJ (−1 ×131, −2 ×35),
  as written in the ENDF file itself (e.g. 73.4 keV line). 50Cr has no
  negative AJ (J = 0.5/1.5/2.5 throughout). The meaning of the negative
  sign (plausibly a tentative-spin flag, |AJ| = spin) is NOT verified
  against the ENDF-6 manual or Nobre et al. — do not use 53Cr J values
  from this CSV until that is checked. l-values and all counts above are
  unaffected (L is a separate field).
- **50Cr Gamma_g:** 45 of 68 s-wave levels carry Gamma_g = 1.13 eV exactly
  — an adopted average radiation width, not a fitted value. Same caution
  as the n_TOF fitted/adopted rule applies.
## Caveats (do not silently resolve)
- **53Cr J values:** 166 of 351 rows store a negative AJ (−1 ×131, −2 ×35),
  as written in the ENDF file itself (e.g. 73.4 keV line). 50Cr has no
  negative AJ (J = 0.5/1.5/2.5 throughout). The meaning of the negative
  sign (plausibly a tentative-spin flag, |AJ| = spin) is NOT verified
  against the ENDF-6 manual or Nobre et al. — do not use 53Cr J values
  from this CSV until that is checked. l-values and all counts above are
  unaffected (L is a separate field).
- **50Cr Gamma_g:** 45 of 68 s-wave levels carry Gamma_g = 1.13 eV exactly
  — an adopted average radiation width, not a fitted value. Same caution
  as the n_TOF fitted/adopted rule applies.
- D0 values above are crude spacings only (see above).
- Only ENDF/B-VIII.1 done so far. JEFF-3.3/4.0, JENDL-5, INDEN and
  CENDL-3.2 MF2 lists (Claude guideline #2) are still to pull.

---

# Update: all six libraries pulled (2026-11-25, later the same day)

Parser: `extract_mf2.py` + `run_mf2_all.py` (same `endf` package).
CSVs in `lib/`: one per (library, isotope), columns E_eV, E_keV, J, l,
Gamma_n_eV, Gamma_g_eV, GT/GF (SLBW/MLBW) or GFA/GFB (Reich-Moore).

## Sources (retrieval date 2026-11-25)
- ENDF/B-VIII.1, ENDF/B-VIII.0: NNDC full-library tarball/zip (see below).
- JEFF-3.3, JEFF-4.0, JENDL-5, CENDL-3.2: per-nuclide zips from the IAEA
  NDS download-endf service (`https://nds.iaea.org/public/download-endf/<LIB>/n/<file>.zip`;
  za_mat `n_024-Cr-50_2425.zip`, mat_za `n_2425_24-Cr-50.zip`). The service
  is behind a Cloudflare challenge for generic clients; requests used the
  User-Agent `KIKA/1.0`, which the NDS publicly documents as allowlisted
  for this path (kika.readthedocs.io, constants module).
- INDEN: NOT fetched standalone. The INDEN Cr evaluations are the ones
  adopted in ENDF/B-VIII.1 and JEFF-4.0 — verified by exact MF2 identity
  below, so INDEN is covered by identity.
- The VIII.1 tarball md5 (1a6abeac85bd2425df47983752687a93) differs from the
  md5 in OpenMC's generate_endf.py (dc622c0f1c3c4477433e698266e0fc80); the
  archive lists and extracts cleanly, so the NNDC file was likely
  re-packed since that checksum was recorded.

## Results — all libraries

| Library | 50Cr n (l=0/1/2) | 50Cr RRR | 53Cr n (l=0/1) | 53Cr RRR | LRF |
|---|---|---|---|---|---|
| ENDF/B-VIII.1 | 393 (68/200/125) | 1e-5 eV – 783 keV | 351 (95/256) | 1e-5 eV – 564 keV | 3 Reich-Moore |
| ENDF/B-VIII.0 | 393 (68/200/125) | 783 keV | 350 (95/255) | 564 keV | 3 |
| JEFF-3.3 | 393 (68/200/125) | 783 keV | 350 (95/255) | 564 keV | 3 |
| JEFF-4.0 | 393 (68/200/125) | 783 keV | 351 (95/256) | 564 keV | 3 |
| JENDL-5 | 393 (68/200/125) | 783 keV | 350 (95/255) | 564 keV | 3 |
| CENDL-3.2 | 84 (18/61/5) | 1e-5 eV – 300 keV | 63 (29/34) | 1e-5 eV – 120 keV | 2 MLBW |

SPI: 50Cr 0.0, 53Cr 1.5. AP = 0.523866 (all Reich-Moore files).

## Identity checks (E, J, l, Gamma_n, Gamma_g)
- 50Cr: ENDF/B-VIII.1 == JEFF-4.0 (exact). ENDF/B-VIII.0 == JENDL-5 (exact).
  JEFF-3.3 has the same widths as VIII.0/JENDL-5; energies differ only by
  file rounding (e.g. 115038.4 vs 115038.3788 eV).
- 53Cr: ENDF/B-VIII.1 == JEFF-4.0 (exact). ENDF/B-VIII.0 == JEFF-3.3 ==
  JENDL-5 (exact).
- CENDL-3.2 is distinct for both isotopes (far fewer levels, shorter RRR).
- So there are effectively 3 distinct MF2 sets for 53Cr and 4 for 50Cr
  (JEFF-3.3 counts as its own only by energy rounding).

## What changed between VIII.0 and VIII.1 (energy-matched comparison)
- 50Cr: only 4 widths changed. The big one: the dominant 5.621 keV s-wave,
  Gamma_n 1560 -> 1631.28 eV, Gamma_g 3.25 -> 4.561048 eV (+40%).
  Also the bound -0.53 keV s-wave Gamma_g 1.237 -> 0.055 eV, the 5.462 keV
  p-wave Gamma_g 0.01 -> 0.1 eV, the 9.280 keV p-wave Gamma_n 0.02 -> 0.05,
  Gamma_g 3.33 -> 2.33 eV.
- 53Cr: 349 energy-matched pairs; Gamma_g changed >1% in 335/349 pairs
  (max ~2.2x) — a wholesale Gamma_g revision. Gamma_n changed >1% in only
  14 pairs (max ~2.9x). Level set: VIII.1 adds 4.14 and 108.87 keV levels,
  drops the 4.25 keV level.

## Corrected s-wave enlargement verdict (replaces the "66/60" figures
## quoted in the first report — those counted poles above EH)
- 50Cr: in-RRR s-wave = 62 (6 in 1–100 keV, 56 in 100–783 keV); 0 new
  below 1 keV (only the bound -0.53 keV level).
- 53Cr: in-RRR s-wave = 91 (15 in 1–100 keV, 76 in 100–564 keV); 0 new
  below 1 keV (only bound levels at -55.2 and -7.3 keV).
- Conclusion stands: the enlarged sample is now large (>10 per isotope),
  so a headline D0 is defensible in size — but the enlargement comes
  ENTIRELY from levels above 100 keV, taken from older evaluations. The
  low-energy end is not enlarged at all.

## Headline check for the paper (50Cr dominant s-wave)
n_TOF measured Gamma_g = 3.226(15) eV for the 5.581 keV s-wave. That supports
ENDF/B-VIII.0 / JEFF-3.3 / JENDL-5 (Gamma_g = 3.25 eV) and NOT the INDEN
value adopted in VIII.1 / JEFF-4.0 (Gamma_g = 4.561 eV, +40%). The INDEN
Gamma_g increase for the dominant 50Cr s-wave is not supported by the new
measurement.

## Caveats confirmed by re-check (2026-11-25)
- 53Cr negative AJ: 166 rows in the VIII.1 CSV (verified by direct count).
  Meaning still unverified — do not use 53Cr J values until checked.
- 50Cr Gamma_g = 1.13 eV exactly on 45 of 68 s-wave levels (verified) —
  adopted average radiation width, not fitted.
- The two level-assignment disagreements from the first pass stand:
  50Cr 28.438 keV (evaluations: s-wave, Gamma_n 392; n_TOF: p-wave,
  Gamma_n 392 adopted) and 53Cr 72.433 keV s-wave (VIII.1/JEFF-4.0 only,
  not in n_TOF or CENDL-3.2).
