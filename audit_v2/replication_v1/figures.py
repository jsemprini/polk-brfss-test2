"""
figures.py

Static figures for the cancer-screening report. Chart rules follow the project's data-visualization
method: one y-axis per chart; categorical slots for the three county groups (Polk blue #257de0,
nearby orange #f47230, other metro aqua #00b894); the statewide reference is a neutral dark-gray dashed
line; 95% confidence intervals are drawn as vertical bars with a marker at the point estimate; every
multi-series chart carries a legend and short end-of-line labels; text is always drawn in the ink colour,
never in the series colour; a table with the same numbers is written alongside every figure (see
make_outputs.py). The orange and aqua slots fail the 3:1 non-text contrast check on white, so identity
is never carried by colour alone: legends, end labels, and markers all differ.
"""
from __future__ import annotations

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.colors import LinearSegmentedColormap

import screening_config as cfg

# Surface and ink tokens (light mode)
SURFACE = "#ffffff"
INK_PRIMARY = "#191919"
INK_SECONDARY = "#666666"
GRID = "#e7e7e7"
BASELINE = "#c2c2c2"

GEO_ORDER = ["Polk County", "Nearby counties", "Other metro counties", "Iowa overall"]
GEO_STYLE = {
    "Polk County": dict(color="#257de0", ls="-", marker="o", z=5, short="Polk"),
    "Nearby counties": dict(color="#f47230", ls="-", marker="s", z=4, short="Nearby"),
    "Other metro counties": dict(color="#00b894", ls="-", marker="^", z=3, short="Other metro"),
    "Iowa overall": dict(color="#666666", ls="--", marker="D", z=2, short="Iowa"),
}
# Horizontal dodge (years) so that overlapping CIs stay readable
GEO_DODGE = {"Polk County": -0.27, "Nearby counties": -0.09, "Other metro counties": 0.09, "Iowa overall": 0.27}

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["DejaVu Sans", "Arial", "Helvetica"],
    "axes.edgecolor": BASELINE, "axes.labelcolor": INK_SECONDARY,
    "xtick.color": INK_SECONDARY, "ytick.color": INK_SECONDARY, "text.color": INK_PRIMARY,
    "axes.titlecolor": INK_PRIMARY, "axes.facecolor": SURFACE, "figure.facecolor": SURFACE,
    "savefig.facecolor": SURFACE, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.8,
    "axes.linewidth": 0.8,
})


def _style_axes(ax, grid_axis="y"):
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    ax.spines["left"].set_color(BASELINE)
    ax.spines["bottom"].set_color(BASELINE)
    ax.grid(axis="x" if grid_axis == "y" else "y", visible=False)
    ax.grid(axis=grid_axis, visible=True)


def _nudge(values: np.ndarray, min_gap: float) -> np.ndarray:
    """Push label positions apart vertically so that end labels never overlap."""
    order = np.argsort(values)
    pos = values[order].astype(float).copy()
    for i in range(1, len(pos)):
        if pos[i] - pos[i - 1] < min_gap:
            pos[i] = pos[i - 1] + min_gap
    out = np.empty_like(pos)
    out[order] = pos
    return out


def _trend_panel(ax, sub: pd.DataFrame, title: str, waves: list[int], break_span=None, note=None):
    _style_axes(ax)
    ends = []
    for geo in GEO_ORDER:
        style = GEO_STYLE[geo]
        g = sub[sub["geo"].eq(geo)].sort_values("year")
        if g.empty:
            continue
        x = g["year"].to_numpy(float) + GEO_DODGE[geo]
        y = g["weighted_pct"].to_numpy(float)
        lo = g["lcl_pct"].to_numpy(float)
        hi = g["ucl_pct"].to_numpy(float)
        ax.vlines(x, lo, hi, color=style["color"], linewidth=1.3, zorder=style["z"])
        ax.plot(x, y, color=style["color"], linestyle=style["ls"], linewidth=1.5, zorder=style["z"] + 0.1)
        ax.plot(x, y, linestyle="none", marker=style["marker"], markersize=6.5, markerfacecolor=style["color"],
                markeredgecolor=SURFACE, markeredgewidth=1.0, zorder=style["z"] + 0.2)
        ends.append((geo, float(x[-1]), float(y[-1])))

    if break_span is not None:
        a, b, label = break_span
        ax.axvspan(a, b, color=INK_SECONDARY, alpha=0.10, linewidth=0, zorder=0)
        ax.text((a + b) / 2, 97, label, ha="center", va="top", fontsize=7, color=INK_SECONDARY)

    # Short end-of-line labels, nudged apart so they never collide
    if ends:
        ys = _nudge(np.array([e[2] for e in ends]), min_gap=4.5)
        for (geo, x_end, _), y_lab in zip(ends, ys):
            ax.text(x_end + 0.45, y_lab, GEO_STYLE[geo]["short"], ha="left", va="center", fontsize=7,
                    color=INK_PRIMARY)

    ax.set_ylim(0, 100)
    ax.set_xlim(min(waves) - 0.8, max(waves) + 4.6)
    ax.set_xticks(waves)
    ax.set_xticklabels([str(w) for w in waves], fontsize=7.5)
    ax.tick_params(axis="y", labelsize=7.5)
    ax.set_title(title, fontsize=9.5, loc="left", color=INK_PRIMARY)
    ax.set_ylabel("Weighted % (95% CI)", fontsize=7.5)
    if note:
        ax.text(0.0, -0.13, note, transform=ax.transAxes, fontsize=6.8, color=INK_SECONDARY, va="top")


def trend_figure(est: pd.DataFrame, out_path: str) -> plt.Figure:
    """Six-panel time series: breast (women), cervical (women), PSA (men), and colorectal (both sexes,
    men, women), each with Polk County, nearby counties, other metro counties, and statewide estimates."""
    panels = [
        dict(outcome="breast", sex="Women", title="Mammogram within 2 years, women 50-74",
             waves=cfg.SCREENING_WAVES, span=None, note=None),
        dict(outcome="cervical", sex="Women", title="Pap/HPV within 3 years, women 21-65",
             waves=cfg.SCREENING_WAVES, span=(2021, 2025.2, "item change"),
             note="Shaded: 2022-2024 instrument change, not comparable with earlier waves."),
        dict(outcome="psa", sex="Men", title="PSA test within 2 years, men 50-74",
             waves=cfg.PSA_WAVES, span=None, note="Item asked in 2012-2020 waves only."),
        dict(outcome="crc", sex="Both sexes", title="Colorectal up to date, both sexes 50-75",
             waves=cfg.SCREENING_WAVES, span=None, note=None),
        dict(outcome="crc", sex="Men", title="Colorectal up to date, men 50-75",
             waves=cfg.SCREENING_WAVES, span=None, note=None),
        dict(outcome="crc", sex="Women", title="Colorectal up to date, women 50-75",
             waves=cfg.SCREENING_WAVES, span=None, note=None),
    ]
    fig, axes = plt.subplots(2, 3, figsize=(13.0, 7.6))
    for ax, p in zip(axes.ravel(), panels):
        sub = est[est["outcome"].eq(p["outcome"]) & est["sex"].eq(p["sex"])]
        _trend_panel(ax, sub, p["title"], p["waves"], break_span=p["span"], note=p["note"])
    handles = [plt.Line2D([0], [0], color=GEO_STYLE[g]["color"], linestyle=GEO_STYLE[g]["ls"],
                          marker=GEO_STYLE[g]["marker"], markersize=6.5, markerfacecolor=GEO_STYLE[g]["color"],
                          markeredgecolor=SURFACE, label=g) for g in GEO_ORDER]
    fig.legend(handles=handles, loc="upper center", ncol=4, frameon=False, fontsize=9, bbox_to_anchor=(0.5, 1.0))
    fig.tight_layout(rect=(0, 0.02, 1, 0.94), h_pad=3.0)
    fig.savefig(out_path, dpi=200)
    return fig


def gap_figure(gap: pd.DataFrame, out_path: str) -> plt.Figure:
    """Polk County minus statewide prevalence (percentage points, 95% CI) by wave. Filled markers: BH q < 0.05."""
    panels = [("breast", "Women", "Mammogram, women 50-74"),
              ("cervical", "Women", "Pap/HPV, women 21-65"),
              ("psa", "Men", "PSA, men 50-74"),
              ("crc", "Both sexes", "Colorectal, both sexes"),
              ("crc", "Men", "Colorectal, men"),
              ("crc", "Women", "Colorectal, women")]
    fig, axes = plt.subplots(2, 3, figsize=(12.0, 6.6), sharex=False)
    blue = GEO_STYLE["Polk County"]["color"]
    for ax, (oc, sx, title) in zip(axes.ravel(), panels):
        _style_axes(ax, grid_axis="x")
        g = gap[gap["outcome"].eq(oc) & gap["sex"].eq(sx)].sort_values("year", ascending=False)
        y = np.arange(len(g))
        ax.axvline(0, color=INK_SECONDARY, linewidth=1.0, zorder=1)
        ax.hlines(y, g["lcl_pct_points"], g["ucl_pct_points"], color=blue, linewidth=1.3, zorder=2)
        sig = g["q_value"].fillna(1.0).to_numpy() < 0.05
        for yy, xx, s in zip(y, g["gap_pct_points"], sig):
            ax.plot(xx, yy, linestyle="none", marker="o", markersize=6.5,
                    markerfacecolor=blue if s else SURFACE, markeredgecolor=blue, markeredgewidth=1.3, zorder=3)
        ax.set_yticks(y)
        ax.set_yticklabels([str(v) for v in g["year"]], fontsize=7.5)
        ax.set_ylim(-0.7, len(g) - 0.3)
        ax.set_title(title, fontsize=9.5, loc="left")
        ax.set_xlabel("Polk minus Iowa (points, 95% CI)", fontsize=7.5)
        ax.tick_params(axis="x", labelsize=7.5)
    fig.text(0.01, 0.005, "Filled marker: Benjamini-Hochberg q < 0.05 across all Polk-Iowa contrasts; "
                          "open marker: not significant after adjustment. Cervical 2022-2024 not comparable.",
             fontsize=7, color=INK_SECONDARY)
    fig.tight_layout(rect=(0, 0.03, 1, 1), h_pad=2.5)
    fig.savefig(out_path, dpi=200)
    return fig


def disparity_figure(dis: pd.DataFrame, title: str, out_path: str, level_order: dict | None = None) -> plt.Figure:
    """Pooled-wave estimates by income, education and race/ethnicity, Polk County versus statewide.
    Filled markers: stable estimates (n >= 50, RSE <= 30%). Open markers: unstable (n 30-49 or RSE > 30%).
    Suppressed cells (n < 30) and missing/refused rows are reported in the table only."""
    names = {"income4": "Household income", "educ4": "Education", "race5": "Race / ethnicity"}
    factors = [f for f in ["income4", "educ4", "race5"] if f in set(dis["factor"])]
    d = dis[dis["flag"].ne("suppressed (n<30)") & dis["level"].ne("Missing / refused")].copy()
    colours = {"Polk County": GEO_STYLE["Polk County"]["color"], "Iowa overall": GEO_STYLE["Iowa overall"]["color"]}
    markers = {"Polk County": "o", "Iowa overall": "D"}
    fig, axes = plt.subplots(1, len(factors), figsize=(4.3 * len(factors), 3.6), squeeze=False)
    for ax, fac in zip(axes.ravel(), factors):
        _style_axes(ax, grid_axis="x")
        sub = d[d["factor"].eq(fac)]
        present = set(sub["level"])
        levels = [lab for lab in (level_order or {}).get(fac, []) if lab in present] or list(dict.fromkeys(sub["level"]))
        for j, geo in enumerate(["Polk County", "Iowa overall"]):
            g = sub[sub["geo"].eq(geo)].set_index("level").reindex(levels)
            yy = np.arange(len(levels)) + (-0.14 if j == 0 else 0.14)
            ok = g["weighted_pct"].notna().to_numpy()
            ax.hlines(yy[ok], g["lcl_pct"].to_numpy()[ok], g["ucl_pct"].to_numpy()[ok],
                      color=colours[geo], linewidth=1.3, zorder=2)
            stable = g["flag"].eq("ok").to_numpy()
            for k in np.where(ok)[0]:
                ax.plot(g["weighted_pct"].iloc[k], yy[k], linestyle="none", marker=markers[geo], markersize=6.5,
                        markerfacecolor=colours[geo] if stable[k] else SURFACE, markeredgecolor=colours[geo],
                        markeredgewidth=1.3, zorder=3)
        ax.set_yticks(np.arange(len(levels)))
        ax.set_yticklabels(levels, fontsize=8)
        ax.set_ylim(len(levels) - 0.5, -0.5)
        ax.set_xlim(0, 100)
        ax.set_title(names.get(fac, fac), fontsize=9.5, loc="left")
        ax.set_xlabel("Weighted % (95% CI)", fontsize=7.5)
        ax.tick_params(axis="x", labelsize=7.5)
    handles = [plt.Line2D([0], [0], color=colours[g], linestyle="-", marker=markers[g], markersize=6.5,
                          markerfacecolor=colours[g], markeredgecolor=colours[g], label=g) for g in colours]
    handles.append(plt.Line2D([0], [0], color=INK_SECONDARY, linestyle="none", marker="o", markersize=6.5,
                              markerfacecolor=SURFACE, markeredgecolor=INK_SECONDARY,
                              label="open marker = unstable (n 30-49 or RSE > 30%)"))
    fig.legend(handles=handles, loc="upper center", ncol=3, frameon=False, fontsize=8.5, bbox_to_anchor=(0.5, 1.02))
    fig.suptitle(title, x=0.01, ha="left", fontsize=10.5, color=INK_PRIMARY, y=1.10)
    fig.tight_layout(rect=(0, 0, 1, 0.93))
    fig.savefig(out_path, dpi=200, bbox_inches="tight")
    return fig


def coverage_figure(cov: pd.DataFrame, out_path: str) -> plt.Figure:
    """Share of respondents with a non-missing answer for each item, by survey year (sequential blue ramp)."""
    cmap = LinearSegmentedColormap.from_list("seq_blue", ["#ffffff", "#cce3fd", "#84b9f3", "#338ced", "#0e3d7e"])
    fig, ax = plt.subplots(figsize=(10.5, 0.42 * len(cov) + 1.3))
    data = cov.to_numpy(float)
    cmap = cmap.copy()
    cmap.set_bad("#f2f2f2")  # not fielded in that year (or not in the module): gray, labelled "-"
    im = ax.imshow(np.ma.masked_invalid(data), aspect="auto", cmap=cmap, vmin=0, vmax=1)
    ax.set_xticks(range(cov.shape[1]))
    ax.set_xticklabels([str(c) for c in cov.columns], fontsize=8)
    ax.set_yticks(range(cov.shape[0]))
    ax.set_yticklabels(list(cov.index), fontsize=7.5)
    ax.grid(False)
    for s in ax.spines.values():
        s.set_visible(False)
    for i in range(data.shape[0]):
        for j in range(data.shape[1]):
            v = data[i, j]
            if np.isfinite(v):
                ax.text(j, i, f"{100 * v:.0f}", ha="center", va="center", fontsize=6.5,
                        color="#ffffff" if v > 0.6 else INK_PRIMARY)
            else:
                ax.text(j, i, "-", ha="center", va="center", fontsize=6.5, color=INK_SECONDARY)
    cbar = fig.colorbar(im, ax=ax, fraction=0.025, pad=0.02)
    cbar.set_label("% of respondents with a valid answer", fontsize=8)
    cbar.ax.tick_params(labelsize=7)
    fig.tight_layout()
    fig.savefig(out_path, dpi=200)
    return fig
