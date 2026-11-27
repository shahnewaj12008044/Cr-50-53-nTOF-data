# Cr paper — EXFOR selection rules (DRAFT, step 3)

Date: 2026-11-25. Status: draft for Shahnewaj / supervisor approval BEFORE
the inventory results are examined (per Claude guideline: set the rules
before looking at results, so the validation cannot be cherry-picked).
Applies to the fast-region validation only: 50Cr and 53Cr, E > 100 keV,
channels (n,γ), (n,p), (n,α), (n,2n), (n,inl).

## Include
- Target is enriched 50Cr or 53Cr (target field states the isotope).
- Quantity is the angle-integrated cross section (SIG) for that channel.
- Energy range overlaps the TALYS validation range (> 100 keV) with at
  least 3 data points inside it.
- Uncertainties are reported (statistical, systematic, or both).

## Exclude (and record the reason in the inventory table)
- natCr or 52Cr-only targets — they cannot validate a single-isotope
  calculation. Note them in a separate "not usable for isotope claims"
  list, do not silently drop them from the record.
- Superseded entries: where EXFOR marks an entry superseded, or a later
  paper by the same group re-measures the same channel and energy range,
  keep the newer one and record the superseded ID.
- Datasets with no uncertainties at all — unless used only qualitatively,
  in which case say so in the paper.
- Ratio / relative measurements whose absolute normalisation cannot be
  recovered (no monitor reaction stated).
- (n,γ) data below 100 keV — that is the n_TOF paper's own energy range,
  not an independent validation of the fast-region TALYS curve.

## Normalisation
- Use the automatically renormalised C5 values (x4get op=c5a) where the
  API provides them; record the monitor reaction used.
- If a dataset was renormalised by the compilers, record the factor.
- Do not re-normalise a dataset to TALYS or to a library curve.

## What to record per dataset (inventory table columns)
Entry/Subentry (DatasetID), author + year, facility, target + enrichment,
reaction, E_min–E_max, number of points, uncertainties present (y/n),
superseded (y/n + replacement ID), included (y/n + reason if excluded).

## Channels with 0–1 datasets
Per Claude guideline: a channel with one or zero usable datasets is
dropped from the paper's claims (it may stay in the inventory table as
"insufficient data"). No claim may rest on a single dataset.

## Open points (need Shahnewaj / supervisor, not to be decided here)
- (n,inl): EXFOR (n,inl) is usually level-specific (n,inl to a given
  level) — decide whether to validate the summed inelastic or
  level-by-level, before counting.
- Whether MACS-relevant (n,γ) data just above 100 keV counts as
  fast-region validation or belongs with the MACS check (step 5).
