#!/usr/bin/env python3
"""Figures v3 for the 50,53Cr n_TOF re-analysis paper.

v3 = v2 + Claude's Figure 4 critique (figure4-critique-claude.md, 2026-11-28)
applied to ALL seven figures:
- Okabe-Ito colour-blind-safe palette (TALYS #D55E00, VIII.0 #0072B2,
  VIII.1 #CC79A7, CENDL-3.2 #009E73, TENDL-2025 #56B4E9 dotted, n_TOF/Xia
  black); dashed is reserved for PSF-constrained TALYS only.
- One legend per figure, outside below the axes (fig.legend, ncol=4,
  frameon=False), full labels, no "= JEFF-3.3" on VIII.0.
- Arial (Liberation Sans stand-in), 8 pt text, 190 mm width, vector PDF +
  EPS and PNG >= 600 dpi.
- Fig. 4: 20 MeV cliffs masked (VIII.0/CENDL-3.2 end at 20 MeV), xlim
  0.04-30 MeV, shaded n_TOF region, annotations moved to the empty area,
  Xia with error bars (0.05 MeV point open), binned part as stairs,
  TENDL underneath, dense TALYS runs 0.1-2 MeV stitched to the full grids.
- Data checks (raw files): CENDL-3.2 really does fall ~2 decades 10-20 MeV
  with no 10-15 MeV bump; the VIII.0 50Cr V at ~7.5 MeV and 1.6 mb spike at
  10 MeV are both in the raw MF3 - kept.
- Xia gap recomputed with the dense runs (N = 5, exact Xia energies):
  +3.56 -> -1.27 mb, revising the v2 coarse-grid +4.29 -> -1.37 mb (N = 6).

Style: CERN n_TOF paper (Perez-Maroto et al. 2026, EPJ A 62:5) --
white background, thin black axes box, NO grid lines, thin lines
(~1 pt), small markers, small black data points with thin error bars,
muted colours, minimal in-plot text, nothing clipped or overlapping.

Data are read from the files in ~/workspace/github-repos/cr-paper-data/
(01-07 package + 08_figure_data); nothing is hard-coded that the CSVs
provide. Constants taken from the figure list / brief (RIPL-3 values,
MACS30 values that are not in library_macs.csv) are marked with their
source in the comments.

Fig. 1 counting rule: s-wave (l = 0) ENDF/B-VIII.1 MF2 levels with
E > 0 and E <= the panel limit (800 keV for 50Cr, 600 keV for 53Cr).
That reproduces the v1 counts N = 64 / 92 and crude D0 = 12.58 /
6.28 keV. NOTE: the brief's RRR-end counts are 62 / 91 (E <= 780.7 /
549.9 keV); the two extra 50Cr levels lie at 780.7-800 keV and the
extra 53Cr level at 575.3 keV. The mismatch is flagged in the report,
not hidden.
"""
import os
import glob
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import FuncFormatter, NullFormatter

BASE = os.path.expanduser("~/workspace/github-repos/cr-paper-data")
FD = os.path.join(BASE, "08_figure_data")
OUT = os.path.expanduser("~/workspace/research_notes/cr-paper/figures_v3")

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Liberation Sans", "DejaVu Sans"],
    "font.size": 8,
    "axes.labelsize": 9,
    "xtick.labelsize": 8,
    "ytick.labelsize": 8,
    "legend.fontsize": 8,
    "axes.linewidth": 0.6,
    "axes.grid": False,
    "xtick.major.size": 3.0,
    "ytick.major.size": 3.0,
    "xtick.major.width": 0.8,
    "ytick.major.width": 0.8,
    "xtick.direction": "in",
    "ytick.direction": "in",
    "xtick.top": True,
    "ytick.right": True,
    "savefig.dpi": 600,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})
CM = 1 / 2.54
W190 = 19.0 * CM  # 190 mm, Elsevier full width

# muted palette, same hues as the figure list (n_TOF black, VIII.0 blue,
# VIII.1 red, CENDL-3.2 green, TENDL purple, TALYS orange)
# Okabe-Ito colour-blind-safe palette (critique item 10); dashed is
# reserved for PSF-constrained TALYS only, TENDL is dotted.
C = dict(ntof="black", viii0="#0072B2", viii1="#CC79A7", cendl="#009E73",
         tendl="#56B4E9", talys="#D55E00", grey="#7f7f7f",
         lgrey="#b0b0b0", dgrey="#555555")
LW = 1.0          # library / model line width
LW_TALYS = 1.6    # TALYS curves (critique item 10)
LW_THIN = 0.9     # axes-adjacent / reference lines
MS = 3.5          # data marker size


def fig_legend(fig, handles, ncol=4, y=None, rect_bottom=None,
               rect_top=None, anchor_y=None):
    """One legend per figure, outside below the axes (critique item 1).
    y: bbox anchor in figure fraction for subplots_adjust figures (just
    below the axes bottom). For constrained_layout figures (y None) the
    layout rect is shrunk to leave a strip at the bottom and the legend
    is anchored by its top edge just under the x-labels: constrained
    layout does not reserve space for fig.legend, so loc="lower center"
    grows up over the x-labels. (loc="outside ..." needs matplotlib
    >= 3.8; this box runs 3.6.3, so the anchor form is used instead.)"""
    labels = [h.get_label() for h in handles]
    if y is None:
        # rect top < 1: constrained layout puts the title ABOVE the
        # rect top, so top=1.0 clips the title and the top of the data
        fig.get_layout_engine().set(rect=(0, rect_bottom, 1, rect_top))
        return fig.legend(handles, labels, loc="upper center",
                          bbox_to_anchor=(0.5, anchor_y), ncol=ncol,
                          frameon=False, handlelength=1.6, labelspacing=0.3,
                          handletextpad=0.4, columnspacing=1.0)
    return fig.legend(handles, labels, loc="upper center",
                      bbox_to_anchor=(0.5, y), ncol=ncol, frameon=False,
                      handlelength=1.6, labelspacing=0.3, handletextpad=0.4,
                      columnspacing=1.0)


def fmt_pm(v, nd=2):
    """Signed number with a true minus (U+2212): +3.56 / \u22121.27."""
    return ("+" if v >= 0 else "\u2212") + f"{abs(v):.{nd}f}"


def save(fig, name):
    """Vector PDF + EPS and PNG at >=600 dpi (critique item 12)."""
    fig.savefig(os.path.join(OUT, name + ".pdf"))
    fig.savefig(os.path.join(OUT, name + ".eps"))
    fig.savefig(os.path.join(OUT, name + ".png"), dpi=600)


def style_ax(ax):
    ax.tick_params(which="both", top=True, right=True, labeltop=False,
                   labelright=False)
    for s in ax.spines.values():
        s.set_linewidth(0.9)


def read_tot(path):
    """TALYS .tot: columns E [MeV], xs [mb] (total.tot has only 2 cols)."""
    rows = []
    for line in open(path):
        if line.startswith("#"):
            continue
        p = line.split()
        if len(p) >= 2:
            rows.append((float(p[0]), float(p[1])))
    a = np.array(rows)
    return a[:, 0], a[:, 1]


def read_exfor(path):
    """EXFOR YANDF file: columns E, dE, xs, dxs (MeV, mb)."""
    rows = []
    data = False
    for line in open(path):
        if line.startswith("##"):
            data = True
            continue
        if line.startswith("#"):
            if data:
                break
            continue
        if data:
            p = line.split()
            if len(p) >= 4:
                rows.append([float(x) for x in p[:4]])
    return np.array(rows)


def logbin(E, xs, lo, hi, bpd=10):
    """Log-bin averages, 10 bins/decade: trapezoid integral sigma dE / dE.

    Returns bin centres (geometric mean), bin-averaged xs, and the
    (contiguous) bin edges, so the binned part can be drawn with
    ax.stairs (critique item 8) instead of straight segments.
    """
    edges = np.logspace(np.log10(lo), np.log10(hi),
                        int(round(np.log10(hi / lo) * bpd)) + 1)
    cen, avg = [], []
    for a, b in zip(edges[:-1], edges[1:]):
        # every bin is kept, even a sparse one: the trapezoid uses the
        # interpolated endpoints, so a bin with 0-1 RECONR points still
        # gets a sensible average instead of being dropped (a dropped bin
        # would stretch its neighbour's step across two bins)
        sel = (E >= a) & (E <= b)
        ee = np.concatenate([[a], E[sel], [b]])
        xx = np.concatenate([[np.interp(a, E, xs)], xs[sel],
                             [np.interp(b, E, xs)]])
        avg.append(np.trapz(xx, ee) / (b - a))
        cen.append(np.sqrt(a * b))
    return np.array(cen), np.array(avg), edges


def plot_steps(ax, edges, values, **kw):
    """Step plot of bin averages. ax.stairs is NOT used: it draws vertical
    closers down to the baseline, which a log axis sends to the frame
    bottom (the phantom cliffs in the first v3 run)."""
    x = np.asarray(edges, dtype=float)
    y = np.concatenate([np.asarray(values, dtype=float), [values[-1]]])
    ax.step(x, y, where="post", **kw)


def plot_lib(ax, libfile, mt, iso, color, lw=1.0, zorder=2,
             xlo=0.05, xhi=60.0):
    """Plot an NJOY library curve: log-bin averages as stairs below 1 MeV,
    raw points above. sigma <= 0 is masked out - the VIII.0 file carries
    zero rows above 20 MeV, which a log axis draws as a cliff to the frame
    bottom (critique item 6). Prints the 1 MeV bin/raw junction check."""
    d = pd.read_csv(os.path.join(BASE, "07_njoy_results", "curves",
                                 f"{libfile}_{iso}_{mt}.csv"))
    E, xs = d["E_MeV"].values, d["xs_mb"].values
    m = (E >= xlo) & (E <= xhi) & (xs > 0)
    E, xs = E[m], xs[m]
    lo = E < 1.0
    ce, cx, edges = logbin(E[lo], xs[lo], max(xlo, E[lo].min()), 1.0)
    plot_steps(ax, edges, cx, color=color, lw=lw, zorder=zorder)
    hi = E >= 1.0
    ax.plot(E[hi], xs[hi], color=color, lw=lw, zorder=zorder)
    print(f"  {libfile} {iso} {mt}: last bin avg {cx[-1]:.3f} mb, "
          f"first raw {xs[hi][0]:.3f} mb @ {E[hi][0]:.2f} MeV; "
          f"last plotted E {E[-1]:.1f} MeV xs {xs[-1]:.4g} mb")


def plot_tendl(ax, mt, iso, color=None, lw=1.4, zorder=1.5):
    """TENDL-2025: dotted, underneath the libraries (critique item 8),
    0.1-30 MeV only, stairs below 1 MeV like the libraries."""
    if color is None:
        color = C["tendl"]
    d = pd.read_csv(os.path.join(BASE, "07_njoy_results", "tendl_curves",
                                 f"TENDL-2025_{iso}_{mt}.csv"))
    E, xs = d["E_MeV"].values, d["xs_mb"].values
    m = (E >= 0.05) & (E <= 30.0) & (xs > 0)
    E, xs = E[m], xs[m]
    lo = E < 1.0
    ce, cx, edges = logbin(E[lo], xs[lo], max(0.05, E[lo].min()), 1.0)
    plot_steps(ax, edges, cx, color=color, lw=lw, ls=":", zorder=zorder)
    hi = E >= 1.0
    ax.plot(E[hi], xs[hi], color=color, lw=lw, ls=":", zorder=zorder)


def stitch_talys(dense_path, full_path):
    """Dense 0.1-2 MeV TALYS run stitched to the full 0.1-60 MeV grid
    above 2 MeV (critique item 9)."""
    Ed, xd = read_tot(dense_path)
    Ef, xf = read_tot(full_path)
    m = Ef > 2.0
    return (np.concatenate([Ed, Ef[m]]),
            np.concatenate([xd, xf[m]]))




# ---------------------------------------------------------------- Fig. 1
def fig1():
    # RIPL-3 (brief section 6.2)
    ripl = {"50Cr": dict(D0=12.5, D0u=1.2, S0=3.80e-4, S0u=0.40e-4),
            "53Cr": dict(D0=6.70, D0u=0.60, S0=5.10e-4, S0u=1.00e-4)}
    fig, axs = plt.subplots(2, 2, figsize=(W190, 12.5 * CM),
                            constrained_layout=True)
    checks = {}
    for col, (iso, xmax, d100) in enumerate([("50Cr", 800, 17.86),
                                            ("53Cr", 600, 6.46)]):
        mf = pd.read_csv(os.path.join(
            BASE, "02_evaluated_libraries",
            f"ENDF_B-VIII.1_{iso}_mf2.csv"))
        s = mf[(mf["l"] == 0) & (mf["E_keV"] > 0)
               & (mf["E_keV"] <= xmax)].sort_values("E_keV")
        E = s["E_keV"].values
        n = len(E)
        d0 = (E[-1] - E[0]) / (n - 1)
        g0 = s["Gamma_n_eV"].values / np.sqrt(s["E_eV"].values)
        s0mean = g0.mean() / (d0 * 1000.0)
        s0med = np.median(g0) / (d0 * 1000.0)
        tab = pd.read_csv(os.path.join(
            BASE, "01_ntof_tables",
            f"table{'7' if iso == '50Cr' else '8'}_{iso}_resonances.csv"))
        t = tab[tab["l"] == 0].sort_values("E_keV")
        tE = t["E_keV"].values
        tg0 = t["Gamma_n_eV"].values / np.sqrt(t["E_keV"].values * 1000.0)
        checks[iso] = dict(N=n, D0=d0, S0mean=s0mean, S0med=s0med,
                           ntof_n=len(t), widest=np.sort(g0)[::-1][:4])
        print(f"Fig1 {iso}: VIII.1 s-wave N={n}, crude D0={d0:.2f} keV, "
              f"S0 mean={s0mean:.3e}, median={s0med:.3e}, "
              f"n_TOF s-wave n={len(t)}, widest Gamma0^0="
              f"{np.round(np.sort(g0)[::-1][:4], 1)}")

        # ---- top: cumulative count
        ax = axs[0, col]
        style_ax(ax)
        ax.set_xlim(0, xmax)
        ax.set_ylim(0, 70 if iso == "50Cr" else 100)
        eg = np.linspace(0, xmax, 200)
        r = ripl[iso]
        ax.plot(eg, eg / (r["D0"] + r["D0u"]), color=C["grey"], lw=0.8,
                ls=(0, (1, 1.5)), zorder=1)
        ax.plot(eg, eg / (r["D0"] - r["D0u"]), color=C["grey"], lw=0.8,
                ls=(0, (1, 1.5)), zorder=1)
        ax.plot(eg, eg / r["D0"], color=C["grey"], lw=1.0, ls="--",
                zorder=1)
        # crude D0: dash-dot (median S0 below is dotted, so the two
        # red reference lines stay distinguishable in one shared legend)
        ax.plot(eg, eg / d0, color=C["viii1"], lw=1.0, ls=(0, (4, 2)),
                zorder=1)
        ax.step(np.concatenate([[0], E]), np.arange(n + 1),
                where="post", color=C["viii1"], lw=LW, zorder=3)
        ax.step(np.concatenate([[0], tE]), np.arange(len(tE) + 1),
                where="post", color=C["ntof"], lw=LW, zorder=4)
        ax.set_xlabel("E (keV)")
        ax.set_ylabel("N(E)")
        ax.set_title(f"({chr(97 + col)}) {iso}", fontsize=10)
        # numbers as in-panel text (the shared legend below has no values)
        ax.text(0.03, 0.97,
                f"RIPL-3 D0 {r['D0']:.2f}$\\pm${r['D0u']:.2f} keV\n"
                f"crude D0 {d0:.2f} keV",
                transform=ax.transAxes, fontsize=7.5, ha="left", va="top")
        # inset: 0-100 keV staircase, lower right (empty space below the
        # diagonal step curve)
        ins = ax.inset_axes([0.60, 0.10, 0.37, 0.42])
        style_ax(ins)
        ins.tick_params(labelsize=7)
        m100 = E <= 100
        ins.step(np.concatenate([[0], E[m100]]),
                 np.arange(m100.sum() + 1), where="post",
                 color=C["viii1"], lw=1.0)
        tm100 = tE <= 100
        ins.step(np.concatenate([[0], tE[tm100]]),
                 np.arange(tm100.sum() + 1), where="post",
                 color=C["ntof"], lw=1.0)
        ins.set_xlim(0, 100)
        ins.set_ylim(0, 8 if iso == "50Cr" else 17)
        ins.set_title("0-100 keV", fontsize=7.5, pad=2)
        ins.text(98, 0.4 if iso == "50Cr" else 0.8,
                 f"D0 {d100:.2f} keV", fontsize=7, ha="right",
                 va="bottom")

        # ---- bottom: ranked Gamma_n^0 / D0
        ax = axs[1, col]
        style_ax(ax)
        order = np.argsort(g0)[::-1]
        y = g0[order] / (d0 * 1000.0)
        ax.plot(np.arange(1, n + 1), y, color=C["viii1"], lw=0.8,
                marker="o", ms=MS, zorder=3)
        torder = np.argsort(tg0)[::-1]
        ax.plot(np.arange(1, len(tg0) + 1), tg0[torder] / (d0 * 1000.0),
                color=C["ntof"], ls="none", marker="s", ms=MS, zorder=4)
        ax.axhline(s0mean, color=C["viii1"], lw=1.0, ls="--", zorder=2)
        ax.axhline(s0med, color=C["viii1"], lw=1.0, ls=":", zorder=2)
        # RIPL-3 S0 band: dash-dot-dot, distinct from the grey dashed
        # RIPL-3 D0 line in the top panels
        ax.axhline((r["S0"] + r["S0u"]), color=C["grey"], lw=0.9,
                   ls=(0, (5, 2, 1, 2)), zorder=1)
        ax.axhline((r["S0"] - r["S0u"]), color=C["grey"], lw=0.9,
                   ls=(0, (5, 2, 1, 2)), zorder=1)
        ax.set_yscale("log")
        ax.set_xlim(0, n + 2)
        ax.set_ylim(5e-8, 1e-2 if iso == "50Cr" else 4e-2)
        ax.set_xlabel("rank (widest first)")
        ax.set_ylabel(r"$\Gamma_n^0 / D_0$")
        ax.set_title(f"({chr(99 + col)}) {iso}", fontsize=10)
        ax.text(0.03, 0.03,
                f"mean {s0mean:.2e}\nmedian {s0med:.2e}\n"
                f"RIPL-3 {r['S0']:.2e}$\\pm${r['S0u']:.1e}",
                transform=ax.transAxes, fontsize=7.5, ha="left", va="bottom")
        if iso == "53Cr":
            # four widest levels, listed in rank order in the empty
            # space above the curve (per-point labels would overlap:
            # ranks 1-4 sit only ~0.08 cm apart on the page)
            wv = np.sort(g0)[::-1][:4]
            ax.text(2, 3.0e-2,
                    "widest $\\Gamma_n^0$ (eV):\n"
                    + ", ".join(f"{v:.1f}" for v in wv),
                    fontsize=8, ha="left", va="top")
    # one shared legend below the figure (critique item 1)
    fig_legend(fig, [
        Line2D([], [], color=C["viii1"], lw=LW, label="ENDF/B-VIII.1"),
        Line2D([], [], color=C["ntof"], lw=LW, label="n_TOF"),
        Line2D([], [], color=C["grey"], lw=1.0, ls="--",
               label="RIPL-3 D0"),
        Line2D([], [], color=C["viii1"], lw=1.0, ls=(0, (4, 2)),
               label="crude D0"),
        Line2D([], [], color=C["viii1"], lw=1.0, ls="--",
               label="mean S0"),
        Line2D([], [], color=C["viii1"], lw=1.0, ls=":",
               label="median S0"),
        Line2D([], [], color=C["grey"], lw=0.9, ls=(0, (5, 2, 1, 2)),
               label="RIPL-3 S0"),
    ], rect_bottom=0.1, rect_top=0.88, anchor_y=0.075)
    save(fig, "fig1_level_statistics")
    plt.close(fig)
    return checks




# ---------------------------------------------------------------- Fig. 2
def fig2():
    # six inconsistent-K rows (paper and EXFOR agree they are inconsistent)
    bad = {"50Cr": [5.464, 28.48, 37.57, 59.21],
           "53Cr": [76.62, 85.80]}
    fams = [("ENDF/B-VIII.0", "ENDF_B-VIII.0", C["viii0"]),
            ("ENDF/B-VIII.1", "ENDF_B-VIII.1", C["viii1"]),
            ("CENDL-3.2", "CENDL-3.2", C["cendl"])]
    comp = pd.read_csv(os.path.join(FD, "kernel", "kernel_comparison.csv"))
    fig, axs = plt.subplots(1, 2, figsize=(W190, 8.5 * CM),
                            constrained_layout=True)
    ylims = {"50Cr": (-1.85, 1.30), "53Cr": (-1.40, 1.50)}
    allmed = {}
    for col, iso in enumerate(["50Cr", "53Cr"]):
        ax = axs[col]
        style_ax(ax)
        ax.set_xlim(3, 110)
        ax.set_ylim(*ylims[iso])
        ax.set_xscale("log")
        ax.axhline(0, color="black", lw=LW_THIN, zorder=1)
        med = {}
        for name, fn, colr in fams:
            m = comp[(comp["isotope"] == iso)
                     & (comp["library"] == name)]["median_log10"].iloc[0]
            med[name] = m
            ax.axhline(m, color=colr, lw=1.0, ls="--", zorder=1)
        for name, fn, colr in fams:
            k = pd.read_csv(os.path.join(
                FD, "kernel", f"kernel_{iso}_{fn}.csv"))
            for lv, mk in [(0, "o"), (1, "^")]:
                d = k[k["l_ntof"] == lv]
                ax.plot(d["E_keV"], d["log10_ratio"], ls="none",
                        marker=mk, ms=MS, color=colr,
                        markeredgewidth=0.7, zorder=3)
            # open black circles on the inconsistent-K rows
            for e0 in bad[iso]:
                d = k[np.abs(k["E_keV"] - e0) < 0.06]
                if len(d):
                    ax.scatter(d["E_keV"], d["log10_ratio"], s=95,
                               facecolors="none", edgecolors="black",
                               linewidths=0.8, zorder=4)
        ax.set_xlabel("E (keV)")
        if col == 0:
            ax.set_ylabel(r"log$_{10}$(K$_{lib}$ / K$_{n\_TOF}$) (dex)")
        ax.set_title(f"({chr(97 + col)}) {iso}", fontsize=10)
        allmed[iso] = dict(med)
        if iso == "50Cr":
            ax.annotate("", xy=(6.0, -1.12), xytext=(11.5, -0.88),
                        arrowprops=dict(arrowstyle="-", color="black",
                                        lw=0.8, shrinkA=0, shrinkB=2))
            ax.text(12, -0.80,
                    "5.581 keV: $\\Gamma_\\gamma$ = 3.226(15) eV\n"
                    "VIII.0 3.25 eV, VIII.1 4.56 eV",
                    fontsize=8, ha="left", va="top")
            ax.text(0.98, 0.03, "matched 31/33", transform=ax.transAxes,
                    fontsize=8, ha="right", va="bottom")
        else:
            ax.text(0.03, 0.03,
                    "matched 51/51 (VIII.0, VIII.1)\nmatched 41/51 (CENDL-3.2)",
                    transform=ax.transAxes, fontsize=8, ha="left",
                    va="bottom")
        print(f"Fig2 {iso}: medians " +
              ", ".join(f"{k} {v:+.3f}" for k, v in med.items()))
    # one shared legend below the figure; each library entry carries
    # both isotopes' medians (the per-panel values cannot fit one legend)
    fig_legend(fig, [
        Line2D([], [], color=fams[i][2], lw=1.0, ls="--",
               label=f"{fams[i][0]}: "
                     f"{fmt_pm(allmed['50Cr'][fams[i][0]], 3)} (50Cr), "
                     f"{fmt_pm(allmed['53Cr'][fams[i][0]], 3)} (53Cr)")
        for i in range(3)] + [
        Line2D([], [], color="black", ls="none", marker="o", ms=MS,
               label="s-wave"),
        Line2D([], [], color="black", ls="none", marker="^", ms=MS,
               label="p-wave"),
    ], rect_bottom=0.14, rect_top=0.85, anchor_y=0.15)
    save(fig, "fig2_kernel_ratios")
    plt.close(fig)


# ---------------------------------------------------------------- Fig. 3
def fig3():
    fig, axs = plt.subplots(1, 2, figsize=(W190, 14.0 * CM))
    fig.subplots_adjust(left=0.08, right=0.98, top=0.93, bottom=0.36,
                        wspace=0.25)
    # ---- (a) 50Cr (n,2n): Wang-screened EXFOR + TALYS ld2 str5
    ax = axs[0]
    style_ax(ax)
    ax.set_xlim(13, 40)
    ax.set_ylim(0, 155)
    w = pd.read_csv(os.path.join(FD, "wang_screen_50Cr_n2n_ld2str5.csv"))
    Et, xt = read_tot(os.path.join(FD, "talys", "sweep", "50Cr",
                                   "ld2_str5", "xs200000.tot"))
    ax.plot(Et, xt, color=C["talys"], lw=LW_TALYS, zorder=3,
            label="TALYS 2.26 ld2 str5")
    for libfile, colr, name in [("ENDF_B-VIII.0", C["viii0"], "VIII.0"),
                                ("ENDF_B-VIII.1", C["viii1"], "VIII.1"),
                                ("CENDL-3.2", C["cendl"], "CENDL-3.2")]:
        d = pd.read_csv(os.path.join(BASE, "07_njoy_results", "curves",
                                     f"{libfile}_50Cr_MT16.csv"))
        m = (d["E_MeV"] >= 13) & (d["E_MeV"] <= 40) & (d["xs_mb"] > 0)
        ax.plot(d["E_MeV"][m], d["xs_mb"][m], color=colr, lw=1.0,
                zorder=2, label=name)
    td = pd.read_csv(os.path.join(BASE, "07_njoy_results", "tendl_curves",
                                  "TENDL-2025_50Cr_MT16.csv"))
    m = (td["E_MeV"] >= 13) & (td["E_MeV"] <= 30) & (td["xs_mb"] > 0)
    ax.plot(td["E_MeV"][m], td["xs_mb"][m], color=C["tendl"], lw=1.0,
            ls=":", zorder=2, label="TENDL-2025")
    # screened-out points first (light grey, underneath)
    for pat, in [("n-Cr050-MT016-Uwamino-22703006.1992",),
                 ("n-Cr050-MT016-Ikeda-22089036.1988",)]:
        a = read_exfor(os.path.join(BASE, "03_exfor", "Cr050_016_n_2n",
                                    pat))
        ax.plot(a[:, 0], a[:, 2], ls="none", marker="x", ms=MS,
                color=C["lgrey"], markeredgewidth=0.7, zorder=2)
    markers = {"Bormann 1965": "o", "Ghorai 1987": "s",
               "Zhou 2005": "^", "Pasha 2020": "D"}
    per_ds = {}
    for ds, d in w.groupby("dataset"):
        per_ds[ds] = (len(d), d["diff_mb"].mean(),
                      (d["talys_mb"] / d["exfor_mb"]).mean())
        ax.errorbar(d["E_MeV"], d["exfor_mb"], yerr=d["dxs_mb"],
                    fmt=markers[ds], ms=MS, color="black",
                    ecolor="black", elinewidth=0.8, capsize=2,
                    capthick=0.8, markeredgewidth=0.7, zorder=4)
    ax.axvline(13.260, color=C["grey"], lw=0.9, ls=":", zorder=1)
    ax.text(14.2, 100, "13.26 MeV", rotation=90, fontsize=8,
            ha="center", va="center")
    mdiff = w["diff_mb"].mean()
    mratio = (w["talys_mb"] / w["exfor_mb"]).mean()
    ds_order = ["Bormann 1965", "Ghorai 1987", "Zhou 2005",
                "Pasha 2020"]
    ax.text(13.4, 152,
            f"TALYS $-$ EXFOR: +{mdiff:.1f} mb ($\\times${mratio:.2f})\n"
            + ", ".join(f"{ds.split()[0]} $\\times${per_ds[ds][2]:.2f}"
                        for ds in ds_order[:2]) + "\n"
            + ", ".join(f"{ds.split()[0]} $\\times${per_ds[ds][2]:.2f}"
                        for ds in ds_order[2:]),
            fontsize=8, ha="left", va="top")
    ax.set_xlabel("E (MeV)")
    ax.set_ylabel(r"$\sigma$ (mb)")
    ax.set_title("(a) 50Cr(n,2n)49Cr", fontsize=10)
    print(f"Fig3a: mean diff +{mdiff:.2f} mb, mean ratio x{mratio:.2f}; "
          + "; ".join(f"{ds}: x{v[2]:.2f} (n={v[0]})"
                      for ds, v in per_ds.items()))

    # ---- (b) 53Cr (n,p)
    ax = axs[1]
    style_ax(ax)
    ax.set_xlim(4, 22)
    ax.set_ylim(0, 60)
    talys_np = [("ld4_str8", LW_TALYS, "-", "TALYS 2.26 ld4 str8"),
                ("ld3_str5", 1.0, "-", "TALYS 2.26 ld3 str5"),
                ("ld1_str7", 0.8, "-", "TALYS 2.26 ld1 str7")]
    for ld, lw, ls, lab in talys_np:
        Et, xt = read_tot(os.path.join(FD, "talys", "sweep", "53Cr", ld,
                                       "xs010000.tot"))
        ax.plot(Et, xt, color=C["talys"], lw=lw, ls=ls, zorder=3,
                label=lab)
    for libfile, colr, name in [("ENDF_B-VIII.0", C["viii0"], "VIII.0"),
                                ("ENDF_B-VIII.1", C["viii1"], "VIII.1"),
                                ("CENDL-3.2", C["cendl"], "CENDL-3.2")]:
        d = pd.read_csv(os.path.join(BASE, "07_njoy_results", "curves",
                                     f"{libfile}_53Cr_MT103.csv"))
        m = (d["E_MeV"] >= 4) & (d["E_MeV"] <= 22) & (d["xs_mb"] > 0)
        ax.plot(d["E_MeV"][m], d["xs_mb"][m], color=colr, lw=1.0,
                zorder=2, label=name)
    td = pd.read_csv(os.path.join(BASE, "07_njoy_results", "tendl_curves",
                                  "TENDL-2025_53Cr_MT103.csv"))
    m = (td["E_MeV"] >= 4) & (td["E_MeV"] <= 22) & (td["xs_mb"] > 0)
    ax.plot(td["E_MeV"][m], td["xs_mb"][m], color=C["tendl"], lw=1.0,
            ls=":", zorder=2, label="TENDL-2025")
    keep = [("Fessler", "n-Cr053-MT103-Fessler-22406004.1998", "o"),
            ("Kasugai", "n-Cr053-MT103-Kasugai-22433008.1998", "s"),
            ("Smith", "n-Cr053-MT103-Smith-127130022.1981", "^"),
            ("Lalremruata", "n-Cr053-MT103-Lalremruata-33034003.2012",
             "D")]
    Et4, xt4 = read_tot(os.path.join(FD, "talys", "sweep", "53Cr",
                                     "ld4_str8", "xs010000.tot"))
    diffs, ratios = [], []
    for name, fn, mk in keep:
        a = read_exfor(os.path.join(BASE, "03_exfor", "Cr053_103_n_p",
                                    fn))
        tv = np.interp(a[:, 0], Et4, xt4)
        diffs.extend(tv - a[:, 2])
        ratios.extend(tv / a[:, 2])
        yerr = np.where(a[:, 3] > 0, a[:, 3], np.nan)
        ax.errorbar(a[:, 0], a[:, 2], yerr=yerr, fmt=mk, ms=MS,
                    color="black", ecolor="black", elinewidth=0.8,
                    capsize=2, capthick=0.8, markeredgewidth=0.7,
                    zorder=4)
    # dropped points: every other file except .A001 duplicates, grey x
    keepfns = {fn for _, fn, _ in keep}
    ndropped = 0
    for f in sorted(glob.glob(os.path.join(BASE, "03_exfor",
                                           "Cr053_103_n_p", "*"))):
        if os.path.basename(f) in keepfns or "A001" in f:
            continue
        a = read_exfor(f)
        ndropped += len(a)
        ax.plot(a[:, 0], a[:, 2], ls="none", marker="x", ms=MS,
                color=C["lgrey"], markeredgewidth=0.7, zorder=2)
    mdiff = float(np.mean(diffs))
    mratio = float(np.mean(ratios))
    ax.text(21.8, 4, f"ld4 str8: +{mdiff:.1f} mb ($\\times${mratio:.2f})",
            fontsize=8, ha="right", va="center")
    ax.set_xlabel("E (MeV)")
    ax.set_ylabel(r"$\sigma$ (mb)")
    ax.set_title("(b) 53Cr(n,p)53V", fontsize=10)
    print(f"Fig3b: ld4 str8 mean diff +{mdiff:.2f} mb, mean ratio "
          f"x{mratio:.2f} (n={len(diffs)}); dropped points plotted: "
          f"{ndropped}")
    # one shared legend below the figure (18 entries, ncol=4)
    fig_legend(fig, [
        Line2D([], [], color=C["talys"], lw=LW_TALYS,
               label="TALYS 2.26 ld2 str5"),
        Line2D([], [], color=C["talys"], lw=LW_TALYS,
               label="TALYS 2.26 ld4 str8"),
        Line2D([], [], color=C["talys"], lw=1.0,
               label="TALYS 2.26 ld3 str5"),
        Line2D([], [], color=C["talys"], lw=0.8,
               label="TALYS 2.26 ld1 str7"),
        Line2D([], [], color=C["viii0"], lw=1.0, label="ENDF/B-VIII.0"),
        Line2D([], [], color=C["viii1"], lw=1.0, label="ENDF/B-VIII.1"),
        Line2D([], [], color=C["cendl"], lw=1.0, label="CENDL-3.2"),
        Line2D([], [], color=C["tendl"], lw=1.0, ls=":",
               label="TENDL-2025"),
        Line2D([], [], color="black", ls="none", marker="o", ms=MS,
               label="Bormann (9)"),
        Line2D([], [], color="black", ls="none", marker="s", ms=MS,
               label="Ghorai (5)"),
        Line2D([], [], color="black", ls="none", marker="^", ms=MS,
               label="Zhou (4)"),
        Line2D([], [], color="black", ls="none", marker="D", ms=MS,
               label="Pasha (1)"),
        Line2D([], [], color="black", ls="none", marker="o", ms=MS,
               label="Fessler (19)"),
        Line2D([], [], color="black", ls="none", marker="s", ms=MS,
               label="Kasugai (6)"),
        Line2D([], [], color="black", ls="none", marker="^", ms=MS,
               label="Smith (23)"),
        Line2D([], [], color="black", ls="none", marker="D", ms=MS,
               label="Lalremruata (1)"),
        Line2D([], [], color=C["lgrey"], ls="none", marker="x", ms=MS,
               label="screened out (32)"),
        Line2D([], [], color=C["lgrey"], ls="none", marker="x", ms=MS,
               label=f"dropped ({ndropped})"),
    ], y=0.29)
    save(fig, "fig3_talys_vs_exfor")
    plt.close(fig)


# ---------------------------------------------------------------- Fig. 4
def fig4():
    xia = read_exfor(os.path.join(BASE, "03_exfor", "Cr050_102_n_gamma",
                                  "n-Cr050-MT102-YIJUNXIAA-32648002.2002"))
    fig, axs = plt.subplots(1, 2, figsize=(W190, 10.5 * CM), sharey=True)
    fig.subplots_adjust(left=0.08, right=0.98, top=0.90, bottom=0.30,
                        wspace=0.25)
    # (sweep ld, constr _full dir, dense uncons dir, dense constr dir, knob)
    prim = {"50Cr": ("ld2_str5", "50Cr_ld2_str5_sg0.35_full",
                     "50Cr_ld2_str5_uncons", "50Cr_ld2_str5_sg0.35",
                     "sg 0.35"),
            "53Cr": ("ld4_str8", "53Cr_ld4_str8_ft0.5_full",
                     "53Cr_ld4_str8_uncons", "53Cr_ld4_str8_ft0.5",
                     "ft 0.5")}
    gap = {}
    for col, iso in enumerate(["50Cr", "53Cr"]):
        ax = axs[col]
        style_ax(ax)
        ax.set_xlim(0.04, 30)
        ax.set_ylim(1e-3, 1e2)
        ax.set_xscale("log")
        ax.set_yscale("log")
        ax.set_xticks([0.05, 0.1, 0.2, 0.5, 1, 2, 5, 10, 20])
        ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:g}"))
        ax.xaxis.set_minor_formatter(NullFormatter())
        # n_TOF region: shaded band + dashed boundary line (critique item 4)
        ax.axvspan(0.04, 0.1, color="0.94", zorder=0)
        ax.axvline(0.1, color="0.4", lw=0.8, ls="--", zorder=1)
        ax.text(0.063, 60, "n_TOF region", rotation=90, ha="center",
                va="top", color="0.35", fontsize=7)
        ld, cdir, udense, cdense, knob = prim[iso]
        # TALYS: dense 0.1-2 MeV runs stitched to the full grids above 2 MeV
        Eu, xu = stitch_talys(
            os.path.join(FD, "talys", "lowE-constr-dense", udense,
                         "xs000000.tot"),
            os.path.join(FD, "talys", "sweep", iso, ld, "xs000000.tot"))
        Ec, xc = stitch_talys(
            os.path.join(FD, "talys", "lowE-constr-dense", cdense,
                         "xs000000.tot"),
            os.path.join(FD, "talys", "constr", cdir, "xs000000.tot"))
        print(f"Fig4 {iso} stitch: dense@2.0 uncon {xu[Eu == 2.0][0]:.3f} / "
              f"constr {xc[Ec == 2.0][0]:.3f} mb; first full-grid pt >2 MeV: "
              f"uncon {xu[Eu > 2.0][0]:.3f} @ {Eu[Eu > 2.0][0]:.1f} MeV, "
              f"constr {xc[Ec > 2.0][0]:.3f} @ {Ec[Ec > 2.0][0]:.1f} MeV")
        ax.plot(Eu, xu, color=C["talys"], lw=LW_TALYS, zorder=4,
                solid_joinstyle="round")
        ax.plot(Ec, xc, color=C["talys"], lw=LW_TALYS, ls="--", zorder=4,
                solid_joinstyle="round")
        # TENDL underneath, then the three library families (stairs <1 MeV)
        plot_tendl(ax, "MT102", iso)
        for libfile, colr in [("ENDF_B-VIII.0", C["viii0"]),
                              ("ENDF_B-VIII.1", C["viii1"]),
                              ("CENDL-3.2", C["cendl"])]:
            plot_lib(ax, libfile, "MT102", iso, colr)
        if iso == "50Cr":
            # Xia with error bars; the 0.05 MeV point is an open marker:
            # it lies below the TALYS grid start (no TALYS below 0.1 MeV)
            m5 = xia[:, 0] >= 0.1
            ax.errorbar(xia[m5, 0], xia[m5, 2], yerr=xia[m5, 3],
                        fmt="o", ms=4, mfc="black", mec="white", mew=0.7,
                        ecolor="black", elinewidth=0.8, capsize=1.5,
                        capthick=0.8, zorder=5)
            ax.errorbar(xia[~m5, 0], xia[~m5, 2], yerr=xia[~m5, 3],
                        fmt="o", ms=4, mfc="none", mec="black", mew=0.8,
                        ecolor="black", elinewidth=0.8, capsize=1.5,
                        capthick=0.8, zorder=5)
            # Xia gap from the dense runs at the exact Xia energies (N = 5)
            du = float(np.mean(np.interp(xia[m5, 0], Eu, xu) - xia[m5, 2]))
            dc = float(np.mean(np.interp(xia[m5, 0], Ec, xc) - xia[m5, 2]))
            gap[iso] = (du, dc)
            # annotation in the empty area above 10 mb, E > 1 MeV
            ax.text(0.97, 0.96,
                    "Mean TALYS \u2212 Xia (N = 5):\n"
                    f"unconstrained {fmt_pm(du)} mb\n"
                    f"PSF-constrained {fmt_pm(dc)} mb",
                    transform=ax.transAxes, fontsize=8, ha="right",
                    va="top")
            print(f"Fig4 Xia gap (dense runs, N=5): {fmt_pm(du)} -> "
                  f"{fmt_pm(dc)} mb (v2 coarse-grid N=6: +4.29 -> -1.37 mb)")
        ax.set_xlabel("E (MeV)")
        if col == 0:
            ax.set_ylabel(r"$\sigma$(n,$\gamma$) (mb)")
        A = int(iso[:2])
        ax.set_title(f"({chr(97 + col)}) $^{{{A}}}$Cr(n,$\\gamma$)"
                     f"$^{{{A + 1}}}$Cr, TALYS {ld.replace('_', ' ')}",
                     fontsize=10, loc="left")
    # one shared legend below the figure (critique item 1)
    fig_legend(fig, [
        Line2D([], [], color=C["talys"], lw=LW_TALYS,
               label="TALYS 2.26, unconstrained"),
        Line2D([], [], color=C["talys"], lw=LW_TALYS, ls="--",
               label="TALYS 2.26, PSF-constrained"),
        Line2D([], [], color=C["viii0"], lw=1.0, label="ENDF/B-VIII.0"),
        Line2D([], [], color=C["viii1"], lw=1.0, label="ENDF/B-VIII.1"),
        Line2D([], [], color=C["cendl"], lw=1.0, label="CENDL-3.2"),
        Line2D([], [], color=C["tendl"], lw=1.0, ls=":",
               label="TENDL-2025"),
        Line2D([], [], color="black", ls="none", marker="o", ms=MS,
               label="Xia (2002)"),
    ], y=0.20)
    save(fig, "fig4_ngamma_above_0p1mev")
    plt.close(fig)
    return gap




# ---------------------------------------------------------------- Fig. 5
def fig5():
    binned = pd.read_csv(os.path.join(FD, "binned_capture.csv"))
    # MACS30 / n_TOF ratios, unconstrained -> constrained (brief 6.9)
    macs = {("50Cr", "ld2_str5"): (0.95, 0.60),
            ("50Cr", "ld2_str6"): (0.70, 0.62),
            ("53Cr", "ld4_str8"): (0.90, 0.63),
            ("53Cr", "ld3_str5"): (0.94, 0.48)}
    specs = [("50Cr", "ld2_str5", "sg0.35", False),
             ("50Cr", "ld2_str6", "ft0.75", False),
             ("53Cr", "ld4_str8", "ft0.5", True),
             ("53Cr", "ld3_str5", "sg0.25", True)]
    fig, axs = plt.subplots(2, 2, figsize=(W190, 12.5 * CM))
    fig.subplots_adjust(left=0.10, right=0.98, top=0.92, bottom=0.16,
                        wspace=0.22, hspace=0.45)
    for i, (iso, ld, knob, edge) in enumerate(specs):
        ax = axs.flat[i]
        style_ax(ax)
        ax.set_xlim(0, 100)
        ax.set_ylim(-0.98, 0.90)
        ax.axhline(0, color="black", lw=LW_THIN, zorder=1)
        ax.axvline(10, color=C["grey"], lw=0.9, ls=":", zorder=1)
        ax.text(1, -0.93, "0-10 keV excluded", fontsize=8,
                ha="left", va="bottom")
        avg = binned[binned["isotope"] == iso]["avg_sigma_mb"].values
        centres = np.arange(5, 100, 10, dtype=float)

        def bin_curve(path):
            E, xs = read_tot(path)
            out = []
            for lo, hi in zip(range(0, 100, 10), range(10, 101, 10)):
                m = (E * 1000 >= lo) & (E * 1000 < hi)
                out.append(xs[m].mean())
            return np.array(out)

        unc = bin_curve(os.path.join(
            FD, "talys", "scan", f"{iso}_{ld}_gg1.0", "xs000000.tot"))
        con = bin_curve(os.path.join(
            FD, "talys", "lowE-constr", f"{iso}_{ld}_{knob}",
            "xs000000.tot"))
        lu = np.log10(unc / avg)
        lc = np.log10(con / avg)
        ax.plot(centres, lu, color=C["talys"], lw=1.2, marker="o",
                ms=MS, zorder=3, label="unconstrained (gg 1.0)")
        ax.plot(centres, lc, color=C["talys"], lw=1.2, ls="--",
                marker="s", ms=MS, zorder=3, label="PSF-constrained")
        mu = float(np.mean(np.abs(lu[1:])))
        mc = float(np.mean(np.abs(lc[1:])))
        m0, m1 = macs[(iso, ld)]
        ax.set_title(f"({chr(97 + i)}) {iso} {ld.replace('_', ' ')} "
                     f"({knob})", fontsize=10)
        if edge:
            ax.text(98, 0.86, "best knob at scan edge", fontsize=8,
                    ha="right", va="top")
        ax.text(98, -0.62,
                f"mean|log$_{{10}}$| {mu:.2f} $\\rightarrow$ {mc:.2f}"
                f"\nMACS30 {m0:.2f} $\\rightarrow$ {m1:.2f}",
                fontsize=8, ha="right", va="bottom")
        ax.set_xlabel("bin centre (keV)")
        if i in (0, 2):
            ax.set_ylabel(r"log$_{10}$(TALYS / binned avg) (dex)")
        if i == 0:
            # the 80-90 keV bin holds a single level (flagged in the list)
            ax.text(82, 0.78, "1 level", fontsize=8, ha="right",
                    va="center")
            pass  # legend is shared, below the figure
        print(f"Fig5 {iso} {ld} {knob}: mean|log10| 10-100 keV "
              f"{mu:.3f} -> {mc:.3f}; max|.| unc {np.max(np.abs(lu)):.2f}, "
              f"con {np.max(np.abs(lc)):.2f}")
    # one shared legend below the figure
    fig_legend(fig, [
        Line2D([], [], color=C["talys"], lw=1.2, marker="o", ms=MS,
               label="TALYS 2.26, unconstrained (gg 1.0)"),
        Line2D([], [], color=C["talys"], lw=1.2, ls="--", marker="s",
               ms=MS, label="TALYS 2.26, PSF-constrained"),
    ], y=0.08)
    save(fig, "fig5_psf_shape")
    plt.close(fig)


# ---------------------------------------------------------------- Fig. 6
def fig6():
    # libraries from NJOY (0 K column); the rest from the figure list
    # (brief sections 6.10/6.11), in mb
    lib = pd.read_csv(os.path.join(BASE, "07_njoy_results",
                                   "library_macs.csv"))
    libv = {}
    for _, r in lib.iterrows():
        if r["library"] in ("ENDF_B-VIII.0", "ENDF_B-VIII.1",
                            "CENDL-3.2"):
            libv[(r["library"], int(r["isotope"]))] = r["MACS30_0K_mb"]
    rows50 = [
        ("n_TOF", 35.0, 2.4, "black"),
        ("KADoNiS v0.3", 49.0, 13.0, C["grey"]),
        ("HiSPANoS", 37.1, 2.0, C["grey"]),
        ("ENDF/B-VIII.0", libv[("ENDF_B-VIII.0", 50)], 0.0, C["viii0"]),
        ("ENDF/B-VIII.1", libv[("ENDF_B-VIII.1", 50)], 0.0, C["viii1"]),
        ("CENDL-3.2", libv[("CENDL-3.2", 50)], 0.0, C["cendl"]),
        ("TENDL-2025", 40.19, 0.0, C["tendl"]),
        ("TALYS ld2 str5, uncons.", 33.16, 0.0, C["talys"]),
        ("TALYS ld2 str5, cons.", 21.03, 0.0, C["talys"]),
        ("TALYS ld2 str6, uncons.", 24.36, 0.0, C["talys"]),
        ("TALYS ld2 str6, cons.", 21.81, 0.0, C["talys"]),
    ]
    rows53 = [
        ("n_TOF", 30.9, 2.2, "black"),
        ("KADoNiS v0.3", 58.0, 10.0, C["grey"]),
        ("ENDF/B-VIII.0", libv[("ENDF_B-VIII.0", 53)], 0.0, C["viii0"]),
        ("ENDF/B-VIII.1", libv[("ENDF_B-VIII.1", 53)], 0.0, C["viii1"]),
        ("CENDL-3.2", libv[("CENDL-3.2", 53)], 0.0, C["cendl"]),
        ("TENDL-2025", 52.40, 0.0, C["tendl"]),
        ("TALYS ld4 str8, uncons.", 27.86, 0.0, C["talys"]),
        ("TALYS ld4 str8, cons.", 19.59, 0.0, C["talys"]),
        ("TALYS ld3 str5, uncons.", 29.13, 0.0, C["talys"]),
        ("TALYS ld3 str5, cons.", 14.78, 0.0, C["talys"]),
    ]
    fig, axs = plt.subplots(2, 1, figsize=(W190, 13.0 * CM))
    fig.subplots_adjust(left=0.24, right=0.98, top=0.94, bottom=0.08,
                        hspace=0.35)
    for col, (iso, rows, ntof, ntof_u) in enumerate([
            ("50Cr", rows50, 35.0, 2.4), ("53Cr", rows53, 30.9, 2.2)]):
        ax = axs[col]
        style_ax(ax)
        ax.set_xlim(0, 92)
        ax.set_ylim(-0.6, len(rows) - 0.4)
        ax.invert_yaxis()
        ax.set_yticks(range(len(rows)))
        ax.set_yticklabels([r[0] for r in rows], fontsize=9)
        ax.axvline(ntof - ntof_u, color="black", lw=0.9,
                   ls=(0, (3, 2)), zorder=1)
        ax.axvline(ntof + ntof_u, color="black", lw=0.9,
                   ls=(0, (3, 2)), zorder=1)
        for y, (name, val, err, colr) in enumerate(rows):
            open_m = "cons." in name
            ax.plot([0, val], [y, y], color=colr, lw=1.0, zorder=2)
            ax.plot([val], [y], marker="o", ms=4.5, color=colr,
                    markerfacecolor="white" if open_m else colr,
                    markeredgewidth=1.0, zorder=3)
            if err:
                ax.errorbar([val], [y], xerr=[[err], [err]], fmt="none",
                            ecolor="black", elinewidth=0.9, capsize=2.5,
                            capthick=0.9, zorder=3)
            _bb = dict(facecolor="white", edgecolor="none", pad=0.8)
            if name == "n_TOF":
                ax.text(val + err + 1.5, y, "ref.", fontsize=8,
                        ha="left", va="center", bbox=_bb)
                continue
            lx = val + (err if err else 0) + 1.5
            ax.text(lx, y, f"$\\times${val / ntof:.2f}", fontsize=8,
                    ha="left", va="center", bbox=_bb)
        if col == 1:
            ax.set_xlabel("MACS30 (mb)")
        ax.set_title(f"({chr(97 + col)}) {iso}", fontsize=10)
        print(f"Fig6 {iso}: n_TOF {ntof} mb; " +
              ", ".join(f"{r[0]} {r[1]:.2f} (x{r[1] / ntof:.2f})"
                        for r in rows))
    save(fig, "fig6_macs30")
    plt.close(fig)


# ---------------------------------------------------------------- Fig. 7
def fig7():
    fig = plt.figure(figsize=(W190, 12.0 * CM), constrained_layout=True)
    gs = fig.add_gridspec(2, 2, height_ratios=[3, 1], hspace=0.08,
                          wspace=0.28)
    ax_a = fig.add_subplot(gs[0, 0])
    ax_r = fig.add_subplot(gs[1, 0], sharex=ax_a)
    ax_b = fig.add_subplot(gs[:, 1])

    # ---- (a) natCr, 2-60 MeV, with residual strip
    style_ax(ax_a)
    style_ax(ax_r)
    weights = {"50Cr_ld2_str5": 0.04345, "52Cr_ld1_str9": 0.83789,
               "53Cr_ld4_str8": 0.09501, "54Cr_ld1_str9": 0.02365}
    E0 = None
    tot = None
    for ld, wgt in weights.items():
        E, x = read_tot(os.path.join(FD, "talys", "sigtot", ld,
                                     "total.tot"))
        if E0 is None:
            E0, tot = E, wgt * x
        else:
            tot = tot + wgt * np.interp(E0, E, x)
    ax_a.plot(E0, tot, color=C["talys"], lw=LW_TALYS, zorder=3,
              label="TALYS 2.26 (abund.-weighted)")
    sig = [("Abfalterer 2001",
            "n-Cr000-MT001-Abfalterer-13753017.2001", "o", "black"),
           ("Larson 1980", "n-Cr000-MT001-Larson-12882008.1980", "s",
            C["dgrey"]),
           ("Perey 1973", "n-Cr000-MT001-Perey-10342004.1973", "^",
            "#888888"),
           ("Cierjacks 1968",
            "n-Cr000-MT001-Cierjacks-20012003.1968", "D", C["lgrey"])]
    res = []
    for name, fn, mk, colr in sig:
        files = [fn] if "Cierjacks" not in fn else [
            "n-Cr000-MT001-Cierjacks-20012003.1968",
            "n-Cr000-MT001-Cierjacks-20012005.1968"]
        for f in files:
            a = read_exfor(os.path.join(FD, "exfor_sigtot", f))
            m = (a[:, 0] >= 2) & (a[:, 0] <= 60)
            ax_a.plot(a[m, 0], a[m, 2], ls="none", marker=mk, ms=2,
                      color=colr, zorder=2)
            ax_r.plot(a[m, 0],
                      np.log10(np.interp(a[m, 0], E0, tot) / a[m, 2]),
                      ls="none", marker=mk, ms=1.8, color=colr, zorder=2)
            res.extend(np.log10(np.interp(a[m, 0], E0, tot) / a[m, 2]))
    res = np.array(res)
    print(f"Fig7a residual: n={len(res)}, range {res.min():.3f}.."
          f"{res.max():.3f} dex")
    ax_a.set_xlim(2, 60)
    ax_a.set_ylim(1200, 9000)
    ax_a.set_yscale("log")
    ax_a.set_ylabel(r"$\sigma_{tot}$ (mb)")
    ax_a.set_title("(a) natCr", fontsize=10)
    ax_a.tick_params(labelbottom=False)
    ax_r.axhline(0, color="black", lw=LW_THIN, zorder=1)
    ax_r.set_ylim(-0.25, 0.25)
    ax_r.set_xlabel("E (MeV)")
    ax_r.set_ylabel(r"log$_{10}$(TALYS/EXFOR)", fontsize=9)

    # ---- (b) 53Cr, 0.01-2 MeV
    style_ax(ax_b)
    ax_b.set_xlim(0.01, 2)
    ax_b.set_ylim(1.5e1, 1.2e5)
    ax_b.set_xscale("log")
    ax_b.set_yscale("log")
    # TALYS ld4 str8: low-E scan total.tot stitched to the full-grid one
    Es, xs_ = read_tot(os.path.join(FD, "talys", "scan",
                                   "53Cr_ld4_str8_gg1.0", "total.tot"))
    Ef, xf = read_tot(os.path.join(FD, "talys", "sigtot",
                                   "53Cr_ld4_str8", "total.tot"))
    E4 = np.concatenate([Es[Es < 0.1], Ef[Ef >= 0.1]])
    x4 = np.concatenate([xs_[Es < 0.1], xf[Ef >= 0.1]])
    ax_b.plot(E4, x4, color=C["talys"], lw=LW_TALYS, zorder=3,
              label="TALYS 2.26 ld4 str8")
    E3, x3 = read_tot(os.path.join(FD, "talys", "sigtot",
                                   "53Cr_ld3_str5", "total.tot"))
    ax_b.plot(E3, x3, color=C["talys"], lw=0.8, ls="-", zorder=3,
              label="TALYS 2.26 ld3 str5")
    for libfile, colr, name in [("ENDF_B-VIII.0", C["viii0"], "VIII.0"),
                                ("ENDF_B-VIII.1", C["viii1"], "VIII.1"),
                                ("CENDL-3.2", C["cendl"], "CENDL-3.2")]:
        plot_lib(ax_b, libfile, "MT1", "53Cr", colr, xlo=0.01, xhi=2.0)
    good = read_exfor(os.path.join(
        FD, "exfor_sigtot", "n-Cr053-MT001-Good-11626021.1966"))
    muel = read_exfor(os.path.join(
        FD, "exfor_sigtot", "n-Cr053-MT001-Mueller-20155012.1971"))
    print(f"Fig7b: Good xs<=0 dropped: {(good[:, 2] <= 0).sum()} of "
          f"{len(good)} points")
    g = good[(good[:, 2] > 0) & (good[:, 0] >= 0.01)
             & (good[:, 0] <= 2)]
    mu = muel[(muel[:, 2] > 0) & (muel[:, 0] >= 0.01)
              & (muel[:, 0] <= 2)]
    ax_b.plot(g[:, 0], g[:, 2], ls="none", marker="o", ms=2,
              color="black", zorder=2)
    ax_b.plot(mu[:, 0], mu[:, 2], ls="none", marker="s", ms=2,
              color=C["dgrey"], zorder=2)
    # mean log10(TALYS/EXFOR) below 200 keV, ld4 str8
    vals = []
    for a in (g, mu):
        m = a[:, 0] < 0.2
        vals.extend(np.log10(np.interp(a[m, 0], E4, x4) / a[m, 2]))
    meanlog = float(np.mean(vals))
    ax_b.text(0.011, 1.1e5,
              "mean TALYS/EXFOR < 200 keV:\n"
              f"+{meanlog:.2f} dex (Foster 1971: no pts)",
              fontsize=8, ha="left", va="top")
    print(f"Fig7b: mean log10(TALYS/EXFOR) below 200 keV: "
          f"+{meanlog:.3f} dex (n={len(vals)}); "
          "Foster 1971 data start at 2.26 MeV, outside the panel")
    ax_b.set_xlabel("E (MeV)")
    ax_b.set_ylabel(r"$\sigma_{tot}$ (mb)")
    ax_b.set_title("(b) 53Cr", fontsize=10)
    # one shared legend below the figure
    fig_legend(fig, [
        Line2D([], [], color=C["talys"], lw=LW_TALYS,
               label="TALYS 2.26 (abund.-weighted)"),
        Line2D([], [], color=C["talys"], lw=LW_TALYS,
               label="TALYS 2.26 ld4 str8"),
        Line2D([], [], color=C["talys"], lw=0.8,
               label="TALYS 2.26 ld3 str5"),
        Line2D([], [], color=C["viii0"], lw=1.0, label="ENDF/B-VIII.0"),
        Line2D([], [], color=C["viii1"], lw=1.0, label="ENDF/B-VIII.1"),
        Line2D([], [], color=C["cendl"], lw=1.0, label="CENDL-3.2"),
        Line2D([], [], color="black", ls="none", marker="o", ms=MS,
               label="Abfalterer 2001"),
        Line2D([], [], color=C["dgrey"], ls="none", marker="s", ms=MS,
               label="Larson 1980"),
        Line2D([], [], color="#888888", ls="none", marker="^", ms=MS,
               label="Perey 1973"),
        Line2D([], [], color=C["lgrey"], ls="none", marker="D", ms=MS,
               label="Cierjacks 1968"),
        Line2D([], [], color="black", ls="none", marker="o", ms=MS,
               label="Good 1966"),
        Line2D([], [], color=C["dgrey"], ls="none", marker="s", ms=MS,
               label="Mueller 1971"),
    ], rect_bottom=0.15, rect_top=0.83, anchor_y=0.12)
    save(fig, "fig7_sigtot")
    plt.close(fig)


CAPTIONS = {
    "fig1_level_statistics":
        "s-wave level statistics of 50Cr and 53Cr: cumulative counts (top) "
        "and ranked S0 contributions (bottom) from ENDF/B-VIII.1, with "
        "n_TOF levels and RIPL-3. VIII.1 s-wave counts use E <= 800/600 keV "
        "(N = 64/92); the brief's RRR-end counts are 62/91.",
    "fig2_kernel_ratios":
        "Library-to-n_TOF radiative-kernel ratios per resonance; dashed "
        "lines are unweighted medians; INDEN (VIII.1) runs high for 53Cr. "
        "Open circles mark the six inconsistent-K rows (paper and EXFOR "
        "agree).",
    "fig3_talys_vs_exfor":
        "TALYS 2.26, library and TENDL-2025 curves against Wang-screened "
        "EXFOR data: 50Cr(n,2n) is overpredicted by x1.41 (mean of ratios; "
        "list ratio-of-means x1.38), 53Cr(n,p) is unbiased (ld4 str8 x0.96; "
        "list x0.91). ld3 str5 (n,p): +0.4 mb / x0.90.",
    "fig4_ngamma_above_0p1mev":
        "(n,gamma) cross sections from 0.1 to 30 MeV: TALYS 2.26 before and "
        "after PSF constraint, evaluated libraries, TENDL-2025 and Xia "
        "(2002) data. Below 1 MeV: log-bin averages, 10 per decade. "
        "Shaded band: n_TOF region (below 0.1 MeV, constrained TALYS "
        "above). VIII.0 and CENDL-3.2 end at 20 MeV. TENDL-2025 coincides "
        "with VIII.1 below ~1 MeV. At the 1 MeV bin/raw junction the last "
        "bin average sits above the first raw point (50Cr: VIII.0 4.05 vs "
        "2.93, VIII.1 4.64 vs 3.54, CENDL-3.2 7.50 vs 5.48 mb; 53Cr within "
        "0.03 dex) - a step of the binning convention on the steeply "
        "falling curve, not a data feature. The 0.05 MeV Xia point (open marker) "
        "has no TALYS below 0.1 MeV. (a) sg 0.35, (b) ft 0.5. CENDL-3.2 "
        "falls ~2 decades between 10 and 20 MeV with no 10-15 MeV bump "
        "(checked against raw MT102 - real). Constrained TALYS undershoots "
        "Xia at 0.145, 0.27 and 1.052 MeV; the mean hides an energy trend - "
        "no validation claim above ~1 MeV (data stop at 1.052 MeV). (b) no "
        "usable EXFOR (n,gamma) above 100 keV.",
    "fig5_psf_shape":
        "TALYS/n_TOF binned-average capture in 10-keV bins: PSF constraint "
        "improves 10-100 keV but cannot fix 0-10 keV and degrades MACS30.",
    "fig6_macs30":
        "MACS30 at kT = 30 keV for 50Cr and 53Cr; NJOY values run ~1-2% "
        "above the parent paper's Table 5. Filled lollipops: unconstrained "
        "TALYS; open: PSF-constrained.",
    "fig7_sigtot":
        "TALYS total cross sections are validated above 2 MeV (natCr) but "
        "overpredict 53Cr below ~200 keV. Foster 1971 starts at 2.26 MeV, "
        "outside panel (b).",
}


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    fig1()
    fig2()
    fig3()
    fig4()
    fig5()
    fig6()
    fig7()
    with open(os.path.join(OUT, "captions_v3.txt"), "w") as f:
        for k, v in CAPTIONS.items():
            f.write(f"Fig. {k}: {v}\n\n")
    print("All 7 figures written to", OUT)
