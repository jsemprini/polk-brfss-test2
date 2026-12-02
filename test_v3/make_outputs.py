"""
make_outputs.py

Runs the full analysis and writes every table and figure used in the report. The notebook calls
run_all(); it can also be run from the command line:

    python make_outputs.py --data-dir ../data --out-dir outputs [--frame-cache /path/frame.pkl]

Outputs (relative to --out-dir):
    tables/study_population.csv     respondents and denominators by wave
    tables/estimates_long.csv       weighted and unweighted prevalence, 95% CI, by outcome x sex x geography x wave
    tables/polk_vs_iowa_gap.csv     Polk minus Iowa differences by wave, with BH q-values
    tables/trends.csv               primary linear trends (cervical restricted to 2012-2020)
    tables/trends_all_waves.csv     linear trends using all waves (cervical includes 2022-2024)
    tables/disparities_pooled.csv   pooled-wave estimates by income, education, and race/ethnicity
    tables/gap_change.csv           change in income/education gaps between early and late pooled waves
    tables/coverage.csv             share of eligible respondents with a valid answer, by item and year
    figures/fig1_trends.png         time series with 95% CIs (breast, cervical, PSA, colorectal by sex)
    figures/fig2_polk_gap.png       Polk minus Iowa by wave with BH-adjusted significance
    figures/fig3_disparities_*.png  pooled disparity dot plots
    figures/fig4_coverage.png       item coverage heatmap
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
import analysis_tables as at
import figures as fg
import harmonize_screening as hs
import sensitivity


INCOME_LEVELS = {1: "<$25k", 2: "$25-49k", 3: "$50-74k", 4: "$75k+"}
EDUC_LEVELS = {1: "<High school", 2: "High school", 3: "Some college", 4: "College+"}
RACE_LEVELS = {1: "White NH", 2: "Black NH", 3: "Other NH", 4: "Multiracial NH", 5: "Hispanic"}

LEVEL_ORDER = {"income4": list(INCOME_LEVELS.values()), "educ4": list(EDUC_LEVELS.values()),
               "race5": list(RACE_LEVELS.values())}

# Natural sex stratum for each outcome (used when pooling disparities and labelling figures)
NATURAL_SEX = {"breast": "Women", "cervical": "Women", "psa": "Men", "crc": "Both sexes"}


def load_frame(data_dir: str, frame_cache: str | None = None) -> pd.DataFrame:
    """Build the analysis frame from the raw survey files, or read a cached copy if one is given."""
    if frame_cache and os.path.exists(frame_cache):
        return pd.read_pickle(frame_cache)
    return hs.build_analysis_frame(data_dir)


def coverage_table(d: pd.DataFrame, years=cfg.ALL_YEARS) -> pd.DataFrame:
    """Share of eligible respondents with a valid (non-missing) answer for each item, by survey year.
    NaN means the item was not fielded in that year (or the respondent group was not in the module)."""
    items = [
        ("Mammogram (women 50-74)", "breast_elig", "breast_state"),
        ("Pap/HPV (women 21-65)", "cervical_elig", "cervical_state"),
        ("PSA test (men 50-74)", "psa_elig", "psa_state"),
        ("PSA recommended (men 50-74)", "psa_elig", "psa_rec_state"),
        ("PSA benefit/harm talk (men 50-74)", "psa_elig", "psa_bh_state"),
        ("Colorectal (50-75)", "crc_elig", "crc_state"),
        ("Stool-DNA ever (50-75)", "crc_elig", "crc_dna_ever"),
        ("Household income", None, "income4"),
        ("Education", None, "educ4"),
        ("Race/ethnicity", None, "race5"),
        ("County (geo assigned)", None, "geo_assigned"),
    ]
    d = d.assign(geo_assigned=d["geo"].ne("County unassigned").astype(float))
    rows = {}
    for label, elig, col in items:
        vals = []
        for yr in years:
            dy = d[d["year"].eq(yr)]
            base = dy[dy[elig].eq(True)] if elig else dy
            if len(base) == 0 or base[col].notna().sum() == 0:
                vals.append(np.nan)
            elif col == "geo_assigned":
                vals.append(float(base[col].mean()))  # share assigned to a county (0/1 column)
            else:
                vals.append(float(base[col].notna().mean()))
        rows[label] = vals
    return pd.DataFrame(rows, index=list(years)).T


def run_all(data_dir: str, out_dir: str, frame_cache: str | None = None, verbose: bool = True,
            frame: pd.DataFrame | None = None) -> dict:
    """Compute every table and figure. Returns a dict of the main DataFrames for in-notebook display."""
    tdir = os.path.join(out_dir, "tables")
    fdir = os.path.join(out_dir, "figures")
    os.makedirs(tdir, exist_ok=True)
    os.makedirs(fdir, exist_ok=True)
    log = (lambda m: print(m, flush=True)) if verbose else (lambda m: None)

    log("Building analysis frame ...")
    d = frame if frame is not None else load_frame(data_dir, frame_cache)
    log(f"  respondents: {len(d):,}; survey years: {sorted(d['year'].unique())}")

    pd.DataFrame([dict(respondents_all_files=len(d), years_all_files=f"{int(d['year'].min())}-{int(d['year'].max())}",
                       screening_waves=f"{min(cfg.SCREENING_WAVES)}-{max(cfg.SCREENING_WAVES)} (even years)")]
                 ).to_csv(os.path.join(tdir, "data_summary.csv"), index=False)
    log("Study population ...")
    pop = at.sample_population(d)
    pop.to_csv(os.path.join(tdir, "study_population.csv"), index=False)

    log("Prevalence by county group and wave ...")
    est = at.estimate_grid(d)
    est.to_csv(os.path.join(tdir, "estimates_long.csv"), index=False)

    log("Polk minus Iowa gaps ...")
    gap = at.polk_vs_iowa_gap(d)
    gap["q_value"] = at.benjamini_hochberg(gap["p_value"]).to_numpy()
    gap.to_csv(os.path.join(tdir, "polk_vs_iowa_gap.csv"), index=False)

    log("Linear trends ...")
    trend_all = at.wave_trend(est)
    trend_all.to_csv(os.path.join(tdir, "trends_all_waves.csv"), index=False)
    # Primary trends: cervical restricted to the comparable 2012-2020 waves (2022-2024 item change)
    est_trend = est[(est["outcome"].ne("cervical")) | (est["year"].le(2020))]
    trend = at.wave_trend(est_trend)
    trend.to_csv(os.path.join(tdir, "trends.csv"), index=False)

    log("Pooled disparities ...")
    dis_specs = [
        (at.OUTCOME_SPECS[0], None),                 # breast, all even waves
        (at.OUTCOME_SPECS[1], None),                 # cervical, 2012-2020 primary series
        (at.OUTCOME_SPECS[2], None),                 # PSA, 2012-2020
        (at.OUTCOME_SPECS[3], None),                 # colorectal, all even waves
    ]
    dis_frames = []
    for spec, years in dis_specs:
        yrs = years or (cfg.CERV_OLD_WAVES if spec["key"] == "cervical" else spec["waves"])
        for by, levels in [("income4", INCOME_LEVELS), ("educ4", EDUC_LEVELS), ("race5", RACE_LEVELS)]:
            t = at.pooled_disparities(d, spec, by, levels, years=yrs)
            t["years_pooled"] = f"{min(yrs)}-{max(yrs)}"
            dis_frames.append(t)
    dis = pd.concat(dis_frames, ignore_index=True)
    dis.to_csv(os.path.join(tdir, "disparities_pooled.csv"), index=False)

    log("Change in income and education gaps (early vs late pools) ...")
    gc_rows = []
    gc_specs = [(at.OUTCOME_SPECS[0], "breast", (2012, 2014, 2016), (2018, 2020, 2022, 2024)),
                (at.OUTCOME_SPECS[3], "crc", (2012, 2014, 2016), (2018, 2020, 2022, 2024)),
                (at.OUTCOME_SPECS[2], "psa", (2012, 2014, 2016), (2018, 2020))]
    for spec, _, early, late in gc_specs:
        for geo in ["Polk County", "Iowa overall"]:
            for by, a, b, lab in [("income4", 4, 1, "$75k+ minus <$25k"), ("educ4", 4, 1, "College+ minus <High school")]:
                r = at.gap_change(d, spec, by, a, b, early, late, geo=geo)
                gc_rows.append(dict(outcome=spec["key"], geo=geo, contrast=lab,
                                    early_years=f"{min(early)}-{max(early)}", late_years=f"{min(late)}-{max(late)}",
                                    **r))
    gc = pd.DataFrame(gc_rows)
    gc["q_value"] = at.benjamini_hochberg(gc["p_value"]).to_numpy()
    gc.to_csv(os.path.join(tdir, "gap_change.csv"), index=False)

    log("Coverage ...")
    cov = coverage_table(d)
    cov.to_csv(os.path.join(tdir, "coverage.csv"))

    log("Sensitivity analyses ...")
    sens = sensitivity.run_sensitivity(d, est)
    sens["estimates"].to_csv(os.path.join(tdir, "sensitivity_estimates.csv"), index=False)
    sens["gap_conservative"].to_csv(os.path.join(tdir, "sensitivity_gap_conservative.csv"), index=False)

    log("Figures ...")
    fg.trend_figure(est, os.path.join(fdir, "fig1_trends.png"))
    fg.gap_figure(gap, os.path.join(fdir, "fig2_polk_gap.png"))
    fg.disparity_figure(dis[dis["outcome"].eq("breast")].loc[lambda t: t["sex"].eq("Women")],
                        "Mammogram within 2 years, women 50-74 (pooled 2012-2024)",
                        os.path.join(fdir, "fig3_disparities_breast.png"), level_order=LEVEL_ORDER)
    fg.disparity_figure(dis[dis["outcome"].eq("crc")].loc[lambda t: t["sex"].eq("Both sexes")],
                        "Colorectal up to date, both sexes 50-75 (pooled 2012-2024)",
                        os.path.join(fdir, "fig3_disparities_crc.png"), level_order=LEVEL_ORDER)
    fg.disparity_figure(dis[dis["outcome"].eq("psa")].loc[lambda t: t["sex"].eq("Men")],
                        "PSA test within 2 years, men 50-74 (pooled 2012-2020)",
                        os.path.join(fdir, "fig3_disparities_psa.png"), level_order=LEVEL_ORDER)
    fg.coverage_figure(cov, os.path.join(fdir, "fig4_coverage.png"))
    log("Done.")
    return dict(frame=d, population=pop, estimates=est, gap=gap, trends=trend, disparities=dis,
                gap_change=gc, coverage=cov)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--data-dir", default=os.path.join(HERE, "..", "data"))
    ap.add_argument("--out-dir", default=os.path.join(HERE, "outputs"))
    ap.add_argument("--frame-cache", default=None)
    args = ap.parse_args()
    run_all(args.data_dir, args.out_dir, args.frame_cache)
