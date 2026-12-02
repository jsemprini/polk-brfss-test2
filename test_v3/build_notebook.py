"""Builds cancer_screening/Cancer_Screening_BRFSS_Iowa_2011_2025.ipynb (cells only; outputs added by nbclient)."""
import nbformat as nbf

cells = []


def md(text):
    cells.append(nbf.v4.new_markdown_cell(text.strip("\n")))


def code(text):
    cells.append(nbf.v4.new_code_cell(text.strip("\n")))


md("""
# Cancer screening among Iowa adults, BRFSS 2011-2025

Polk County, nearby counties, other metropolitan counties, and Iowa overall: breast (mammography), cervical (Pap or HPV), prostate (PSA), and colorectal screening, with survey-weighted estimates, 95% confidence intervals, Polk-versus-statewide gaps, socioeconomic and racial/ethnic disparities, and sensitivity analyses.

**Data.** The public-use Iowa BRFSS files in `data/` (`iadata11_main.csv` to `iadata25_main.csv`). These files contain no direct identifiers; no protected health information is entered or produced.

**Run it.** In Google Colab, open the notebook from the repository (`cancer_screening/Cancer_Screening_BRFSS_Iowa_2011_2025.ipynb`) and choose *Runtime > Run all*. The first cell clones the public repository into the Colab session. Locally, open the notebook from the `cancer_screening` folder of a clone of the repository. Runtime is about one minute on a standard CPU.

**Outputs.** Every table and figure used in the report is written to `cancer_screening/outputs/tables/` (CSV) and `cancer_screening/outputs/figures/` (PNG) by the last section.

**Design in one paragraph.** Estimates use the BRFSS complex design: the final weight `_LLCPWT`, stratum `_STSTR` and cluster `_PSU`, with Taylor linearisation for the variance, logit-transformed 95% confidence intervals, and domain estimation so that out-of-domain records carry zero weight. Each survey year has its own strata and clusters, and pooled estimates combine years with the weights divided by the number of years. Screening items are asked only in even-numbered waves between 2012 and 2024; odd-numbered years and 2011 and 2025 carry no screening items in these files (Section 4 shows this).
""")

md("## 0. Setup")

code("""
import os, sys, subprocess, importlib.util

REPO_URL = "https://github.com/jsemprini/polk-brfss-test.git"
if os.path.isdir("/content"):                                  # Google Colab
    if not os.path.isdir("/content/polk-brfss-test"):
        subprocess.run(["git", "clone", "--depth", "1", REPO_URL], cwd="/content", check=True)
    REPO = "/content/polk-brfss-test"
else:                                                          # local run from cancer_screening/
    REPO = os.path.abspath(os.path.join(os.getcwd(), ".."))
    if not os.path.isdir(os.path.join(REPO, "data")):
        REPO = os.path.abspath(os.getcwd())

CODE_DIR = os.path.join(REPO, "cancer_screening")
DATA_DIR = os.path.join(REPO, "data")
OUT_DIR = os.path.join(CODE_DIR, "outputs")
for sub in ["tables", "figures"]:
    os.makedirs(os.path.join(OUT_DIR, sub), exist_ok=True)
sys.path.insert(0, CODE_DIR)
os.chdir(CODE_DIR)
print("Code:   ", CODE_DIR)
print("Data:   ", DATA_DIR)
print("Outputs:", OUT_DIR)
""")

code("""
REQUIRED = ["pandas", "numpy", "matplotlib", "scipy", "IPython"]
missing = [m for m in REQUIRED if importlib.util.find_spec(m) is None]
if missing:
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "-r", "requirements.txt"], check=True)
print("Dependencies available." if not missing else f"Installed: {missing}")
""")

code("""
import numpy as np
import pandas as pd
import matplotlib
from IPython.display import Image, display

import screening_config as cfg
import harmonize_screening as hs
import analysis_tables as at
import survey_estimates as se
import figures as fg
import make_outputs as mo
import sensitivity as sens
import validate_cervical_2024 as vc

pd.set_option("display.width", 180)
pd.set_option("display.max_columns", 40)
pd.set_option("display.max_rows", 200)

def show(path, width=1000):
    display(Image(filename=path, width=width))

print("numpy", np.__version__, "| pandas", pd.__version__, "| matplotlib", matplotlib.__version__)
""")

md("""
## 1. Analysis file: harmonisation across 15 survey years

`harmonize_screening.build_analysis_frame()` reads each yearly file, keeps only the variables that exist in that year, and does four things. It harmonises demographics (sex, age, race and ethnicity, household income, education) across year-specific variable names and codes, including the 2022 race variable (`_RACEGR4`) and the 2011-2012 race and Hispanic-origin items (`RACE2`, `HISPANC2`). It assigns each respondent to a county group from the free-text county field `CPCOUNTY` with the validated matching rule (Section 3). It derives item-level screening states and eligibility flags from the codebook definitions. It attaches the design variables (`_STSTR`, `_PSU`, `_LLCPWT`).

Eligibility: breast, women 50-74; cervical, women 21-65 without a hysterectomy; PSA, men 50-74 in the PSA waves 2012-2020; colorectal, both sexes 50-75.
""")

code("""
frame = hs.build_analysis_frame(DATA_DIR)
print("Respondents:", f"{len(frame):,}", "| columns:", frame.shape[1])
print(frame.groupby("year").size().to_string())
""")

md("""
## 2. Demographic categories

Income is collapsed to four groups from the harmonised household-income variable. Education is harmonised to four groups from `_EDUCAG`. Race and ethnicity has five groups; the Polk Black, Other, and Multiracial subgroups are small, and the estimates for them are flagged or suppressed by the reporting rules in Section 7.
""")

code("""
for a, b in [("income4", "income_label"), ("educ4", "educ_label"), ("race5", "race_label")]:
    print(frame[[a, b]].value_counts(dropna=False).sort_index().to_string())
    print()
""")

md("""
## 3. County assignment and validation

`CPCOUNTY` is a free-text field, so each entry is standardised to an Iowa county FIPS code with the matching rule in `county_crosswalk.py`. The permissive rule is primary; the conservative rule is a sensitivity analysis (Section 9). Validation compares Polk assignments with the state's own Polk raking category (`_LLCPM13`, 2013 onward). This is a conditional reference: the state built the margin from its own county code, so it is a check of internal consistency rather than verified residence.
""")

code("""
val = hs.county_validation_table(frame)
assert val["ppv"].min() >= 0.99, "Polk assignment precision fell below 0.99"
val
""")

md("""
## 4. Item coverage by survey year

Share of eligible respondents with a valid answer, by item and survey year. A dash means the item was not fielded in that year. The screening items appear only in even-numbered waves from 2012 to 2024. The cervical item changed in 2022 (Section 5).
""")

code("""
cov = mo.coverage_table(frame)
cov.round(3)
""")

code("""
path = os.path.join(OUT_DIR, "figures", "fig4_coverage.png")
fg.coverage_figure(cov, path)
show(path, width=1000)
""")

md("""
## 5. Cervical screening rule for 2022-2024

From 2022 the cervical item changed. The calculated variable `_CRVSCRN` (available in 2024) gives the official definition: Pap within 3 years, or HPV-only test within 5 years, with the item-level codes `CERVSCRN`, `CRVCLPAP`, `CRVCLHPV` and `CRVCLCNC`. The primary rule now implements that definition. `validate_cervical_2024.py` compares it with `_CRVSCRN` for women 21-65 without a hysterectomy. The check reproduces the official variable exactly; the earlier version of the rule omitted HPV-only tests within 5 years.
""")

code("""
cerv_val = vc.main(DATA_DIR, OUT_DIR)
row = cerv_val.loc[cerv_val["rule"].eq("current primary rule") & cerv_val["section"].eq("agreement")]
assert float(row["agreement_pct"].iloc[0]) == 100.0, "Primary cervical rule disagrees with _CRVSCRN"
""")

md("## 6. Study population by wave")

code("""
pop = at.sample_population(frame)
pop
""")

md("""
## 7. Weighted prevalence with 95% CIs by county group and wave

`estimate_grid()` returns, for every outcome, sex, county group and wave, the weighted prevalence, its design-based standard error and 95% CI, the unweighted percentage, the number of analysed respondents, and a reporting flag. Estimates with fewer than 30 respondents are suppressed; those with fewer than 50 respondents or a relative standard error above 30% are marked unstable.
""")

code("""
est = at.estimate_grid(frame)
print("Cells:", len(est), "| flags:", est["flag"].value_counts().to_dict())
wide = est.pivot_table(index=["outcome", "sex", "geo"], columns="year", values="weighted_pct").round(1)
wide
""")

md("""
## 8. Time series, Polk County versus nearby counties, other metros, and Iowa

Each panel shows one outcome and sex. Vertical bars are 95% confidence intervals. The cervical panel shades 2022-2024, when the item changed. The PSA item was asked only in the 2012-2020 waves.
""")

code("""
path = os.path.join(OUT_DIR, "figures", "fig1_trends.png")
fg.trend_figure(est, path)
show(path, width=1100)
""")

md("""
## 9. Polk County minus statewide, with multiplicity correction

Polk is part of Iowa, so the contrast accounts for the overlap between the two groups (`survey_estimates.contrast`). The Benjamini-Hochberg false discovery rate is applied across all Polk-minus-Iowa contrasts in the table. Filled markers in the figure mark q < 0.05. Sensitivity to the conservative county rule is shown below.
""")

code("""
gap = at.polk_vs_iowa_gap(frame)
gap["q_value"] = at.benjamini_hochberg(gap["p_value"]).to_numpy()
print("Smallest q-value across", len(gap), "contrasts:", round(float(gap["q_value"].min()), 3))
gap.round(3)
""")

code("""
path = os.path.join(OUT_DIR, "figures", "fig2_polk_gap.png")
fg.gap_figure(gap, path)
show(path, width=1000)
""")

md("""
## 10. Linear trends across waves

The slope is estimated by weighted least squares across waves, with variance from the wave-level standard errors (independent surveys). Cervical trends use the comparable 2012-2020 waves only, because of the 2022 item change.
""")

code("""
est_trend = est[(est["outcome"].ne("cervical")) | (est["year"].le(2020))]
trends = at.wave_trend(est_trend)
trends.round(3)
""")

md("""
## 11. Disparities by income, education, and race/ethnicity

Pooled-wave estimates (breast and colorectal 2012-2024, cervical 2012-2020, PSA 2012-2020) within Polk County and statewide. Each pooled estimate uses all of its waves with year-specific design variables. Filled markers are stable estimates; open markers are unstable; suppressed cells are shown only in the table, and the missing or refused category is left out of the figure.
""")

code("""
frames = []
disparity_specs = [
    (at.OUTCOME_SPECS[0], None),
    (at.OUTCOME_SPECS[1], cfg.CERV_OLD_WAVES),
    (at.OUTCOME_SPECS[2], None),
    (at.OUTCOME_SPECS[3], None),
]
for spec, yrs in disparity_specs:
    yrs = yrs or spec["waves"]
    for by, levels in [("income4", mo.INCOME_LEVELS), ("educ4", mo.EDUC_LEVELS), ("race5", mo.RACE_LEVELS)]:
        t = at.pooled_disparities(frame, spec, by, levels, years=yrs)
        t["years_pooled"] = f"{min(yrs)}-{max(yrs)}"
        frames.append(t)
dis = pd.concat(frames, ignore_index=True)
dis.loc[dis["outcome"].eq("breast") & dis["sex"].eq("Women")].round(1)
""")

code("""
titles = {
    ("breast", "Women"): ("Mammogram within 2 years, women 50-74 (pooled 2012-2024)", "fig3_disparities_breast.png"),
    ("crc", "Both sexes"): ("Colorectal up to date, both sexes 50-75 (pooled 2012-2024)", "fig3_disparities_crc.png"),
    ("psa", "Men"): ("PSA test within 2 years, men 50-74 (pooled 2012-2020)", "fig3_disparities_psa.png"),
}
for (oc, sx), (title, fname) in titles.items():
    sub = dis[dis["outcome"].eq(oc) & dis["sex"].eq(sx)]
    path = os.path.join(OUT_DIR, "figures", fname)
    fg.disparity_figure(sub, title, path, level_order=mo.LEVEL_ORDER)
    show(path, width=1000)
""")

md("""
## 12. Change in socioeconomic gaps between early and late waves

The gap between the highest and lowest groups is compared between an early pool (2012-2016) and a late pool (2018-2024; PSA 2018-2020). The early and late pools use disjoint survey years, so their estimation errors are independent and the change has variance equal to the sum of the two variances. Benjamini-Hochberg q-values are computed across all contrasts in this table.
""")

code("""
gc_rows = []
gap_change_specs = [
    (at.OUTCOME_SPECS[0], (2012, 2014, 2016), (2018, 2020, 2022, 2024)),
    (at.OUTCOME_SPECS[3], (2012, 2014, 2016), (2018, 2020, 2022, 2024)),
    (at.OUTCOME_SPECS[2], (2012, 2014, 2016), (2018, 2020)),
]
for spec, early, late in gap_change_specs:
    for geo in ["Polk County", "Iowa overall"]:
        for by, a, b, lab in [("income4", 4, 1, "$75k+ minus <$25k"), ("educ4", 4, 1, "College+ minus <High school")]:
            r = at.gap_change(frame, spec, by, a, b, early, late, geo=geo)
            gc_rows.append(dict(outcome=spec["key"], geo=geo, contrast=lab,
                                early_years=f"{min(early)}-{max(early)}", late_years=f"{min(late)}-{max(late)}", **r))
gc = pd.DataFrame(gc_rows)
gc["q_value"] = at.benjamini_hochberg(gc["p_value"]).to_numpy()
gc.round(3)
""")

md("""
## 13. Sensitivity analyses

Each analysis changes one definition and re-estimates the same outcomes:

- `conservative_county`: county assignment without fuzzy matching.
- `narrow_county_lists`: a smaller list of other-metro counties (Black Hawk, Johnson, Linn, Scott).
- `nearby_incl_marion`: the nearby group widened to include Marion County, as in the earlier pilot.
- `guideline_windows`: age windows matched to the USPSTF recommendation in force in each wave.
- `crc_strict` and `crc_upper`: colorectal with a strict 5-year endoscopy window, and with stool-DNA ever-use counted as up to date.
- `psa_recommended` and `psa_benefit_harm`: clinician recommendation and discussion of benefits and harms.
- `cervical_2012_2020`: the primary cervical series restricted to the comparable waves.
""")

code("""
sens_out = sens.run_sensitivity(frame, est)
s = sens_out["estimates"]
cmp = s[s["analysis"].isin(["conservative_county", "narrow_county_lists"])].merge(
    est[["outcome", "sex", "geo", "year", "weighted_pct"]].rename(columns={"weighted_pct": "primary_pct"}),
    on=["outcome", "sex", "geo", "year"], how="left")
cmp["diff_points"] = cmp["weighted_pct"] - cmp["primary_pct"]
summary = cmp.groupby(["analysis", "geo"])["diff_points"].agg(
    cells="count", mean_abs_diff="mean", max_abs_diff=lambda x: x.abs().max()).round(2)
summary
""")

code("""
print("Polk minus Iowa under the conservative county rule (smallest q-value:",
      round(float(sens_out["gap_conservative"]["q_value"].min()), 3), ")")
sens_out["gap_conservative"].round(3)
""")

code("""
guideline = s[s["analysis"].eq("guideline_windows")]
guideline.pivot_table(index=["outcome", "sex", "geo"], columns="year", values="weighted_pct").round(1)
""")

md("## 14. Write all tables and figures\n\nThe final section regenerates every output file used in the report from the same functions.")

code("""
results = mo.run_all(DATA_DIR, OUT_DIR, frame=frame)
for sub in ["tables", "figures"]:
    print(sub + ":", sorted(os.listdir(os.path.join(OUT_DIR, sub))))
""")

md("## 15. Checks\n\nThese assertions guard the main results. If any fails, the notebook stops and the output files are not trusted.")

code("""
# Estimates are internally consistent
assert len(est) == 160, len(est)
assert est["weighted_pct"].between(0, 100).all()
assert ((est["lcl_pct"] <= est["weighted_pct"]) & (est["weighted_pct"] <= est["ucl_pct"])).all()
assert (frame["w"] > 0).all()

# Spot check: Polk mammography 2012 (value reported in the report)
polk_breast_2012 = est.query("outcome == 'breast' and geo == 'Polk County' and year == 2012")["weighted_pct"].iloc[0]
assert abs(polk_breast_2012 - 76.5) < 0.1, polk_breast_2012

# Cervical item rule agrees with the official calculated variable
assert float(cerv_val.loc[cerv_val["rule"].eq("current primary rule"), "agreement_pct"].iloc[0]) == 100.0

print("All checks passed.")
""")

md("""
## Limitations

- Screening items are fielded only in even-numbered waves between 2012 and 2024 in these files. Trends are therefore based on seven waves for breast and colorectal, five for PSA, and five comparable waves for cervical.
- The cervical item changed in 2022. The 2022-2024 estimates are not comparable with earlier waves, and the primary cervical trend uses 2012-2020 only.
- Colorectal screening combines endoscopy and stool tests. Older waves ask about endoscopy and stool tests in different items, and the stool-DNA test is recorded without a date, so the upper-bound definition is a sensitivity analysis.
- County assignment relies on free-text county names. Assignment is validated against the state's Polk raking margin, which is a conditional reference, and about 8% of respondents are unassigned under the conservative rule.
- Race and ethnicity subgroups within Polk County are small. Several estimates are unstable or suppressed.
- The BRFSS is a telephone survey with cellular-telephone sampling; the weights adjust for this, but residual non-response bias is possible.
- Self-reported screening is subject to recall error and social desirability bias.
- The analysis is descriptive. Polk-versus-statewide differences and socioeconomic gaps are associations; no difference is statistically significant after multiplicity correction across the contrasts reported here.
""")

nb = nbf.v4.new_notebook()
nb["cells"] = cells
nb["metadata"] = {
    "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
    "language_info": {"name": "python"},
    "colab": {"provenance": []},
}
nbf.write(nb, "/home/claude/polk-brfss-test/cancer_screening/Cancer_Screening_BRFSS_Iowa_2011_2025.ipynb")
print("cells:", len(cells))
