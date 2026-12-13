"""Build the README images and animations from the archived run outputs.

    python papers/gaia-schelling/unpack_run.py
    python docs/assets/make_readme_media.py

Writes docs/assets/: lo_drift.gif, nova_ellipsoid.gif, frame_test.png, controls.png, rv_distance.png.
Every value comes from the 1977 printout (research.gaia_dr4.lo_frame), the pipeline configuration
or the archived run; nothing is typed by hand. Needs matplotlib and Pillow.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.animation import FuncAnimation, PillowWriter  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "papers" / "gaia-schelling"))
from research.gaia_dr4 import config as C, fields as F, lo_frame as LO, physics as P  # noqa: E402
import make_figures as MF  # noqa: E402  (same palette and figure code as the paper)

RUN = ROOT / "results" / "gaia_dr4" / "run_49065087134"
OUT = Path(__file__).resolve().parent
BLUE, ORANGE, AQUA, INK, INK2, GRID = MF.BLUE, MF.ORANGE, MF.AQUA, MF.INK, MF.INK2, MF.GRID
PC_PER_YR = 0.306601  # light-year in parsec


def lo_drift_gif(path: Path) -> None:
    """The printed second-LO values appear row by row; only Galactic tracking follows them."""
    d, fit, frames = LO.load(), LO.fit_all(), LO.candidate_frames()
    lo = d["lo_mhz"] * 1e3 - 120e3
    t = (d["mjd_utc"] - np.floor(d["mjd_utc"][0])) * 24.0
    keep = np.ones(lo.size, bool)
    keep[fit["excluded_rows"]] = False
    show = [("barycentric_only", "Barycentric", BLUE), ("LSR_Schoenrich2010", "Local standard of rest", ORANGE),
            ("GSR_IAU1964_250", "Galactic standard of rest", AQUA)]
    models = {}
    for key, lab, col in show:
        m = fit["frames"][key]["fitted_f2LOc_mhz"] + d["f0_mhz"] * LO.observer_projection(d, frames[key][0]) / LO.C_KMS
        models[key] = (m * 1e3 - 120e3, f"{lab} ({fit['frames'][key]['rms_resid_khz']:.2f} kHz rms)", col)
    fig, ax = plt.subplots(figsize=(6.4, 3.4), dpi=100)
    for key, (m, lab, col) in models.items():
        ax.plot(t, m, color=col, lw=1.6, label=lab)
    pts, = ax.plot([], [], "o", ms=3.4, mfc="white", mec=INK, mew=0.8, zorder=3)
    peak = t[LO.PEAK_ROW]
    ax.axvline(peak, color=INK2, lw=0.8, ls=(0, (3, 2)))
    ax.text(peak, lo.max() + 2, " Wow! peak", color=INK2, fontsize=7, va="top")
    ax.set_xlim(t[0] - 0.005, t[-1] + 0.005)
    ax.set_ylim(lo.min() - 3, lo.max() + 3)
    ax.set_xlabel("UT on 1977 August 16 (h)")
    ax.set_ylabel("printed 2nd LO $-$ 120 MHz (kHz)")
    ax.legend(loc="upper left", fontsize=7, frameon=False)
    ax.set_title("The 1977 receiver tracked a Galactic frame", fontsize=9, color=INK)
    fig.tight_layout()
    n = lo.size

    def update(i):
        j = min(i + 1, n)
        sel = keep[:j]
        pts.set_data(t[:j][sel], lo[:j][sel])
        return pts,

    FuncAnimation(fig, update, frames=n + 24, interval=80, blit=True).save(path, writer=PillowWriter(fps=12))
    plt.close(fig)


def nova_ellipsoid_gif(path: Path) -> None:
    """Nova Aquilae 1918: the SETI Ellipsoid grows until, in 1977, it crosses the beam at ~100 pc."""
    ev = next(e for e in C.NOVAE if e["name"] == "V603_Aql_1918")
    from astropy.coordinates import SkyCoord
    theta = F.wow_centre().separation(SkyCoord(ev["ra"], ev["dec"])).rad
    D = 1000 * ev["dist"][0]                                   # pc
    N = D * np.array([np.cos(theta), np.sin(theta)])           # nova, beam along +x
    t_e, t_arr = ev["t_earth"], C.EVENT_YEAR
    stars = None
    sp = RUN / "wow-field" / "wow" / "wow_stars.csv"
    if sp.exists():
        from astropy.table import Table
        s = Table.read(str(sp), format="ascii.csv")
        dk = 1000 * np.asarray(s["d_med_kpc"], float)
        w = np.asarray(s["m_beam"], float)
        rv = np.isfinite(np.asarray(s["radial_velocity"], float))
        sel = np.isfinite(dk) & (dk < 160) & (w > 0.3)
        stars = (dk[sel], rv[sel])
    years = np.concatenate([np.linspace(t_e + 0.2, t_arr, 70), np.full(24, t_arr)])
    fig, ax = plt.subplots(figsize=(6.4, 3.9), dpi=100)
    ax.set_aspect("equal")
    ax.set_xlim(-40, 400)
    ax.set_ylim(-60, 210)
    ax.axis("off")
    ax.plot([0, 395], [0, 0], color=INK2, lw=0.8)
    ax.text(395, -9, "Wow! beam direction", ha="right", fontsize=7, color=INK2)
    ax.plot(0, 0, "o", color=BLUE, ms=6)
    ax.text(0, -14, "Earth", ha="center", fontsize=7.5, color=BLUE)
    ax.plot(*N, "*", color=ORANGE, ms=13)
    ax.text(N[0] + 8, N[1] + 6, f"Nova Aquilae\n{t_e:.0f}, {D:.0f} pc", fontsize=7.5, color=ORANGE)
    d_lo = 1000 * P.ellipsoid_distance_for_delay(t_arr - 10 - t_e, ev["dist"][0], np.cos(theta))
    d_hi = 1000 * P.ellipsoid_distance_for_delay(t_arr - t_e, ev["dist"][0], np.cos(theta))
    band = ax.axvspan(d_lo, d_hi, ymin=0.18, ymax=0.26, color=AQUA, alpha=0.0, lw=0)
    if stars is not None:
        ax.plot(stars[0][stars[1]], np.zeros(stars[1].sum()) + 4, "|", color=INK, ms=7, mew=1.0)
        ax.plot(stars[0][~stars[1]], np.zeros((~stars[1]).sum()) - 4, "|", color=INK2, ms=7, mew=0.6, alpha=0.6)
        ax.text(150, -22, "beam stars (ticks): dark = with Gaia RV, light = without", fontsize=6.5,
                color=INK2, ha="center")
    ax.plot([250, 350], [-40, -40], color=INK, lw=1.2)
    ax.text(300, -52, "100 pc", ha="center", fontsize=7, color=INK)
    ell, = ax.plot([], [], color=AQUA, lw=1.8)
    hit, = ax.plot([], [], "o", color=AQUA, ms=6, zorder=5)
    label = ax.text(-35, 195, "", fontsize=10, color=INK, va="top")
    note = ax.text(-35, 178, "", fontsize=7.5, color=INK2, va="top")
    u = np.linspace(0, 2 * np.pi, 400)
    phi = np.arctan2(N[1], N[0])
    R = np.array([[np.cos(phi), -np.sin(phi)], [np.sin(phi), np.cos(phi)]])

    def update(i):
        yr = years[i]
        L = D + (yr - t_e) * PC_PER_YR   # path length Earth -> star -> nova (focal-sum of the ellipse)
        a, c = L / 2, D / 2
        b = np.sqrt(max(a * a - c * c, 1e-9))
        xy = R @ np.vstack([a * np.cos(u), b * np.sin(u)]) + (N / 2)[:, None]
        ell.set_data(xy[0], xy[1])
        dx = 1000 * P.ellipsoid_distance_for_delay(yr - t_e, ev["dist"][0], np.cos(theta))
        hit.set_data([dx], [0])
        label.set_text(f"signals arriving in {int(yr)}")
        if i >= 70:
            band.set_alpha(0.35)
            note.set_text(f"Aug 1977: stars at {d_lo:.0f}\u2013{d_hi:.0f} pc that reacted\n"
                          "within 10 yr are heard now. None with a\nGaia velocity matches the signal.")
        else:
            band.set_alpha(0.0)
            note.set_text("a star on the ellipse that transmitted on first sight of the nova\nis heard at Earth that year")
        return ell, hit, label, note, band

    FuncAnimation(fig, update, frames=len(years), interval=90, blit=False).save(path, writer=PillowWriter(fps=11))
    plt.close(fig)


def static_pngs() -> None:
    wf, sm = RUN / "wow-field", RUN / "summary"
    MF.fig_frames(OUT / "frame_test.png", json.loads((wf / "frame_test.json").read_text()))
    if (sm / "summary_vs_controls.json").exists():
        summ = json.loads((sm / "summary_vs_controls.json").read_text())
        wow = json.loads((wf / "wow" / "wow_summary.json").read_text())
        MF.fig_controls(OUT / "controls.png", wow, MF._controls(RUN / "controls"), summ)
    MF.fig_rv(OUT / "rv_distance.png", wf / "wow" / "wow_stars.csv")


if __name__ == "__main__":
    plt.rcParams["savefig.dpi"] = 220
    lo_drift_gif(OUT / "lo_drift.gif")
    nova_ellipsoid_gif(OUT / "nova_ellipsoid.gif")
    static_pngs()
    for p in sorted(OUT.glob("*.gif")) + sorted(OUT.glob("*.png")):
        print(f"{p.name:22s} {p.stat().st_size / 1e3:7.0f} kB")
