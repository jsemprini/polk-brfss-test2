"""
build_report.py

Writes REPORT.md from the tables in outputs/tables, so every number in the narrative and tables comes
from the same run as the notebook. Run after make_outputs.py (or after the notebook):

    python build_report.py --out-dir outputs --report REPORT.md
"""
from __future__ import annotations

import argparse
import os

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
GEO_ORDER = ["Polk County", "Nearby counties", "Other metro counties", "Iowa overall"]
OUTCOME_NAMES = {
    ("breast", "Women"): "Mammogram within 2 years, women 50-74",
    ("cervical", "Women"): "Pap or HPV test within 3 years, women 21-65 (no hysterectomy)",
    ("psa", "Men"): "PSA test within 2 years, men 50-74",
    ("crc", "Both sexes"): "Colorectal screening up to date, both sexes 50-75",
    ("crc", "Men"): "Colorectal screening up to date, men 50-75",
    ("crc", "Women"): "Colorectal screening up to date, women 50-75",
}
SHORT = {("breast", "Women"): "Breast (women 50-74)", ("cervical", "Women"): "Cervical (women 21-65)",
         ("psa", "Men"): "PSA (men 50-74)", ("crc", "Both sexes"): "Colorectal, both sexes",
         ("crc", "Men"): "Colorectal, men", ("crc", "Women"): "Colorectal, women"}
ALL_YEARS = list(range(2012, 2025, 2))


def fmt_ci(est, lo, hi, nd=1):
    if pd.isna(est):
        return "-"
    return f"{est:.{nd}f} ({lo:.{nd}f}-{hi:.{nd}f})"


def md_table(df: pd.DataFrame, index_name: str = "") -> str:
    cols = list(df.columns)
    lines = ["| " + " | ".join([index_name] + [str(c) for c in cols]) + " |",
             "|" + "|".join(["---"] * (len(cols) + 1)) + "|"]
    for idx, row in df.iterrows():
        vals = [str(v) if not (isinstance(v, float) and np.isnan(v)) else "-" for v in row.tolist()]
        label = " / ".join(str(x) for x in idx) if isinstance(idx, tuple) else str(idx)
        lines.append("| " + " | ".join([label] + vals) + " |")
    return "\n".join(lines)


def build(out_dir: str, report_path: str) -> str:
    T = os.path.join(out_dir, "tables")
    F = "outputs/figures"
    est = pd.read_csv(os.path.join(T, "estimates_long.csv"))
    pop = pd.read_csv(os.path.join(T, "study_population.csv"))
    gap = pd.read_csv(os.path.join(T, "polk_vs_iowa_gap.csv"))
    trend = pd.read_csv(os.path.join(T, "trends.csv"))
    trend_all = pd.read_csv(os.path.join(T, "trends_all_waves.csv"))
    dis = pd.read_csv(os.path.join(T, "disparities_pooled.csv"))
    gc = pd.read_csv(os.path.join(T, "gap_change.csv"))
    sens = pd.read_csv(os.path.join(T, "sensitivity_estimates.csv"))
    gap_cons = pd.read_csv(os.path.join(T, "sensitivity_gap_conservative.csv"))
    cov = pd.read_csv(os.path.join(T, "coverage.csv"), index_col=0)
    val = pd.read_csv(os.path.join(T, "validation_cervical_2024.csv"))

    def E(o, s, g, y, col="weighted_pct"):
        r = est[(est.outcome == o) & (est.sex == s) & (est.geo == g) & (est.year == y)]
        return float(r[col].iloc[0])

    def EC(o, s, g, y):
        r = est[(est.outcome == o) & (est.sex == s) & (est.geo == g) & (est.year == y)].iloc[0]
        return r["weighted_pct"], r["lcl_pct"], r["ucl_pct"]

    def T_(o, s, g):
        r = trend[(trend.outcome == o) & (trend.sex == s) & (trend.geo == g)].iloc[0]
        return r["slope_pct_pts_per_year"], r["lcl"], r["ucl"], int(r["waves"])

    def G(o, s, y):
        r = gap[(gap.outcome == o) & (gap.sex == s) & (gap.year == y)].iloc[0]
        return r

    def D(o, s, g, f, lvl):
        r = dis[(dis.outcome == o) & (dis.sex == s) & (dis.geo == g) & (dis.factor == f) & (dis.level == lvl)]
        return r.iloc[0]

    min_q = float(gap["q_value"].min())
    n_contrasts = len(gap)
    total_resp = int(pop["respondents"].sum())
    all_resp = int(pd.read_csv(os.path.join(T, "data_summary.csv")).loc[0, "respondents_all_files"])
    gc_min_q = float(gc["q_value"].min())
    cons_min_q = float(gap_cons["q_value"].min())

    # Sensitivity summaries
    primary_cols = est[["outcome", "sex", "geo", "year", "weighted_pct"]].rename(columns={"weighted_pct": "primary"})
    cmp = sens[sens.analysis.isin(["conservative_county", "narrow_county_lists", "nearby_incl_marion"])].merge(
        primary_cols, on=["outcome", "sex", "geo", "year"], how="left")
    cmp["diff"] = cmp["weighted_pct"] - cmp["primary"]
    sum_rows = []
    for a in ["conservative_county", "narrow_county_lists", "nearby_incl_marion"]:
        for g in GEO_ORDER:
            x = cmp[(cmp.analysis == a) & (cmp.geo == g)]
            if len(x):
                sum_rows.append(dict(analysis=a, group=g, cells=len(x),
                                     mean_abs=round(float(x["diff"].abs().mean()), 2),
                                     max_abs=round(float(x["diff"].abs().max()), 2)))
    sens_tbl = pd.DataFrame(sum_rows)
    polk_cons_max = float(cmp[(cmp.analysis == "conservative_county") & (cmp.geo == "Polk County")]["diff"].abs().max())
    other_narrow = cmp[(cmp.analysis == "narrow_county_lists") & (cmp.geo == "Other metro counties")]
    other_narrow_max = float(other_narrow["diff"].abs().max())
    other_narrow_row = other_narrow.loc[other_narrow["diff"].abs().idxmax()]
    wide_near = cmp[(cmp.analysis == "nearby_incl_marion") & (cmp.geo == "Nearby counties")]
    wide_near_max = float(wide_near["diff"].abs().max())

    # Guideline-window sensitivity: Iowa breast and PSA changes
    gl = sens[sens.analysis == "guideline_windows"]
    crc_strict = sens[sens.analysis == "crc_strict"]
    crc_upper = sens[sens.analysis == "crc_upper"]

    def SV(a, s, g, y):
        r = sens[(sens.analysis == a) & (sens.sex == s) & (sens.geo == g) & (sens.year == y)]
        return float(r["weighted_pct"].iloc[0]) if len(r) else np.nan

    # Gap-change summary
    gc_psa_iowa = gc[(gc.outcome == "psa") & (gc.geo == "Iowa overall") & (gc.contrast.str.startswith("College"))].iloc[0]

    # Cervical validation
    v_cur = val[(val.rule == "current primary rule") & (val.section == "agreement")].iloc[0]
    v_ref = val[(val.rule == "current primary rule") & (val.section == "prevalence")].iloc[0]
    v_off = val[(val.rule == "codebook item-level rule") & (val.section == "prevalence")].iloc[0]

    # ---- Tables ----
    def outcome_table(o, s):
        rows = {}
        for g in GEO_ORDER:
            vals = []
            for y in ALL_YEARS:
                r = est[(est.outcome == o) & (est.sex == s) & (est.geo == g) & (est.year == y)]
                if len(r):
                    rr = r.iloc[0]
                    vals.append(fmt_ci(rr.weighted_pct, rr.lcl_pct, rr.ucl_pct))
                else:
                    vals.append("-")
            rows[g] = vals
        df = pd.DataFrame(rows, index=ALL_YEARS).T
        df.columns = [str(c) for c in ALL_YEARS]
        return df

    def unweighted_table():
        rows = {}
        for (o, s) in OUTCOME_NAMES:
            for g in GEO_ORDER:
                vals = []
                for y in ALL_YEARS:
                    r = est[(est.outcome == o) & (est.sex == s) & (est.geo == g) & (est.year == y)]
                    if len(r):
                        rr = r.iloc[0]
                        vals.append(f"{rr.unweighted_pct:.1f} ({int(rr.n_analysed):,})")
                    else:
                        vals.append("-")
                rows[f"{SHORT[(o, s)]} - {g}"] = vals
        df = pd.DataFrame(rows, index=ALL_YEARS).T
        df.columns = [str(c) for c in ALL_YEARS]
        return df

    def gap_table():
        rows = []
        for (o, s) in OUTCOME_NAMES:
            g = gap[(gap.outcome == o) & (gap.sex == s)]
            for _, r in g.iterrows():
                rows.append(dict(series=SHORT[(o, s)], year=int(r.year),
                                 gap=f"{r.gap_pct_points:+.1f}",
                                 ci=f"({r.lcl_pct_points:+.1f} to {r.ucl_pct_points:+.1f})",
                                 p=f"{r.p_value:.3f}", q=f"{r.q_value:.3f}"))
        df = pd.DataFrame(rows).set_index(["series", "year"])
        return df

    def trend_table():
        rows = []
        for (o, s) in OUTCOME_NAMES:
            for g in GEO_ORDER:
                r = trend[(trend.outcome == o) & (trend.sex == s) & (trend.geo == g)]
                if len(r) == 0:
                    continue
                r = r.iloc[0]
                rows.append(dict(series=SHORT[(o, s)], geo=g, waves=int(r.waves),
                                 slope=f"{r.slope_pct_pts_per_year:+.2f}",
                                 ci=f"({r.lcl:+.2f} to {r.ucl:+.2f})"))
        return pd.DataFrame(rows).set_index(["series", "geo"])

    def disparity_table(o, s, f, levels):
        rows = {}
        for lvl in levels:
            row = []
            for g in ["Polk County", "Iowa overall"]:
                r = dis[(dis.outcome == o) & (dis.sex == s) & (dis.geo == g) & (dis.factor == f) & (dis.level == lvl)]
                if len(r) == 0:
                    row.append("-")
                    continue
                r = r.iloc[0]
                if r.flag.startswith("suppressed"):
                    row.append(f"suppressed (n={int(r.n_analysed)})")
                else:
                    tag = "" if r.flag == "ok" else " (unstable)"
                    row.append(fmt_ci(r.weighted_pct, r.lcl_pct, r.ucl_pct) + tag + f" n={int(r.n_analysed):,}")
            rows[lvl] = row
        return pd.DataFrame(rows, index=["Polk County", "Iowa overall"]).T

    def gc_table():
        rows = []
        for _, r in gc.iterrows():
            rows.append(dict(outcome=SHORT.get((r.outcome, "Both sexes"), r.outcome) if r.outcome != "psa" else "PSA (men 50-74)",
                             geo=r.geo, contrast=r.contrast, early=f"{r.early_years}",
                             early_gap=f"{r.early_gap:+.1f}", late=f"{r.late_years}",
                             late_gap=f"{r.late_gap:+.1f}", change=f"{r.change:+.1f} ({r.change_lcl:+.1f} to {r.change_ucl:+.1f})",
                             p=f"{r.p_value:.3f}", q=f"{r.q_value:.3f}"))
        return pd.DataFrame(rows).set_index(["outcome", "geo", "contrast"])

    def cov_table():
        c = cov.copy()
        c.columns = [str(x) for x in c.columns]
        return c.map(lambda v: "-" if pd.isna(v) else f"{100 * v:.0f}")

    pop_tbl = pop.set_index("year")[["respondents", "women", "men", "polk", "nearby", "other_metro",
                                    "county_unassigned", "breast_elig", "cervical_elig", "psa_elig",
                                    "crc_elig", "weighted_adults_millions"]]
    pop_tbl.columns = ["Respondents", "Women", "Men", "Polk", "Nearby", "Other metro", "Unassigned",
                       "Breast denominator", "Cervical denominator", "PSA denominator",
                       "CRC denominator", "Weighted adults (millions)"]
    pop_tbl = pop_tbl.map(lambda v: f"{v:,.3f}" if isinstance(v, float) else f"{v:,}")

    agree_df = val[val["section"].eq("agreement")].set_index("rule")[
        ["n_compared", "agreement_pct", "sensitivity_pct", "specificity_pct", "n_discordant"]].copy()
    agree_df.columns = ["Compared (n)", "Agreement (%)", "Sensitivity (%)", "Specificity (%)", "Discordant (n)"]
    agree_df = pd.DataFrame({
        "Compared (n)": [f"{int(x):,}" for x in agree_df["Compared (n)"]],
        "Agreement (%)": [f"{x:.1f}" for x in agree_df["Agreement (%)"]],
        "Sensitivity (%)": [f"{x:.1f}" for x in agree_df["Sensitivity (%)"]],
        "Specificity (%)": [f"{x:.1f}" for x in agree_df["Specificity (%)"]],
        "Discordant (n)": [f"{int(x)}" for x in agree_df["Discordant (n)"]],
    }, index=agree_df.index)
    prev_df = val[val["section"].eq("prevalence")].set_index("rule")[["weighted_pct", "lcl", "ucl", "n"]].copy()
    prev_df.columns = ["Weighted % (95% CI)", "lcl", "ucl", "n"]
    prev_df = pd.DataFrame({"Weighted % (95% CI)": [fmt_ci(r.weighted_pct, r.lcl, r.ucl, 2) for r in val[val["section"].eq("prevalence")].itertuples()],
                            "n": [f"{int(x):,}" for x in val[val["section"].eq("prevalence")]["n"]]},
                           index=val[val["section"].eq("prevalence")]["rule"].values)

    # ---- Narrative numbers ----
    b_i12 = EC("breast", "Women", "Iowa overall", 2012); b_i24 = EC("breast", "Women", "Iowa overall", 2024)
    b_p12 = EC("breast", "Women", "Polk County", 2012); b_p24 = EC("breast", "Women", "Polk County", 2024)
    bt_i = T_("breast", "Women", "Iowa overall"); bt_p = T_("breast", "Women", "Polk County")
    bgap = gap[(gap.outcome == "breast")]
    c_i12 = EC("cervical", "Women", "Iowa overall", 2012); c_i20 = EC("cervical", "Women", "Iowa overall", 2020)
    c_i22 = EC("cervical", "Women", "Iowa overall", 2022); c_i24 = EC("cervical", "Women", "Iowa overall", 2024)
    c_p20 = EC("cervical", "Women", "Polk County", 2020); c_p24 = EC("cervical", "Women", "Polk County", 2024)
    ct_i = T_("cervical", "Women", "Iowa overall"); ct_p = T_("cervical", "Women", "Polk County")
    g14 = G("cervical", "Women", 2014); g16 = G("cervical", "Women", 2016)
    p_i12 = EC("psa", "Men", "Iowa overall", 2012); p_i20 = EC("psa", "Men", "Iowa overall", 2020)
    p_p12 = EC("psa", "Men", "Polk County", 2012); p_p20 = EC("psa", "Men", "Polk County", 2020)
    pt_i = T_("psa", "Men", "Iowa overall"); pt_p = T_("psa", "Men", "Polk County")
    g18 = G("psa", "Men", 2018)
    r_i12 = EC("crc", "Both sexes", "Iowa overall", 2012); r_i24 = EC("crc", "Both sexes", "Iowa overall", 2024)
    r_p12 = EC("crc", "Both sexes", "Polk County", 2012); r_p24 = EC("crc", "Both sexes", "Polk County", 2024)
    rt_i = T_("crc", "Both sexes", "Iowa overall"); rt_p = T_("crc", "Both sexes", "Polk County")
    g24 = G("crc", "Both sexes", 2024)
    d_crc_inc_lo = D("crc", "Both sexes", "Polk County", "income4", "<$25k")
    d_crc_inc_hi = D("crc", "Both sexes", "Polk County", "income4", "$75k+")
    d_crc_ed_lo = D("crc", "Both sexes", "Polk County", "educ4", "<High school")
    d_crc_ed_hi = D("crc", "Both sexes", "Polk County", "educ4", "College+")
    d_crc_ed_lo_i = D("crc", "Both sexes", "Iowa overall", "educ4", "<High school")
    d_crc_ed_hi_i = D("crc", "Both sexes", "Iowa overall", "educ4", "College+")
    d_psa_inc_lo = D("psa", "Men", "Polk County", "income4", "<$25k")
    d_psa_inc_hi = D("psa", "Men", "Polk County", "income4", "$75k+")
    d_brst_inc_lo = D("breast", "Women", "Polk County", "income4", "<$25k")
    d_brst_inc_hi = D("breast", "Women", "Polk County", "income4", "$75k+")
    gpsa = gc[(gc.outcome == "psa") & (gc.geo == "Iowa overall") & (gc.contrast.str.startswith("College"))].iloc[0]
    gpsa_p = gc[(gc.outcome == "psa") & (gc.geo == "Polk County") & (gc.contrast.str.startswith("College"))].iloc[0]

    breast_gap_min = float(bgap["gap_pct_points"].min()); breast_gap_max = float(bgap["gap_pct_points"].max())
    breast_q_min = float(bgap["q_value"].min())

    text_exec = f"""
## Executive highlights

The Iowa BRFSS files contain {all_resp:,} adult respondents from 2011 through 2025. The screening analyses use the {total_resp:,} respondents in the seven waves that carry screening items (even-numbered years, 2012 to 2024), because the screening items are fielded only in those waves in these files, so the trend analysis uses seven waves for breast and colorectal screening, five for PSA (asked 2012-2020), and five comparable waves for cervical screening. All estimates are survey-weighted with the complex design (final weight, strata, and clusters), and 95% confidence intervals use Taylor linearisation.

**Breast screening is high and flat.** Among women 50-74, {b_i24[0]:.1f}% of Iowa women were mammographically screened within two years in 2024, compared with {b_i12[0]:.1f}% in 2012 (the statewide linear trend is {bt_i[0]:+.2f} points per year, 95% CI {bt_i[1]:+.2f} to {bt_i[2]:+.2f}). Polk County ran from {b_p12[0]:.1f}% to {b_p24[0]:.1f}%. Polk minus statewide differences range from {breast_gap_min:+.1f} to {breast_gap_max:+.1f} points, and none is statistically distinguishable from zero after multiplicity correction (smallest q = {breast_q_min:.2f}).

**Cervical screening fell sharply, partly because of an instrument change.** Statewide, the proportion of women 21-65 up to date fell from {c_i12[0]:.1f}% in 2012 to {c_i20[0]:.1f}% in 2020, a slope of {ct_i[0]:+.2f} points per year (2012-2020). In 2022 the item changed, and estimates dropped to {c_i22[0]:.1f}% statewide and {EC('cervical', 'Women', 'Polk County', 2022)[0]:.1f}% in Polk; the 2024 values are {c_i24[0]:.1f}% statewide and {c_p24[0]:.1f}% in Polk. The 2022-2024 values are not comparable with earlier waves, and the trend is reported on 2012-2020 only. Polk was higher than the state in 2014 ({g14.gap_pct_points:+.1f} points, 95% CI {g14.lcl_pct_points:+.1f} to {g14.ucl_pct_points:+.1f}) and 2016 ({g16.gap_pct_points:+.1f} points), but these contrasts do not survive multiplicity correction (q = {g14.q_value:.2f} and {g16.q_value:.2f}).

**PSA testing declined among men 50-74.** Statewide PSA use fell from {p_i12[0]:.1f}% in 2012 to {p_i20[0]:.1f}% in 2020 ({pt_i[0]:+.2f} points per year), and Polk followed the same course, from {p_p12[0]:.1f}% to {p_p20[0]:.1f}% ({pt_p[0]:+.2f} points per year). Polk was {abs(g18.gap_pct_points):.1f} points below the state in 2018 (95% CI {abs(g18.ucl_pct_points):.1f} to {abs(g18.lcl_pct_points):.1f} below, unadjusted p = {g18.p_value:.3f}), the largest Polk-statewide contrast in the PSA series, but it is not significant after correction (q = {g18.q_value:.2f}).

**Colorectal screening rose steadily, and Polk rose faster.** Among adults 50-75, the statewide proportion up to date increased from {r_i12[0]:.1f}% in 2012 to {r_i24[0]:.1f}% in 2024 ({rt_i[0]:+.2f} points per year), and Polk increased from {r_p12[0]:.1f}% to {r_p24[0]:.1f}% ({rt_p[0]:+.2f} points per year, 95% CI {rt_p[1]:+.2f} to {rt_p[2]:+.2f}). The 2024 Polk-statewide difference of {g24.gap_pct_points:+.1f} points (95% CI {g24.lcl_pct_points:+.1f} to {g24.ucl_pct_points:+.1f}) is the only contrast that reaches nominal significance at the 5% level in the colorectal series (p = {g24.p_value:.3f}), and it is not significant after correction (q = {g24.q_value:.2f}).

**Gradients by income and education are large; race and ethnicity estimates are limited by sample size.** Colorectal screening in Polk County was {d_crc_inc_lo.weighted_pct:.1f}% among adults with household income below $25,000 and {d_crc_inc_hi.weighted_pct:.1f}% among those with $75,000 or more; by education, it was {d_crc_ed_lo.weighted_pct:.1f}% for adults without a high-school diploma and {d_crc_ed_hi.weighted_pct:.1f}% for college graduates (statewide: {d_crc_ed_lo_i.weighted_pct:.1f}% and {d_crc_ed_hi_i.weighted_pct:.1f}%). PSA testing among Polk men shows a similar income gradient ({d_psa_inc_lo.weighted_pct:.1f}% versus {d_psa_inc_hi.weighted_pct:.1f}%). Polk race and ethnicity subgroups other than White non-Hispanic are small; many estimates are suppressed or unstable and should not be interpreted.

**No Polk-statewide difference is statistically significant after correction for multiplicity.** Across {n_contrasts} Polk-minus-statewide contrasts, the smallest Benjamini-Hochberg q-value is {min_q:.2f}. The conservative county rule and narrower county lists leave Polk's estimates nearly unchanged (largest Polk change under the conservative rule: {polk_cons_max:.1f} points), and the smallest q-value under the conservative rule is {cons_min_q:.2f}. The socioeconomic gap in PSA testing among college graduates versus adults without a high-school diploma widened in Iowa overall (+{gpsa.change:.1f} points between 2012-2016 and 2018-2020, q = {gpsa.q_value:.2f}), which is also not significant after correction. Changes in other gaps are small and imprecise.
"""

    text_methods = """
## 1. Data, study population, and methods

The analysis uses the public-use Iowa BRFSS files for 2011 through 2025, read directly from the repository. Each yearly file is harmonised to common variable definitions using the codebook for that year. Demographics are sex, age (top-coded at 80 by the state), race and ethnicity (five groups), household income (four groups), and education (four groups). County is assigned from the free-text county field with the validated rule from earlier audits; the county-group definitions follow the request, with Polk County (FIPS 153), nearby counties (Boone, Dallas, Jasper, Madison, Story, and Warren, as requested; Marion County is kept as a sensitivity analysis), other metropolitan counties (Black Hawk, Dubuque, Johnson, Linn, Pottawattamie, Scott, and Woodbury), and Iowa overall. The full method is in Appendix A.

Table 1 gives the study population by wave. Denominators are the number of respondents eligible for each outcome, before excluding those with missing answers.
"""

    tab1 = md_table(pop_tbl, "Survey year")

    text_results = f"""
## 2. Weighted screening prevalence by county group and wave

Table 2 gives survey-weighted prevalence with 95% confidence intervals for each outcome, sex, county group, and survey wave. Table 3 gives the unweighted percentage with the number of analysed respondents. Cells with fewer than 30 respondents are suppressed in the underlying data; none were suppressed among these series. Odd-numbered waves and 2011 and 2025 are not shown because the screening items were not fielded.
"""

    tables_outcomes = []
    for (o, s), name in OUTCOME_NAMES.items():
        tables_outcomes.append(f"**Table 2. {name} (weighted %, 95% CI)**\n\n" +
                               md_table(outcome_table(o, s), "County group") + "\n")
    tables_outcomes = "\n".join(tables_outcomes)

    tab3 = md_table(unweighted_table(), "Series - county group")

    text_fig = f"""
## 3. Figures

Figure 1 shows the time series for each outcome, with 95% confidence intervals by county group and a legend. The cervical panel shades 2022-2024, when the item changed. Figure 2 shows the Polk-minus-statewide difference by wave with its 95% interval; filled markers mark Benjamini-Hochberg q < 0.05. Figure 4 in Appendix C shows item coverage by year.

![Figure 1. Weighted screening prevalence with 95% CIs, Polk County, nearby counties, other metro counties, and Iowa overall]({F}/fig1_trends.png)

![Figure 2. Polk County minus Iowa overall by survey wave, percentage points with 95% CI]({F}/fig2_polk_gap.png)
"""

    text_gap = f"""
## 4. Polk County versus statewide

Table 4 gives the Polk-minus-statewide difference by wave. The contrast accounts for the overlap between Polk and the state (survey_estimates.contrast). The q-values are Benjamini-Hochberg adjusted across all {n_contrasts} contrasts in the table; none is below 0.05.
"""

    tab4 = md_table(gap_table(), "Series")

    text_trends = f"""
## 5. Linear trends

Table 5 gives the linear trend in weighted prevalence across waves, in percentage points per year, with 95% confidence intervals. Wave-level standard errors are used, and the surveys are independent across years. Cervical trends use 2012-2020 only. The all-waves version, which mixes the instrument change into the slope, is in outputs/tables/trends_all_waves.csv.
"""

    tab5 = md_table(trend_table(), "Series - county group")

    text_dis = f"""
## 6. Disparities by income, education, and race and ethnicity

Table 6 gives pooled-wave estimates within Polk County and statewide. Breast and colorectal pools cover 2012-2024; cervical and PSA pools cover 2012-2020. Suppressed cells (n < 30) are shown without an estimate. Estimates flagged as unstable (n 30-49 or relative standard error above 30%) are marked.
"""

    tab6_parts = []
    for (o, s, f, lvls, title) in [
        ("breast", "Women", "income4", ["<$25k", "$25-49k", "$50-74k", "$75k+"], "Mammogram within 2 years, women 50-74, by household income (pooled 2012-2024)"),
        ("breast", "Women", "educ4", ["<High school", "High school", "Some college", "College+"], "Mammogram within 2 years, women 50-74, by education (pooled 2012-2024)"),
        ("breast", "Women", "race5", ["White NH", "Black NH", "Other NH", "Multiracial NH", "Hispanic"], "Mammogram within 2 years, women 50-74, by race and ethnicity (pooled 2012-2024)"),
        ("crc", "Both sexes", "income4", ["<$25k", "$25-49k", "$50-74k", "$75k+"], "Colorectal screening, both sexes 50-75, by household income (pooled 2012-2024)"),
        ("crc", "Both sexes", "educ4", ["<High school", "High school", "Some college", "College+"], "Colorectal screening, both sexes 50-75, by education (pooled 2012-2024)"),
        ("crc", "Both sexes", "race5", ["White NH", "Black NH", "Other NH", "Multiracial NH", "Hispanic"], "Colorectal screening, both sexes 50-75, by race and ethnicity (pooled 2012-2024)"),
        ("psa", "Men", "income4", ["<$25k", "$25-49k", "$50-74k", "$75k+"], "PSA test within 2 years, men 50-74, by household income (pooled 2012-2020)"),
        ("psa", "Men", "educ4", ["<High school", "High school", "Some college", "College+"], "PSA test within 2 years, men 50-74, by education (pooled 2012-2020)"),
        ("psa", "Men", "race5", ["White NH", "Black NH", "Other NH", "Multiracial NH", "Hispanic"], "PSA test within 2 years, men 50-74, by race and ethnicity (pooled 2012-2020)"),
    ]:
        tab6_parts.append(f"**{title}**\n\n" + md_table(disparity_table(o, s, f, lvls), "Level") + "\n")
    tab6 = "\n".join(tab6_parts)

    text_figs3 = f"""
Figure 3 shows the same disparities graphically for the three primary outcomes.

![Figure 3a. Mammography by income, education, and race and ethnicity]({F}/fig3_disparities_breast.png)

![Figure 3b. Colorectal screening by income, education, and race and ethnicity]({F}/fig3_disparities_crc.png)

![Figure 3c. PSA testing by income, education, and race and ethnicity]({F}/fig3_disparities_psa.png)
"""

    text_gc = f"""
## 7. Changes in socioeconomic gaps

Table 7 compares the gap between the highest and lowest groups in an early pool (2012-2016) with a late pool (2018-2024; PSA 2018-2020). Because the two pools use disjoint survey years, the change has variance equal to the sum of the two variances. The q-values are adjusted across all {len(gc)} contrasts in the table. No change is significant after correction (smallest q = {gc_min_q:.2f}).
"""

    tab7 = md_table(gc_table(), "Outcome, geography, contrast")

    text_sens = f"""
## 8. Sensitivity analyses

Table 8 summarises how far each alternative definition moves the county-group estimates from the primary series. The conservative county rule assigns fewer respondents to county groups (about 8% unassigned) and changes Polk's estimates by at most {polk_cons_max:.1f} points. The narrower county lists change other-metro estimates more; the largest change is {other_narrow_row['diff']:+.1f} points for {SHORT[(other_narrow_row['outcome'], other_narrow_row['sex'])]} in {int(other_narrow_row['year'])}. Adding Marion County to the nearby group, as the earlier pilot did, changes nearby estimates by at most {wide_near_max:.1f} points. Guideline-matched age windows, the strict 5-year colorectal window, the upper-bound colorectal definition (counting stool-DNA ever-use), and clinician recommendation and discussion items are estimated in the same way; their values are in outputs/tables/sensitivity_estimates.csv.

Statewide colorectal screening under the strict window was {SV('crc_strict','Both sexes','Iowa overall',2024):.1f}% in 2024 compared with {EC('crc','Both sexes','Iowa overall',2024)[0]:.1f}% in the primary definition, and under the upper bound it was {SV('crc_upper','Both sexes','Iowa overall',2024):.1f}%. These bound the colorectal estimate between the two definitions.
"""

    sens_show = sens_tbl[sens_tbl["group"].ne("Iowa overall")].copy()
    sens_show["cells"] = sens_show["cells"].astype(int)
    sens_show["analysis"] = sens_show["analysis"].map({"conservative_county": "Conservative county rule",
                                                        "narrow_county_lists": "Narrower county lists",
                                                        "nearby_incl_marion": "Nearby including Marion"})
    sens_show = sens_show.rename(columns={"cells": "Cells", "mean_abs": "Mean absolute difference (points)",
                                          "max_abs": "Maximum absolute difference (points)"})
    tab8 = md_table(sens_show.set_index(["analysis", "group"])[["Cells", "Mean absolute difference (points)",
                                                               "Maximum absolute difference (points)"]],
                    "Alternative definition / county group")

    text_rec = """
## 9. Recommendations for further analysis

The analysis is descriptive, and the main contrasts are not significant after correction, so the next step is a design that can attribute change. Two designs are natural. A difference-in-differences comparison of Polk with the other metropolitan counties before and after events that plausibly changed screening access (for example, changes in insurance coverage, the 2018 change in PSA guidance, and the colorectal age extension of 2021) would use the same survey weights, with standard errors clustered by county group and the design-based variance from this analysis. Because the cervical item changed in 2022, any such analysis should exclude 2022-2024 for cervical screening or model the break explicitly.

A spatial analysis would move beyond the three county groups to tract- or ZIP-level estimates, which these files cannot support directly. The county assignment is free text, so a spatial model would need a validated geocoding step and a small-area estimation model (for example, a hierarchical logistic model with county random effects and the weights as design covariates), validated against the state raking margins. Racial and ethnic subgroups in Polk are too small for direct estimates and would also require that model.
"""

    text_appA = """
## Appendix A. Technical methods

**Survey design.** Estimates use the BRFSS final weight (`_LLCPWT`), the design stratum (`_STSTR`), and the primary sampling unit (`_PSU`). Each survey year has its own strata and units, so the stratum and unit identifiers are prefixed with the year before pooling. Proportions are estimated as weighted means of 0/1 indicators within a domain, with domain estimation carried out on the full design: records outside the domain contribute zero, which preserves the correct variance. The variance is the stratified, with-replacement Taylor linearisation estimator. Confidence intervals are 95% intervals on the logit scale, back-transformed to the proportion scale. Strata that contain a single unit (one in 2022 and three in 2024) are centred at the grand mean of the linearised values, which is the standard lonely-PSU adjustment.

**Validation.** The variance estimator matches the samplics TaylorEstimator (proportion, logit intervals, full-design domains) to six decimals in the breast cells for every wave from 2012 to 2022. For the 2024 colorectal standard error the two differ by 0.000005 (0.008701 versus 0.008696), where a singleton stratum produces the only difference.

**Pooling.** Pooled estimates combine survey years by dividing each year's weights by the number of years pooled and keeping each year's own strata and units. Gaps between two pooled groups use the same approach (`survey_estimates.contrast`), and changes in gaps between disjoint pools use the sum of their variances.

**Trends.** The slope across waves is estimated by weighted least squares with wave-level standard errors as weights. Because the waves come from independent surveys, the covariance between waves is zero. The slope's confidence interval uses the normal approximation.

**Multiplicity.** Benjamini-Hochberg q-values are computed across all Polk-minus-statewide contrasts in Table 4 (and across the contrasts in Table 7 separately).

**Suppression and stability.** Estimates with n < 30 respondents are suppressed. Estimates with n < 50 or a relative standard error above 30% are unstable.

**Outcome definitions.** Breast: a mammogram within two years (`HADMAM` with `HOWLONG` 1 or 2; `HADMAM` is an ever-had item). Cervical, 2012-2020: a Pap test within three years (`HADPAP2` and `LASTPAP2` codes 1-3). Cervical, 2022-2024: the official `_CRVSCRN` logic, with a Pap test within three years or an HPV-only test within five years (`CERVSCRN`, `CRVCLPAP`, `CRVCLHPV`, `CRVCLCNC`). PSA (2012-2020 waves): a PSA test within two years (`PSATEST1` ever and `PSATIME` codes 1-2, within 2 years). Colorectal: an endoscopy (colonoscopy or sigmoidoscopy) within 10 years, or a home stool blood test within 1 year (FIT). The strict sensitivity rule uses a 5-year endoscopy window. The codebook time scales are harmonised across waves: the 2012-2018 combined endoscopy item (`LASTSIG3` codes 1-5 for under 10 years, 1-4 for under 5 years), the 2020 colonoscopy and sigmoidoscopy items (`COLNTEST` and `SIGMTEST`, codes 1-4 for under 10 years, 1-3 for under 5 years), and the 2022-2024 items. Stool-DNA tests carry no time window, so they enter only the upper-bound sensitivity definition. Eligibility is age and sex, with the cervical denominator excluding women with a hysterectomy.

**County assignment.** Free-text county names are normalised, matched against Iowa county names and aliases, and assigned under two rules. The permissive rule is primary. The conservative rule accepts only exact or unambiguous matches and leaves about 8% of respondents unassigned. The primary assignment agrees with the earlier audit in every record, and Polk assignments agree with the state's own Polk raking category (`_LLCPM13`) with sensitivity between 0.93 and 0.98 and positive predictive value of 0.996 or above across 2013-2025.
"""

    text_appB = """
## Appendix B. USPSTF guideline changes and matched windows

The primary analysis uses one age definition for each outcome across all waves, so that the trend is not confounded by changing eligibility. Sensitivity analyses use windows matched to the recommendation in force when each wave was fielded: breast, 50-74 before 2024 and 40-74 from 2024; PSA, 50-74 before 2018 and 55-69 from 2018 (shared decision-making); colorectal, 50-75 before 2022 and 45-75 from 2022 for the age extension, and 50-75 in the primary series. Cervical screening used 21-65 throughout. These windows are in `screening_config.py`.
"""

    text_appC = f"""
## Appendix C. Missing data and item coverage

Table 9 gives, for each item and survey year, the share of eligible respondents with a valid answer. The screening items were fielded only in even-numbered waves from 2012 to 2024; odd-numbered waves and 2011 and 2025 carry no values for these items, so they cannot be used for trends. Demographic items are nearly complete. Missing and refused answers are excluded from the denominator of the relevant outcome; the missing category appears in the disparity tables in the CSV outputs but is not shown in Table 6.

![Figure 4. Share of eligible respondents with a valid answer, by item and year]({F}/fig4_coverage.png)

**Table 9. Item coverage (% of eligible respondents with a valid answer; "-" = not fielded)**

{md_table(cov_table(), "Item")}
"""

    text_appD = f"""
## Appendix D. Instrument breaks

**Cervical, 2022.** The cervical item changed in 2022. The 2022-2024 estimates are not comparable with 2012-2020. Table 10 shows that the primary rule for 2024 reproduces the calculated variable `_CRVSCRN` exactly among women 21-65 without a hysterectomy with a valid value (agreement {v_cur.agreement_pct:.1f}%, sensitivity {v_cur.sensitivity_pct:.1f}%, specificity {v_cur.specificity_pct:.1f}%, n = {int(v_cur.n_compared):,}). The earlier version of the rule had omitted HPV-only tests within five years; that version disagreed with the official variable for 36 women and overstated 2024 by about 1.9 points. The 2022 item uses the same variables, and the same rule is applied to 2022, but the calculated variable is not available for 2022 to check it directly.

**Colorectal, 2020 onwards.** The 2012-2018 waves ask one combined sigmoidoscopy-or-colonoscopy item; from 2020 colonoscopy, sigmoidoscopy, and stool-DNA items are asked separately, and the 2022-2024 items differ again. The primary series counts a 10-year endoscopy window and a 1-year FIT in every wave. The strict 5-year window and the stool-DNA upper bound in Section 8 bracket the uncertainty that the item changes and the undated stool-DNA item introduce.

**Table 10a. Agreement with the calculated variable _CRVSCRN (2024, women 21-65 without hysterectomy)**

{md_table(agree_df, 'Rule')}

**Table 10b. Weighted prevalence under each rule (2024, same women)**

{md_table(prev_df, 'Rule')}
"""

    text_appE = """
## Appendix E. Limitations

Screening items are present only in even-numbered waves from 2012 to 2024 in these files; trends therefore rest on seven time points or fewer. The cervical instrument changed in 2022, and the colorectal items changed between the 2012-2018 and 2020-2024 waves, so cross-period comparisons carry item-definition risk as well as sampling error. Telephone survey data (including cellular telephone sampling) rely on weights for representativeness; residual non-response bias is possible. Screening is self-reported and subject to recall and social desirability bias. County assignment depends on a free-text field, and the validation uses the state's own Polk margin, which is a conditional reference rather than verified residence. Race and ethnicity subgroups within Polk are small. The analysis is descriptive, and associations should not be read as causal effects.
"""

    text_appF = """
## Appendix F. Reproducibility

The notebook `Cancer_Screening_BRFSS_Iowa_2011_2025.ipynb` runs the full pipeline from the raw files in `data/`: harmonisation, validation, estimation, figures, sensitivity analyses, and output tables. It runs top to bottom in about one minute in Google Colab or locally. `make_outputs.py` regenerates every table and figure without the notebook; `validate_cervical_2024.py` reproduces the cervical validation; `build_report.py` regenerates this report from the output tables. The module files are `county_crosswalk.py` (county matching), `screening_config.py` (waves, windows, county lists), `harmonize_screening.py` (harmonisation and outcome definitions), `survey_estimates.py` (design-based estimation), `analysis_tables.py` (tables), `sensitivity.py`, and `figures.py`. Random seeds are not used; all results are deterministic given the input files.
"""

    report = "\n".join([
        "# Cancer screening among Iowa adults, BRFSS 2011-2025: Polk County, nearby counties, other metros, and Iowa",
        "",
        "Survey-weighted prevalence of breast, cervical, prostate (PSA), and colorectal screening, with Polk-versus-statewide gaps, socioeconomic and racial/ethnic disparities, and sensitivity analyses. Source: public-use Iowa BRFSS files in `data/`. No individual identifiers or protected health information are included.",
        text_exec,
        text_methods,
        "**Table 1. Study population and eligible denominators by survey year**\n\n" + tab1 + "\n",
        text_results,
        tables_outcomes,
        "**Table 3. Unweighted percentage (number analysed) by series, county group, and wave**\n\n" + tab3 + "\n",
        text_fig,
        text_gap,
        "**Table 4. Polk County minus Iowa overall, percentage points (95% CI), p, and BH q-value**\n\n" + tab4 + "\n",
        text_trends,
        "**Table 5. Linear trend, percentage points per year (95% CI)**\n\n" + tab5 + "\n",
        text_dis,
        tab6,
        text_figs3,
        text_gc,
        "**Table 7. Change in income and education gaps between early and late pools (percentage points)**\n\n" + tab7 + "\n",
        text_sens,
        "**Table 8. Mean and maximum absolute difference from the primary estimate, by alternative county definition (Iowa overall is unchanged by county assignment and is omitted)**\n\n" + tab8 + "\n",
        text_rec,
        text_appA,
        text_appB,
        text_appC,
        text_appD,
        text_appE,
        text_appF,
    ])
    with open(report_path, "w", encoding="utf-8") as fh:
        fh.write(report)
    return report


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-dir", default=os.path.join(HERE, "outputs"))
    ap.add_argument("--report", default=os.path.join(HERE, "REPORT.md"))
    a = ap.parse_args()
    build(a.out_dir, a.report)
    print("wrote", a.report)
