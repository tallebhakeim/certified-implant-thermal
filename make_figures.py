"""Figures of Article 9 v2 (IEEE TBME).  Reads results_v2.json, fields_v2.npz, bench_results.json,
check3d_results.json, pmax_results.json.  Output: fig*.png (600 dpi) + fig*.pdf in figures/."""
import json, os, sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.tri as mtri
from matplotlib.colors import LogNorm
from matplotlib.patches import Rectangle

plt.rcParams.update({"font.size": 8, "axes.labelsize": 8, "axes.titlesize": 8, "legend.fontsize": 7,
                     "xtick.labelsize": 7, "ytick.labelsize": 7, "font.family": "DejaVu Sans",
                     "axes.linewidth": 0.6, "lines.linewidth": 1.0, "savefig.dpi": 600})
W1, W2 = 3.5, 7.16
os.makedirs("figures", exist_ok=True)
R = json.load(open("results_v2.json")); B = json.load(open("bench_results.json"))
C3 = json.load(open("check3d_results.json")); PM = json.load(open("pmax_results.json"))
F = np.load("fields_v2.npz", allow_pickle=True)
Rb, Rc, Rs, Rsc, a, zb, zt = F["geom"]
MM = 1e3
C_IDLE, C_CH, C_LIM = "#4C72B0", "#C44E52", "#555555"


def save(fig, name):
    fig.savefig(f"figures/{name}.png", bbox_inches="tight"); fig.savefig(f"figures/{name}.pdf", bbox_inches="tight")
    plt.close(fig)


def layers(ax, zoom=False):
    th = np.linspace(-np.pi / 2, np.pi / 2, 400)
    for Rr in [Rb, Rc, Rs, Rsc]:
        ax.plot(Rr * np.cos(th) * MM, Rr * np.sin(th) * MM, color="k", lw=0.5)
    ax.add_patch(Rectangle((0, zb * MM), a * MM, (zt - zb) * MM, fc="#d9d9d9", ec="k", lw=0.6))


# ------------------------------------------------------------------ Fig 1: model
def fig1():
    import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from certex.implant_axi import build_head_mesh, HeadGeom
    hm = build_head_mesh(HeadGeom(), hmin=0.3e-3, hmax=4e-3, with_air=False)
    fig, axs = plt.subplots(1, 2, figsize=(W2, 3.3), gridspec_kw=dict(width_ratios=[1, 1.35]))
    ax = axs[0]
    cols = {1: "#f4c7a1", 2: "#efe6c8", 3: "#b9d7ea", 4: "#e7b7c8", 5: "#bdbdbd"}
    cen = hm.pts[hm.tris].mean(1)
    for k, c in cols.items():
        m = hm.reg == k
        ax.tripcolor(hm.pts[:, 0] * MM, hm.pts[:, 1] * MM, hm.tris[m], facecolors=np.ones(m.sum()),
                     cmap=matplotlib.colors.ListedColormap([c]), shading="flat")
    layers(ax)
    ax.plot([20], [92.5], "o", ms=4, mfc="#C44E52", mec="k", mew=0.5)
    ax.plot([9], [0.5 * (zb + zt) * MM], "o", ms=3, mfc="#4C72B0", mec="k", mew=0.5)
    ax.annotate("charger coil\n(r = 20 mm, 5 turns)", (20, 92.5), (30, 108), fontsize=7, arrowprops=dict(arrowstyle="-", lw=0.5))
    ax.annotate("receiver coil\n(r = 9 mm, 8 turns)", (9, 81), (24, 52), fontsize=7, bbox=dict(fc="w", ec="none", alpha=0.85, pad=0.5), arrowprops=dict(arrowstyle="-", lw=0.5))
    from matplotlib.patches import Patch
    ax.legend(handles=[Patch(fc=cols[k], ec="k", lw=0.4, label=n) for k, n in
                       [(1, "scalp"), (2, "skull"), (3, "CSF"), (4, "brain"), (5, "implant")]],
              loc="lower left", bbox_to_anchor=(1.01, 0.0), frameon=False, fontsize=6.5, handlelength=1.2)
    ax.set_xlim(0, 100); ax.set_ylim(-95, 125); ax.set_aspect("equal")
    ax.set_xlabel("r (mm)"); ax.set_ylabel("z (mm)"); ax.set_title("(a) meridian plane, symmetry axis r = 0", loc="left")
    ax.text(1.03, 0.62, "skin: Robin,\nh = 10 W m$^{-2}$K$^{-1}$;\nh = 0 under the\ncharger (r < 30 mm)", fontsize=6.5, transform=ax.transAxes, va="top")
    ax = axs[1]
    sel = (cen[:, 0] < 0.018) & (cen[:, 1] > 0.0715)
    ax.triplot(mtri.Triangulation(hm.pts[:, 0] * MM, hm.pts[:, 1] * MM, hm.tris[sel]), lw=0.15, color="#888888")
    for i, c in enumerate(hm.cortex_cells[:-1]):
        if i < 18:
            ax.tripcolor(hm.pts[:, 0] * MM, hm.pts[:, 1] * MM, hm.tris[c], facecolors=np.ones(c.sum()) * (i % 2),
                         cmap=matplotlib.colors.ListedColormap(["#C44E52", "#e8a3a5"]), shading="flat", alpha=0.85)
    for i, c in enumerate(hm.contact_cells):
        ax.tripcolor(hm.pts[:, 0] * MM, hm.pts[:, 1] * MM, hm.tris[c], facecolors=np.ones(c.sum()) * (i % 2),
                     cmap=matplotlib.colors.ListedColormap(["#4C72B0", "#9db4d8"]), shading="flat", alpha=0.85)
    th = np.linspace(0, np.pi / 2, 400)
    for Rr in [Rb, Rc, Rs, Rsc]:
        ax.plot(Rr * np.sin(th) * MM, Rr * np.cos(th) * MM, color="k", lw=0.6)
    ax.add_patch(Rectangle((0, zb * MM), a * MM, (zt - zb) * MM, fc="none", ec="k", lw=0.9))
    ax.text(3.5, 81.2, "implant\n(23 mm × 8 mm coin)", fontsize=7)
    ax.annotate("cortex cells (1 mm)", (3, 74.6), (0.6, 72.0), fontsize=7, color="#C44E52",
                arrowprops=dict(arrowstyle="-", lw=0.5, color="#C44E52"))
    ax.annotate("contact cells (0.5 mm)\nand implant faces", (11.8, 84.0), (12.2, 87.9), fontsize=7, color="#4C72B0", bbox=dict(fc="w", ec="none", alpha=0.85, pad=0.5),
                arrowprops=dict(arrowstyle="-", lw=0.5, color="#4C72B0"))
    ax.annotate("", (0.6, Rb * MM), (0.6, zb * MM), arrowprops=dict(arrowstyle="<->", lw=0.6))
    ax.text(0.9, 76.0, f"g = {(zb - Rb) * MM:.2f} mm", fontsize=6.5)
    for txt, (x, y) in [("scalp", (1.0, 89.6)), ("skull", (13.2, 80.8)), ("CSF", (13.8, 75.0)), ("brain", (12.0, 71.9))]:
        ax.text(x, y, txt, fontsize=7)
    ax.set_xlim(0, 18); ax.set_ylim(71.5, 91.5); ax.set_aspect("equal")
    ax.set_xlabel("r (mm)"); ax.set_ylabel("z (mm)")
    ax.set_title(f"(b) conformal mesh near the implant (shown: {len(hm.tris)} triangles)", loc="left")
    fig.tight_layout(); save(fig, "fig1_model")


# ------------------------------------------------------------------ Fig 2: verification
def fig2():
    fig, axs = plt.subplots(1, 3, figsize=(W2, 2.5))
    ax = axs[0]
    for key, mk, lab in [("A", "o", "radial layering (Bessel)"), ("B", "s", "axial slab (cosh/sinh)")]:
        h = np.array([r["h"] for r in B[key]]) * MM; w = np.array([r["width"] for r in B[key]]) * 100
        ax.loglog(h, w, mk + "-", ms=3.5, label=lab)
    hh = np.array([0.09, 1.5]); ax.loglog(hh, 0.6 * (hh / 0.09) ** 2 * 0.2, "k--", lw=0.6)
    ax.text(0.35, 0.9, "slope 2", fontsize=7)
    ax.set_xlabel("mesh size h (mm)"); ax.set_ylabel("max relative bracket width (%)")
    ax.set_title("(a) analytic benchmarks:\nexact value inside every bracket", loc="left"); ax.legend(frameon=False, loc="upper left")
    conv = R["convergence"]
    for ax, case, ttl in [(axs[1], "idle", "(b) idle, 25 mW"), (axs[2], "charging", "(c) charging")]:
        rows = [r for r in conv if r["case"] == case]
        nt = np.array([r["nt"] for r in rows])
        for qoi, col, lab in [("cortex", C_CH, "hottest 1-mm cortex cell"), ("surface", C_IDLE, "hottest implant-face ring")]:
            lo = np.array([r[qoi][0] for r in rows]); up = np.array([r[qoi][1] for r in rows])
            ax.fill_between(nt, lo, up, color=col, alpha=0.25, lw=0)
            ax.plot(nt, lo, "-", color=col, lw=0.8); ax.plot(nt, up, "-", color=col, lw=0.8, label=lab)
        key = "idle 25 mW" if case == "idle" else None
        if key:
            lv = C3[key]["levels"]
            ax.axhline(lv[-1]["cell0"], color="k", ls=":", lw=0.7, label=f"independent 3D solver ({lv[-1]['nt']/1e6:.2f} M tets)")
        ax.set_xscale("log"); ax.set_xlabel("triangles (axisymmetric mesh)"); ax.set_ylabel("certified mean rise (K)")
        ax.set_title(ttl, loc="left")
        if case == "idle":
            ax.legend(frameon=True, framealpha=0.9, edgecolor="none", fontsize=6.2, loc="lower left", bbox_to_anchor=(0.0, 0.33))
    fig.tight_layout(); save(fig, "fig2_verification")


# ------------------------------------------------------------------ Fig 3: EM fields
def fig3():
    pts, tris, reg = F["pts"] * MM, F["tris"], F["reg"]
    cen = pts[tris].mean(1); sel = (cen[:, 0] < 48) & (cen[:, 1] > 48) & (reg != 5)
    fig, axs = plt.subplots(1, 2, figsize=(W2, 2.6))
    for ax, val, lab, ttl in [(axs[0], F["Erms"], "induced |E| (V/m, rms)", "(a) induced electric field"),
                              (axs[1], F["sar"] * 1e3, "SAR (mW/kg)", "(b) local SAR (element values)")]:
        v = np.maximum(val[sel], 1e-3)
        tp = ax.tripcolor(pts[:, 0], pts[:, 1], tris[sel], facecolors=v, norm=LogNorm(vmin=max(v.max() / 1e3, v.min()), vmax=v.max()),
                          cmap="viridis", shading="flat")
        cb = fig.colorbar(tp, ax=ax, fraction=0.05, pad=0.02); cb.set_label(lab)
        th = np.linspace(0, np.pi / 2, 300)
        for Rr in [Rb, Rc, Rs, Rsc]:
            ax.plot(Rr * np.sin(th) * MM, Rr * np.cos(th) * MM, color="w", lw=0.4)
        ax.add_patch(Rectangle((0, zb * MM), a * MM, (zt - zb) * MM, fc="#bdbdbd", ec="k", lw=0.6))
        ax.plot([20], [92.5], "o", ms=3, mfc="#C44E52", mec="k", mew=0.4)
        ax.set_xlim(0, 40); ax.set_ylim(55, 95); ax.set_aspect("equal"); ax.set_xlabel("r (mm)"); ax.set_ylabel("z (mm)")
        ax.set_title(ttl, loc="left")
    fig.tight_layout(); save(fig, "fig3_fields")


# ------------------------------------------------------------------ Fig 4: temperature
def fig4():
    pts, tris, reg = F["pts"] * MM, F["tris"], F["reg"]
    fig = plt.figure(figsize=(W2, 2.75))
    gs = fig.add_gridspec(1, 3, width_ratios=[1.05, 1, 1])
    ax = fig.add_subplot(gs[0])
    tri = mtri.Triangulation(pts[:, 0], pts[:, 1], tris)
    lev = np.linspace(0, 1.05, 22)
    tc = ax.tricontourf(tri, np.clip(F["th_ch"], 0, None), levels=lev, cmap="inferno")
    ax.tricontour(tri, F["th_ch"], levels=[0.1, 0.25, 0.5, 0.75], colors="w", linewidths=0.4)
    th = np.linspace(0, np.pi / 2, 300)
    for Rr in [Rb, Rc, Rs, Rsc]:
        ax.plot(Rr * np.sin(th) * MM, Rr * np.cos(th) * MM, color="#9ecae1", lw=0.4)
    ax.add_patch(Rectangle((0, zb * MM), a * MM, (zt - zb) * MM, fc="none", ec="w", lw=0.6))
    cb = fig.colorbar(tc, ax=ax, fraction=0.05, pad=0.02, ticks=[0, 0.25, 0.5, 0.75, 1.0]); cb.set_label("rise θ (K)")
    ax.set_xlim(0, 30); ax.set_ylim(62, 92); ax.set_aspect("equal"); ax.set_xlabel("r (mm)"); ax.set_ylabel("z (mm)")
    ax.set_title("(a) charging, P1 field", loc="left")
    ax = fig.add_subplot(gs[1])
    s = F["cortex_s"][:-1] * MM
    for key, col, lab in [("br_cortex_id", C_IDLE, "idle"), ("br_cortex_ch", C_CH, "charging")]:
        br = F[key][:-1]
        ax.fill_between(s, br[:, 0], br[:, 1], step="mid", color=col, alpha=0.35, lw=0)
        ax.step(s, br[:, 1], where="mid", color=col, lw=0.8, label=lab)
    ax.set_xlabel("arc length from axis on cortex (mm)"); ax.set_ylabel("cell-mean rise (K)")
    ax.set_title("(b) cortex cells, 1 mm deep", loc="left"); ax.legend(frameon=False, fontsize=6.5, loc="upper right", title="certified [lower, upper]", title_fontsize=6.5); ax.set_ylim(0, 0.68)
    ax = fig.add_subplot(gs[2])
    info = list(F["surf_info"]); br = F["br_surf_ch"]
    for face, mk, col in [("bottom", "v", "#55A868"), ("top", "^", "#C44E52")]:
        idx = [i for i, t in enumerate(info) if t.startswith(face + ":") and not t.endswith("mean")]
        r = np.array([float(info[i].split(":")[1]) for i in idx]) * MM
        ax.errorbar(r, 0.5 * (br[idx, 0] + br[idx, 1]), yerr=0.5 * (br[idx, 1] - br[idx, 0]), fmt=mk, ms=3,
                    color=col, capsize=1.5, lw=0.7, label=f"{face} face (cortex side)" if face == "bottom" else f"{face} face (scalp side)")
    ax.axhline(2.0, color=C_LIM, ls="--", lw=0.7); ax.text(0.3, 1.9, "ISO 14708-1: 2 K", fontsize=6.5, va="top")
    ax.set_ylim(0, 2.2); ax.set_xlabel("ring centre r (mm)"); ax.set_ylabel("certified face-mean rise (K)")
    ax.set_title("(c) implant surface, charging", loc="left"); ax.legend(frameon=False, fontsize=6.5, loc="lower left")
    fig.tight_layout(); save(fig, "fig4_temperature")


# ------------------------------------------------------------------ Fig 5: sensitivity
def fig5():
    sens = R["sensitivity"] + R["sensitivity_extra"]
    base = sens[0]
    order = [s for s in sens[1:]]
    NM = {"perf brain 412 (IT'IS min)": "brain perfusion 412 mL/min/kg (IT'IS min.)",
          "perf brain 976 (IT'IS max)": "brain perfusion 976 mL/min/kg (IT'IS max.)",
          "perf brain x0.5 (280)": "brain perfusion 280 mL/min/kg (half)",
          "scar 2 mm, perf x0.2": "2 mm cortical scar, perfusion x 0.2",
          "scar 2 mm, perf 0": "2 mm cortical scar, no perfusion",
          "scalp perf x0.5": "scalp perfusion halved",
          "h_air 5": "skin h = 5 W/m2/K", "h_air 20": "skin h = 20 W/m2/K",
          "charger h 10 (not insulating)": "charger not insulating (h = 10)",
          "charger footprint 45 mm": "charger footprint radius 45 mm",
          "k implant 0.5": "implant conductivity 0.5 W/m/K", "k implant 20": "implant conductivity 20 W/m/K",
          "heat in lower half": "implant heat in its lower half",
          "eta_conv 0.40": "conversion efficiency 0.40", "eta_conv 0.70": "conversion efficiency 0.70",
          "Q2 15": "receiver coil Q = 15", "Q2 60": "receiver coil Q = 60",
          "P_load 150 mW": "received power 150 mW",
          "stacked worst case (gap 0.15 mm)": "stacked worst case (all adverse, gap 0.15 mm)",
          "stacked worst case + P_load 150 mW": "stacked worst case, received power 150 mW"}
    names = [NM.get(s["name"], s["name"]).replace("x 0.2", "\u00d7 0.2").replace("m2", "m\u00b2") for s in order]
    fig, axs = plt.subplots(1, 2, figsize=(W2, 4.2), sharey=True)
    y = np.arange(len(order))[::-1]
    for ax, qoi, ttl, lim in [(axs[0], "cortex", "(a) hottest 1-mm cortex cell", 1.0), (axs[1], "surface", "(b) hottest implant-face ring", 2.0)]:
        for yi, s in zip(y, order):
            lo, up = s[qoi]
            col = "#C44E52" if up > lim else "#4C72B0"
            ax.plot([lo, up], [yi, yi], color=col, lw=5, solid_capstyle="butt")
            ax.plot([lo], [yi], "|", color=col, ms=6, mew=1.0); ax.plot([up], [yi], "|", color=col, ms=6, mew=1.0)
            ax.text(up + 0.06, yi, f"{up:.2f}", va="center", fontsize=6)
        ax.axvline(base[qoi][1], color="k", lw=0.6, ls=":")
        ax.axvline(lim, color=C_LIM, lw=0.8, ls="--")
        ax.text(lim + 0.04, y[0] + 0.9, f"{lim:.0f} K limit", ha="left", fontsize=7)
        ax.text(base[qoi][1] - 0.04, y[0] + 0.9, "baseline", ha="right", fontsize=7, bbox=dict(fc="w", ec="none", pad=0.3))
        ax.set_xlabel("certified rise (K), charging"); ax.set_title(ttl, loc="left"); ax.set_xlim(0, 3.1)
    axs[0].set_yticks(y); axs[0].set_yticklabels(names, fontsize=6.5)
    axs[0].set_ylim(-0.8, len(order) + 0.6)
    fig.tight_layout(); save(fig, "fig5_sensitivity")


# ------------------------------------------------------------------ Fig 6: transient + cell size
def fig6():
    T = R["transient"]; t = np.array(T["t"]) / 60
    fig, axs = plt.subplots(1, 2, figsize=(W2, 2.4))
    ax = axs[0]
    ax.plot(t, T["contact_top"], color="#C44E52", label="top contact cell (scalp side)")
    ax.plot(t, T["contact_bottom"], color="#55A868", label="bottom contact cell (cortex side)")
    ax.plot(t, T["cortex"], color="#4C72B0", label="cortex cell on the axis")
    ax.axvspan(0, 120, color="#f0f0f0", lw=0); ax.text(60, 1.08, "charger on", ha="center", fontsize=7)
    ax.set_xlabel("time (min)"); ax.set_ylabel("cell-mean rise (K)"); ax.set_xlim(0, 180); ax.set_ylim(0, 1.15)
    ax.set_title("(a) transient: idle → 2 h charging → idle", loc="left"); ax.legend(frameon=False, fontsize=6.5, loc="lower left", bbox_to_anchor=(0.12, 0.03))
    ax = axs[1]
    cs = R["cellsize"]; d = np.array([c["d"] for c in cs]) * MM
    lo = np.array([c["cortex"][0] for c in cs]); up = np.array([c["cortex"][1] for c in cs])
    ax.errorbar(d, 0.5 * (lo + up), yerr=0.5 * (up - lo), fmt="o", ms=3, capsize=2, color="#C44E52", label="certified bracket, cortex cell on axis")
    ax.axhline(cs[0]["nodal_brain"], color="k", ls=":", lw=0.7); ax.text(0.27, cs[0]["nodal_brain"] + 0.008, "P1 nodal peak on the cortical surface (not certified)", fontsize=6.5)
    ax.set_xscale("log"); ax.set_xticks([0.25, 0.5, 1, 2]); ax.set_xticklabels(["0.25", "0.5", "1", "2"]); ax.minorticks_off(); ax.set_xlabel("cell depth = arc length (mm)"); ax.set_ylabel("rise (K), charging")
    ax.set_title("(b) averaging-cell size", loc="left"); ax.legend(frameon=False, fontsize=6.5, loc="lower left"); ax.set_ylim(0.4, 0.66)
    fig.tight_layout(); save(fig, "fig6_transient_cellsize")


if __name__ == "__main__":
    for f in [fig1, fig2, fig3, fig4, fig5, fig6]:
        f(); print("ok", f.__name__)


# ------------------------------------------------------------------ Fig 7: validation against Kim et al. 2007
def fig7():
    K = json.load(open("kim_repro_results.json")); D = K["measured"]["digitised"]
    fig, axs = plt.subplots(1, 2, figsize=(W2, 2.6))
    P = np.linspace(0, 40, 2)
    for ax, key, rows, ref_sel, env_sel, ttl, meas in [
        (axs[0], "in_vitro", K["vitro"],
         lambda r: r["spikes"] == "ortho" and r["h_air"] == 5 and r["h_bath"] > 1e4,
         lambda r: r["spikes"] == "ortho" and r["h_bath"] >= 300,
         "(a) in vitro: agarose dish in a 37 °C bath", 0.067),
        (axs[1], "in_vivo", K["vivo"] + K["vivo_wet_surface_h30"],
         lambda r: r["spikes"] == "ortho" and r["h_air"] == 5 and r["perf_label"].startswith("Kim"),
         lambda r: r["spikes"] == "ortho",
         "(b) in vivo: exposed cat cortex", 0.050)]:
        env = [r for r in rows if env_sel(r)]
        lo = min(r["slope_lo"] for r in env); up = max(r["slope_up"] for r in env)
        ax.fill_between(P, lo * P, up * P, color="#9db4d8", alpha=0.45, lw=0, label=f"model-form envelope, {lo:.4f} to {up:.4f} K/mW")
        ref = [r for r in rows if ref_sel(r)][0]
        ax.fill_between(P, ref["slope_lo"] * P, ref["slope_up"] * P, color="#C44E52", alpha=0.9, lw=0,
                        label=f"certified, paper's inputs: [{ref['slope_lo']:.4f}, {ref['slope_up']:.4f}] K/mW")
        pts = np.array([p for p in D[key] if p[0] > 1])
        ax.plot(pts[:, 0], pts[:, 1], "kv" if key == "in_vitro" else "k^", ms=5, label=f"measured [Kim 2007], fit {meas:.3f} K/mW")
        ax.set_xlim(0, 41); ax.set_ylim(0, 3.2); ax.set_xlabel("dissipated power (mW)"); ax.set_ylabel("mean rise of array surface (K)")
        ax.set_title(ttl, loc="left"); ax.legend(frameon=False, fontsize=6.2, loc="upper left")
    fig.tight_layout(); save(fig, "fig7_validation_kim")


if __name__ == "__main__" and "fig7" in sys.argv:
    fig7(); print("ok fig7")
