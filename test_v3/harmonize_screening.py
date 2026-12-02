"""
harmonize_screening.py

Loads the Iowa BRFSS public-use CSV files (2011-2025), harmonizes demographic variables across all
15 years, assigns Iowa counties from the free-text CPCOUNTY field, and derives sex- and age-specific
up-to-date cancer-screening outcomes for the analysis waves.

Every codebook-based mapping below was checked against the codebook value labels AND against the
observed codes in the data files (see notebook section 2). Missing / don't-know / refused responses
become NaN and are excluded from the relevant denominator, never recoded as "not screened".
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import county_crosswalk as cc
import screening_config as cfg

# Columns the analysis reads from each yearly file (only those present in a given year are kept)
NEEDED_COLUMNS = [
    "_STATE", "_STSTR", "_PSU", "_LLCPWT", "_REGION", "_LLCPM13", "CPCOUNTY", "SEQNO",
    "_AGE80", "SEX", "SEX1", "_SEX", "SEXVAR",
    "RACE2", "HISPANC2", "_RACEGR3", "_RACEGR4", "_HISPANC",
    "INCOME2", "INCOME3", "_EDUCAG",
    "HADHYST2", "HADMAM", "HOWLONG",
    "HADPAP2", "LASTPAP2", "CERVSCRN", "CRVCLCNC", "CRVCLPAP", "CRVCLHPV", "_CRVSCRN",
    "PSATEST1", "PSATIME", "PSATIME1", "PCPSARE1", "PCPSAAD1", "PCPSAAD2", "PCPSAAD3", "PCPSADI1",
    "HADSIGM3", "LASTSIG3", "BLDSTOOL", "LSTBLDS3",
    "COLNSCPY", "COLNTEST", "SIGMSCPY", "SIGMTEST", "BLDSTOL1", "LSTBLDS4", "STOOLDNA",
    "HADSIGM4", "COLNSIGM", "COLNTES1", "SIGMTES1", "COLNCNCR", "_RFBLDS5", "_RFBLDS6", "STOOLDN2",
]


# ---------------------------------------------------------------------------------------------
# 1. Loading
# ---------------------------------------------------------------------------------------------
def load_year(data_dir, year: int) -> pd.DataFrame:
    """Read one year's file, keeping only the analysis columns that exist in that year."""
    path = f"{data_dir}/" + cfg.DATA_FILE_TEMPLATE.format(yy=year % 100)
    header = pd.read_csv(path, nrows=0, encoding=cfg.CSV_ENCODING).columns
    keep = [c for c in NEEDED_COLUMNS if c in header]
    df = pd.read_csv(path, usecols=keep, encoding=cfg.CSV_ENCODING,
                     dtype={"CPCOUNTY": str}, low_memory=False)
    df.insert(0, "year", year)
    return df


def load_all(data_dir, years=cfg.ALL_YEARS) -> pd.DataFrame:
    return pd.concat([load_year(data_dir, y) for y in years], ignore_index=True)


# ---------------------------------------------------------------------------------------------
# 2. Helpers
# ---------------------------------------------------------------------------------------------
def _col(df: pd.DataFrame, name: str) -> pd.Series:
    """Return a numeric column, or an all-NaN series when the variable is absent from that year."""
    if name in df.columns:
        return pd.to_numeric(df[name], errors="coerce")
    return pd.Series(np.nan, index=df.index, dtype="float64")


def _is(s: pd.Series, codes) -> pd.Series:
    return s.isin(list(codes))


def _ternary(yes_mask, no_mask) -> np.ndarray:
    """1 where yes_mask, 0 where no_mask (and not yes), NaN otherwise."""
    out = np.full(len(yes_mask), np.nan)
    out[np.asarray(no_mask, bool)] = 0.0
    out[np.asarray(yes_mask, bool)] = 1.0
    return out


def _any_positive(states: list[np.ndarray]) -> np.ndarray:
    """Up-to-date if any component is 1; not up-to-date if all components are 0; else missing."""
    stack = np.vstack(states)
    any_pos = np.nanmax(np.where(np.isnan(stack), 0, stack), axis=0) == 1
    all_neg = np.all(stack == 0, axis=0)
    out = np.full(stack.shape[1], np.nan)
    out[all_neg] = 0.0
    out[any_pos] = 1.0
    return out


# ---------------------------------------------------------------------------------------------
# 3. Demographic harmonization (all 15 years)
# ---------------------------------------------------------------------------------------------
def harmonize_demographics(df: pd.DataFrame) -> pd.DataFrame:
    d = df.copy()
    yr = d["year"]

    # Sex: SEX (2011-2017), SEX1 (2018), _SEX (2019-2025). 1 = male, 2 = female.
    sex = np.where(yr <= 2017, _col(d, "SEX"), np.where(yr == 2018, _col(d, "SEX1"), _col(d, "_SEX")))
    sex = pd.Series(sex, index=d.index, dtype="float64")
    d["female"] = np.where(sex.isin([1, 2]), (sex == 2).astype(float), np.nan)
    d["male"] = np.where(sex.isin([1, 2]), (sex == 1).astype(float), np.nan)

    # Exact age, top-coded at 80 by the state (_AGE80)
    d["age"] = _col(d, "_AGE80")

    # Race / ethnicity, five categories.
    # 2011-2012: derived from raw RACE2 (8 = Hispanic) and HISPANC2.
    # 2013-2025 (except 2022): _RACEGR3. 2022: _RACEGR4 (same five codes).
    raw_r = _col(d, "RACE2")
    hisp_raw = _col(d, "HISPANC2")
    hisp = (hisp_raw == 1) | (raw_r == 8)
    race_early = np.select(
        [hisp, raw_r == 1, raw_r == 2, raw_r.isin([3, 4, 5, 6]), raw_r == 7],
        [5, 1, 2, 3, 4], default=np.nan)
    race_grp = np.where(yr == 2022, _col(d, "_RACEGR4"), _col(d, "_RACEGR3"))
    race = np.where(yr <= 2012, race_early, race_grp)
    d["race5"] = pd.Series(race, index=d.index).where(lambda s: s.isin([1, 2, 3, 4, 5]))
    race_labels = {1: "White NH", 2: "Black NH", 3: "Other NH", 4: "Multiracial NH", 5: "Hispanic"}
    d["race_label"] = d["race5"].map(race_labels)

    # Household income, four groups.
    # 2011-2020: INCOME2 (8 levels). 2021-2025: INCOME3 (11 levels). Levels 1-4 < $25k,
    # 5-6 = $25k-<$50k, 7 = $50k-<$75k, 8+ = $75k+. 77 (DK) and 99 (refused) -> missing.
    inc = np.where(yr <= 2020, _col(d, "INCOME2"), _col(d, "INCOME3"))
    inc = pd.Series(inc, index=d.index, dtype="float64")
    d["income4"] = pd.Series(np.select(
        [inc.isin([1, 2, 3, 4]), inc.isin([5, 6]), inc == 7, inc.isin([8, 9, 10, 11])],
        [1, 2, 3, 4], default=np.nan), index=d.index)
    d["income_label"] = d["income4"].map({1: "<$25k", 2: "$25-49k", 3: "$50-74k", 4: "$75k+"})

    # Education, four groups (_EDUCAG is defined identically in every year)
    edu = _col(d, "_EDUCAG")
    d["educ4"] = edu.where(edu.isin([1, 2, 3, 4]))
    d["educ_label"] = d["educ4"].map({1: "<HS", 2: "HS grad", 3: "Some college", 4: "College+"})
    return d


# ---------------------------------------------------------------------------------------------
# 4. County assignment and geography
# ---------------------------------------------------------------------------------------------
def assign_geography(df: pd.DataFrame, rule: str = "permissive") -> pd.DataFrame:
    """Standardise CPCOUNTY to Iowa FIPS (permissive or conservative rule) and add reporting groups."""
    d = cc.assign_county(df, rule=rule)
    f = d["county_fips"]
    d["geo"] = np.select(
        [f.isin([cfg.POLK_FIPS]).fillna(False), f.isin(cfg.NEARBY_FIPS).fillna(False),
         f.isin(cfg.OTHER_METRO_FIPS).fillna(False)],
        ["Polk County", "Nearby counties", "Other metro counties"], default="Rest of Iowa")
    d.loc[f.isna(), "geo"] = "County unassigned"
    return d


def county_validation_table(df: pd.DataFrame) -> pd.DataFrame:
    """Compare text-assigned Polk with the state's county raking margin (_LLCPM13), 2013-2025.

    In each year Polk is its own raking category; its code changes from year to year, so the code is
    identified as the category holding most text-assigned Polk respondents. This is a conditional
    reference (the state built the margin from its own county code), not verified residence."""
    rows = []
    for yr, g in df[df["year"] >= 2013].groupby("year"):
        assigned = g["county_fips"].eq(cfg.POLK_FIPS).fillna(False).to_numpy()
        if not assigned.any():
            continue
        code = g.loc[assigned, "_LLCPM13"].mode()
        if not len(code):
            continue
        ref = g["_LLCPM13"].eq(code.iat[0]).to_numpy()
        tp = int((assigned & ref).sum())
        rows.append(dict(year=yr, reference_polk=int(ref.sum()), text_assigned_polk=int(assigned.sum()),
                         true_positive=tp, false_positive=int((assigned & ~ref).sum()),
                         sensitivity=round(tp / ref.sum(), 4), ppv=round(tp / assigned.sum(), 4)))
    return pd.DataFrame(rows)


# ---------------------------------------------------------------------------------------------
# 5. Screening outcomes (up-to-date definitions, sex- and age-specific denominators)
# ---------------------------------------------------------------------------------------------
def _breast_state(d: pd.DataFrame) -> np.ndarray:
    """Mammogram within the past 2 years: HADMAM (ever) then HOWLONG (time since last).
    HOWLONG 1 = within past year, 2 = within past 2 years. Blank/DK/refused -> missing."""
    had = _col(d, "HADMAM")
    howl = _col(d, "HOWLONG")
    up = _is(had, [1]) & _is(howl, [1, 2])
    not_up = _is(had, [2]) | (_is(had, [1]) & _is(howl, [3, 4, 5]))
    return _ternary(up, not_up)


def _cervical_state(d: pd.DataFrame) -> np.ndarray:
    """Pap within 3 years (2012-2020 items) or cervical screening within 3 years (2022-2024 items).
    2022-2024 rule follows the codebook definition of the calculated variable _CRVSCRN (2024):
      CERVSCRN=1 and [(CRVCLPAP=1 and CRVCLCNC in 1-3) or (CRVCLPAP=2 and CRVCLHPV=1 and CRVCLCNC in 1-4)],
    where CRVCLCNC 1-3 = within 1, 2 or 3 years and 4 = within 5 years. The rule reproduces _CRVSCRN
    exactly in 2024 (validate_cervical_2024.py); the 2022 item uses the same variables and codes."""
    yr = d["year"].to_numpy()
    old = (yr <= 2020)
    had_pap = _col(d, "HADPAP2")
    lastpap = _col(d, "LASTPAP2")
    up_old = _is(had_pap, [1]) & _is(lastpap, [1, 2, 3])
    not_old = _is(had_pap, [2]) | (_is(had_pap, [1]) & _is(lastpap, [4, 5]))
    cerv = _col(d, "CERVSCRN")
    rec = _col(d, "CRVCLCNC")
    pap = _col(d, "CRVCLPAP")
    hpv = _col(d, "CRVCLHPV")
    cond_new = ((_is(pap, [1]) & _is(rec, [1, 2, 3])) |
                (_is(pap, [2]) & _is(hpv, [1]) & _is(rec, [1, 2, 3, 4])))
    up_new = _is(cerv, [1]) & cond_new
    not_new = _is(cerv, [2]) | (_is(cerv, [1]) & _is(rec, [1, 2, 3, 4, 5]) & ~cond_new)
    up = np.where(old, up_old, up_new)
    nu = np.where(old, not_old, not_new)
    return _ternary(up, nu)


def _psa_state(d: pd.DataFrame) -> np.ndarray:
    """PSA test within the past 2 years: PSATEST1 (ever), PSATIME (time since last; 1-2 = <2 years)."""
    ever = _col(d, "PSATEST1")
    tsince = _col(d, "PSATIME")
    up = _is(ever, [1]) & _is(tsince, [1, 2])
    not_up = _is(ever, [2]) | (_is(ever, [1]) & _is(tsince, [3, 4, 5]))
    return _ternary(up, not_up)


def _psa_discussion_state(d: pd.DataFrame) -> np.ndarray:
    """A clinician has recommended a PSA test (PCPSARE1, 2012-2020; 1 = yes, 2 = no)."""
    rec = _col(d, "PCPSARE1")
    return _ternary(_is(rec, [1]), _is(rec, [2]))


def _psa_benefit_harm_state(d: pd.DataFrame) -> np.ndarray:
    """Clinician discussed both advantages AND disadvantages of PSA testing (2012-2020 items).
    Advantages item: PCPSAAD1 (2012), PCPSAAD2 (2014-2016), PCPSAAD3 (2018-2020); disadvantages: PCPSADI1."""
    yr = d["year"].to_numpy()
    adv = np.select([yr == 2012, np.isin(yr, [2014, 2016]), np.isin(yr, [2018, 2020])],
                    [_col(d, "PCPSAAD1"), _col(d, "PCPSAAD2"), _col(d, "PCPSAAD3")], default=np.nan)
    adv = pd.Series(adv, index=d.index)
    dis = _col(d, "PCPSADI1")
    yes = _is(adv, [1]) & _is(dis, [1])
    no = _is(adv, [2]) | _is(dis, [2])
    return _ternary(yes, no & ~yes)


def _crc_state(d: pd.DataFrame, strict: bool = False) -> np.ndarray:
    """Up-to-date colorectal screening (both sexes, 50-75).

    Components (any positive -> up to date; all negative -> not up to date; else missing):
      * Endoscopy: colonoscopy or sigmoidoscopy within 10 years (lenient, primary) or within 5 years
        (strict). The 2012-2018 items combine the two exam types, so the lenient window is applied to
        the combined item in every wave for consistency.
      * Home fecal blood test within 1 year (FIT/FOBT).
    Stool-DNA (Cologuard) tests carry no time window in any year and are not credited here; the
    'upper bound' sensitivity credits ever-use (see notebook)."""
    yr = d["year"].to_numpy()
    lookback_codes = [1, 2, 3, 4] if strict else [1, 2, 3, 4, 5]   # LASTSIG3 scale, 2012-2018
    new_codes = [1, 2, 3] if strict else [1, 2, 3, 4]               # 2020/2022/2024 time scales (<=5y vs <=10y)

    # 2012-2018 combined endoscopy item (HADSIGM3 ever, LASTSIG3 time) and FIT (BLDSTOOL, LSTBLDS3)
    had_scope = _col(d, "HADSIGM3")
    lastsig = _col(d, "LASTSIG3")
    endo_old_pos = _is(had_scope, [1]) & _is(lastsig, lookback_codes)
    endo_old_neg = _is(had_scope, [2]) | (_is(had_scope, [1]) & _is(lastsig, [6]))
    fit_ever = _col(d, "BLDSTOOL")
    fit_lastyr = _col(d, "LSTBLDS3")
    fit_old_pos = _is(fit_ever, [1]) & _is(fit_lastyr, [1])
    fit_old_neg = _is(fit_ever, [2]) | (_is(fit_ever, [1]) & _is(fit_lastyr, [2, 3, 4, 5]))
    old_state = _any_positive([_ternary(endo_old_pos, endo_old_neg), _ternary(fit_old_pos, fit_old_neg)])

    # 2020: separate colonoscopy and sigmoidoscopy items; FIT within 1 year via LSTBLDS4
    col_ever = _col(d, "COLNSCPY")
    col_time = _col(d, "COLNTEST")
    sig_ever = _col(d, "SIGMSCPY")
    sig_time = _col(d, "SIGMTEST")
    col_pos = _is(col_ever, [1]) & _is(col_time, new_codes)
    col_neg = _is(col_ever, [2]) | (_is(col_ever, [1]) & _is(col_time, [5]))
    sig_pos = _is(sig_ever, [1]) & _is(sig_time, new_codes)
    sig_neg = _is(sig_ever, [2]) | (_is(sig_ever, [1]) & _is(sig_time, [5]))
    fit20_ever = _col(d, "BLDSTOL1")
    fit20_time = _col(d, "LSTBLDS4")
    fit20_pos = _is(fit20_ever, [1]) & _is(fit20_time, [1])
    fit20_neg = _is(fit20_ever, [2]) | (_is(fit20_ever, [1]) & _is(fit20_time, [2, 3, 4, 5]))
    mid_state = _any_positive([_ternary(col_pos, col_neg), _ternary(sig_pos, sig_neg),
                               _ternary(fit20_pos, fit20_neg)])

    # 2022/2024: COLNSIGM (1 colonoscopy, 2 sigmoidoscopy, 3 both); times COLNTES1 / SIGMTES1; FIT via
    # the computed 1-year stool-test variables _RFBLDS5 (2022) / _RFBLDS6 (2024): 1 = within 1 year.
    colsig_type = _col(d, "COLNSIGM")
    colon_time_new = _col(d, "COLNTES1")
    sig_time_new = _col(d, "SIGMTES1")
    hadcs = _col(d, "HADSIGM4")
    colon_pos_n = _is(colsig_type, [1, 3]) & _is(colon_time_new, new_codes)
    colon_neg_n = _is(colsig_type, [2]) | (_is(colsig_type, [1, 3]) & _is(colon_time_new, [5]))
    sig_pos_n = _is(colsig_type, [2, 3]) & _is(sig_time_new, new_codes)
    sig_neg_n = _is(colsig_type, [1]) | (_is(colsig_type, [2, 3]) & _is(sig_time_new, [5]))
    new_endo_pos = (_is(hadcs, [1]) & (colon_pos_n | sig_pos_n))
    new_endo_neg = _is(hadcs, [2]) | (_is(hadcs, [1]) & colon_neg_n & sig_neg_n)
    rf = np.where(yr == 2022, _col(d, "_RFBLDS5"), _col(d, "_RFBLDS6"))
    rf = pd.Series(rf, index=d.index)
    new_state = _any_positive([_ternary(new_endo_pos, new_endo_neg), _ternary(_is(rf, [1]), _is(rf, [2, 3]))])

    out = np.where(np.isin(yr, cfg.CRC_OLD_WAVES), old_state,
                   np.where(np.isin(yr, cfg.CRC_MID_WAVES), mid_state,
                            np.where(np.isin(yr, cfg.CRC_NEW_WAVES), new_state, np.nan)))
    return out.astype(float)


def _crc_stool_dna_ever(d: pd.DataFrame) -> np.ndarray:
    """Stool-DNA (Cologuard) ever-use, used only for the upper-bound sensitivity.
    2020: STOOLDNA is asked of most respondents (1 yes, 2 no).
    2022/2024: STOOLDN2 is asked only of respondents who reported any other colorectal test
    (COLNCNCR == 1); COLNCNCR == 2 (no other test) therefore implies no stool-DNA test."""
    yr = d["year"].to_numpy()
    s20 = _col(d, "STOOLDNA")
    s22 = _col(d, "STOOLDN2")
    cn = _col(d, "COLNCNCR")
    ever20 = _ternary(_is(s20, [1]), _is(s20, [2]))
    ever22 = _ternary(_is(s22, [1]), _is(s22, [2]) | _is(cn, [2]))
    return np.where(yr == 2020, ever20, np.where(np.isin(yr, cfg.CRC_NEW_WAVES), ever22, np.nan))


def derive_outcomes(df: pd.DataFrame) -> pd.DataFrame:
    """Add eligibility flags (*_elig), raw item-level states (*_state, defined for every respondent)
    and up-to-date outcomes (*_utd, NaN outside the denominator). Outcomes are also NaN when the item
    is missing, don't know or refused, which removes those respondents from the denominator."""
    d = df.copy()
    age = d["age"]
    fem, mal = d["female"].eq(1), d["male"].eq(1)

    # Raw states (same logic for every wave; the wave filter is applied through the eligibility masks)
    d["breast_state"] = _breast_state(d)
    d["cervical_state"] = _cervical_state(d)
    d["psa_state"] = _psa_state(d)
    d["psa_rec_state"] = _psa_discussion_state(d)
    d["psa_bh_state"] = _psa_benefit_harm_state(d)
    d["crc_state"] = _crc_state(d, strict=False)
    d["crc_state_strict"] = _crc_state(d, strict=True)
    d["crc_dna_ever"] = _crc_stool_dna_ever(d)

    # Breast: women 50-74 (primary window)
    lo, hi = cfg.AGE_BREAST
    d["breast_elig"] = fem & age.between(lo, hi)
    d["breast_utd"] = np.where(d["breast_elig"], d["breast_state"], np.nan)

    # Cervical: women 21-65 with no hysterectomy (HADHYST2 == 1 excluded)
    lo, hi = cfg.AGE_CERVICAL
    no_hyst = ~_is(_col(d, "HADHYST2"), [1])
    d["cervical_elig"] = fem & age.between(lo, hi) & pd.Series(no_hyst, index=d.index)
    d["cervical_utd"] = np.where(d["cervical_elig"], d["cervical_state"], np.nan)

    # Prostate: men 50-74, PSA waves only
    lo, hi = cfg.AGE_PSA
    d["psa_elig"] = mal & age.between(lo, hi) & d["year"].isin(cfg.PSA_WAVES)
    d["psa_utd"] = np.where(d["psa_elig"], d["psa_state"], np.nan)
    d["psa_recommended"] = np.where(d["psa_elig"], d["psa_rec_state"], np.nan)
    d["psa_benefit_harm"] = np.where(d["psa_elig"], d["psa_bh_state"], np.nan)

    # Colorectal: both sexes 50-75
    lo, hi = cfg.AGE_CRC
    d["crc_elig"] = age.between(lo, hi)
    d["crc_utd"] = np.where(d["crc_elig"], d["crc_state"], np.nan)
    d["crc_utd_strict"] = np.where(d["crc_elig"], d["crc_state_strict"], np.nan)
    d["crc_stool_dna_ever"] = np.where(d["crc_elig"], d["crc_dna_ever"], np.nan)
    # Upper bound: any stool-DNA ever-use also counted as up to date (no time window is recorded)
    up, dna = d["crc_utd"], d["crc_stool_dna_ever"]
    d["crc_utd_upper"] = np.where((up == 1) | (dna == 1), 1.0,
                                  np.where((up == 0) & (dna == 0), 0.0, np.nan))
    d["crc_utd_upper"] = np.where(d["crc_elig"], d["crc_utd_upper"], np.nan)
    return d


def add_guideline_windows(d: pd.DataFrame) -> pd.DataFrame:
    """Sensitivity: age windows that match the USPSTF recommendation in force when each wave was fielded
    (config.GUIDELINE_WINDOWS). Adds *_elig_gl and *_utd_gl columns for breast, PSA and colorectal."""
    d = d.copy()
    age = d["age"]
    yr = d["year"]

    def window(key):
        lo = yr.map({y: w[0] for y, w in cfg.GUIDELINE_WINDOWS[key].items()})
        hi = yr.map({y: w[1] for y, w in cfg.GUIDELINE_WINDOWS[key].items()})
        return lo, hi

    lo, hi = window("breast")
    d["breast_elig_gl"] = d["female"].eq(1) & age.between(lo, hi) & yr.isin(cfg.SCREENING_WAVES)
    d["breast_utd_gl"] = np.where(d["breast_elig_gl"], d["breast_state"], np.nan)
    lo, hi = window("psa")
    d["psa_elig_gl"] = d["male"].eq(1) & age.between(lo, hi) & yr.isin(cfg.PSA_WAVES)
    d["psa_utd_gl"] = np.where(d["psa_elig_gl"], d["psa_state"], np.nan)
    lo, hi = window("crc")
    d["crc_elig_gl"] = age.between(lo, hi)
    d["crc_utd_gl"] = np.where(d["crc_elig_gl"], d["crc_state"], np.nan)
    return d


def build_analysis_frame(data_dir) -> pd.DataFrame:
    """Full pipeline: load, harmonize demographics, assign counties, derive outcomes, add design ids."""
    raw = load_all(data_dir)
    d = harmonize_demographics(raw)
    d = assign_geography(d, rule="permissive")
    d = assign_geography_conservative_flag(d)
    d = derive_outcomes(d)
    d = add_guideline_windows(d)
    d["stratum"] = d["year"].astype(np.int64) * 10**7 + _col(d, "_STSTR").astype(np.int64)
    d["psu"] = d["year"].astype(np.int64) * 10**11 + _col(d, "_PSU").astype(np.int64)
    d["w"] = _col(d, "_LLCPWT").astype(float)
    return d


def assign_geography_conservative_flag(d: pd.DataFrame) -> pd.DataFrame:
    """Attach the conservative-rule county assignment as a sensitivity column."""
    c = cc.assign_county(d[["year", "CPCOUNTY", "_REGION"]].copy(), rule="conservative")
    d = d.copy()
    d["county_fips_conservative"] = c["county_fips"].to_numpy()
    return d
