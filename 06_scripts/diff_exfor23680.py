#!/usr/bin/env python3
"""Diff the digitised n_TOF Tables 7/8 against EXFOR 23680 subentries
23680006 (50Cr) and 23680007 (53Cr), parsed from the X4 text retrieved
via the IAEA EXFOR site (browser task, 2026-11-26).

X4 layout: DATA section, 12 fields per resonance, 6 fields per line
(11 chars each). Line A: E, dE, J, l, Gamma_g, dGamma_g.
Line B: ASSUM1(Gamma_g), Gamma_n, dGamma_n, ASSUM2(Gamma_n), Kgamma, dKgamma.
A width in an ASSUM column is an adopted (assumed) value, no uncertainty.
"""
import csv, math, os

BASE = os.path.dirname(os.path.abspath(__file__))
X4DIR = "/home/hatch/workspace/.hatch-browser/outputs/browser-task:16c4f4be-0be0-5e01-af7f-a748d4a8536c"

def parse_x4(path):
    lines = open(path, errors="replace").read().split("\n")
    # DATA section: line starting 'DATA ' with the count, then 4 header lines
    i = next(n for n, l in enumerate(lines) if l.startswith("DATA ") and l.split()[-1].isdigit())
    nrows = int(lines[i].split()[-1])
    rows = []
    j = i + 5  # skip DATA header + 4 header lines
    while len(rows) < nrows and j < len(lines):
        a, b = lines[j], lines[j + 1]
        j += 2
        if a.strip().startswith("ENDDATA") or not a.strip():
            continue
        # Token-based parse (pdftotext stretches blank fields, so fixed
        # 11-char slicing misaligns when an ASSUM value is present).
        # Line A tokens: E, dE, J, l, [Gamma_g, dGamma_g] (6 if measured, 4 if assumed).
        # Line B tokens: [ASSUM1] + [Gamma_n, dGamma_n | ASSUM2] + [Kgamma, dKgamma].
        # No-Kgamma rows always have BOTH widths assumed -> exactly 2 tokens.
        ta = a.split()
        tb = b.split()
        E, dE, J, l = float(ta[0]), float(ta[1]), float(ta[2]), int(float(ta[3]))
        Gg = dGg = None
        Gg_assumed = len(ta) == 4
        if not Gg_assumed:
            Gg, dGg = float(ta[4]), float(ta[5])
        Kg = dKg = None
        Gn = dGn = None
        Gn_assumed = False
        A1 = None
        if len(tb) == 2:
            # both assumed, no Kgamma
            A1, A2 = float(tb[0]), float(tb[1])
            Gg, Gn = A1, A2
            Gg_assumed = True
            Gn_assumed = True
        else:
            Kg, dKg = float(tb[-2]), float(tb[-1])
            rest = tb[:-2]
            if Gg_assumed:
                A1 = float(rest[0])
                Gg = A1
                rest = rest[1:]
            if len(rest) == 2:
                Gn, dGn = float(rest[0]), float(rest[1])
            elif len(rest) == 1:
                Gn = float(rest[0])
                Gn_assumed = True
            else:
                raise ValueError(f"unparsable line B: {b!r}")
        rows.append(dict(E=float(E), dE=float(dE) if dE else None,
                         J=float(J), l=int(float(l)),
                         Gg=float(Gg) if Gg else None,
                         dGg=float(dGg) if dGg else None,
                         Gg_assumed=Gg_assumed,
                         Gn=float(Gn) if Gn else None,
                         dGn=float(dGn) if dGn else None,
                         Gn_assumed=Gn_assumed,
                         Kg=float(Kg) if Kg else None,
                         dKg=float(dKg) if dKg else None))
    assert len(rows) == nrows, f"{path}: parsed {len(rows)} rows, expected {nrows}"
    return rows

def read_ours(path):
    out = []
    with open(path) as f:
        for r in csv.DictReader(f):
            out.append(dict(E=float(r["E_keV"]), dE=float(r["E_unc_keV"]),
                            J=float(r["J"]), l=int(r["l"]),
                            Gg=float(r["Gamma_g_eV"]) if r["Gamma_g_eV"] else None,
                            dGg=float(r["Gamma_g_unc_eV"]) if r["Gamma_g_unc_eV"] else None,
                            Gg_status=r["Gamma_g_status"],
                            Gn=float(r["Gamma_n_eV"]) if r["Gamma_n_eV"] else None,
                            dGn=float(r["Gamma_n_unc_eV"]) if r["Gamma_n_unc_eV"] else None,
                            Gn_status=r["Gamma_n_status"],
                            Kg=float(r["Kgamma_eV"]) if r["Kgamma_eV"] else None,
                            dKg=float(r["Kgamma_unc_eV"]) if r["Kgamma_unc_eV"] else None))
    return out

def num_eq(a, b, tol=1e-9):
    if a is None and b is None: return True
    if a is None or b is None: return False
    return abs(a - b) <= tol * max(1.0, abs(a), abs(b))

def diff_iso(name, x4path, ourpath, I):
    ex = parse_x4(x4path)
    ours = read_ours(ourpath)
    print(f"\n=== {name}: EXFOR {len(ex)} rows, digitised {len(ours)} rows ===")
    mism = []
    # energy-match: sort both by E and pair in order (both sorted ascending)
    ex_s, our_s = sorted(ex, key=lambda r: r["E"]), sorted(ours, key=lambda r: r["E"])
    if len(ex_s) != len(our_s):
        print(f"ROW COUNT MISMATCH: EXFOR {len(ex_s)} vs digitised {len(our_s)}")
    for k, (x, o) in enumerate(zip(ex_s, our_s)):
        probs = []
        if not num_eq(x["E"], o["E"], 1e-6): probs.append(f"E {x['E']} vs {o['E']}")
        if not num_eq(x["dE"], o["dE"], 1e-6): probs.append(f"dE {x['dE']} vs {o['dE']}")
        if not num_eq(x["J"], o["J"], 1e-9): probs.append(f"J {x['J']} vs {o['J']}")
        if x["l"] != o["l"]: probs.append(f"l {x['l']} vs {o['l']}")
        if not num_eq(x["Gg"], o["Gg"], 1e-9): probs.append(f"Gg {x['Gg']} vs {o['Gg']}")
        if not num_eq(x["dGg"], o["dGg"], 1e-9): probs.append(f"dGg {x['dGg']} vs {o['dGg']}")
        xg = "adopted" if x["Gg_assumed"] else "fitted"
        if xg != o["Gg_status"]: probs.append(f"Gg_status {xg} vs {o['Gg_status']}")
        if not num_eq(x["Gn"], o["Gn"], 1e-9): probs.append(f"Gn {x['Gn']} vs {o['Gn']}")
        if not num_eq(x["dGn"], o["dGn"], 1e-9): probs.append(f"dGn {x['dGn']} vs {o['dGn']}")
        xg = "adopted" if x["Gn_assumed"] else "fitted"
        if xg != o["Gn_status"]: probs.append(f"Gn_status {xg} vs {o['Gn_status']}")
        if not num_eq(x["Kg"], o["Kg"], 1e-9): probs.append(f"Kg {x['Kg']} vs {o['Kg']}")
        if not num_eq(x["dKg"], o["dKg"], 1e-9): probs.append(f"dKg {x['dKg']} vs {o['dKg']}")
        if probs:
            mism.append((x["E"], probs))
            print(f"  row {k+1} E={x['E']} keV: " + "; ".join(probs))
    print(f"Mismatched rows: {len(mism)} / {len(ex_s)}")
    # Kgamma internal-consistency check from EXFOR widths
    print("Kgamma recomputed from EXFOR widths (K = g*Gn*Gg/(Gn+Gg), g=(2J+1)/(2(2I+1))):")
    bad = 0
    for x in ex_s:
        if x["Kg"] is None or x["Gg"] is None or x["Gn"] is None:
            continue
        g = (2*x["J"]+1) / (2*(2*I+1))
        kc = g*x["Gn"]*x["Gg"]/(x["Gn"]+x["Gg"])
        if abs(kc - x["Kg"]) > 0.02*max(x["Kg"], kc) and abs(kc - x["Kg"]) > 0.02:
            bad += 1
            print(f"  E={x['E']} keV: listed Kg={x['Kg']}, recomputed={kc:.4f} (ratio {x['Kg']/kc:.3f})")
    print(f"Internally inconsistent Kgamma in EXFOR itself: {bad}")
    return ex, mism

if __name__ == "__main__":
    ex50, m50 = diff_iso("50Cr", f"{X4DIR}/x4-50Cr.txt",
                         f"{BASE}/table7_50Cr_resonances.csv", I=0)
    ex53, m53 = diff_iso("53Cr", f"{X4DIR}/x4-53Cr.txt",
                         f"{BASE}/table8_53Cr_resonances.csv", I=1.5)
    # save parsed EXFOR resonance tables
    with open(f"{BASE}/exfor23680_resonances.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["isotope","E_keV","E_unc_keV","J","l","Gamma_g_eV","Gamma_g_unc_eV",
                    "Gamma_g_status","Gamma_n_eV","Gamma_n_unc_eV","Gamma_n_status",
                    "Kgamma_eV","Kgamma_unc_eV"])
        for iso, rows in (("50Cr", ex50), ("53Cr", ex53)):
            for r in rows:
                w.writerow([iso, r["E"], r["dE"], r["J"], r["l"],
                            r["Gg"], r["dGg"], "adopted" if r["Gg_assumed"] else "fitted",
                            r["Gn"], r["dGn"], "adopted" if r["Gn_assumed"] else "fitted",
                            r["Kg"], r["dKg"]])
    print("\nWrote exfor23680_resonances.csv")
    print(f"TOTAL mismatched rows: {len(m50)+len(m53)} / {len(ex50)+len(ex53)}")
