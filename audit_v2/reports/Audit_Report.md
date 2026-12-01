# Audit of Iowa BRFSS cancer screening

December 1, 2026. Independent replication and correction of test_v1.

## Audit judgment

The numerical results are reproducible, but several screening definitions and interpretations require correction. All 160 original annual prevalence estimates and all 11 main CSV tables reproduce exactly, byte for byte, when the delivered code is rerun on the pinned source data. Exact reproduction confirms what the program did; it does not establish that its outcomes measure guideline adherence.

The principal descriptive patterns survive: mammography is broadly stable, recent PSA use is lower by 2020, common colorectal screening tests increase over time, and income and education gradients are substantial. No primary annual Polk-versus-Iowa contrast survives Benjamini-Hochberg correction after correction of the definitions (minimum q = 0.279, 40 comparisons). This does not show geographic equivalence or absence of unmet need.

## Quantified effect of corrections

The table compares the delivered v1 estimates with corrected common measures. Percentages are weighted. Cervical comparisons additionally change eligibility to a reported no-hysterectomy answer; the 2024 corrected column measures Pap, rather than the original mixed Pap/HPV algorithm.

| Measure | Year | Geography | v1 % | Corrected % | Change, points |
| --- | --- | --- | --- | --- | --- |
| Mammogram within 2 years | 2024 | Polk County | 83.27 | 83.27 | +0.00 |
| Mammogram within 2 years | 2024 | Iowa overall | 79.94 | 79.94 | +0.00 |
| Pap within 3 years | 2020 | Polk County | 75.80 | 74.77 | -1.03 |
| Pap within 3 years | 2020 | Iowa overall | 77.35 | 76.83 | -0.52 |
| Pap within 3 years | 2024 | Polk County | 63.83 | 62.08 | -1.75 |
| Pap within 3 years | 2024 | Iowa overall | 64.05 | 63.62 | -0.44 |
| PSA use within 2 years | 2020 | Polk County | 35.70 | 35.70 | +0.00 |
| PSA use within 2 years | 2020 | Iowa overall | 36.33 | 36.33 | +0.00 |
| CRC common tests | 2024 | Polk County | 79.49 | 79.51 | +0.02 |
| CRC common tests | 2024 | Iowa overall | 75.14 | 74.93 | -0.22 |

For all measured recommended CRC modalities in 2024, the corrected estimates are 81.1% for Polk and 77.0% statewide. These expand the measured test set and must not be substituted into the historical common-test trend without acknowledging the change. The original statement that stool-DNA test dates are unavailable is false for 2020, 2022, and 2024.

## Findings and actions

| Priority | Finding | Evidence and implication | Correction |
| --- | --- | --- | --- |
| Major | CRC modalities were omitted | HADSGCO1 identifies the last exam type in 2012-2018; SDNATEST/SDNATES1 date stool-DNA use from 2020. CT colonography dates are also available. | Use colonoscopy 10y and sigmoidoscopy 5y; add dated stool DNA 3y and CT 5y in a separate expanded measure. |
| Major | Cervical metric is mislabeled | 2012-2020 code measures Pap only. The recent rule is not the complete age-specific Pap-or-HPV pathway; matching _CRVSCRN validates coding of that variable, not guideline adherence. | Report Pap separately; add Pap 3y or HPV 5y for ages 30-65, using a three-valued OR and the post-2022 instrument break. |
| Major | Unknown hysterectomy treated as intact cervix | The original uses HADHYST2 != 1, admitting missing, refused, and unknown responses. | Require HADHYST2 = 2; document that this is still a proxy for retained cervix and average-risk eligibility. |
| Major | PSA use framed as compliance | Ages 50-74 and a 2y test window are descriptive choices. USPSTF 2012 discouraged routine screening; 2018 supports individual decisions at ages 55-69. | Describe utilization and decision discussions separately; do not treat higher use as intrinsically better care. |
| Moderate | Trend estimator described incorrectly | The code estimates ordinary least squares across wave prevalences; it does not use inverse-variance weighted least squares. | Retain OLS, label it correctly, propagate wave design variances, and formally test differences in slopes. |
| Moderate | Faster Polk growth asserted without testing the difference | Separate positive slopes do not establish that Polk improved faster than Iowa. | The corrected CRC slope difference is +0.34 (-0.11 to +0.79) points/year; its interval includes zero. |
| Moderate | Strict CRC sensitivity changes missingness | The strict rule fails to classify time codes outside its shorter positive window as negative, while retaining only the longest-time code as negative. | Do not interpret the old strict estimate as a clean lower bound. Correct known negative states and use explicit missing-data bounds. |
| Moderate | County coverage shown as 100% | Coverage takes notna() of a Boolean assignment flag, so both assigned and unassigned records are called nonmissing. | Report assigned proportions and weighted missingness directly. Preserve unassigned respondents in Iowa overall. |
| Moderate | Small cells and scope of disparity analysis | The original CSV retains point estimates below its stated suppression threshold; disparities are pooled for Polk and Iowa, and race gaps are not formally tested. | Blank suppressed numeric results, add all geographic groups, annual and CRC sex-specific subgroup tables, and prespecified income/education contrasts. |
| Moderate | Causal follow-up recommendations overreach | No adjusted geographic significance is not evidence that a causal design is ready. Clustering on four geographic groups cannot provide reliable general inference. | Require a defined exposure, credible comparison, pretrend checks, county-level assignment, and inference appropriate to few treated units. |
| Workflow | Original Colab path is unavailable on the source main branch | The original notebook clones the data repository but expects cancer_screening helpers on that branch; the delivered helpers are inside the target test_v1 ZIP. | Deliver a self-contained notebook with embedded helpers, pinned data URLs, checksums, exact v1 rerun, and corrected outputs. |

## What was confirmed

The data contain 124,819 adults across 2011-2025. The seven screening waves contain 59,027 respondents. The selected screening items are blank in the other years; the absence is verified from the supplied files, not inferred from a national questionnaire. PSA testing is available only in 2012-2020 among these waves.

The final weight, strata, and PSU variables are present and valid; every included record is Iowa. The original survey ratio estimates preserve the full annual design, zero scores outside the domain, and covariance between Polk and statewide estimates. Pooling nests strata and PSUs within year. Missing outcomes are not universally recoded as no. Income and education recodes, sex variable transitions, and the earlier race/ethnicity mapping are consistent with the inspected state codebooks and observed codes.

The original mammography and PSA primary estimates are unchanged. The broad recommendation to interpret the 2022 cervical break cautiously is appropriate. Small subgroup counts and self-report error remain substantive limitations.

## Independent estimation and reference checks

The audit implements a separate vectorized Taylor estimator and checks it against a slow PSU-by-stratum calculation for every primary annual outcome/geography cell. Maximum absolute variance discrepancy is 8.7e-19. Statsmodels DescrStatsW separately verifies weighted point estimates; its simple-sample variance is not used for survey inference. Synthetic checks cover date boundaries and missing-value OR logic. Aggregated record-level checks confirm that 5-10-year-old colonoscopies qualify whereas sigmoidoscopies do not unless another valid pathway qualifies; stool-DNA dates are nonmissing in every recent wave.

Recent mammography definitions agree with available CDC calculated variables on jointly classified observations. Expanded CRC agrees with _CRCREC1 for all 4,200 jointly classified 2020 records and _CRCREC2 for all 3,895 such 2022 records. One 2024 record differs because the audit counts a reported endoscopy within 2 years despite unknown exam type: either colonoscopy or sigmoidoscopy meets the audit interval. No personal record identifiers are published. Different missing-data and age-imputation rules can change available-sample estimates even with agreement on the common sample; these comparisons do not validate the county assignment.

## Clinical and geographic limits

Cervical eligibility requires a reported no-hysterectomy answer. The survey cannot fully identify removal of the cervix, high-risk surveillance needs, or all older test histories. Recent questions ask the type and date of the most recent screening; a prior qualifying test may be unobserved. A Pap-only decline is not the same as a decline in all recommended cervical screening, because HPV-based alternatives can replace cytology.

County is reconstructed from CPCOUNTY and year-specific region consistency. This is a fallible classification, not an official county FIPS field. Validation against a modal raking category uses an internal, partly circular reference and does not independently prove residence. The primary county rule is retained to isolate outcome corrections, with a conservative rule and the user's example county lists as sensitivity analyses.

## Reproducibility record

outputs/tables/v1_replication_checks.csv records exact original-table replication; v1_vs_corrected.csv compares all 160 primary prevalence cells. Other checks cover design strata, county missingness, official-variable agreement, age standardization, and record-level recodes. The original Python modules are preserved unedited in replication_v1/ for an exact rerun. The corrected workflow is analysis.py, additional_checks.py, plots.py, build_reports.py, and the accompanying self-contained Colab notebook. provenance.json records source commit, input file sizes, SHA-256 hashes, and runtime versions.

## Sources and scope

The source data and Iowa annual codebooks are pinned to [source commit b504a897](https://github.com/jsemprini/polk-brfss-test/tree/b504a8979ef87bc128c07adb03f4cadcb2c29eea). Annual Iowa codebooks were reviewed for 2011-2025; cancer-item value labels were checked in all seven screening waves. The audited package is pinned to [test_v1 commit 77759d6](https://github.com/jsemprini/polk-brfss-test2/tree/77759d6b9fb110f7acd79a972f85a48686f37e61/test_v1).

The clinical interpretations use the [USPSTF breast recommendation (2024)](https://www.uspreventiveservicestaskforce.org/uspstf/recommendation/breast-cancer-screening), [colorectal recommendation (2021)](https://www.uspreventiveservicestaskforce.org/uspstf/recommendation/colorectal-cancer-screening), [cervical recommendation (2018)](https://www.uspreventiveservicestaskforce.org/uspstf/recommendation/cervical-cancer-screening), and [prostate recommendation (2018, describing the prior 2012 recommendation)](https://www.uspreventiveservicestaskforce.org/uspstf/recommendation/prostate-cancer-screening). These are the relevant recommendation periods for the analyzed waves, rather than a claim about future guidance.

Survey methods were checked against [CDC's 2011 weighting documentation](https://www.cdc.gov/brfss/annual_data/2011/2011_weighting.htm). Additional calculated-variable documentation is available for [2022](https://www.cdc.gov/brfss/annual_data/2022/pdf/2022-calculated-variables-version4-508.pdf) and [2024](https://www.cdc.gov/brfss/annual_data/2024/pdf/2024-calculated-variables-version4-508.pdf). Annual state codebooks, rather than similarly named variables in another year, determine the time-code mappings.

This audit verifies the supplied extracts and code; it does not independently reconstruct Iowa's sampling frame or establish error-free survey responses. The corrected report supersedes the original findings for interpretation.
