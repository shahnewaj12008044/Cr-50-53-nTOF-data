"""Verify RIPL-3 values from the downloaded .dat files and recompute
MF2-derived D0/S0/<Gg> from the ENDF/B-VIII.1 MF2 CSVs."""
import csv, math, statistics

BASE = "/home/hatch/workspace/research_notes/cr-paper"
DL = "/home/hatch/workspace/browser_downloads/sess-3275134843"

def parse_ripl(path):
    rows = []
    for line in open(path):
        if line.startswith("#") or not line.strip():
            continue
        p = line.split()
        p += ["—"] * (12 - len(p))  # blank Gg/dG fields collapse in split()
        # Z El A Io Bn D dD S dS Gg dG Ref
        rows.append(dict(Z=int(p[0]), El=p[1], A=int(p[2]), Io=p[3],
                          Bn=float(p[4]), D=p[5], dD=p[6], S=p[7], dS=p[8],
                          Gg=p[9], dG=p[10], Ref=p[11] if len(p) > 11 else ""))
    return rows

WANT = {(24, 50), (24, 53), (24, 52), (24, 54),
        (22, 46), (22, 47), (22, 48), (22, 49), (22, 50),
        (23, 50), (23, 51), (25, 55),
        (26, 54), (26, 56), (26, 57), (26, 58),
        (28, 58), (28, 60), (28, 61), (28, 62), (28, 64)}

for name, path in [("resonances0 (s-wave)", DL + "/browser-download-20261125T135355.613968436Z-0-resonances0.dat"),
                   ("resonances1 (p-wave)", DL + "/browser-download-20261125T135442.331386348Z-1-resonances1.dat")]:
    print(f"=== {name} ===")
    for r in parse_ripl(path):
        if (r["Z"], r["A"]) in WANT:
            print(f"{r['El']}-{r['A']}: Bn={r['Bn']} D={r['D']}±{r['dD']} "
                  f"S={r['S']}±{r['dS']} Gg={r['Gg']}±{r['dG']} Ref={r['Ref']}")

# --- MF2 recompute (VIII.1, s-wave, inside RRR) ---
EH = {50: 783000.0, 53: 564000.0}  # eV
for A in (50, 53):
    rows = []
    with open(f"{BASE}/lib/ENDF_B-VIII.1_{A}Cr_mf2.csv") as f:
        for r in csv.DictReader(f):
            if int(r["l"]) == 0:
                E = float(r["E_eV"])
                if 0 < E <= EH[A]:
                    rows.append((E, float(r["Gamma_n_eV"]), float(r["Gamma_g_eV"])))
    rows.sort()
    N = len(rows)
    D0_eV = (rows[-1][0] - rows[0][0]) / (N - 1)
    g0 = [gn / math.sqrt(E) for E, gn, _ in rows]
    S0 = statistics.mean(g0) / D0_eV
    S0_med = statistics.median(g0) / D0_eV
    Gg = statistics.mean([gg for _, _, gg in rows])
    top = sorted(g0, reverse=True)[:5]
    # subset below 100 keV
    sub = [(E, gn, gg) for E, gn, gg in rows if E <= 100000.0]
    D0_sub = (sub[-1][0] - sub[0][0]) / (len(sub) - 1) if len(sub) > 1 else float("nan")
    S0_sub = statistics.mean([gn / math.sqrt(E) for E, gn, _ in sub]) / D0_sub if len(sub) > 1 else float("nan")
    print(f"\n=== VIII.1 {A}Cr s-wave in-RRR (n={N}) ===")
    print(f"D0 = {D0_eV/1000:.2f} keV ; S0(mean) = {S0:.3e} ; S0(median) = {S0_med:.3e}")
    print(f"<Gg> = {Gg:.3f} eV ; <Gn0> = {statistics.mean(g0):.2f} eV")
    print(f"top Gn0: {[round(x, 1) for x in top]}")
    print(f"below 100 keV: n={len(sub)} D0={D0_sub/1000:.2f} keV S0={S0_sub:.3e}")
