# Cancer screening in Polk County and Iowa

Corrected findings from Iowa BRFSS, 2011-2025 source files. December 1, 2026.

## Highlights

Colorectal screening with the tests measured consistently across waves increased from 66.3% to 79.5% in Polk County and from 66.3% to 74.9% statewide between 2012 and 2024. Adding the dated stool-DNA and CT colonography pathways produces 2024 estimates of 81.1% in Polk (95% CI 76.2-85.1) and 77.0% statewide (75.3-78.6).

Mammography within two years among women aged 50-74 was 83.3% in Polk and 79.9% statewide in 2024. Neither geographic series has a statistically distinguishable linear slope from zero. Using the expanded 2024 age range of 40-74 lowers the estimates to 77.7% and 75.5%, respectively, reflecting a different population rather than deterioration in the fixed-age series.

Pap testing within three years among women aged 21-65 reporting no hysterectomy declined before the questionnaire changed in 2022. Pap-only measurement does not capture all guideline-compatible HPV screening. In 2024, the age-specific Pap-or-HPV proxy is 72.2% in Polk and 70.2% statewide. Pre-2022 and later cervical values should not be interpreted as one uninterrupted trend.

PSA use within two years among men aged 50-74 declined from 53.2% to 35.7% in Polk and from 53.9% to 36.3% statewide between 2012 and 2020. These are utilization measures. Higher PSA use is not necessarily more appropriate care; informed individual decisions and potential harms matter.

Income and education gradients are large. In pooled Polk estimates, CRC common-test uptake is 60.0% below $25,000 income versus 79.2% at $75,000 or more, and 41.8% without a high-school diploma versus 79.1% among college graduates. These crude gaps support attention to access and follow-up, while their causes require further study.

## Data and study population

All 15 supplied Iowa files were ingested, covering 124,819 adult respondents. Screening items in these extracts are usable only in 2012, 2014, 2016, 2018, 2020, 2022, and 2024: 59,027 respondents before screening-specific restrictions. Missing survey years are left unestimated. The latest available PSA wave is 2020. Survey items describe self-reported tests and may include diagnostic testing or surveillance.

The following table gives analyzed/eligible counts for Iowa. Eligibility comes before excluding unknown screening answers. Cervical eligibility requires HADHYST2 = 2; outcome-specific missingness means the cohorts do not sum to the survey sample.

| Year | All adults | Breast n/N | Cervical n/N | PSA n/N | CRC common n/N |
| --- | --- | --- | --- | --- | --- |
| 2012 | 7166 | 1,930/1,998 | 2,034/2,051 | 1,308/1,454 | 3,387/3,562 |
| 2014 | 8130 | 2,228/2,376 | 2,147/2,161 | 1,591/1,779 | 3,966/4,274 |
| 2016 | 7257 | 1,925/2,030 | 1,778/1,803 | 1,497/1,669 | 3,545/3,803 |
| 2018 | 9127 | 2,195/2,317 | 2,301/2,330 | 1,846/2,053 | 4,251/4,510 |
| 2020 | 9663 | 2,278/2,421 | 2,300/2,342 | 1,899/2,158 | 4,329/4,707 |
| 2022 | 8949 | 2,009/2,117 | 1,919/2,088 | Not fielded | 3,954/4,252 |
| 2024 | 8735 | 1,829/1,911 | 1,968/2,036 | Not fielded | 3,617/3,826 |

Geographic groups are Polk; nearby Boone, Dallas, Jasper, Madison, Marion, Story, and Warren; and selected other metropolitan counties Black Hawk, Dubuque, Johnson, Linn, Pottawattamie, Scott, and Woodbury. These are study-defined lists, not a comprehensive official metro classification or a list of only directly adjacent counties. Iowa overall includes Polk, the comparison groups, the rest of the state, and respondents with unassigned county. County names are reconstructed from free text rather than an available official county FIPS field.

## First and latest measured screening prevalence

Each cell is a weighted percentage with 95% confidence limits. The expanded cervical row describes only the new-question era. The recent CRC expanded measure includes stool DNA and CT colonography; the common-test measure supports the longer comparison.

| Measure | Years | Polk first | Polk latest | Iowa first | Iowa latest |
| --- | --- | --- | --- | --- | --- |
| Mammogram within 2 years | 2012-2024 | 76.5 (69.7-82.2) | 83.3 (76.3-88.5) | 79.6 (77.5-81.6) | 79.9 (77.6-82.1) |
| Pap within 3 years | 2012-2020 | 86.6 (80.9-90.8) | 74.8 (67.3-81.0) | 86.9 (84.9-88.7) | 76.8 (74.7-78.9) |
| PSA use within 2 years | 2012-2020 | 53.2 (44.2-62.0) | 35.7 (27.7-44.5) | 53.9 (50.9-57.0) | 36.3 (33.9-38.8) |
| CRC common tests | 2012-2024 | 66.3 (60.7-71.4) | 79.5 (74.6-83.7) | 66.3 (64.5-68.1) | 74.9 (73.2-76.6) |
| CRC all measured modalities | 2020-2024 | 75.8 (70.4-80.6) | 81.1 (76.2-85.1) | 74.0 (72.4-75.5) | 77.0 (75.3-78.6) |
| Pap 3y or age-eligible HPV 5y | 2022-2024 | 57.2 (49.2-64.9) | 72.2 (64.8-78.5) | 55.1 (52.1-58.0) | 70.2 (67.5-72.8) |

## Annual prevalence by geography and sex

Tables below include all primary annual geographic estimates. CRC is shown for both sexes and separately for men and women. Exact weighted and unweighted values, eligible and analyzed counts, Kish weight diagnostics, standard errors, and flags are in outputs/tables/estimates_long.csv. Annual subgroup estimates are in disparities_annual.csv; suppressed estimates are blank, with their counts retained.

### Mammogram within 2 years, women

| Year | Polk | Nearby | Other selected metros | Iowa |
| --- | --- | --- | --- | --- |
| 2012 | 76.5 (69.7-82.2) | 77.5 (69.6-83.8) | 85.6 (82.0-88.6) | 79.6 (77.5-81.6) |
| 2014 | 84.4 (77.3-89.6) | 83.4 (76.1-88.8) | 82.9 (78.9-86.3) | 80.8 (78.8-82.8) |
| 2016 | 80.4 (72.2-86.7) | 75.7 (66.5-83.1) | 81.6 (76.6-85.7) | 77.5 (75.1-79.8) |
| 2018 | 79.7 (73.6-84.7) | 78.6 (71.8-84.2) | 84.6 (81.0-87.6) | 80.7 (78.8-82.4) |
| 2020 | 84.5 (77.8-89.4) | 83.7 (76.3-89.2) | 85.0 (81.7-87.7) | 80.9 (78.9-82.8) |
| 2022 | 80.9 (72.5-87.2) | 74.0 (63.1-82.6) | 82.7 (78.6-86.1) | 79.4 (76.9-81.6) |
| 2024 | 83.3 (76.3-88.5) | 75.6 (67.4-82.2) | 85.0 (80.8-88.4) | 79.9 (77.6-82.1) |

### Pap within 3 years, women

| Year | Polk | Nearby | Other selected metros | Iowa |
| --- | --- | --- | --- | --- |
| 2012 | 86.6 (80.9-90.8) | 92.8 (87.9-95.8) | 89.0 (85.1-91.9) | 86.9 (84.9-88.7) |
| 2014 | 90.4 (83.9-94.4) | 85.4 (77.8-90.7) | 86.2 (81.8-89.8) | 84.4 (82.2-86.4) |
| 2016 | 86.7 (79.8-91.5) | 80.5 (71.8-87.0) | 84.7 (80.0-88.5) | 81.5 (79.1-83.8) |
| 2018 | 83.9 (78.8-88.0) | 78.2 (71.3-83.9) | 83.8 (79.9-87.0) | 81.0 (79.0-82.8) |
| 2020 | 74.8 (67.3-81.0) | 78.2 (70.4-84.4) | 80.6 (77.1-83.6) | 76.8 (74.7-78.9) |
| 2022 | 53.4 (45.6-61.1) | 47.2 (37.4-57.2) | 50.8 (45.7-55.8) | 50.3 (47.4-53.1) |
| 2024 | 62.1 (54.4-69.2) | 63.1 (54.0-71.3) | 64.7 (59.5-69.6) | 63.6 (60.8-66.3) |

### PSA use within 2 years, men

| Year | Polk | Nearby | Other selected metros | Iowa |
| --- | --- | --- | --- | --- |
| 2012 | 53.2 (44.2-62.0) | 48.4 (38.8-58.1) | 58.1 (52.2-63.8) | 53.9 (50.9-57.0) |
| 2014 | 51.4 (42.4-60.3) | 52.4 (43.8-60.9) | 55.6 (49.7-61.3) | 52.9 (50.0-55.8) |
| 2016 | 42.9 (34.1-52.1) | 56.2 (46.2-65.8) | 49.2 (43.2-55.3) | 47.3 (44.4-50.3) |
| 2018 | 31.7 (25.5-38.7) | 42.8 (34.9-51.0) | 42.3 (37.1-47.6) | 39.8 (37.3-42.2) |
| 2020 | 35.7 (27.7-44.5) | 32.2 (24.0-41.6) | 38.7 (34.2-43.5) | 36.3 (33.9-38.8) |

### CRC common tests, both sexes

| Year | Polk | Nearby | Other selected metros | Iowa |
| --- | --- | --- | --- | --- |
| 2012 | 66.3 (60.7-71.4) | 65.7 (59.3-71.7) | 72.2 (68.7-75.5) | 66.3 (64.5-68.1) |
| 2014 | 67.3 (61.6-72.6) | 70.3 (64.5-75.6) | 71.4 (67.8-74.7) | 67.7 (65.9-69.5) |
| 2016 | 73.8 (67.7-79.1) | 74.2 (67.6-79.8) | 73.5 (69.6-77.0) | 68.6 (66.7-70.5) |
| 2018 | 70.6 (65.9-75.0) | 78.6 (74.0-82.6) | 75.8 (72.7-78.6) | 71.5 (69.9-73.0) |
| 2020 | 73.9 (68.4-78.8) | 75.5 (69.3-80.8) | 76.4 (73.5-79.0) | 72.2 (70.6-73.7) |
| 2022 | 78.1 (72.3-82.9) | 75.9 (69.1-81.6) | 77.4 (74.3-80.2) | 74.1 (72.3-75.8) |
| 2024 | 79.5 (74.6-83.7) | 79.3 (73.5-84.1) | 79.9 (76.6-82.9) | 74.9 (73.2-76.6) |

### CRC common tests, women

| Year | Polk | Nearby | Other selected metros | Iowa |
| --- | --- | --- | --- | --- |
| 2012 | 68.3 (61.1-74.7) | 71.8 (63.5-78.8) | 73.6 (69.1-77.6) | 69.3 (66.9-71.5) |
| 2014 | 65.9 (58.2-72.8) | 72.4 (64.3-79.3) | 74.3 (69.8-78.3) | 69.1 (66.7-71.4) |
| 2016 | 73.4 (64.5-80.8) | 68.3 (58.4-76.8) | 73.8 (68.5-78.4) | 68.9 (66.3-71.5) |
| 2018 | 72.9 (66.4-78.5) | 78.4 (71.7-83.8) | 77.1 (73.0-80.8) | 74.1 (72.1-76.1) |
| 2020 | 73.5 (66.2-79.8) | 76.5 (68.2-83.2) | 78.6 (74.8-82.0) | 73.6 (71.4-75.7) |
| 2022 | 79.6 (70.8-86.2) | 78.0 (67.5-85.8) | 77.5 (73.1-81.3) | 75.0 (72.5-77.4) |
| 2024 | 81.1 (74.0-86.7) | 75.5 (67.3-82.1) | 81.3 (76.8-85.1) | 75.8 (73.3-78.1) |

### CRC common tests, men

| Year | Polk | Nearby | Other selected metros | Iowa |
| --- | --- | --- | --- | --- |
| 2012 | 63.9 (55.2-71.7) | 60.3 (50.7-69.2) | 70.8 (65.3-75.8) | 63.3 (60.4-66.1) |
| 2014 | 69.2 (60.2-76.9) | 68.4 (59.7-75.9) | 68.3 (62.6-73.5) | 66.3 (63.5-69.0) |
| 2016 | 74.3 (65.6-81.4) | 79.6 (70.7-86.3) | 73.2 (67.4-78.3) | 68.2 (65.4-70.9) |
| 2018 | 68.1 (61.1-74.5) | 78.7 (71.9-84.2) | 74.2 (69.4-78.4) | 68.8 (66.5-71.0) |
| 2020 | 74.5 (65.7-81.6) | 74.5 (64.9-82.2) | 73.9 (69.6-77.9) | 70.7 (68.3-73.0) |
| 2022 | 76.7 (68.6-83.2) | 74.1 (64.6-81.7) | 77.3 (72.7-81.2) | 73.1 (70.6-75.5) |
| 2024 | 78.1 (70.9-83.9) | 83.6 (74.8-89.8) | 78.5 (73.3-82.9) | 74.1 (71.5-76.5) |

## Trends and geographic differences

![Corrected annual screening trends](../outputs/figures/screening_trends.png)

Figure 1. Weighted prevalence and 95% survey-design intervals. The cervical line is broken between 2020 and 2022 because the questions changed. The CRC common-test measure uses colonoscopy within 10 years, sigmoidoscopy within 5 years, or stool blood testing within one year. Broader modality use is shown separately.

The slopes below use ordinary least squares across independent survey-wave prevalence estimates. Confidence intervals propagate each wave's survey-design variance. Cervical slopes stop in 2020. Slopes describe a linear projection, not necessarily constant annual change or a causal effect.

| Measure | Polk slope | Iowa slope | Polk minus Iowa slope |
| --- | --- | --- | --- |
| Mammogram within 2 years | +0.31 (-0.29 to +0.91) | +0.03 (-0.18 to +0.23) | +0.28 (-0.27 to +0.84) |
| Pap within 3 years | -1.51 (-2.42 to -0.60) | -1.18 (-1.49 to -0.87) | -0.33 (-1.15 to +0.50) |
| PSA use within 2 years | -2.73 (-4.09 to -1.38) | -2.42 (-2.85 to -1.98) | -0.32 (-1.58 to +0.95) |
| CRC common tests | +1.10 (+0.61 to +1.58) | +0.75 (+0.58 to +0.92) | +0.34 (-0.11 to +0.79) |

Units are percentage points per calendar year; parentheses give 95% limits. Polk's CRC slope is numerically steeper, but the slope difference includes zero. A statistically significant Polk slope and a smaller Iowa slope do not by themselves establish a statistically significant difference in improvement.

No primary Polk-minus-Iowa annual contrast survives Benjamini-Hochberg adjustment across 40 tests (minimum q = 0.279). The 2024 common-test CRC gap is +4.6 points with an unadjusted 95% interval of +0.4 to +8.8; its q-value is 0.437. Iowa includes Polk, and the variance estimator accounts for that overlap. These results do not establish equivalence; clinically meaningful differences may remain compatible with the uncertainty.

![Recent expanded screening measures](../outputs/figures/expanded_measures.png)

Figure 2. Recent CRC measures add dated stool-DNA and CT colonography. The cervical measure accepts Pap within three years or, at ages 30-65, HPV within five years; it is a proxy based on the reported tests, not complete medical-record confirmation. The pre-2022 and later cervical question sets remain separated.

## Income, education, and race/ethnicity

The table compares pooled Polk screening measures in the lowest and highest income or education groups. Income contrasts compare below $25,000 with $75,000 or more; education contrasts compare less than high school with college graduates. Pools cover 2012-2024 for breast and CRC common tests and 2012-2020 for PSA and Pap. Income thresholds are nominal dollars, so their purchasing power and population composition change over time.

| Measure | Factor | Lowest % (CI) | n | Highest % (CI) | n | Gap q |
| --- | --- | --- | --- | --- | --- | --- |
| Mammogram within 2 years | Income | 66.4 (58.8-73.3) | 272 | 89.8 (86.3-92.5) | 515 | 2.36e-08 |
| Mammogram within 2 years | Education | 57.8 (39.4-74.3) | 53 | 87.6 (84.4-90.2) | 658 | 0.00235 |
| Pap within 3 years | Income | 78.0 (70.9-83.7) | 221 | 90.6 (87.1-93.3) | 525 | 0.000756 |
| Pap within 3 years | Education | 73.7 (56.0-86.1) | 44 | 91.1 (88.3-93.3) | 644 | 0.0313 |
| PSA use within 2 years | Income | 30.3 (20.3-42.6) | 102 | 49.3 (43.7-54.9) | 381 | 0.00439 |
| PSA use within 2 years | Education | Suppressed | 29 | 55.8 (50.1-61.3) | 375 | Suppressed |
| CRC common tests | Income | 60.0 (53.8-65.9) | 433 | 79.2 (76.3-81.8) | 1137 | 5.67e-08 |
| CRC common tests | Education | 41.8 (31.3-53.2) | 117 | 79.1 (76.3-81.6) | 1256 | 6.88e-10 |

The cervical low-education estimate has only 44 observations and is unstable. The PSA low-education estimate has 29 observations and is suppressed, including its inferential contrast. The q-values adjust the set of reportable highest-versus-lowest income and education contrasts across all included outcomes, sex strata, and geographic groups (80 planned contrasts; unreportable small-cell contrasts are excluded before adjustment). These are crude associations and can reflect age, insurance, prior testing, and other differences. They are not causal socioeconomic effects.

![Income disparities](../outputs/figures/income_disparities.png)

Figure 3. Pooled income-specific prevalence with 95% confidence intervals for Polk and Iowa. Annual income-, education-, and race/ethnicity-specific tables cover all four reporting groups; CRC is additionally stratified by sex. White NH denotes non-Hispanic White; analogous labels apply to the other groups. Small racial/ethnic cells prevent precise county conclusions, and broad combined race categories conceal heterogeneity. No formal racial/ethnic gap family is presented, to avoid unstable multiple comparisons.

No income or education gap change survives adjustment across reportable early-versus-late comparisons (minimum q = 0.491; 32 planned comparisons). The early pool is 2012-2016 and the late pool is 2018 onward within each comparable outcome. Therefore, the data support persistent socioeconomic gradients more clearly than claims that they widened or narrowed.

## PSA discussions and clinical interpretation

Clinician recommendation and a discussion of both benefits and harms are measured separately from PSA testing. The annual values are included in estimates_long.csv. For men 50-74 in Polk, both-sided discussions were reported by 24.7% in 2020, versus 18.2% statewide. These ever-discussion items do not establish when discussion occurred, whether it was complete, or whether an individual made an informed choice.

The supplementary family has 23 annual Polk-Iowa comparisons. One survives adjustment: the 2014 benefits-and-harms discussion gap (+12.9 points, q = 0.037). This exploratory historical communication result is separate from the 40 primary screening/use comparisons; a universal statement that no geographic difference of any kind survives adjustment would be incorrect.

## Practical implications

Prioritize removal of financial, scheduling, transportation, and follow-up barriers for recommended breast, cervical, and colorectal screening, while evaluating which barriers actually account for the observed gradients. Preserve age-specific reporting when eligibility expands. Track uptake, completion after abnormal results, and access together rather than treating a crude prevalence ranking as a quality score.

For PSA, prioritize informed decisions consistent with patient preferences rather than a target of uniformly increasing test use. Avoid using these descriptive data to attribute changes to a policy or program without a separate identification strategy.

## Technical appendix

### Outcome definitions and harmonization

Mammography uses HADMAM = 1 and HOWLONG = 1 or 2. Never tested and valid older time codes are negative; unknown answers remain missing. The primary denominator is women 50-74 throughout; the 2024 age-window sensitivity expands to 40-74. Age is the supplied imputed age variable _AGE80, capped at 80, rather than a newly imputed age.

Cervical eligibility is women 21-65 with HADHYST2 = 2. The primary metric is Pap within three years: HADPAP2/LASTPAP2 in 2012-2020, and CERVSCRN/CRVCLPAP/CRVCLCNC in 2022-2024. The recent question measures Pap at the last reported cervical screening, so earlier Pap histories may be unavailable. The expanded measure accepts HPV within five years only at ages 30-65, using HPVTEST/HPLSTTST in 2018-2020 or CRVCLHPV/CRVCLCNC in 2022-2024. Positive evidence on either pathway is sufficient; a negative requires all applicable pathways to be known negative. No expanded guideline claim is made for 2012 or 2014, where HPV timing is unavailable, or for 2016, when primary HPV-alone screening did not yet match the 2018 USPSTF recommendation. Pap-only results remain available for these waves.

PSA uses PSATEST1 = 1 and PSATIME = 1 or 2. Men 50-74 form a fixed descriptive cohort, with an additional 55-69 sensitivity cohort. Clinician recommendation uses PCPSARE1. Both-sided discussion requires yes to the year-specific advantages item (PCPSAAD1/2/3) and PCPSADI1; one known no is a logical negative for this joint event. These measures cannot establish individual clinical appropriateness or distinguish all surveillance tests from average-risk screening.

CRC common tests are colonoscopy within 10 years, sigmoidoscopy within 5 years, or home stool blood testing within one year. In 2012-2018, HADSGCO1 identifies which exam LASTSIG3 refers to (1 = sigmoidoscopy, 2 = colonoscopy). Codes 1-4 denote less than five years and code 5 denotes five to less than ten years. At the latter time interval, only a known colonoscopy qualifies. Unknown type and ambiguous older timing remain unknown unless another pathway qualifies. Only the most recent endoscopy type is recorded in those years, so older qualifying colonoscopies can be missed.

In 2020, separate COLNSCPY/COLNTEST and SIGMSCPY/SIGMTEST items use codes 1-4 for colonoscopy within 10 years and 1-3 for sigmoidoscopy within five years. In 2022-2024, HADSIGM4/COLNSIGM and COLNTES1/SIGMTES1 use those same endoscopy time windows. LASTSIG4 can establish a qualifying exam within five years when type is unknown. Annual stool testing uses BLDSTOOL/LSTBLDS3, BLDSTOL1/LSTBLDS4, or the annual _RFBLDS5/6 calculated variable. The report retains the common pathways rather than falsely imposing a 10-year window on sigmoidoscopy.

The expanded CRC metric adds STOOLDNA/SDNATEST in 2020 and STOOLDN2/SDNATES1 in 2022-2024, requiring time codes 1-3 (less than three years). CT colonography requires codes 1-4 in VCLNTEST in 2020, but codes 1-3 in VCLNTES2 in 2022-2024 (less than five years). COLNCNCR = 2 establishes no other CRC tests in the recent question set. An annual FIT pathway also covers respondents who meet the longer sigmoidoscopy-plus-annual-FIT strategy. The test set expands in 2020, so a single long-term slope is reported only for the common-test measure.

Sex is SEX through 2017, SEX1 in 2018, and _SEX thereafter; sex-specific estimates are based on those available survey classifications, not confirmed organ inventory or gender identity. CRC both-sex estimates include adults with unknown sex when age and testing are known; they need not equal an unweighted average of the male and female estimates. Race/ethnicity is mapped from RACE2/HISPANC2 in the early files and _RACEGR3 or the 2022 _RACEGR4 thereafter. INCOME2 and INCOME3 are collapsed to consistent nominal brackets; _EDUCAG supplies four education groups. No new demographic values are imputed.

### Guideline periods and comparability

The 2024 breast recommendation expanded routine biennial mammography to ages 40-74; the earlier fixed comparison uses ages 50-74. The 2021 CRC recommendation added ages 45-49 to the routine screening population, reflected in the 2022 and 2024 age-window sensitivities. Earlier USPSTF guidance also differed in the sigmoidoscopy combinations recommended. Thus the common-test series is a fixed operational measure, not a reconstruction of every historical recommendation.

The 2012 prostate recommendation discouraged routine screening; the 2018 recommendation supports an individual decision at 55-69 and recommends against routine screening at 70 or older. There is no universal PSA compliance percentage. The 2018 cervical recommendation permits Pap every three years at 21-29 and Pap three-year or HPV-based five-year strategies at 30-65. Survey test timing and eligibility proxies cannot recover all risk exclusions, prior abnormal results, or hysterectomy details. Questionnaire years containing a midyear guideline change are not split into pre/post guidance populations.

### Survey variance and contrasts

All study years are in the post-2011 BRFSS era of raking and combined cellular/landline sampling. Each year uses its supplied final _LLCPWT rather than reconstructing earlier weighting methods; no pre-2011 comparability bridge is needed. Annual changes in strata and weights are preserved.

The weighted prevalence is sum(w D y)/sum(w D), where D selects the geography, eligibility, sex or subgroup, and a known outcome. Each respondent's linearized score is w D (y-p)/sum(w D). Scores are summed within PSU; within each stratum with m PSUs, variance is m/(m-1) times the sum of squared deviations from the stratum PSU mean. Records outside the domain remain in the full annual design with zero scores. No finite-population correction is assumed. Ratios condition on known outcomes rather than estimating a complete-data prevalence without assumptions.

Year is nested into both stratum and PSU identifiers when pooling. All observed PSUs are single respondents in these extracts. Singleton strata use the original convention of centering their PSU score at the grand PSU-score mean. Design diagnostics identify one singleton in 2022 and three in 2024 among screening waves. The full 2011-2025 diagnostics additionally identify a singleton in 2021, which has no screening estimates. Proportion intervals use a normal 1.96 critical value on the logit scale; contrasts use a normal interval on the percentage-point scale. Large full-design degrees of freedom support this approximation, but small domain counts remain a concern.

Polk-minus-Iowa differences use the difference of their linearized score vectors, preserving covariance due to overlap. Slope differences use the annual gap scores and independent-wave variances. Pooled estimates divide annual weights by the number of included years: this rescales totals without changing ratio estimates. The pooled prevalence is a population-weighted average across year populations and valid-response denominators, not an arithmetic average of annual prevalences. Repeated cross-sections are treated as independent across years; unidentified repeat respondents could violate that approximation.

Income/education gap changes compare disjoint early and late survey pools. Their variances add across periods. Benjamini-Hochberg adjustment is separate for the 40 primary annual geographic contrasts, the 23 supplementary geographic contrasts, reportable pooled socioeconomic contrasts, reportable gap changes, and the trend family. These are exploratory families selected for this report; they do not guarantee study-wide false discovery control over every possible analysis, and their dependence warrants caution.

### Missingness, suppression, and sensitivity

Do not treat no item data in an unfielded year as a screening rate of zero. Within fielded years, known no answers are negative; refused, unknown, and unasked answers are missing unless a survey skip establishes a definite no or another positive test establishes a definite yes. For any composite, unknown plus negative remains unknown. Missing outcome bounds set all eligible missing answers to no or yes; these are descriptive extreme-value bounds, not confidence intervals or corrections for nonresponse.

Estimates with fewer than 30 analyzed respondents have their numeric estimates and inference blanked in public tables; counts remain. Estimates with 30-49 respondents or relative standard error above 30% are flagged unstable. An all-zero or all-one estimate is additionally unstable, since simple logit intervals cannot be formed. Kish effective sample size diagnoses unequal weights and does not substitute for survey-design effective sample size.

Unassigned county represents 2.5% of the weighted adult sample in 2012, 6.7% in 2022, and 5.8% in 2024. These respondents remain in statewide estimates, and their true distribution among county groups is unknown.

County sensitivity uses the inherited conservative resolver and the user's narrower example lists. It does not correct an unknown true county. Age standardization uses the fixed weighted 2012 Iowa eligible distribution in age bands 50-59, 60-69, and the remaining upper eligible ages; cervical bands are 21-29, 30-39, 40-49, and 50-65. The reference distribution is treated as fixed for conditional variance, and sparse age cells suppress the standardized estimate. These are age-composition checks, not age-adjusted causal effects or models of subgroup disparities.

outputs/tables/sensitivity_estimates.csv also gives updated age denominators. For 2024, all-modality CRC at ages 45-75 is 74.7% in Polk and 71.9% statewide, versus 81.1% and 77.0% at ages 50-75. The denominator change has practical implications: broader eligibility reaches a group with a different testing history, and the rates should not be mixed in one trend.

### Limitations and future research

These are direct survey estimates with self-report, recall, selection, nonresponse, imputed age, uncertain county classification, and changing instruments. Statewide final weights support domain estimation but do not guarantee that each reconstructed county domain is calibrated to its true local population. Expanded test measures remain proxies for average-risk screening and cannot establish downstream diagnostic completion, cancer prevention, or treatment benefit. Crude group gaps may reflect age and other composition; even age-standardized results do not remove all confounding. Fixed nominal income categories complicate long-period disparity interpretation.

A continuous difference-in-differences analysis requires a specified county-year exposure, an estimand, plausible treatment timing, overlap, pretrend assessment, and a justified untreated trajectory. Broad national guideline changes alone do not produce an untreated comparison. Analyze individual survey responses or carefully aggregated county-year outcomes with design-aware measurement uncertainty; do not rely on clustering only four reporting groups. Few treated counties may require randomization-style/placebo inference or a defensible synthetic-control design. Sparse waves and the cervical item break constrain event-study claims.

Spatial work requires trustworthy county or finer geographies and explicit uncertainty in direct estimates. Use a survey-aware area model or poststratification with external population covariates, assess informative sampling, compare direct and model-based results, and validate out of sample. Merely adding survey weights as a regression covariate is insufficient. Aggregate county comparisons cannot establish individual spatial mechanisms, and these files do not support direct tract-level prevalence.

### Reproduction and sources

The self-contained notebook runs in Colab, obtains pinned source files, writes every helper, runs the original analysis for replication, and regenerates corrected tables, figures, and reports. The code fails on unexpected non-Iowa records or invalid design weights. Source hashes, runtime versions, and test results are delivered alongside the outputs. No credentials are embedded. All reports are generated from saved results; the audit report explains deviations from v1.

The source data and Iowa annual codebooks are pinned to [source commit b504a897](https://github.com/jsemprini/polk-brfss-test/tree/b504a8979ef87bc128c07adb03f4cadcb2c29eea). Annual Iowa codebooks were reviewed for 2011-2025; cancer-item value labels were checked in all seven screening waves. The audited package is pinned to [test_v1 commit 77759d6](https://github.com/jsemprini/polk-brfss-test2/tree/77759d6b9fb110f7acd79a972f85a48686f37e61/test_v1).

The clinical interpretations use the [USPSTF breast recommendation (2024)](https://www.uspreventiveservicestaskforce.org/uspstf/recommendation/breast-cancer-screening), [colorectal recommendation (2021)](https://www.uspreventiveservicestaskforce.org/uspstf/recommendation/colorectal-cancer-screening), [cervical recommendation (2018)](https://www.uspreventiveservicestaskforce.org/uspstf/recommendation/cervical-cancer-screening), and [prostate recommendation (2018, describing the prior 2012 recommendation)](https://www.uspreventiveservicestaskforce.org/uspstf/recommendation/prostate-cancer-screening). These are the relevant recommendation periods for the analyzed waves, rather than a claim about future guidance.

Survey methods were checked against [CDC's 2011 weighting documentation](https://www.cdc.gov/brfss/annual_data/2011/2011_weighting.htm). Additional calculated-variable documentation is available for [2022](https://www.cdc.gov/brfss/annual_data/2022/pdf/2022-calculated-variables-version4-508.pdf) and [2024](https://www.cdc.gov/brfss/annual_data/2024/pdf/2024-calculated-variables-version4-508.pdf). Annual state codebooks, rather than similarly named variables in another year, determine the time-code mappings.

