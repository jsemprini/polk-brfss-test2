"""
survey_estimates.py

Design-based estimation for the Iowa BRFSS (complex sample: _LLCPWT weights, _STSTR strata, _PSU
clusters). Implements the Taylor-linearisation (delta-method) variance used by SAS PROC SURVEYMEANS,
SUDAAN and R 'survey', written out explicitly so that every step can be audited.

Design facts that drive the implementation
  * Strata and PSUs are year-specific. Pooled analyses therefore build stratum and PSU identifiers
    that include the survey year, and divide the weights by the number of pooled years.
  * In these files _PSU equals the annual sequence number (codebook: "Equal to Annual Sequence
    Number"), so each PSU is one respondent. The with-replacement stratified formula then reduces to
    the standard within-stratum variance of the linearised scores.
  * Lone-PSU strata (a stratum holding a single respondent) are handled as in the pilot's audit_v4
    code: the single PSU total is centred at the grand mean of all PSU totals.
  * Domain (subpopulation) estimates keep the full design: records outside the domain contribute
    zero to the linearised scores rather than being dropped.

Proportions are reported with logit-transformed 95% confidence intervals, which stay inside 0-1.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import screening_config as cfg

Z95 = 1.959963984540054


# ---------------------------------------------------------------------------------------------
# Variance of a total of linearised scores
# ---------------------------------------------------------------------------------------------
def taylor_variance(z: np.ndarray, stratum: np.ndarray, psu: np.ndarray) -> float:
    """With-replacement stratified variance of the total of scores z (one value per record)."""
    d = pd.DataFrame({"h": stratum, "c": psu, "z": z})
    psu_tot = d.groupby(["h", "c"], sort=False)["z"].sum().reset_index()
    g = psu_tot.groupby("h")["z"]
    n_h = g.transform("size").to_numpy()
    mean_h = g.transform("mean").to_numpy()
    dev = psu_tot["z"].to_numpy() - mean_h
    keep = n_h > 1
    var = float(np.sum((n_h[keep] / (n_h[keep] - 1.0)) * dev[keep] ** 2))
    if (~keep).any():                                      # lone-PSU strata: centre at grand mean
        grand = psu_tot["z"].to_numpy().mean()
        var += float(np.sum((psu_tot["z"].to_numpy()[~keep] - grand) ** 2))
    return var


# ---------------------------------------------------------------------------------------------
# Domain estimators
# ---------------------------------------------------------------------------------------------
def _logit_ci(p: float, se: float, z: float = Z95):
    if not (np.isfinite(p) and np.isfinite(se)) or se == 0:
        return np.nan, np.nan
    if p <= 0 or p >= 1:
        return max(p - z * se, 0.0), min(p + z * se, 1.0)
    lse = se / (p * (1 - p))
    lp = np.log(p / (1 - p))
    return 1 / (1 + np.exp(-(lp - z * lse))), 1 / (1 + np.exp(-(lp + z * lse)))


def domain_proportion(df: pd.DataFrame, y: str, domain: np.ndarray | None = None,
                      weight: str = "w") -> dict:
    """Weighted proportion of the 0/1 outcome y within a domain, with the full-design linearised SE.

    Records with missing y are outside the estimand (they are not counted in n or the denominator).
    Returns the estimate, SE, logit 95% CI, unweighted n, weighted total, and an RSE-based flag."""
    yv = df[y].to_numpy(float)
    dom = np.ones(len(df), bool) if domain is None else np.asarray(domain, bool)
    dom = dom & ~np.isnan(yv)
    n = int(dom.sum())
    if n == 0:
        return dict(est=np.nan, se=np.nan, lcl=np.nan, ucl=np.nan, n=0, wsum=0.0, neff=np.nan, rse=np.nan,
                    flag="no respondents")
    w = df[weight].to_numpy(float) * dom
    W = w.sum()
    y0 = np.where(dom, np.nan_to_num(yv), 0.0)
    p = float((w * y0).sum() / W)
    z = np.where(dom, w * (y0 - p) / W, 0.0)
    se = float(np.sqrt(taylor_variance(z, df["stratum"].to_numpy(), df["psu"].to_numpy())))
    lcl, ucl = _logit_ci(p, se)
    neff = float(W ** 2 / np.sum(w[dom] ** 2)) if np.sum(w[dom] ** 2) > 0 else np.nan
    rse = se / p if p > 0 else np.nan
    return dict(est=p, se=se, lcl=lcl, ucl=ucl, n=n, wsum=float(W), neff=neff, rse=rse,
                flag=reporting_flag(n, rse))


def domain_scores(df: pd.DataFrame, y: str, domain: np.ndarray | None = None, weight: str = "w"):
    """Return (estimate, linearised score vector over all records) for use in contrasts."""
    yv = df[y].to_numpy(float)
    dom = np.ones(len(df), bool) if domain is None else np.asarray(domain, bool)
    dom = dom & ~np.isnan(yv)
    w = df[weight].to_numpy(float) * dom
    W = w.sum()
    y0 = np.where(dom, np.nan_to_num(yv), 0.0)
    p = float((w * y0).sum() / W)
    z = np.where(dom, w * (y0 - p) / W, 0.0)
    return p, z


def contrast(df: pd.DataFrame, y: str, dom_a: np.ndarray, dom_b: np.ndarray, weight: str = "w") -> dict:
    """Difference p_a - p_b with the covariance handled through the shared design (overlapping domains
    such as Polk and Iowa overall are allowed)."""
    pa, za = domain_scores(df, y, dom_a, weight)
    pb, zb = domain_scores(df, y, dom_b, weight)
    se = float(np.sqrt(taylor_variance(za - zb, df["stratum"].to_numpy(), df["psu"].to_numpy())))
    diff = pa - pb
    return dict(diff=diff, se=se, lcl=diff - Z95 * se, ucl=diff + Z95 * se,
                p_value=float(2 * (1 - _norm_cdf(abs(diff / se)))) if se > 0 else np.nan)


def _norm_cdf(x: float) -> float:
    from math import erf, sqrt
    return 0.5 * (1 + erf(x / sqrt(2)))


def reporting_flag(n: int, rse: float) -> str:
    if n < cfg.MIN_N_REPORT:
        return "suppressed (n<30)"
    if n < cfg.MIN_N_STABLE or (rse is not None and np.isfinite(rse) and rse > cfg.MAX_RSE_STABLE):
        return "unstable (n<50 or RSE>30%)"
    return "ok"


# ---------------------------------------------------------------------------------------------
# Pooling and trend helpers
# ---------------------------------------------------------------------------------------------
def pooled(df: pd.DataFrame, years) -> pd.DataFrame:
    """Stack several survey years. Weights are divided by the number of pooled years so the pooled
    population total equals a single-year total; strata and PSUs remain year-specific."""
    d = df[df["year"].isin(years)].copy()
    d["w"] = d["w"] / len(years)
    return d


def linear_trend(points: pd.DataFrame, est_col="est", se_col="se", t_col="year") -> dict:
    """Least-squares slope of the wave estimates on calendar year. Waves come from independent
    samples, so Var(slope) = sum_k (t_k - tbar)^2 * SE_k^2 / (sum_k (t_k - tbar)^2)^2."""
    t = points[t_col].to_numpy(float)
    e = points[est_col].to_numpy(float)
    s = points[se_col].to_numpy(float)
    tc = t - t.mean()
    sxx = np.sum(tc ** 2)
    slope = float(np.sum(tc * e) / sxx)
    se = float(np.sqrt(np.sum((tc ** 2) * s ** 2)) / sxx)
    return dict(slope_per_year=slope, se=se, lcl=slope - Z95 * se, ucl=slope + Z95 * se,
                p_value=float(2 * (1 - _norm_cdf(abs(slope / se)))) if se > 0 else np.nan,
                n_waves=int(len(t)))
