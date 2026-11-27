# Cr paper — Step 1 provenance (digitized Tables 7 and 8)

Date: 2026-11-25. Source: Pérez-Maroto et al. 2026, EPJ A 62:5
(perez-maroto-2026.pdf, open-access Springer PDF, 19 pp).
Parser: digitize_tables.py (regex over pdftotext -layout output).

## Files
- table7_50Cr_resonances.csv — 33 resonances
- table8_53Cr_resonances.csv — 51 resonances

## Columns
E_keV, E_unc_keV (absolute, from parenthetical last-digit uncertainty),
J, l, Gamma_g_eV, Gamma_g_unc_eV, Gamma_g_status,
Gamma_n_eV, Gamma_n_unc_eV, Gamma_n_status, Corr_pct,
Kgamma_eV, Kgamma_unc_eV, footnote_markers, footnote_meaning.

Status rule (paper footnote): a width with no uncertainty was NOT fitted —
it was adopted from an evaluated library. So status = fitted iff uncertainty present.

## Verified counts (parser output, cross-checked by hand against the PDF text)
- 50Cr: 33 total, s-wave (l=0) = 5 at 5.581, 37.57, 55.13, 64.85, 94.95 keV;
  p-wave = 28. Gamma_n fitted 5/33; Gamma_g fitted 29/33; flagged rows 7.
- 53Cr: 51 total, s-wave = 14 at 4.033, 5.677, 6.857, 8.210, 19.71, 25.90,
  27.28, 29.49, 65.51, 73.60, 74.53, 86.99, 93.64, 94.56 keV;
  p-wave = 37. Gamma_n fitted 10/51; Gamma_g fitted 44/51; flagged rows 11.
- Matches Claude's hand count (~5 and ~14 s-wave) and the paper's own
  totals (33 and 51 resonances).

## Consequence for the S0 rule (Claude guideline: S0 only from fitted Gamma_n)
- 50Cr s-wave: only 1 of 5 levels has a fitted Gamma_n (5.581 keV, 1636 eV).
- 53Cr s-wave: only 4 of 14 levels have a fitted Gamma_n.
- So a fitted-only S0 for 50Cr rests on a single level — D0/S0 for 50Cr
  from n_TOF alone cannot be a headline result; needs the library lists
  (step 2) to enlarge the sample.

## Ambiguity left as-is (not resolved silently)
- Rows carrying two adoption markers (e.g. Table 7, 24.08 keV "+@";
  Table 8, 95.98 keV "+@") list both source libraries in footnote_meaning.
  The paper's legend says each marker means "Gamma_g and Gamma_n from X",
  so which width came from which library is not determinable from the
  table alone — check Sect. 4.3 / the SAMMY input if it matters.
- Corr. (%) is blank (–) where the paper shows a dash.
- Kgamma uncertainties are as printed; Kgamma is a derived quantity.

## Footnote legends (from the paper)
Table 7: +) JEFF-3.3; @) CENDL-3.2; †) JEFF-3.1; •) Energy discrepancy;
  ∗) Removed from JEFF-3.2.
Table 8: +) JEFF-3.3; @) CENDL-3.2; †) INDEN; •) Energy discrepancy;
  ∗) Not included in CENDL-3.2.
