"""Run MF2/MT151 extraction over all Cr library files and compare libraries.

Writes one CSV per (library, isotope) into lib/ and prints a comparison:
RRR limits, counts per l, s-wave counts, and whether resonance lists
are identical between libraries (E, J, l, Gn, Gg).
"""
import csv
import sys
from collections import Counter

sys.path.insert(0, ".")
from extract_mf2 import parse_file

JOBS = [
    ("lib/endfb81/extracted/neutrons-version.VIII.1/n-024_Cr_050.endf", "ENDF/B-VIII.1", "50Cr"),
    ("lib/endfb81/extracted/neutrons-version.VIII.1/n-024_Cr_053.endf", "ENDF/B-VIII.1", "53Cr"),
    ("lib/endfb80/extracted/ENDF-B-VIII.0_neutrons/n-024_Cr_050.endf", "ENDF/B-VIII.0", "50Cr"),
    ("lib/endfb80/extracted/ENDF-B-VIII.0_neutrons/n-024_Cr_053.endf", "ENDF/B-VIII.0", "53Cr"),
    ("lib/iaea/extracted/cendl32/n_024-Cr-50_2425.dat", "CENDL-3.2", "50Cr"),
    ("lib/iaea/extracted/cendl32/n_024-Cr-53_2434.dat", "CENDL-3.2", "53Cr"),
    ("lib/iaea/extracted/jeff33/n_2425_24-Cr-50.dat", "JEFF-3.3", "50Cr"),
    ("lib/iaea/extracted/jeff33/n_2434_24-Cr-53.dat", "JEFF-3.3", "53Cr"),
    ("lib/iaea/extracted/jeff40/n_024-Cr-50_2425.dat", "JEFF-4.0", "50Cr"),
    ("lib/iaea/extracted/jeff40/n_024-Cr-53_2434.dat", "JEFF-4.0", "53Cr"),
    ("lib/iaea/extracted/jendl5/n_024-Cr-50_2425.dat", "JENDL-5", "50Cr"),
    ("lib/iaea/extracted/jendl5/n_024-Cr-53_2434.dat", "JENDL-5", "53Cr"),
]

FIELDS = ["library", "isotope", "E_eV", "E_keV", "J", "l",
          "Gamma_n_eV", "Gamma_g_eV", "GT_eV", "GF_eV", "GFA_eV", "GFB_eV"]


def signature(rows):
    """Hashable signature of a resonance list for identity comparison."""
    return tuple((round(r["E_eV"], 3), r["J"], r["l"],
                  round(r["Gamma_n_eV"], 6), round(r["Gamma_g_eV"], 6))
                 for r in rows)


def main():
    all_rows = {}
    for path, library, isotope in JOBS:
        rows, summary = parse_file(path, library, isotope)
        fn = f"lib/{library.replace('/', '_')}_{isotope}_mf2.csv"
        with open(fn, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=FIELDS)
            w.writeheader()
            w.writerows(rows)
        all_rows[(library, isotope)] = (rows, summary)
        per_l = Counter(r["l"] for r in rows)
        s = [r for r in rows if r["l"] == 0]
        s_pos = [r for r in s if r["E_eV"] > 0]
        print(f"{library:14s} {isotope}: n={len(rows):3d} per_l={dict(sorted(per_l.items()))} "
              f"RRR {summary['EL_eV']:.0e}..{summary['EH_eV']/1000:.0f} keV "
              f"LRF={summary['LRF']} SPI={summary['SPI']} "
              f"s-wave={len(s)} (positive-E: {len(s_pos)}, "
              f"in 1-100 keV: {sum(1 for r in s if 1000 <= r['E_eV'] <= 100000)}, "
              f"below 1 keV: {sum(1 for r in s if 0 < r['E_eV'] < 1000)}, "
              f"above 100 keV: {sum(1 for r in s if r['E_eV'] > 100000)})")

    print("\nIdentity checks (same isotope, E/J/l/Gn/Gg):")
    for isotope in ("50Cr", "53Cr"):
        libs = ["ENDF/B-VIII.1", "ENDF/B-VIII.0", "CENDL-3.2",
                "JEFF-3.3", "JEFF-4.0", "JENDL-5"]
        sigs = {lib: signature(all_rows[(lib, isotope)][0]) for lib in libs}
        for i, a in enumerate(libs):
            for b in libs[i + 1:]:
                print(f"  {isotope}: {a} == {b} ? {sigs[a] == sigs[b]}")


if __name__ == "__main__":
    main()
