"""Extract MF2/MT151 resonance lists from ENDF files (ENDF/B-VIII.1 here).

Uses the `endf` PyPI package (venv-endf) which implements the ENDF-6
MF2 parsers (SLBW/MLBW/Reich-Moore/R-matrix-limited).

Outputs per file:
  <tag>_resonances.csv  — E_eV, E_keV, J, l, Gamma_n_eV, Gamma_g_eV,
                           (GFA/GFB for Reich-Moore), source library/file
  plus a printed summary: EL/EH (RRR limits), LRF, SPI, AP,
  counts per l, s-wave count, energy range of listed levels.
"""
import io
import sys
import csv
import endf


def extract_mf2_section(path):
    """Return the MF=2, MT=151 lines of an ENDF file as a StringIO."""
    lines = []
    in_section = False
    with open(path, encoding="utf-8", errors="ignore") as f:
        for line in f:
            if len(line) < 75:
                continue
            mf = line[70:72]
            mt = line[72:75]
            if mf == " 2" and mt == "151":
                in_section = True
                lines.append(line)
            elif in_section and mf == " 2" and mt == "  0":
                break
            elif in_section:
                # SEND record of MT151 is MF=2 MT=0; anything else ends it
                if mf.strip() == "2" and mt.strip() == "0":
                    break
    return io.StringIO("".join(lines))


def parse_file(path, library, isotope):
    data = endf.parse_mf2(extract_mf2_section(path))
    rows = []
    summary = {"library": library, "isotope": isotope}
    for iso in data["isotopes"]:
        for r in iso["ranges"]:
            summary.update({
                "EL_eV": r["EL"], "EH_eV": r["EH"],
                "LRU": r["LRU"], "LRF": r["LRF"],
                "NRO": r["NRO"], "NAPS": r["NAPS"],
                "SPI": r.get("SPI"), "AP": r.get("AP"),
                "NLS": r.get("NLS"),
            })
            for sec in r.get("sections", []):
                ell = int(sec["L"])
                if "GFA" in sec:  # Reich-Moore (LRF=3): ER, AJ, GN, GG, GFA, GFB
                    cols = zip(sec["ER"], sec["AJ"], sec["GN"],
                               sec["GG"], sec["GFA"], sec["GFB"])
                    for er, aj, gn, gg, gfa, gfb in cols:
                        rows.append({
                            "library": library, "isotope": isotope,
                            "E_eV": er, "E_keV": er / 1000.0,
                            "J": aj, "l": ell,
                            "Gamma_n_eV": gn, "Gamma_g_eV": gg,
                            "GFA_eV": gfa, "GFB_eV": gfb,
                            "GT_eV": "", "GF_eV": "",
                        })
                else:  # SLBW/MLBW (LRF=1/2): ER, AJ, GT, GN, GG, GF
                    cols = zip(sec["ER"], sec["AJ"], sec["GT"],
                               sec["GN"], sec["GG"], sec["GF"])
                    for er, aj, gt, gn, gg, gf in cols:
                        rows.append({
                            "library": library, "isotope": isotope,
                            "E_eV": er, "E_keV": er / 1000.0,
                            "J": aj, "l": ell,
                            "Gamma_n_eV": gn, "Gamma_g_eV": gg,
                            "GFA_eV": "", "GFB_eV": "",
                            "GT_eV": gt, "GF_eV": gf,
                        })
    return rows, summary


def main():
    jobs = [
        ("lib/endfb81/extracted/neutrons-version.VIII.1/n-024_Cr_050.endf",
         "ENDF/B-VIII.1", "50Cr"),
        ("lib/endfb81/extracted/neutrons-version.VIII.1/n-024_Cr_053.endf",
         "ENDF/B-VIII.1", "53Cr"),
    ]
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    for path, library, isotope in jobs:
        rows, summary = parse_file(path, library, isotope)
        fn = f"{out}/{library.replace('/', '_')}_{isotope}_mf2.csv"
        fields = ["library", "isotope", "E_eV", "E_keV", "J", "l",
                  "Gamma_n_eV", "Gamma_g_eV", "GFA_eV", "GFB_eV"]
        with open(fn, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=fields)
            w.writeheader()
            w.writerows(rows)
        from collections import Counter
        per_l = Counter(r["l"] for r in rows)
        s_wave = [r for r in rows if r["l"] == 0]
        print(f"{library} {isotope}: rows={len(rows)} per_l={dict(sorted(per_l.items()))}")
        print(f"  RRR: EL={summary['EL_eV']} eV EH={summary['EH_eV']} eV "
              f"({summary['EH_eV']/1000:.1f} keV) LRU={summary['LRU']} "
              f"LRF={summary['LRF']} SPI={summary['SPI']} AP={summary['AP']}")
        print(f"  E range: {min(r['E_eV'] for r in rows):.1f} eV .. "
              f"{max(r['E_eV'] for r in rows):.1f} eV "
              f"({max(r['E_eV'] for r in rows)/1000:.1f} keV)")
        print(f"  s-wave: n={len(s_wave)} "
              f"E_keV={[round(r['E_keV'], 3) for r in s_wave]}")
        print(f"  s-wave below 1 keV: "
              f"{sum(1 for r in s_wave if r['E_eV'] < 1000)}; "
              f"above 100 keV: {sum(1 for r in s_wave if r['E_eV'] > 100000)}")
        print(f"  -> {fn}")


if __name__ == "__main__":
    main()
