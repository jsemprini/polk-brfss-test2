"""
sensitivity.py

Sensitivity analyses for the main estimates. Each analysis changes one definition and re-estimates the
same outcomes with the same design-based methods, so differences can be attributed to that definition:

  conservative_county : county assignment with the conservative matching rule (no fuzzy candidates)
  narrow_county_lists : smaller nearby and other-metro county lists (config NARROW lists)
  guideline_windows   : age windows matched to the USPSTF recommendation in force in each wave
  crc_strict          : colorectal with a strict 5-year endoscopy window (lookback 1-4 codes)
  crc_upper           : colorectal counting any stool-DNA ever-use as up to date (upper bound)
  psa_recommended     : clinician recommended a PSA test (men 50-74)
  psa_benefit_harm    : clinician discussed PSA benefits and harms (men 50-74)
  cervical_2012_2020  : primary cervical series restricted to the comparable Pap-based waves
  nearby_incl_marion  : nearby group widened to include Marion County (audit_v4 definition)
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import screening_config as cfg
import analysis_tables as at

NARROW_NEARBY = cfg.NEARBY_NARROW_FIPS
NARROW_OTHER = cfg.OTHER_METRO_NARROW_FIPS

GUIDELINE_SPECS = [
    dict(key="breast_gl", label="Mammogram within 2 years, USPSTF window in force (women)",
         y="breast_utd_gl", elig="breast_elig_gl", waves=cfg.SCREENING_WAVES, sex="female"),
    dict(key="psa_gl", label="PSA test within 2 years, guideline-matched window (men)",
         y="psa_utd_gl", elig="psa_elig_gl", waves=cfg.PSA_WAVES, sex="male"),
    dict(key="crc_gl", label="Colorectal up to date, guideline-matched window (both sexes)",
         y="crc_utd_gl", elig="crc_elig_gl", waves=cfg.SCREENING_WAVES, sex=None),
]


def _geo_from_fips(fips: pd.Series, nearby: list, other: list) -> np.ndarray:
    f = pd.to_numeric(fips, errors="coerce")
    is_polk = f.eq(cfg.POLK_FIPS).fillna(False).to_numpy(dtype=bool)
    is_near = f.isin(nearby).fillna(False).to_numpy(dtype=bool)
    is_other = f.isin(other).fillna(False).to_numpy(dtype=bool)
    geo = np.select([is_polk, is_near, is_other],
                    ["Polk County", "Nearby counties", "Other metro counties"], default="Rest of Iowa")
    return np.where(f.isna().to_numpy(), "County unassigned", geo)


def with_conservative_geo(d: pd.DataFrame) -> pd.DataFrame:
    out = d.copy()
    out["geo"] = _geo_from_fips(d["county_fips_conservative"], cfg.NEARBY_FIPS, cfg.OTHER_METRO_FIPS)
    return out


def with_wide_nearby(d: pd.DataFrame) -> pd.DataFrame:
    out = d.copy()
    out["geo"] = _geo_from_fips(d["county_fips"], cfg.NEARBY_WIDE_FIPS, cfg.OTHER_METRO_FIPS)
    return out


def with_narrow_geo(d: pd.DataFrame) -> pd.DataFrame:
    out = d.copy()
    out["geo"] = _geo_from_fips(d["county_fips"], NARROW_NEARBY, NARROW_OTHER)
    return out


def _narrow_masks() -> dict:
    return {
        "Polk County": lambda d: d["geo"].eq("Polk County").to_numpy(),
        "Nearby counties": lambda d: d["geo"].eq("Nearby counties").to_numpy(),
        "Other metro counties": lambda d: d["geo"].eq("Other metro counties").to_numpy(),
        "Iowa overall": lambda d: np.ones(len(d), bool),
    }


def run_sensitivity(d: pd.DataFrame, primary_est: pd.DataFrame) -> dict:
    """Return a long table of sensitivity estimates (same columns as the primary estimates, plus 'analysis')."""
    frames = []

    d_cons = with_conservative_geo(d)
    e = at.estimate_grid(d_cons, specs=at.OUTCOME_SPECS)
    frames.append(e.assign(analysis="conservative_county"))

    d_narrow = with_narrow_geo(d)
    e = at.estimate_grid(d_narrow, specs=at.OUTCOME_SPECS, geos=_narrow_masks())
    frames.append(e.assign(analysis="narrow_county_lists"))

    d_wide = with_wide_nearby(d)
    e = at.estimate_grid(d_wide, specs=at.OUTCOME_SPECS, geos=_narrow_masks())
    frames.append(e.assign(analysis="nearby_incl_marion"))

    e = at.estimate_grid(d, specs=GUIDELINE_SPECS)
    frames.append(e.assign(analysis="guideline_windows"))

    supp = at.estimate_grid(d, specs=at.SUPPLEMENTARY_SPECS)
    labels = {"crc_strict": "crc_strict", "crc_upper": "crc_upper",
              "psa_recommended": "psa_recommended", "psa_benefit_harm": "psa_benefit_harm"}
    for key, name in labels.items():
        frames.append(supp[supp["outcome"].eq(key)].assign(analysis=name))

    cerv = primary_est[(primary_est["outcome"].eq("cervical")) & (primary_est["year"] <= 2020)]
    frames.append(cerv.assign(analysis="cervical_2012_2020"))

    long = pd.concat(frames, ignore_index=True)

    # Primary estimates for comparison, labelled the same way
    base = primary_est.assign(analysis="primary")
    allrows = pd.concat([base, long], ignore_index=True)

    # Polk-minus-Iowa gap under the conservative county rule (the main geographic sensitivity)
    gap_cons = at.polk_vs_iowa_gap(d_cons)
    gap_cons["analysis"] = "conservative_county"
    gap_cons["q_value"] = at.benjamini_hochberg(gap_cons["p_value"]).to_numpy()

    return dict(estimates=allrows, gap_conservative=gap_cons)
