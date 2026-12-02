# Cancer screening in Polk County and Iowa

Final corrected findings and technical appendix, audit v4. December 1, 2026.

## Executive highlights

Mammography remains broadly stable; common colorectal testing increased over the observed waves. Polk’s 2024 estimates were 83.3% for mammography at ages 50–74 and 79.5% for the historical common-test colorectal measure at ages 50–75. Their statewide counterparts were 79.9% and 74.9%.

Lower-income and less-educated groups have lower uptake of recommended breast and colorectal testing. These are useful outreach signals even though no primary annual Polk–Iowa contrast survives adjustment for multiple testing. PSA use fell, but higher PSA use is not intrinsically better care; informed decisions are the appropriate focus.

The disputed 2024 cervical figures both reproduce under different definitions. The age-specific Pap-or-HPV proxy is 72.2% in Polk and 70.2% statewide. These are not estimates of the stored _CRVSCRN variable. Pap-only uptake is 62.1% and 63.6%, respectively. Keep these measures separate and do not connect the pre-2022 and recent instruments as one trend.

## Study population and definitions

The files contain 124,819 adult respondents across 2011–2025. The seven even-year screening waves, 2012–2024, contain 59,027 respondents before outcome-specific eligibility restrictions. PSA items are available through 2020 in these extracts. Unfielded waves remain missing; nothing is interpolated.

Nearby counties are Boone, Dallas, Jasper, Madison, Story and Warren. Marion is included only in the wider-nearby sensitivity. Other metros are Black Hawk, Dubuque, Johnson, Linn, Pottawattamie, Scott and Woodbury; the narrower four-metro group is a separate sensitivity. Polk is FIPS 153. Iowa overall includes county-unassigned respondents. The reporting groups are not a partition of Iowa; residual counties are outside the three named local groups.

| Measure | Population | Rule |
| --- | --- | --- |
| Breast | Women 50–74 | Mammogram within 2 years; 40–74 sensitivity in 2024 |
| Cervical, primary | Women 21–65, HADHYST2=2 | Pap within 3 years; primary slope through 2020 |
| Cervical, expanded | Same, age-specific | Pap within 3 years OR HPV within 5 years at ages 30–65; recent pool 2022/2024 |
| PSA | Men 50–74 | Test within 2 years; utilization, not guideline compliance |
| CRC common tests | Adults 50–75, both sexes and by sex | Colonoscopy 10 years OR sigmoidoscopy 5 years OR stool blood 1 year |
| CRC expanded | Adults 50–75, from 2020 | Common tests plus dated stool DNA 3 years and CT colonography 5 years |

The recent cervical proxy reflects age-specific pathways in the [2018 USPSTF recommendation](https://www.uspreventiveservicestaskforce.org/uspstf/recommendation/cervical-cancer-screening). It is neither the stored _CRVSCRN variable nor full medical-record confirmation of average-risk screening. Unknown hysterectomy answers are excluded. PSA testing at ages 50–74 is a descriptive cohort; shared decisions, not maximizing testing, are the appropriate interpretation. Source links appear in the appendix.

## Annual weighted estimates

Values are percentages with survey-design 95% confidence intervals; n is the unweighted valid-response count. These are weighted descriptions of each domain, not automatically age-adjusted comparisons. Cervical results after 2020 use a different instrument.


### Mammogram within 2 years

| Year | Polk County | Nearby counties | Other metro counties | Iowa overall |
| --- | --- | --- | --- | --- |
| 2012 | 76.5 (69.7–82.2); n=230 | 76.9 (68.3–83.8); n=143 | 85.6 (82.0–88.6); n=516 | 79.6 (77.5–81.6); n=1930 |
| 2014 | 84.4 (77.3–89.6); n=254 | 84.2 (76.2–89.9); n=181 | 82.9 (78.9–86.3); n=593 | 80.8 (78.8–82.8); n=2228 |
| 2016 | 80.4 (72.2–86.7); n=250 | 74.0 (63.9–82.1); n=167 | 81.6 (76.6–85.7); n=429 | 77.5 (75.1–79.8); n=1925 |
| 2018 | 79.7 (73.6–84.7); n=263 | 78.8 (71.6–84.5); n=186 | 84.6 (81.0–87.6); n=513 | 80.7 (78.8–82.4); n=2195 |
| 2020 | 84.5 (77.8–89.4); n=220 | 83.9 (76.1–89.5); n=133 | 85.0 (81.7–87.7); n=636 | 80.9 (78.9–82.8); n=2278 |
| 2022 | 80.9 (72.5–87.2); n=161 | 74.2 (62.8–83.0); n=106 | 82.7 (78.6–86.1); n=636 | 79.4 (76.9–81.6); n=2009 |
| 2024 | 83.3 (76.3–88.5); n=229 | 73.3 (64.5–80.6); n=134 | 85.0 (80.8–88.4); n=565 | 79.9 (77.6–82.1); n=1829 |

### Pap within 3 years

| Year | Polk County | Nearby counties | Other metro counties | Iowa overall |
| --- | --- | --- | --- | --- |
| 2012 | 86.6 (80.9–90.8); n=255 | 92.5 (87.1–95.8); n=179 | 89.0 (85.1–91.9); n=585 | 86.9 (84.9–88.7); n=2034 |
| 2014 | 90.4 (83.9–94.4); n=259 | 85.5 (77.2–91.2); n=208 | 86.2 (81.8–89.8); n=591 | 84.4 (82.2–86.4); n=2147 |
| 2016 | 86.7 (79.8–91.5); n=240 | 79.1 (69.8–86.1); n=184 | 84.7 (80.0–88.5); n=448 | 81.5 (79.1–83.8); n=1778 |
| 2018 | 83.9 (78.8–88.0); n=311 | 78.6 (71.2–84.5); n=204 | 83.8 (79.9–87.0); n=598 | 81.0 (79.0–82.8); n=2301 |
| 2020 | 74.8 (67.3–81.0); n=226 | 77.3 (69.0–83.9); n=175 | 80.6 (77.1–83.6); n=716 | 76.8 (74.7–78.9); n=2300 |
| 2022 | 53.4 (45.6–61.1); n=196 | 48.5 (38.2–59.0); n=119 | 50.8 (45.7–55.8); n=678 | 50.3 (47.4–53.1); n=1919 |
| 2024 | 62.1 (54.4–69.2); n=337 | 62.7 (53.3–71.3); n=141 | 64.7 (59.5–69.6); n=653 | 63.6 (60.8–66.3); n=1968 |

Recent Pap measurement uses the type and timing of the most recent cervical screen. The questionnaire changed in 2022; the split is substantive, not a missing wave.

### PSA use within 2 years

| Year | Polk County | Nearby counties | Other metro counties | Iowa overall |
| --- | --- | --- | --- | --- |
| 2012 | 53.2 (44.2–62.0); n=142 | 49.2 (39.0–59.4); n=122 | 58.1 (52.2–63.8); n=353 | 53.9 (50.9–57.0); n=1308 |
| 2014 | 51.4 (42.4–60.3); n=175 | 52.1 (43.0–61.2); n=162 | 55.6 (49.7–61.3); n=398 | 52.9 (50.0–55.8); n=1591 |
| 2016 | 42.9 (34.1–52.1); n=168 | 58.4 (47.6–68.5); n=131 | 49.2 (43.2–55.3); n=354 | 47.3 (44.4–50.3); n=1497 |
| 2018 | 31.7 (25.5–38.7); n=204 | 43.5 (35.1–52.2); n=173 | 42.3 (37.1–47.6); n=410 | 39.8 (37.3–42.2); n=1846 |
| 2020 | 35.7 (27.7–44.5); n=158 | 31.0 (22.2–41.3); n=103 | 38.7 (34.2–43.5); n=526 | 36.3 (33.9–38.8); n=1899 |

### CRC common tests

| Year | Polk County | Nearby counties | Other metro counties | Iowa overall |
| --- | --- | --- | --- | --- |
| 2012 | 66.3 (60.7–71.4); n=390 | 66.1 (59.2–72.3); n=282 | 72.2 (68.7–75.5); n=905 | 66.3 (64.5–68.1); n=3387 |
| 2014 | 67.3 (61.6–72.6); n=445 | 71.2 (64.9–76.8); n=348 | 71.4 (67.8–74.7); n=1020 | 67.7 (65.9–69.5); n=3966 |
| 2016 | 73.8 (67.7–79.1); n=443 | 74.6 (67.5–80.6); n=301 | 73.5 (69.6–77.0); n=820 | 68.6 (66.7–70.5); n=3545 |
| 2018 | 70.6 (65.9–75.0); n=492 | 78.7 (73.7–82.9); n=371 | 75.8 (72.7–78.6); n=979 | 71.5 (69.9–73.0); n=4251 |
| 2020 | 73.9 (68.4–78.8); n=397 | 75.8 (69.1–81.5); n=246 | 76.4 (73.5–79.0); n=1209 | 72.2 (70.6–73.7); n=4329 |
| 2022 | 78.1 (72.3–82.9); n=317 | 74.8 (67.5–80.9); n=233 | 77.4 (74.3–80.2); n=1224 | 74.1 (72.3–75.8); n=3954 |
| 2024 | 79.5 (74.6–83.7); n=480 | 78.5 (72.1–83.7); n=247 | 79.9 (76.6–82.9); n=1050 | 74.9 (73.2–76.6); n=3617 |


## Trends and geographic comparisons

| Measure | Polk slope, points/year (95% CI) | Iowa slope, points/year (95% CI) |
| --- | --- | --- |
| Mammogram within 2 years | +0.31 (-0.29 to +0.91) | +0.03 (-0.18 to +0.23) |
| Pap within 3 years | -1.51 (-2.42 to -0.60) | -1.18 (-1.49 to -0.87) |
| PSA use within 2 years | -2.73 (-4.09 to -1.38) | -2.42 (-2.85 to -1.98) |
| CRC common tests | +1.10 (+0.61 to +1.58) | +0.75 (+0.58 to +0.92) |

Cervical slopes use 2012–2020 only; other slopes use their available primary waves. These are ordinary least-squares slopes across wave estimates, with uncertainty propagated from survey-design variances. They are not inverse-variance weighted regressions. The CRC slope difference, Polk minus Iowa, is +0.34 (-0.11 to +0.79) points/year. A faster observed increase in Polk is descriptive; its uncertainty does not establish a different underlying rate of change.

No primary annual Polk-minus-Iowa contrast survives Benjamini–Hochberg adjustment across 40 contrasts (minimum q=0.279). No income- or education-gap change survives its separate family adjustment. These results do not demonstrate equivalence or remove the case for outreach. Practical burden, unmet screening and uncertainty matter alongside hypothesis tests.

## Recent expanded measures and unweighted checks

| Measure | Year | Area | Weighted % | Unweighted % | Valid n |
| --- | --- | --- | --- | --- | --- |
| Mammogram within 2 years | 2024 | Polk County | 83.3 | 79.5 | 229 |
| Mammogram within 2 years | 2024 | Iowa overall | 79.9 | 79.8 | 1829 |
| Pap within 3 years | 2024 | Polk County | 62.1 | 63.8 | 337 |
| Pap within 3 years | 2024 | Iowa overall | 63.6 | 64.0 | 1968 |
| PSA use within 2 years | 2020 | Polk County | 35.7 | 39.2 | 158 |
| PSA use within 2 years | 2020 | Iowa overall | 36.3 | 39.3 | 1899 |
| CRC common tests | 2024 | Polk County | 79.5 | 78.8 | 480 |
| CRC common tests | 2024 | Iowa overall | 74.9 | 74.8 | 3617 |
| CRC all measured modalities | 2024 | Polk County | 81.1 | 80.6 | 479 |
| CRC all measured modalities | 2024 | Iowa overall | 77.0 | 77.0 | 3613 |
| Age-specific Pap-or-HPV proxy | 2024 | Polk County | 72.2 | 72.1 | 319 |
| Age-specific Pap-or-HPV proxy | 2024 | Iowa overall | 70.2 | 70.7 | 1877 |

The expanded 2024 CRC measure is 81.1% in Polk and 77.0% statewide; it adds stool-DNA and CT pathways available from 2020 and should not be appended to the historical common-test series without labeling the change. The 2024 mammography 40–74 sensitivity is 77.7% in Polk and 75.5% statewide. Its lower rates reflect a different age cohort, not a correction to the 50–74 estimate.

The recent age-specific cervical proxy is 72.2 (64.8–78.5)% in Polk and 70.2 (67.5–72.8)% statewide. Pap-only values remain in the annual table. The audit’s definition bridge explains why the stored _CRVSCRN estimate differs; neither percentage should be substituted for the other without its denominator and rule.

## Groups to prioritize for discussion and outreach

| Measure | Polk group | Weighted % (95% CI) | Valid n | Reliability |
| --- | --- | --- | --- | --- |
| Mammogram within 2 years | <$25k | 66.4 (58.8–73.3) | 272 | ok |
| Mammogram within 2 years | $75k+ | 89.8 (86.3–92.5) | 515 | ok |
| Mammogram within 2 years | <High school | 57.8 (39.4–74.3) | 53 | ok |
| Mammogram within 2 years | College+ | 87.6 (84.4–90.2) | 658 | ok |
| CRC common tests | <$25k | 60.0 (53.8–65.9) | 433 | ok |
| CRC common tests | $75k+ | 79.2 (76.3–81.8) | 1137 | ok |
| CRC common tests | <High school | 41.8 (31.3–53.2) | 117 | ok |
| CRC common tests | College+ | 79.1 (76.3–81.6) | 1256 | ok |
| PSA use within 2 years | <$25k | 30.3 (20.3–42.6) | 102 | ok |
| PSA use within 2 years | $75k+ | 49.3 (43.7–54.9) | 381 | ok |
| PSA use within 2 years | <High school | Suppressed | 29 | suppressed (n<30) |
| PSA use within 2 years | College+ | 55.8 (50.1–61.3) | 375 | ok |

Breast and colorectal screening are lower in the lowest-income and least-educated groups. These pooled estimates identify populations for further discussion about cost, scheduling, transportation, access and follow-up; the data do not establish which barriers explain the differences. Pools are 2012–2024 even waves for breast and CRC, and 2012–2020 even waves for PSA. They describe average uptake over those waves, not 2024 alone.

Use lower breast/CRC uptake as an outreach signal without requiring a statistically significant county contrast. Maintain follow-up after abnormal tests and explicit age eligibility. For PSA, emphasize understanding benefits and harms and informed decisions. Race/ethnicity results remain in the CSV tables with counts and suppression flags; small local samples should not be interpreted as evidence that a group has no unmet need. Separate demographic estimates are not intersectional profiles.

The 2014 Polk–Iowa PSA benefit-and-harm discussion gap is 12.85 points (95% CI 4.88 to 20.83; p=0.00159). Its q-value is 0.0079 across five waves of that measure and 0.0366 across all 23 supplementary contrasts. Both are below .05. This historical supplementary finding must not be included in a statement that no primary screening contrast survives adjustment.

## Figures

![Annual weighted trends](../outputs/figures/screening_trends.png)

Figure 1. Weighted prevalence and 95% confidence intervals. Cervical lines are split at the 2022 instrument change. CRC common tests exclude stool DNA and CT colonography. PSA is utilization.

![Expanded measures](../outputs/figures/expanded_measures.png)

Figure 2. Dated expanded CRC tests and the age-specific cervical proxy. Do not connect the two cervical instruments as one continuous series.

![Income gradients](../outputs/figures/income_disparities.png)

Figure 3. Pooled income-group estimates for Polk and Iowa. Different outcomes use their available wave pools; this is not a current-year subgroup ranking.

## Technical appendix

### Survey design and denominators

Analyses use _LLCPWT, _STSTR and _PSU. Taylor linearization aggregates scores within PSU, then computes within-stratum variance. Full annual designs are retained with zero scores outside each outcome/domain; Polk–Iowa covariance is retained because Polk is included in Iowa. Singleton strata are centered at the grand mean of PSU scores under the stated convention. Logit-transformed 95% intervals use the normal critical value. These weights do not guarantee calibration to every reconstructed county domain.

Pooled years nest strata and PSUs within year and divide weights by the number of included waves. Missing, refused and unknown responses are not automatically negative. A multi-pathway outcome is positive if any applicable pathway establishes a positive; negative requires all applicable pathways to be known negative. Thus expanded measures can have different denominators. Hysterectomy eligibility requires an explicit no response; it does not resolve all clinical exclusions.

### Coverage, county definitions and sensitivity

In 2024, 439 of 8,735 respondents have no assigned county: 5.03% unweighted and 5.78% survey-weighted. Assigned coverage is 94.97% unweighted. The 100% coverage bug is corrected. County assignment uses free text and region checks, with a conservative alternative. Do not call this error-free official residence.

The six-county nearby definition is primary. Adding Marion changes only nearby results; Polk, Iowa overall and the metro group do not change. Four-metro and conservative county scenarios are reported separately. V4 primary estimates outside Nearby reproduce v2 to numerical precision. These checks do not identify a true county for ambiguous records. Age-window and age-standardized estimates remain sensitivity analyses; the latter condition on the fixed 2012 Iowa age distribution and suppress sparse age cells.

The cervical definition bridge distinguishes the uploaded mixed rule, the stored calculated variable, Pap alone, and the age-specific proxy. The CRC bridge isolates the overly long sigmoidoscopy interval and the added classification of unknown exam type using reported timing. All CRC variants keep unassigned respondents in the statewide primary denominator.

### Multiplicity and reliability

Primary annual geographic contrasts form one 40-test family, including CRC both sexes and sex-specific contrasts. Supplementary contrasts form a separate 23-test family: expanded CRC, age-specific cervical proxy, PSA recommendation, and PSA benefit/harm discussions. The five PSA discussion waves are shown as a narrower sensitivity family, not selected to overturn a result. Disparity contrasts, gap changes and slopes each retain their explicitly separate families in the delivered tables.

Numeric screening estimates are blanked below 30 valid responses. Cells below 50 or with relative standard error above 30% are flagged unstable. Boundary estimates are also flagged. Counts and flags are retained. Suppression is not a zero estimate. Large intervals and sparse race/ethnicity cells constrain interpretation. A nonsignificant contrast does not prove equality; an isolated small p-value is not an outreach criterion.

### Reproducibility and verification

The self-contained notebook embeds helper code, the reference update modules and the v2 reference table. It downloads pinned public files, checks their SHA-256 hashes, generates all corrected tables, runs audit_checks.py, and rebuilds Markdown/DOCX reports. PDF regeneration requires a renderer. Every notebook code cell was executed sequentially in one shared Python process and checked for errors. Jupyter startup was blocked by local TCP/IPC socket restrictions; Colab and a native Jupyter kernel were not tested here. The notebook records this execution method explicitly.

Independent grouped-score checks cover 160 primary annual cells; maximum absolute standard-error discrepancy is 6.9e-18 on the proportion scale. Literal CDC _CRVSCRN logic matches all 1,954 jointly classified strict-eligibility records. The uploaded 11 main tables reproduce numerically, but the clinical corrections described above remain necessary. The final numerical-claim checks are recorded in delivery_validation.json; they verify selected report claims and core invariants rather than every possible analytical decision.

### Limits and continued monitoring

Self-report, nonresponse, ambiguous county text, changing test availability, incomplete screening histories and clinical eligibility proxies all remain. The pre-2022 Pap series does not measure all guideline-compatible cervical options. Recent Pap/HPV questions concern the most recent screen; older qualifying histories may be unobserved. Guideline changes and expanded age windows alter the population at risk and the meaning of a trend.

For continued monitoring, retain stable age-specific measures alongside expanded cohorts, separate questionnaire instruments, report response coverage, and improve sampling or pool a limited number of comparable waves for sparse groups. Focus local discussion on reaching underserved populations and supporting informed decisions and follow-up. These descriptive data do not establish causes of disparities.

### Sources

Raw files: [Iowa BRFSS source snapshot b504a897](https://github.com/jsemprini/polk-brfss-test/tree/b504a8979ef87bc128c07adb03f4cadcb2c29eea/data). Audit v2: [reviewed audit-v2 snapshot 520411bb](https://github.com/jsemprini/polk-brfss-test2/tree/520411bb29ab817e098d3984fa64f047bb995e5d/audit_v2). The reviewed [test_v3 snapshot 8ebeb3ce](https://github.com/jsemprini/polk-brfss-test2/tree/8ebeb3ce8c322f835d728bf5afb4f8b8a03e2d48/test_v3) contains the same helpers and numerical CSV values as the attached update. File hashes are recorded in source_versions.json.

Cervical definitions were checked against the [CDC 2024 calculated-variable specification, pages 22–25](https://www.cdc.gov/brfss/annual_data/2024/pdf/2024-calculated-variables-version4-508.pdf), the [Iowa 2024 codebook](https://github.com/jsemprini/polk-brfss-test/blob/b504a8979ef87bc128c07adb03f4cadcb2c29eea/code/IA24CODE_LLCP_VER1.docx), and the [2018 USPSTF cervical recommendation](https://www.uspreventiveservicestaskforce.org/uspstf/recommendation/cervical-cancer-screening). Definitions concern the analyzed survey years, not individualized screening advice.
