"""Independent checks of the audit_v2 claims against the polk-brfss-test analysis frame."""
import sys
import numpy as np
import pandas as pd

sys.path.insert(0, "/home/claude/polk-brfss-test/cancer_screening")
import screening_config as cfg
import survey_estimates as se
import analysis_tables as at

d = pd.read_pickle("/home/claude/work/frame.pkl")
d24 = d[d["year"].eq(2024)].copy()
print("2024 respondents:", len(d24), " weighted total:", round(d24["w"].sum()))

# A. County assignment: share with no county
unassigned = d24["geo"].eq("County unassigned")
print("\n[A] 2024 county unassigned: unweighted %.2f%%, weighted %.2f%%" % (
    100 * unassigned.mean(), 100 * np.average(unassigned, weights=d24["w"])))
blank = d24["CPCOUNTY"].isna() | d24["CPCOUNTY"].astype(str).str.strip().isin(["", "nan"])
print("    CPCOUNTY blank/missing: unweighted %.2f%%, weighted %.2f%%" % (
    100 * blank.mean(), 100 * np.average(blank, weights=d24["w"])))
print("    all-years county unassigned share:", round(100 * d["geo"].eq("County unassigned").mean(), 2), "%")

# B. Breast 2024: 50-74 (primary) vs 40-74 (2024 guideline window)
def breast_2024(lo, hi):
    elig = d24["female"].eq(1) & d24["age"].between(lo, hi)
    y = np.where(elig, d24["breast_state"], np.nan)
    sub = d24.assign(_y=y)
    sub = sub[sub["_y"].notna()]
    out = {}
    for label, mask in [("Polk", sub["geo"].eq("Polk County")), ("Iowa", sub["geo"].notna())]:
        r = se.domain_proportion(sub, "_y", mask.to_numpy())
        out[label] = (100 * r["est"], 100 * r["lcl"], 100 * r["ucl"], r["n"])
    return out

for lo, hi in [(50, 74), (40, 74)]:
    r = breast_2024(lo, hi)
    print(f"\n[B] breast 2024 women {lo}-{hi}:")
    for k, (e, l, u, n) in r.items():
        print(f"    {k}: {e:.1f} ({l:.1f}-{u:.1f}) n={n}")

# C. Cervical 2024 variants (women 21-65)
def cerv_variant(name, up, base):
    elig = base
    sub = d24[elig].copy()
    y = up[elig].astype(float)
    sub = sub.assign(_y=y.to_numpy())
    sub = sub[sub["_y"].notna()]
    res = {}
    for label, mask in [("Polk", sub["geo"].eq("Polk County")), ("Iowa", sub["geo"].notna())]:
        r = se.domain_proportion(sub, "_y", mask.to_numpy())
        res[label] = 100 * r["est"]
    print(f"    {name:55s} Polk {res['Polk']:.1f}  Iowa {res['Iowa']:.1f}  n={len(sub)}")

print("\n[C] cervical 2024 variants, women 21-65:")
fem = d24["female"].eq(1)
age_ok = d24["age"].between(21, 65)
nohyst = ~d24["HADHYST2"].eq(1)
base_nohyst = fem & age_ok & nohyst
base_all = fem & age_ok

cerv = pd.to_numeric(d24["CERVSCRN"], errors="coerce")
pap = pd.to_numeric(d24["CRVCLPAP"], errors="coerce")
hpv = pd.to_numeric(d24["CRVCLHPV"], errors="coerce")
rec = pd.to_numeric(d24["CRVCLCNC"], errors="coerce")

primary = d24["cervical_state"]
cerv_official = (cerv == 1).astype(float).where(cerv.isin([1, 2]))
any_pap_or_hpv = (((pap == 1) & rec.isin([1, 2, 3])) | ((hpv == 1) & rec.isin([1, 2, 3, 4])))
any_pap_or_hpv = any_pap_or_hpv.astype(float).where(pap.notna() | hpv.notna())
cerv_or_proxy = ((cerv == 1) | any_pap_or_hpv.eq(1)).astype(float).where(cerv.isin([1, 2]) | any_pap_or_hpv.notna())

cerv_variant("primary (cervical_state), no-hysterectomy", primary, base_nohyst)
cerv_variant("official CERVSCRN==1, no-hysterectomy", cerv_official, base_nohyst)
cerv_variant("official CERVSCRN==1, all women 21-65", cerv_official, base_all)
cerv_variant("Pap<=3y OR HPV<=5y (no CERVSCRN), no-hysterectomy", any_pap_or_hpv, base_nohyst)
cerv_variant("CERVSCRN==1 OR Pap/HPV proxy, no-hysterectomy", cerv_or_proxy, base_nohyst)

# D. PSA benefit/harm discussion: Polk minus Iowa, by wave
print("\n[D] PSA benefit/harm discussion, Polk minus Iowa (men 50-74):")
spec = dict(key="psa_bh", label="PSA benefit/harm", y="psa_benefit_harm", elig="psa_elig",
            waves=cfg.PSA_WAVES, sex="male")
gap = at.polk_vs_iowa_gap(d, specs=[spec])
from statsmodels.stats.multitest import multipletests  # noqa: E402
print(gap[["year", "gap_pct_points", "lcl_pct_points", "ucl_pct_points", "p_value"]].round(3).to_string(index=False))
q = multipletests(gap["p_value"], method="fdr_bh")[1]
print("BH q across these 5 wave contrasts:", np.round(q, 3))
