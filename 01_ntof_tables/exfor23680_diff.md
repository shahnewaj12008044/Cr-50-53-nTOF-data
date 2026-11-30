# EXFOR 23680 diff — digitised Tables 7/8 vs the EXFOR entry

Date: 2026-11-26. Source: EXFOR entry 23680, subentries 23680006 (50Cr)
and 23680007 (53Cr), retrieved from the IAEA EXFOR site via the browser
(cloud, Env 2 — no sign-in, no block). X4 text saved as PDFs and parsed
with `diff_exfor23680.py`; parsed tables in `exfor23680_resonances.csv`.
EXFOR STATUS line: "Table 7" / "Table 8" of Pérez-Maroto et al. 2026.
ASSUMED note: values adopted from JEFF-3.3, CENDL-3.2 or JEFF-3.1.

## Verdict: digitisation VERIFIED — 0 errors in 84 rows

All 33 + 51 rows match EXFOR exactly on: energy, dE, J, l, Γγ value,
Γn value, and the fitted-vs-adopted flag (EXFOR ASSUM1/ASSUM2 = our
"adopted"). Fitted counts agree with step 1: 50Cr Γγ fitted 29/33,
Γn fitted 5/33; 53Cr Γγ fitted 44/51, Γn fitted 10/51.

## The 13 differences (all paper-vs-EXFOR presentation, none a digitisation error)

### (a) Kγ listed in the paper, omitted in EXFOR — 10 rows
EXFOR's Kγ column (DATA 4) is blank exactly on the rows where BOTH
widths are adopted. The paper lists a kernel for every row.

| Isotope | E (keV) | paper Kγ (eV) |
|---|---|---|
| 50Cr | 24.08 | 0.076 |
| 50Cr | 64.08 | 0.149 |
| 50Cr | 94.95 | 0.967 |
| 53Cr | 47.79 | 0.021 |
| 53Cr | 55.27 | 0.064 |
| 53Cr | 55.87 | 0.064 |
| 53Cr | 62.39 | 0.097 |
| 53Cr | 75.67 | 0.106 |
| 53Cr | 76.62 | 0.681 |
| 53Cr | 95.98 | 0.111 |

Rule verified: Kγ is listed in EXFOR iff at least one width is fitted
(e.g. 28.48: Γγ fitted, Γn adopted → listed; 21.85: Γγ adopted,
Γn fitted → listed). Use the paper's Kγ for these rows and footnote
that EXFOR omits them.

### (b) Γγ uncertainty 10x apart — 3 rows
| Row | paper (from "value(unc)" notation) | EXFOR |
|---|---|---|
| 50Cr 40.65 keV | 0.348(16) = ±0.016 | ±0.16 |
| 53Cr 49.97 keV | 0.257(11) = ±0.011 | ±0.11 |
| 53Cr 85.80 keV | 0.193(16) = ±0.016 | ±0.16 |

Do not adjudicate here — flag for the authors (Guerrero) which is right.
The kernel inconsistency at 85.8 keV (below) is unaffected either way.

## Kγ internally inconsistent with the paper's own widths — 6 rows (REAL)

Recomputed K = g·Γn·Γγ/(Γn+Γγ), g = (2J+1)/(2(2I+1)).

| Row | listed Kγ (eV) | recomputed (eV) | ratio |
|---|---|---|---|
| 50Cr 5.464 keV | 0.61 | 0.0609 | 10.0x high |
| 50Cr 28.48 keV | 1.85 | 0.5971 | 3.1x high |
| 50Cr 37.57 keV | 0.75 | 1.8485 | 0.41x (low) |
| 50Cr 59.21 keV | 0.110 | 1.0993 | 0.10x (low) |
| 53Cr 76.62 keV | 0.681 (paper only; EXFOR omits) | 0.0681 | 10.0x high |
| 53Cr 85.80 keV | 0.455 | 0.0683 | 6.7x high |

Five of the six are in EXFOR exactly as in the paper — EXFOR faithfully
copied them, so they are not digitisation errors in either place.
The 28.48/37.57 pair looks swapped: 28.48's listed 1.85 equals 37.57's
recomputed 1.848, but 37.57's listed 0.75 is only ~25% off 28.48's
recomputed 0.597, so "swapped" is a hypothesis, not proven.

Recommendation for the paper: use the tabulated Kγ and footnote these
6 rows; do not silently recompute them.
