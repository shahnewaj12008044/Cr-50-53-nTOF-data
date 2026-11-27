# Cr paper — Claude data-collection guidelines (2026-11-25)

Source: Claude chat shared by Albert, https://claude.ai/share/33ceafc5-efa0-48b5-bfc0-69206dbf55c2
Parent paper: Pérez-Maroto et al. 2026, EPJ A 62:5, doi:10.1140/epja/s10050-025-01767-3
Revised title: "Average resonance parameters from the n_TOF 50,53Cr(n,γ) measurement and their propagation into statistical-model cross sections above the resonance region"
Target journal: Annals of Nuclear Energy (Q1). October 2026 target passed; new date TBD.

## Principle
Data collection won't make this Q1 by itself — novelty and conclusions do that. What it can do is keep every claim traceable and stop a referee from finding a hole. Collect only what feeds one of four results: average parameters, the TALYS constraint, the fast-region validation, and the MACS check.

## What to collect

| # | Data | Where | Why |
|---|---|---|---|
| 1 | n_TOF resonance tables (Tables 7 and 8): E, J, ℓ, Γγ, Γn, uncertainties, Kγ | Paper appendix, cross-checked with EXFOR (entry 23680, verify what it holds) and the Pérez-Maroto thesis (https://cds.cern.ch/record/2920339) | Raw material for ⟨D₀⟩ and ⟨Γγ⟩ |
| 2 | Resonance lists from the evaluated libraries (MF2/MT151): E, J, ℓ, Γn, Γγ, plus each library's resonance-region upper limit | ENDF/B-VIII.0/VIII.1, JEFF-3.3/4.0, JENDL-5, INDEN, CENDL-3.2 | Gives levels below 1 keV and above 100 keV, so the s-wave sample is big enough for D₀ |
| 3 | Reference average parameters (D₀, S₀, S₁, ⟨Γγ⟩, thermal capture) | RIPL-3, Mughabghab Atlas (book, via institution) | What you compare your numbers against |
| 4 | Neighbour-nucleus values (Ti, V, Mn, Fe, Ni around A≈50–56) | RIPL-3 | The prior for the Bayesian step |
| 5 | EXFOR fast-region data, above 100 keV, 50Cr and 53Cr only: (n,γ), (n,p), (n,α), (n,2n), (n,inl) | EXFOR, EXFORTABLES (https://github.com/arjankoning1/exfortables) | Validates the TALYS output |
| 6 | MACS30 references: n_TOF 35.0(24) and 30.9(22) mb; CNA activation 37.1(20) mb for 50Cr; library values from n_TOF Table 6; KADoNiS | Paper, Phys. Lett. B doi:10.1016/j.physletb.2025.139360 | Independent integral check |
| 7 | Evaluated fast-region curves to overplot | TENDL, JEFF-4.0, ENDF/B-VIII.1, JENDL-5, CENDL-3.2; Nobre et al. (arXiv 2102.11794) | Shows whether your constrained curve beats the libraries |

TALYS output is generated, not collected, so it isn't in this list.

## Rules that make the data Q1-defensible

- Digitize with flags. Add a column for every footnote marker in Tables 7 and 8, and a "fitted vs adopted" column (no uncertainty means adopted). Compute S₀ only from fitted Γn, and say so in the paper.
- Set EXFOR selection rules before you look at results. Decide which entries to include, which superseded or discrepant ones to drop, and how to handle normalisation. Reviewers distrust cherry-picked validation data.
- Natural-Cr data can't validate a single isotope. Many fast-region channels were measured on natCr or 52Cr only. Only claim channels where enriched 50Cr or 53Cr data exist.
- Keep a provenance sheet. For every number, record source, library version, retrieval date and any transformation. Deposit the CSVs and scripts on Zenodo and cite the DOI in your data availability statement.

## Check these two things first

Do this inventory before any TALYS work, because it decides what you can claim:

1. s-wave count after enlarging the sample. Combine n_TOF levels with the library lists. By Claude's hand count n_TOF alone has only ~5 s-wave levels for 50Cr and ~14 for 53Cr. If 50Cr is still very small, report D₀ as a consistency check rather than a headline result. Rule of thumb: around ten or more levels per isotope for a headline D₀. That threshold is Claude's judgement, not a standard.
2. EXFOR dataset count per channel per isotope. Build a small table of reaction × isotope × energy range × number of datasets. Reaction channels with one or zero datasets get dropped from the claims.

## Order of work

1. Digitize Tables 7 and 8 with flags.
2. Pull the MF2 lists and note each RRR limit.
3. Run the EXFOR inventory.
4. Pull the RIPL-3 neighbour values.
5. Collect the MACS references.
