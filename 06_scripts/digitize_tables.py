"""Digitize Tables 7 (50Cr) and 8 (53Cr) from Perez-Maroto et al. 2026, EPJ A 62:5.

Source: paper.txt (pdftotext -layout of perez-maroto-2026.pdf).
Authority for flags: table footnote - "If a value has no uncertainty it means that
it has not been fitted but adopted from an evaluated library (see Sect. 4.3)".

Outputs:
  table7_50Cr_resonances.csv
  table8_53Cr_resonances.csv
"""
import re
import csv

MARKERS = set("*∗+@†•")

LEGEND = {
    7: {
        "+": "Gamma_g and Gamma_n from JEFF-3.3",
        "@": "Gamma_g and Gamma_n from CENDL-3.2",
        "†": "Gamma_g and Gamma_n from JEFF-3.1",
        "•": "Energy discrepancy",
        "∗": "Removed from JEFF-3.2",
        "*": "Removed from JEFF-3.2",
    },
    8: {
        "+": "Gamma_g and Gamma_n from JEFF-3.3",
        "@": "Gamma_g and Gamma_n from CENDL-3.2",
        "†": "Gamma_g and Gamma_n from INDEN",
        "•": "Energy discrepancy",
        "∗": "Not included in CENDL-3.2",
        "*": "Not included in CENDL-3.2",
    },
}

ROW = re.compile(
    r"^\s*(\d+\.\d+)\((\d+)\)([*∗+@†•]*)"
    r"\s+(\d+(?:\.\d+)?)\s+(\d)"
    r"\s+(\d+(?:\.\d+)?)(?:\((\d+)\))?"
    r"\s+(\d+(?:\.\d+)?)(?:\((\d+)\))?"
    r"\s+(–|−\s*\d+|\d+)"
    r"\s+(\d+(?:\.\d+)?)(?:\((\d+)\))?\s*$"
)


def abs_unc(value_str, paren_str):
    """Parenthetical uncertainty applies to the last digits, e.g. 5.464(5) -> 0.005."""
    if paren_str is None:
        return ""
    if "." in value_str:
        decimals = len(value_str.split(".")[1])
    else:
        decimals = 0
    return round(int(paren_str) * (10 ** -decimals), 10)


def parse_table(lines, table_no):
    rows = []
    for ln in lines:
        m = ROW.match(ln)
        if not m:
            continue
        (e, e_u, markers, j, ell,
         gg, gg_u, gn, gn_u, corr,
         kg, kg_u) = m.groups()
        corr_val = "" if corr.strip() == "–" else corr.replace("−", "-").replace(" ", "")
        flag_meaning = "; ".join(
            LEGEND[table_no].get(ch, ch) for ch in markers
        ) if markers else ""
        rows.append({
            "E_keV": e,
            "E_unc_keV": abs_unc(e, e_u),
            "J": j,
            "l": ell,
            "Gamma_g_eV": gg,
            "Gamma_g_unc_eV": abs_unc(gg, gg_u) if gg_u else "",
            "Gamma_g_status": "fitted" if gg_u else "adopted",
            "Gamma_n_eV": gn,
            "Gamma_n_unc_eV": abs_unc(gn, gn_u) if gn_u else "",
            "Gamma_n_status": "fitted" if gn_u else "adopted",
            "Corr_pct": corr_val,
            "Kgamma_eV": kg,
            "Kgamma_unc_eV": abs_unc(kg, kg_u) if kg_u else "",
            "footnote_markers": markers,
            "footnote_meaning": flag_meaning,
        })
    return rows


def main():
    with open("paper.txt", encoding="utf-8") as f:
        lines = f.readlines()

    # Locate table sections by their headers.
    i7 = next(i for i, ln in enumerate(lines) if ln.strip().startswith("Table 7 Resonance"))
    i8 = next(i for i, ln in enumerate(lines) if ln.strip().startswith("Table 8 Resonance"))
    i8c = next(i for i, ln in enumerate(lines) if ln.strip().startswith("Table 8 continued"))
    # Table 7 ends where the "uncertainty of the resonance energy" footnote begins.
    end7 = next(i for i in range(i7, i8) if "uncertainty of the resonance energy" in lines[i])
    end8 = next(i for i in range(i8c, len(lines)) if "uncertainty of the resonance energy" in lines[i])

    t7 = parse_table(lines[i7:end7], 7)
    t8 = parse_table(lines[i8:i8c] + lines[i8c:end8], 8)

    fields = ["E_keV", "E_unc_keV", "J", "l",
              "Gamma_g_eV", "Gamma_g_unc_eV", "Gamma_g_status",
              "Gamma_n_eV", "Gamma_n_unc_eV", "Gamma_n_status",
              "Corr_pct", "Kgamma_eV", "Kgamma_unc_eV",
              "footnote_markers", "footnote_meaning"]
    for name, rows in [("table7_50Cr_resonances.csv", t7),
                       ("table8_53Cr_resonances.csv", t8)]:
        with open(name, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=fields)
            w.writeheader()
            w.writerows(rows)

    for label, rows in [("50Cr (Table 7)", t7), ("53Cr (Table 8)", t8)]:
        s_wave = [r for r in rows if r["l"] == "0"]
        p_wave = [r for r in rows if r["l"] == "1"]
        gn_fitted = sum(1 for r in rows if r["Gamma_n_status"] == "fitted")
        gg_fitted = sum(1 for r in rows if r["Gamma_g_status"] == "fitted")
        flagged = sum(1 for r in rows if r["footnote_markers"])
        print(f"{label}: total={len(rows)}  s-wave(l=0)={len(s_wave)}  "
              f"p-wave(l=1)={len(p_wave)}  Gamma_n fitted={gn_fitted}/"
              f"{len(rows)}  Gamma_g fitted={gg_fitted}/{len(rows)}  flagged={flagged}")
        print(f"  s-wave energies (keV): {[r['E_keV'] for r in s_wave]}")
        print(f"  s-wave Gamma_n fitted: "
              f"{sum(1 for r in s_wave if r['Gamma_n_status'] == 'fitted')}/{len(s_wave)}")


if __name__ == "__main__":
    main()
