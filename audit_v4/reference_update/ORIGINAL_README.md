# Cancer screening among Iowa adults, BRFSS 2011-2025

Survey-weighted prevalence of breast, cervical, prostate (PSA), and colorectal screening for Polk County, nearby counties, other metropolitan counties, and Iowa overall, with Polk-versus-statewide gaps, socioeconomic and racial/ethnic disparities, and sensitivity analyses. All inputs are the public-use Iowa BRFSS files in `../data/`. No identifiers or protected health information are used or produced.

## Start here

- `Cancer_Screening_BRFSS_Iowa_2011_2025.ipynb`: the full analysis, with explanations and executed outputs. Open in Google Colab (*Runtime > Run all*, about one minute) or run locally from this folder.
- `REPORT.md`: the narrative report (executive highlights, full report with tables and figures, technical appendix). Generated from the output tables by `build_report.py`.
- `outputs/tables/`: every estimate as CSV (see below).
- `outputs/figures/`: every figure as PNG.

## Files

| File | Purpose |
|---|---|
| `county_crosswalk.py` | Standardises the free-text county field to Iowa FIPS codes (permissive and conservative rules). |
| `screening_config.py` | Waves, eligibility ages, USPSTF windows, county group definitions, reporting thresholds. |
| `harmonize_screening.py` | Harmonises demographics and screening items across years; derives outcomes from the codebook definitions. |
| `survey_estimates.py` | Design-based estimation: Taylor-linearised variance, logit intervals, domain estimation, contrasts, pooling, trends. |
| `analysis_tables.py` | Estimates by outcome, sex, county group, and wave; gaps; disparities; gap changes; Benjamini-Hochberg q-values. |
| `sensitivity.py` | Alternative county rules and lists, guideline-matched windows, colorectal and PSA alternative definitions. |
| `figures.py` | Figures (time series with 95% CIs, gap plot, disparity plots, coverage heatmap). |
| `validate_cervical_2024.py` | Checks the 2022-2024 cervical rule against the calculated variable `_CRVSCRN`. |
| `make_outputs.py` | Runs everything and writes all tables and figures (`python make_outputs.py --data-dir ../data --out-dir outputs`). |
| `build_report.py` | Writes `REPORT.md` from the tables. |
| `requirements.txt` | Python dependencies. |

## Output tables

- `study_population.csv`: respondents and eligible denominators by wave.
- `estimates_long.csv`: weighted and unweighted prevalence, standard error, 95% CI, relative standard error, and flag, by outcome, sex, county group, and wave.
- `polk_vs_iowa_gap.csv`: Polk minus Iowa overall by wave, with p-values and Benjamini-Hochberg q-values.
- `trends.csv`: primary linear trends (cervical restricted to 2012-2020); `trends_all_waves.csv` uses all waves.
- `disparities_pooled.csv`: pooled-wave estimates by income, education, and race and ethnicity.
- `gap_change.csv`: change in socioeconomic gaps between early and late pools.
- `sensitivity_estimates.csv` and `sensitivity_gap_conservative.csv`: sensitivity analyses.
- `coverage.csv`: share of eligible respondents with a valid answer, by item and year.
- `validation_cervical_2024.csv`: cervical rule validation against `_CRVSCRN`.
- `data_summary.csv`: respondent counts for the full files.

## Key design points

Estimates use the BRFSS complex design (`_LLCPWT` weights, `_STSTR` strata, `_PSU` clusters). Screening items are fielded only in even-numbered waves from 2012 to 2024 in these files, so odd years, 2011, and 2025 carry no screening estimates. The cervical item changed in 2022; the primary cervical trend uses 2012-2020. Estimates with fewer than 30 respondents are suppressed, and those with fewer than 50 or a relative standard error above 30% are marked unstable.

## Reproducing the results

With the repository cloned, from this folder run `pip install -r requirements.txt`, then either open the notebook or run `python make_outputs.py --data-dir ../data --out-dir outputs && python build_report.py --out-dir outputs`. Results are deterministic given the input files.
