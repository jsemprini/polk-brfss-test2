"""
analysis_tables.py

Builds the tidy result tables used by the notebook: study population, unadjusted and weighted
prevalence by county group and wave, sex-specific gaps, sociodemographic disparities, and trends.
All estimates use the design-based functions in survey_estimates.py.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import screening_config as cfg
import survey_estimates as se

# (label, outcome column, eligibility column, waves, sex filter or None, guideline key or None)
OUTCOME_SPECS = [
    dict(key="breast", label="Mammogram within 2 years (women 50-74)", y="breast_utd", elig="breast_elig",
         waves=cfg.SCREENING_WAVES, sex="female"),
    dict(key="cervical", label="Pap test within 3 years (women 21-65, no hysterectomy)", y="cervical_utd",
         elig="cervical_elig", waves=cfg.SCREENING_WAVES, sex="female"),
    dict(key="psa", label="PSA test within 2 years (men 50-74)", y="psa_utd", elig="psa_elig",
         waves=cfg.PSA_WAVES, sex="male"),
    dict(key="crc", label="Colorectal screening up to date (50-75)", y="crc_utd", elig="crc_elig",
         waves=cfg.SCREENING_WAVES, sex=None),
]

# Supplementary outcomes (reported in the appendix tables and sensitivity figures)
SUPPLEMENTARY_SPECS = [
    dict(key="psa_recommended", label="Clinician recommended PSA test (men 50-74)", y="psa_recommended",
         elig="psa_elig", waves=cfg.PSA_WAVES, sex="male"),
    dict(key="psa_benefit_harm", label="Clinician discussed PSA benefits and harms (men 50-74)",
         y="psa_benefit_harm", elig="psa_elig", waves=cfg.PSA_WAVES, sex="male"),
    dict(key="crc_strict", label="Colorectal up to date, strict 5-year endoscopy window (50-75)",
         y="crc_utd_strict", elig="crc_elig", waves=cfg.SCREENING_WAVES, sex=None),
    dict(key="crc_upper", label="Colorectal up to date, upper bound counting stool-DNA ever-use (50-75)",
         y="crc_utd_upper", elig="crc_elig", waves=cfg.SCREENING_WAVES, sex=None),
]

GEO_MASKS = {
    "Polk County": lambda d: d["geo"].eq("Polk County").to_numpy(),
    "Nearby counties": lambda d: d["geo"].eq("Nearby counties").to_numpy(),
    "Other metro counties": lambda d: d["geo"].eq("Other metro counties").to_numpy(),
    "Iowa overall": lambda d: np.ones(len(d), bool),
}


def _sex_masks(d: pd.DataFrame, sex_col: str | None):
    """Return [(sex label, mask)] for the requested stratification."""
    if sex_col is None:
        return [("Both sexes", np.ones(len(d), bool)), ("Women", d["female"].eq(1).to_numpy()),
                ("Men", d["male"].eq(1).to_numpy())]
    if sex_col == "female":
        return [("Women", d["female"].eq(1).to_numpy())]
    return [("Men", d["male"].eq(1).to_numpy())]


def estimate_grid(d: pd.DataFrame, specs=OUTCOME_SPECS, geos=GEO_MASKS) -> pd.DataFrame:
    """Weighted and unweighted prevalence with 95% CI for every outcome x sex x geography x wave."""
    rows = []
    for spec in specs:
        for yr in spec["waves"]:
            dy = d[d["year"].eq(yr)]
            elig = dy[spec["elig"]].eq(True).to_numpy()
            for sex_label, smask in _sex_masks(dy, spec["sex"]):
                for gname, gfun in geos.items():
                    dom = elig & smask & gfun(dy)
                    res = se.domain_proportion(dy, spec["y"], dom)
                    unw = dy.loc[dom & dy[spec["y"]].notna().to_numpy(), spec["y"]]
                    rows.append(dict(
                        outcome=spec["key"], outcome_label=spec["label"], sex=sex_label, geo=gname, year=yr,
                        n_eligible=int(dom.sum()), n_analysed=res["n"],
                        unweighted_pct=100 * unw.mean() if len(unw) else np.nan,
                        weighted_pct=100 * res["est"], se_pct=100 * res["se"],
                        lcl_pct=100 * res["lcl"], ucl_pct=100 * res["ucl"], rse=res["rse"],
                        flag=res["flag"]))
    out = pd.DataFrame(rows)
    return out


def sample_population(d: pd.DataFrame, years=cfg.SCREENING_WAVES) -> pd.DataFrame:
    """Study population by wave: respondents, sex, age, geography and eligible denominators."""
    rows = []
    for yr in years:
        g = d[d["year"].eq(yr)]
        rows.append(dict(
            year=yr,
            respondents=len(g),
            women=int(g["female"].eq(1).sum()), men=int(g["male"].eq(1).sum()),
            polk=int(g["geo"].eq("Polk County").sum()),
            nearby=int(g["geo"].eq("Nearby counties").sum()),
            other_metro=int(g["geo"].eq("Other metro counties").sum()),
            county_unassigned=int(g["geo"].eq("County unassigned").sum()),
            breast_elig=int(g["breast_elig"].sum()), cervical_elig=int(g["cervical_elig"].sum()),
            psa_elig=int(g["psa_elig"].sum()), crc_elig=int(g["crc_elig"].sum()),
            weighted_adults_millions=round(g["w"].sum() / 1e6, 3)))
    return pd.DataFrame(rows)


def polk_vs_iowa_gap(d: pd.DataFrame, specs=OUTCOME_SPECS) -> pd.DataFrame:
    """Polk minus Iowa overall (Polk is part of Iowa, so the covariance is handled by contrast())."""
    rows = []
    for spec in specs:
        for yr in spec["waves"]:
            dy = d[d["year"].eq(yr)]
            elig = dy[spec["elig"]].eq(True).to_numpy()
            for sex_label, smask in _sex_masks(dy, spec["sex"]):
                polk = elig & smask & dy["geo"].eq("Polk County").to_numpy()
                iowa = elig & smask
                c = se.contrast(dy, spec["y"], polk, iowa)
                rows.append(dict(outcome=spec["key"], sex=sex_label, year=yr,
                                 gap_pct_points=100 * c["diff"], se_pct_points=100 * c["se"],
                                 lcl_pct_points=100 * c["lcl"], ucl_pct_points=100 * c["ucl"],
                                 p_value=c["p_value"]))
    return pd.DataFrame(rows)


def pooled_disparities(d: pd.DataFrame, spec: dict, by: str, levels: dict, geos=("Polk County", "Iowa overall"),
                       years=None) -> pd.DataFrame:
    """Pooled-wave estimates of an outcome by a sociodemographic variable within each geography."""
    years = years or spec["waves"]
    dp = se.pooled(d, years)
    rows = []
    for gname in geos:
        gmask = GEO_MASKS[gname](dp)
        elig = dp[spec["elig"]].eq(True).to_numpy()
        for sex_label, smask in _sex_masks(dp, spec["sex"]):
            base = elig & smask & gmask
            for code, label in levels.items():
                dom = base & dp[by].eq(code).to_numpy()
                res = se.domain_proportion(dp, spec["y"], dom)
                rows.append(dict(outcome=spec["key"], sex=sex_label, geo=gname, factor=by, level=label,
                                 n_analysed=res["n"], weighted_pct=100 * res["est"],
                                 lcl_pct=100 * res["lcl"], ucl_pct=100 * res["ucl"], rse=res["rse"],
                                 flag=res["flag"]))
            # missing category (refused / don't know / not collected)
            miss = base & dp[by].isna().to_numpy()
            res = se.domain_proportion(dp, spec["y"], miss)
            rows.append(dict(outcome=spec["key"], sex=sex_label, geo=gname, factor=by, level="Missing / refused",
                             n_analysed=res["n"], weighted_pct=100 * res["est"], lcl_pct=100 * res["lcl"],
                             ucl_pct=100 * res["ucl"], rse=res["rse"], flag=res["flag"]))
    return pd.DataFrame(rows)


def pooled_gap_test(d: pd.DataFrame, spec: dict, by: str, level_a, level_b, geo="Polk County",
                    years=None) -> dict:
    """Pooled-wave difference between two levels of a factor (e.g., highest vs lowest education)."""
    years = years or spec["waves"]
    dp = se.pooled(d, years)
    gmask = GEO_MASKS[geo](dp)
    elig = dp[spec["elig"]].eq(True).to_numpy()
    sex_masks = _sex_masks(dp, spec["sex"])
    smask = sex_masks[0][1] if len(sex_masks) == 1 else np.ones(len(dp), bool)
    base = elig & smask & gmask
    a = base & dp[by].eq(level_a).to_numpy()
    b = base & dp[by].eq(level_b).to_numpy()
    c = se.contrast(dp, spec["y"], a, b)
    return dict(diff_pct_points=100 * c["diff"], se=100 * c["se"], lcl=100 * c["lcl"], ucl=100 * c["ucl"],
                p_value=c["p_value"])


def wave_trend(est: pd.DataFrame) -> pd.DataFrame:
    """Linear trend in wave estimates for each outcome x sex x geography (estimates in percent)."""
    rows = []
    for keys, g in est.dropna(subset=["weighted_pct"]).groupby(["outcome", "sex", "geo"]):
        if len(g) < 3:
            continue
        t = se.linear_trend(pd.DataFrame({"year": g["year"], "est": g["weighted_pct"] / 100,
                                          "se": g["se_pct"] / 100}))
        rows.append(dict(outcome=keys[0], sex=keys[1], geo=keys[2], waves=t["n_waves"],
                         slope_pct_pts_per_year=100 * t["slope_per_year"], lcl=100 * t["lcl"],
                         ucl=100 * t["ucl"], p_value=t["p_value"]))
    return pd.DataFrame(rows)


def gap_change(d: pd.DataFrame, spec: dict, by: str, level_a, level_b, early_years, late_years,
               geo: str = "Polk County") -> dict:
    """Change in the between-group gap (level_a minus level_b) from an early pool to a late pool.
    The two pools are disjoint survey years, so their estimation errors are independent."""
    e = pooled_gap_test(d, spec, by, level_a, level_b, geo=geo, years=early_years)
    l = pooled_gap_test(d, spec, by, level_a, level_b, geo=geo, years=late_years)
    change = l["diff_pct_points"] - e["diff_pct_points"]
    se_change = float(np.sqrt(e["se"] ** 2 + l["se"] ** 2))
    p = float(2 * (1 - se._norm_cdf(abs(change / se_change)))) if se_change > 0 else np.nan
    return dict(early_gap=e["diff_pct_points"], early_se=e["se"], late_gap=l["diff_pct_points"],
                late_se=l["se"], change=change, change_se=se_change,
                change_lcl=change - se.Z95 * se_change, change_ucl=change + se.Z95 * se_change, p_value=p)


def benjamini_hochberg(p: pd.Series) -> pd.Series:
    """Benjamini-Hochberg false discovery rate adjusted q-values (NaN p-values are left as NaN)."""
    p = pd.Series(p, dtype=float)
    ok = p.notna()
    q = pd.Series(np.nan, index=p.index)
    v = p[ok].to_numpy()
    n = len(v)
    if n == 0:
        return q
    order = np.argsort(v)
    ranked = v[order]
    adj = ranked * n / np.arange(1, n + 1)
    adj = np.minimum.accumulate(adj[::-1])[::-1]
    out = np.empty(n)
    out[order] = np.minimum(adj, 1.0)
    q[ok] = out
    return q
