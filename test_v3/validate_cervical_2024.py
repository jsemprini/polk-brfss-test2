"""
validate_cervical_2024.py

Checks the cervical-screening rule for the 2022-2024 instrument against BRFSS's own calculated variable
_CRVSCRN (available in 2024 only). Three rules are compared on the same women 21-65 without a hysterectomy:

  current   : harmonize_screening._cervical_state as used in the primary analysis
  official  : the codebook definition of _CRVSCRN, applied to the item-level variables
              (CERVSCRN=1 and [(CRVCLPAP=1 and CRVCLCNC in 1-3) or (CRVCLPAP=2 and CRVCLHPV=1 and CRVCLCNC in 1-4)])
  (the official rule is also used as the reference standard for agreement)

Outputs: outputs/tables/validation_cervical_2024.csv and a printed summary.

    python validate_cervical_2024.py --data-dir ../data --out-dir outputs
"""
from __future__ import annotations

import argparse
import os
import sys

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import screening_config as cfg
import harmonize_screening as hs
import survey_estimates as se

ITEMS = ["_AGE80", "SEX", "SEXVAR", "HADHYST2", "HADPAP2", "LASTPAP2", "CERVSCRN", "CRVCLCNC", "CRVCLPAP",
         "CRVCLHPV", "_CRVSCRN", "_STSTR", "_PSU", "_LLCPWT"]


def load_raw_2024(data_dir: str) -> pd.DataFrame:
    path = os.path.join(data_dir, cfg.DATA_FILE_TEMPLATE.format(yy=24))
    header = pd.read_csv(path, nrows=0, encoding=cfg.CSV_ENCODING).columns
    use = [c for c in ITEMS if c in header]
    raw = pd.read_csv(path, usecols=use, encoding=cfg.CSV_ENCODING, low_memory=False)
    raw.insert(0, "year", 2024)
    return raw


def _prev(df: pd.DataFrame, y: str, dom: np.ndarray) -> dict:
    """Design-based prevalence (percent) with 95% CI for a 0/1 outcome within a domain."""
    r = se.domain_proportion(df, y, dom)
    return dict(pct=100 * r["est"], lcl=100 * r["lcl"], ucl=100 * r["ucl"], n=r["n"])


def main(data_dir: str, out_dir: str) -> pd.DataFrame:
    raw = load_raw_2024(data_dir)
    d = raw.copy()
    d["stratum"] = d["year"].astype(np.int64) * 10**7 + hs._col(d, "_STSTR").astype(np.int64)
    d["psu"] = d["year"].astype(np.int64) * 10**11 + hs._col(d, "_PSU").astype(np.int64)
    d["w"] = hs._col(d, "_LLCPWT").astype(float)
    age = hs._col(d, "_AGE80")
    no_hyst = ~hs._is(hs._col(d, "HADHYST2"), [1])
    ref = hs._col(d, "_CRVSCRN")
    dom = (age.between(21, 65) & pd.Series(no_hyst, index=d.index) & ref.isin([1, 2, 3])).to_numpy()

    # Rule 1: the rule used in the primary analysis (the function returns 1 / 0 / NaN)
    cur = hs._cervical_state(d).astype(float)

    # Rule 2: the codebook definition of _CRVSCRN, from item-level variables
    cerv, pap, hpv, rec = (hs._col(d, c) for c in ["CERVSCRN", "CRVCLPAP", "CRVCLHPV", "CRVCLCNC"])
    official_up = ((cerv == 1) & (((pap == 1) & rec.isin([1, 2, 3])) |
                                  ((pap == 2) & (hpv == 1) & rec.isin([1, 2, 3, 4])))).astype(float)
    official_up = official_up.where(ref.isin([1, 2, 3]))

    # Reference: the calculated variable itself
    ref_up = ref.map({1: 1.0, 2: 0.0, 3: 0.0})

    # Agreement with the reference (rows where all three are defined)
    rows = []
    for name, rule in [("current primary rule", cur), ("codebook item-level rule", official_up)]:
        m = dom & pd.Series(rule).notna().to_numpy() & ref_up.notna().to_numpy()
        agree = float(np.mean(pd.Series(rule)[m].to_numpy() == ref_up[m].to_numpy()))
        sens = float(np.mean(pd.Series(rule)[m & (ref_up == 1).to_numpy()].to_numpy() == 1))
        spec = float(np.mean(pd.Series(rule)[m & (ref_up == 0).to_numpy()].to_numpy() == 0))
        disc = m & ((pd.Series(rule).to_numpy() != ref_up.to_numpy()))
        rows.append(dict(rule=name, n_compared=int(m.sum()), agreement_pct=100 * agree,
                         sensitivity_pct=100 * sens, specificity_pct=100 * spec, n_discordant=int(disc.sum())))
    agree_tbl = pd.DataFrame(rows)

    # Weighted prevalence under each rule
    prev_rows = []
    for name, y in [("official _CRVSCRN (reference)", ref_up), ("current primary rule", pd.Series(cur)),
                    ("codebook item-level rule", official_up)]:
        dd = d.assign(_y=pd.to_numeric(y, errors="coerce").to_numpy())
        r = _prev(dd, "_y", dom)
        prev_rows.append(dict(rule=name, weighted_pct=r["pct"], lcl=r["lcl"], ucl=r["ucl"], n=r["n"]))
    prev_tbl = pd.DataFrame(prev_rows)

    # Cross-tabulation: current rule vs reference, and item-level rule vs reference, among the domain
    ct = pd.crosstab(pd.Series(cur[dom], name="current rule"), pd.Series(ref_up[dom].to_numpy(), name="_CRVSCRN"))
    ct2 = pd.crosstab(pd.Series(official_up[dom].to_numpy(), name="item-level rule"),
                      pd.Series(ref_up[dom].to_numpy(), name="_CRVSCRN"))

    os.makedirs(os.path.join(out_dir, "tables"), exist_ok=True)
    out = pd.concat([agree_tbl.assign(section="agreement"), prev_tbl.assign(section="prevalence")], ignore_index=True)
    out.to_csv(os.path.join(out_dir, "tables", "validation_cervical_2024.csv"), index=False)

    print("Women 21-65, no hysterectomy, with a valid _CRVSCRN (2024):", int(dom.sum()))
    print(agree_tbl.round(2).to_string(index=False))
    print()
    print(prev_tbl.round(2).to_string(index=False))
    print()
    print("Current primary rule vs _CRVSCRN (rows: rule, columns: _CRVSCRN 1=up to date, 0=not):")
    print(ct.to_string())
    print()
    print("Codebook item-level rule vs _CRVSCRN:")
    print(ct2.to_string())
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--data-dir", default=os.path.join(HERE, "..", "data"))
    ap.add_argument("--out-dir", default=os.path.join(HERE, "outputs"))
    a = ap.parse_args()
    main(a.data_dir, a.out_dir)
