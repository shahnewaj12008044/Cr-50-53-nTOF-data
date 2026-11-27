#!/usr/bin/env python3
"""Parse EXFORTABLES files for Cr050/Cr053 fast-region inventory.

For each file under exfor/<ISO>_<MT>/, extract header metadata
(author, year, subentry, X4 source version) and the data energy range
(E in MeV) plus the number of points above 100 keV (0.1 MeV).
Writes exfor/inventory.csv and prints a summary table.
"""
import csv
import glob
import os
import re

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "exfor")

MT_NAME = {
    "102": "(n,g)", "103": "(n,p)", "107": "(n,a)",
    "016": "(n,2n)", "004": "(n,inl)",
}

def parse_file(path):
    meta = {"author": "", "year": "", "subentry": "", "x4ver": "",
            "entries": 0, "e_min": None, "e_max": None, "n_above_100keV": 0,
            "n_points": 0}
    data = []
    with open(path, errors="replace") as f:
        for line in f:
            s = line.strip()
            if s.startswith("#"):
                m = re.search(r"author:\s*(\S+)", s)
                if m and not meta["author"]:
                    meta["author"] = m.group(1)
                m = re.search(r"year:\s*(\S+)", s)
                if m and not meta["year"]:
                    meta["year"] = m.group(1)
                m = re.search(r"subentry:\s*(\S+)", s)
                if m and not meta["subentry"]:
                    meta["subentry"] = m.group(1)
                m = re.search(r"database version\s+(\S+)", s)
                if m and not meta["x4ver"]:
                    meta["x4ver"] = m.group(1)
                m = re.search(r"entries:\s*(\d+)", s)
                if m:
                    meta["entries"] = int(m.group(1))
                continue
            if not s:
                continue
            parts = s.split()
            try:
                e = float(parts[0])
            except (ValueError, IndexError):
                continue
            data.append(e)
    if data:
        meta["e_min"] = min(data)
        meta["e_max"] = max(data)
        meta["n_points"] = len(data)
        meta["n_above_100keV"] = sum(1 for e in data if e > 0.1)
    return meta

rows = []
for path in sorted(glob.glob(os.path.join(BASE, "Cr0??_???", "n-Cr0??-MT???*"))):
    rel = os.path.relpath(path, BASE)
    iso, mt = rel.split(os.sep)[0].split("_")
    fn = os.path.basename(path)
    m = parse_file(path)
    # entry = first 5 digits of subentry; sub = rest
    sub = m["subentry"]
    entry = sub[:5] if len(sub) >= 5 else sub
    rows.append({
        "isotope": iso, "MT": mt, "reaction": MT_NAME.get(mt, "?"),
        "file": fn, "author": m["author"], "year": m["year"],
        "entry": entry, "subentry": sub, "x4ver": m["x4ver"],
        "n_points": m["n_points"], "header_entries": m["entries"],
        "E_min_MeV": m["e_min"], "E_max_MeV": m["e_max"],
        "n_above_100keV": m["n_above_100keV"],
        "above_100keV": "yes" if m["n_above_100keV"] > 0 else "no",
    })

out = os.path.join(BASE, "inventory.csv")
with open(out, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)
print(f"wrote {out} ({len(rows)} files)")

# Summary: per (isotope, MT) — distinct entries, datasets with data >100 keV
from collections import defaultdict
agg = defaultdict(list)
for r in rows:
    agg[(r["isotope"], r["MT"], r["reaction"])].append(r)
print(f"\n{'isotope':8s} {'MT':4s} {'reaction':7s} {'files':>5s} {'entries':>7s} {'>100keV files':>12s} {'E range (MeV)':>22s}")
for k in sorted(agg):
    rs = agg[k]
    entries = sorted({r["entry"] for r in rs})
    above = [r for r in rs if r["above_100keV"] == "yes"]
    emin = min(r["E_min_MeV"] for r in rs if r["E_min_MeV"] is not None)
    emax = max(r["E_max_MeV"] for r in rs if r["E_max_MeV"] is not None)
    print(f"{k[0]:8s} {k[1]:4s} {k[2]:7s} {len(rs):5d} {len(entries):7d} {len(above):12d} {emin:.2e} - {emax:.2e}")
    for r in rs:
        flag = "FAST" if r["above_100keV"] == "yes" else "    "
        print(f"   {flag} {r['author']:16s} {r['year']:4s} sub {r['subentry']:14s} "
              f"pts {r['n_points']:5d} >100keV {r['n_above_100keV']:5d} "
              f"E {r['E_min_MeV']:.2e}-{r['E_max_MeV']:.2e} MeV  x4 {r['x4ver']}")
print("\nX4 source versions seen:", sorted({r["x4ver"] for r in rows}))
