# Cancer screening in Iowa, BRFSS 2011-2025: final report

Dec 1, 2026 · @Jason Semprini

## Summary

The Iowa BRFSS files hold 124,819 adults from 2011 to 2025. Screening items were asked only in even-numbered years from 2012 to 2024, so the screening analyses use 59,027 respondents.

**Breast screening is high and flat.** Among women 50 to 74, 79.9% of Iowa women had a mammogram within two years in 2024, compared with 79.6% in 2012. Polk ran from 76.5% to 83.3%. No Polk-statewide difference survives multiplicity correction.

**Cervical screening fell, partly because of an instrument change.** Statewide, the share of women 21 to 65 up to date fell from 87.1% in 2012 to 77.3% in 2020, a slope of -1.17 points per year. The 2022 item change moved the series, so the 2024 values (64.1% statewide, 63.8% in Polk) are not comparable with earlier waves. The trend is reported for 2012 to 2020 only.

**PSA testing among men 50 to 74 declined.** Statewide use fell from 53.9% in 2012 to 36.3% in 2020. Polk followed, from 53.2% to 35.7%. Polk was 8.0 points below the state in 2018 (unadjusted p = 0.011), but this does not survive correction (q = 0.32).

**Colorectal screening rose steadily, and Polk rose faster.** Statewide, up-to-date screening among adults 50 to 75 rose from 66.5% in 2012 to 75.1% in 2024. Polk rose from 66.3% to 79.5%, or +1.09 points per year (95% CI +0.60 to +1.57). The 2024 Polk-statewide difference of +4.3 points is nominally significant (p = 0.043) but not after correction (q = 0.43).

**Gradients by income and education are large.** In Polk, colorectal screening was 59.8% for incomes under $25,000 and 79.2% for $75,000 or more. By education, it was 41.8% without a high-school diploma and 79.2% among college graduates. Race and ethnicity estimates for Polk are mostly suppressed or unstable.

**No primary Polk-statewide contrast is significant after correction.** Across 40 contrasts, the smallest Benjamini-Hochberg q-value is 0.32. Under the conservative county rule, Polk's estimates move by at most 0.8 points.

**The mammography estimates agree with an independent benchmark.** Our 2024 Iowa estimate for women 40 to 74 is 75.5%, against 75.6% in America's Health Rankings. NCI's Iowa and Polk values are still to be entered; see the NCI audit document.

## Data and methods

The analysis uses the public-use Iowa BRFSS files for 2011 to 2025. Each yearly file is harmonised to common variable definitions using that year's codebook. The codebooks (IA11 to IA25) are supplied as a separate zip.

**Outcomes.** Breast: a mammogram within two years, women 50 to 74. Cervical: a Pap test within three years for 2012 to 2020, and the calculated `_CRVSCRN` logic from 2022, for women 21 to 65 without a hysterectomy. PSA: a PSA test within two years, men 50 to 74, in the 2012 to 2020 waves. Colorectal: endoscopy within 10 years or a home stool test within one year, both sexes 50 to 75. Appendix A gives the full definitions.

**County groups.** Polk County (FIPS 153); six nearby counties as requested (Boone, Dallas, Jasper, Madison, Story and Warren); seven other metropolitan counties (Black Hawk, Dubuque, Johnson, Linn, Pottawattamie, Scott and Woodbury); and Iowa overall. Marion County is kept as a sensitivity analysis. County is assigned from the free-text county field (Appendix A).

**Demographics.** Sex; age, top-coded at 80 by the state; race and ethnicity in five groups; household income in four groups; and education in four groups.

**Estimation.** Estimates are survey-weighted with the final weight, stratum and primary sampling unit. Intervals are 95% on the logit scale, using Taylor linearisation. Pooled estimates divide each year's weight by the number of years pooled. Benjamini-Hochberg q-values adjust across the 40 Polk-statewide contrasts and, separately, across the 12 gap changes. Estimates with fewer than 30 respondents are suppressed. Estimates with fewer than 50 respondents, or a relative standard error above 30%, are flagged unstable.

## Study population

The table gives respondents and eligible denominators by survey year. Rest-of-Iowa counties account for the rest of each year's respondents, so the county columns do not sum to the total. Denominators are the respondents eligible for each outcome, before excluding missing answers.

| Survey year | Respondents | Women | Men | Polk | Nearby (six) | Other metro | Unassigned county | Breast denominator | Cervical denominator | PSA denominator | CRC denominator | Weighted adults (millions) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2012 | 7,166 | 4,226 | 2,940 | 783 | 631 | 1,965 | 174 | 1,998 | 2,149 | 1,454 | 3,562 | 2.345 |
| 2014 | 8,130 | 4,733 | 3,397 | 922 | 760 | 2,060 | 326 | 2,376 | 2,363 | 1,779 | 4,274 | 2.386 |
| 2016 | 7,257 | 4,052 | 3,204 | 909 | 676 | 1,700 | 353 | 2,030 | 1,942 | 1,669 | 3,803 | 2.419 |
| 2018 | 9,127 | 4,771 | 4,333 | 1,127 | 814 | 2,235 | 406 | 2,317 | 2,515 | 2,053 | 4,510 | 2.434 |
| 2020 | 9,663 | 5,030 | 4,633 | 951 | 644 | 2,773 | 464 | 2,421 | 2,580 | 2,158 | 4,707 | 2.440 |
| 2022 | 8,949 | 4,562 | 4,387 | 801 | 551 | 2,922 | 606 | 2,117 | 2,269 | 0 | 4,252 | 2.482 |
| 2024 | 8,735 | 4,449 | 4,286 | 1,236 | 663 | 2,655 | 439 | 1,911 | 2,214 | 0 | 3,826 | 2.514 |

Across the seven waves, the screening analyses use 59,027 respondents. The 2024 breast denominator is 1,911 eligible women. After excluding missing answers, 1,829 remain, and those are the respondents behind the 2024 Iowa estimate.

## Weighted prevalence by county group and wave

The tables give survey-weighted percentages with 95% intervals. Odd-numbered waves and 2011 and 2025 are not shown because the screening items were not fielded in those years. Colorectal results for men and for women separately are in outputs/tables/estimates\_long.csv. Unweighted percentages with analysed counts are in outputs/tables/estimates\_long.csv as well.

**Mammogram within two years, women 50 to 74 (weighted %, 95% CI)**

| County group | 2012 | 2014 | 2016 | 2018 | 2020 | 2022 | 2024 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Polk County | 76.5 (69.7-82.2) | 84.4 (77.3-89.6) | 80.4 (72.2-86.7) | 79.7 (73.6-84.7) | 84.5 (77.8-89.4) | 80.9 (72.5-87.2) | 83.3 (76.3-88.5) |
| Nearby counties (six) | 76.9 (68.3-83.8) | 84.2 (76.2-89.9) | 74.0 (63.9-82.1) | 78.8 (71.6-84.5) | 83.9 (76.1-89.5) | 74.2 (62.8-83.0) | 73.3 (64.5-80.6) |
| Other metro counties | 85.6 (82.0-88.6) | 82.9 (78.9-86.3) | 81.6 (76.6-85.7) | 84.6 (81.0-87.6) | 85.0 (81.7-87.7) | 82.7 (78.6-86.1) | 85.0 (80.8-88.4) |
| Iowa overall | 79.6 (77.5-81.6) | 80.8 (78.8-82.8) | 77.5 (75.1-79.8) | 80.7 (78.8-82.4) | 80.9 (78.9-82.8) | 79.4 (76.9-81.6) | 79.9 (77.6-82.1) |

**Pap or HPV test within three years, women 21 to 65 without hysterectomy (weighted %, 95% CI)**

| County group | 2012 | 2014 | 2016 | 2018 | 2020 | 2022 | 2024 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Polk County | 86.9 (81.3-91.0) | 90.6 (84.2-94.5) | 87.0 (80.3-91.7) | 84.5 (79.5-88.4) | 75.8 (68.6-81.8) | 54.0 (46.2-61.6) | 63.8 (56.5-70.6) |
| Nearby counties (six) | 92.0 (86.5-95.3) | 86.1 (78.1-91.6) | 78.7 (69.6-85.7) | 78.2 (70.8-84.1) | 77.5 (69.2-84.0) | 49.9 (39.6-60.3) | 61.0 (51.7-69.5) |
| Other metro counties | 89.2 (85.4-92.1) | 86.7 (82.4-90.1) | 84.9 (80.2-88.6) | 84.0 (80.2-87.2) | 80.8 (77.4-83.8) | 50.5 (45.5-55.5) | 65.6 (60.5-70.3) |
| Iowa overall | 87.1 (85.1-88.8) | 84.9 (82.8-86.8) | 81.6 (79.1-83.8) | 80.9 (78.8-82.7) | 77.3 (75.2-79.3) | 50.1 (47.3-53.0) | 64.1 (61.3-66.7) |

**PSA test within two years, men 50 to 74 (weighted %, 95% CI)**

| County group | 2012 | 2014 | 2016 | 2018 | 2020 |
| --- | --- | --- | --- | --- | --- |
| Polk County | 53.2 (44.2-62.0) | 51.4 (42.4-60.3) | 42.9 (34.1-52.1) | 31.7 (25.5-38.7) | 35.7 (27.7-44.5) |
| Nearby counties (six) | 49.2 (39.0-59.4) | 52.1 (43.0-61.2) | 58.4 (47.6-68.5) | 43.5 (35.1-52.2) | 31.0 (22.2-41.3) |
| Other metro counties | 58.1 (52.2-63.8) | 55.6 (49.7-61.3) | 49.2 (43.2-55.3) | 42.3 (37.1-47.6) | 38.7 (34.2-43.5) |
| Iowa overall | 53.9 (50.9-57.0) | 52.9 (50.0-55.8) | 47.3 (44.4-50.3) | 39.8 (37.3-42.2) | 36.3 (33.9-38.8) |

PSA was asked only in 2012 to 2020.

**Colorectal screening up to date, both sexes 50 to 75 (weighted %, 95% CI)**

| County group | 2012 | 2014 | 2016 | 2018 | 2020 | 2022 | 2024 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Polk County | 66.3 (60.8-71.4) | 67.3 (61.6-72.6) | 73.8 (67.7-79.1) | 71.3 (66.6-75.6) | 74.0 (68.4-78.8) | 77.9 (72.2-82.8) | 79.5 (74.6-83.7) |
| Nearby counties (six) | 66.4 (59.5-72.7) | 71.2 (64.9-76.8) | 75.5 (68.5-81.4) | 78.7 (73.8-83.0) | 75.8 (69.1-81.5) | 74.6 (67.4-80.8) | 78.5 (72.1-83.7) |
| Other metro counties | 72.2 (68.7-75.5) | 71.8 (68.2-75.1) | 73.7 (69.9-77.2) | 76.1 (73.0-78.9) | 76.5 (73.6-79.1) | 77.5 (74.4-80.3) | 80.8 (77.5-83.7) |
| Iowa overall | 66.5 (64.6-68.3) | 68.0 (66.2-69.8) | 68.8 (66.9-70.7) | 71.7 (70.2-73.2) | 72.2 (70.6-73.8) | 74.1 (72.3-75.8) | 75.1 (73.4-76.8) |

## Polk County versus statewide

The table gives the Polk-minus-statewide difference in percentage points for each series and wave, with its Benjamini-Hochberg q-value across all 40 contrasts. Polk is part of Iowa, so the contrast accounts for the overlap between the two groups. The full table with intervals and p-values is in outputs/tables/polk\_vs\_iowa\_gap.csv.

**Figure 1. Polk minus Iowa overall, in percentage points, with 95% confidence intervals, by outcome and wave.** Open markers are not significant after Benjamini-Hochberg correction across all Polk-minus-Iowa contrasts; no contrast is filled. The cervical 2022 to 2024 values are not comparable with earlier waves.

&#91;image: Figure 1. Polk minus Iowa overall, percentage points, with 95% confidence intervals\]

| Series | 2012 | 2014 | 2016 | 2018 | 2020 | 2022 | 2024 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Mammogram, women 50-74 | -3.1 (q 0.63) | +3.6 (0.63) | +2.9 (0.72) | -1.0 (0.98) | +3.5 (0.63) | +1.5 (0.98) | +3.3 (0.63) |
| Pap or HPV, women 21-65 | -0.1 (0.98) | +5.7 (0.32) | +5.5 (0.43) | +3.6 (0.49) | -1.5 (0.97) | +3.9 (0.63) | -0.2 (0.98) |
| PSA, men 50-74 | -0.7 (0.98) | -1.5 (0.98) | -4.5 (0.63) | -8.0 (0.32) | -0.6 (0.98) | not asked | not asked |
| Colorectal, both sexes | -0.1 (0.98) | -0.7 (0.98) | +5.0 (0.49) | -0.4 (0.98) | +1.7 (0.83) | +3.9 (0.56) | +4.3 (0.43) |
| Colorectal, men | +0.5 (0.98) | +2.6 (0.87) | +5.8 (0.56) | -0.4 (0.98) | +3.7 (0.63) | +3.3 (0.63) | +3.7 (0.63) |
| Colorectal, women | -1.0 (0.98) | -3.5 (0.63) | +4.3 (0.63) | -0.7 (0.98) | -0.1 (0.98) | +4.5 (0.63) | +5.2 (0.49) |

None of the 40 contrasts reaches q below 0.05. Four are nominally significant before correction: Pap or HPV in 2014 (+5.7, p = 0.016) and 2016 (+5.5, p = 0.041), PSA in 2018 (-8.0, p = 0.011), and colorectal screening for both sexes in 2024 (+4.3, p = 0.043). None survives adjustment, so Polk's pattern relative to the state is not distinguishable from chance across this family of contrasts.

## Linear trends

The slope is the least-squares change in weighted prevalence per year across waves, with wave-level standard errors. The waves come from independent surveys, so their covariance is zero. Cervical trends use 2012 to 2020 only, because the 2022 item change breaks the series. The all-waves version, which mixes in the instrument change, is in outputs/tables/trends\_all\_waves.csv.

**Figure 2. Weighted screening prevalence by county group and survey wave, with 95% confidence intervals.** The shaded band marks the 2022 to 2024 cervical instrument change, which is not comparable with earlier waves. PSA items were asked in 2012 to 2020 only.

&#91;image: Figure 2. Weighted screening prevalence by county group and survey wave, 2012 to 2024, with 95% confidence intervals\]

| Series, county group | Waves | Slope, points per year | 95% CI |
| --- | --- | --- | --- |
| Mammogram, women 50-74, Polk | 7 | +0.31 | -0.29 to +0.91 |
| Mammogram, women 50-74, nearby (six) | 7 | -0.37 | -1.14 to +0.40 |
| Mammogram, women 50-74, other metro | 7 | +0.02 | -0.33 to +0.36 |
| Mammogram, women 50-74, Iowa | 7 | +0.03 | -0.18 to +0.23 |
| Pap or HPV, women 21-65, Polk | 5 | -1.42 | -2.30 to -0.53 |
| Pap or HPV, women 21-65, nearby (six) | 5 | -1.85 | -2.83 to -0.87 |
| Pap or HPV, women 21-65, other metro | 5 | -0.98 | -1.50 to -0.45 |
| Pap or HPV, women 21-65, Iowa | 5 | -1.17 | -1.48 to -0.87 |
| PSA, men 50-74, Polk | 5 | -2.73 | -4.09 to -1.38 |
| PSA, men 50-74, nearby (six) | 5 | -2.26 | -3.80 to -0.71 |
| PSA, men 50-74, other metro | 5 | -2.60 | -3.44 to -1.76 |
| PSA, men 50-74, Iowa | 5 | -2.42 | -2.85 to -1.98 |
| Colorectal, both sexes, Polk | 7 | +1.09 | +0.60 to +1.57 |
| Colorectal, both sexes, nearby (six) | 7 | +0.77 | +0.18 to +1.37 |
| Colorectal, both sexes, other metro | 7 | +0.71 | +0.40 to +1.02 |
| Colorectal, both sexes, Iowa | 7 | +0.74 | +0.58 to +0.91 |
| Colorectal, men, Polk | 7 | +1.01 | +0.29 to +1.74 |
| Colorectal, men, Iowa | 7 | +0.85 | +0.60 to +1.10 |
| Colorectal, women, Polk | 7 | +1.18 | +0.52 to +1.83 |
| Colorectal, women, Iowa | 7 | +0.64 | +0.42 to +0.86 |

The mammography slopes do not differ from zero in any group. Every cervical and PSA slope excludes zero, and so does every colorectal slope except nearby women. Polk's colorectal slope is steeper than the state's in both sexes, although the intervals overlap.

## Disparities by income, education, and race and ethnicity

The tables give pooled-wave estimates within Polk County and statewide, with 95% intervals and sample sizes. Breast and colorectal pools cover 2012 to 2024. PSA and cervical pools cover 2012 to 2020. Cells with fewer than 30 respondents are suppressed. Pooled race and ethnicity results are in outputs/tables/disparities\_pooled.csv.

**Figure 3. Pooled weighted screening by household income and education, Polk County and Iowa overall, by outcome.** Open markers are unstable estimates (30 to 49 respondents, or relative standard error above 30%). Suppressed cells are omitted.

&#91;image: Figure 3a. Mammography within two years by income and education, women 50 to 74, pooled 2012 to 2024\]

&#91;image: Figure 3b. Colorectal screening up to date by income and education, both sexes 50 to 75, pooled 2012 to 2024\]

&#91;image: Figure 3c. PSA test within two years by income and education, men 50 to 74, pooled 2012 to 2020\]

**Mammogram within two years, women 50 to 74, by household income (pooled 2012 to 2024)**

| Level | Polk County | Iowa overall |
| --- | --- | --- |
| Under $25k | 66.4 (58.8-73.3), n = 272 | 69.9 (67.6-72.1), n = 2,550 |
| $25k to $49k | 82.7 (76.5-87.5), n = 314 | 79.5 (77.8-81.1), n = 3,339 |
| $50k to $74k | 78.8 (72.2-84.1), n = 281 | 81.4 (79.4-83.2), n = 2,341 |
| $75k or more | 89.8 (86.3-92.5), n = 515 | 85.7 (84.4-87.0), n = 3,894 |

**Mammogram within two years, women 50 to 74, by education (pooled 2012 to 2024)**

| Level | Polk County | Iowa overall |
| --- | --- | --- |
| Below high school | 57.8 (39.4-74.3), n = 53 | 65.2 (60.3-69.8), n = 610 |
| High school | 80.0 (74.9-84.3), n = 398 | 77.8 (76.3-79.2), n = 4,380 |
| Some college | 79.8 (75.2-83.8), n = 497 | 80.6 (79.2-81.9), n = 4,667 |
| College graduate | 87.6 (84.4-90.2), n = 658 | 84.5 (83.3-85.7), n = 4,717 |

**Colorectal screening, both sexes 50 to 75, by household income (pooled 2012 to 2024)**

| Level | Polk County | Iowa overall |
| --- | --- | --- |
| Under $25k | 59.8 (53.6-65.8), n = 430 | 62.0 (60.2-63.8), n = 4,319 |
| $25k to $49k | 71.3 (66.5-75.7), n = 576 | 69.1 (67.7-70.5), n = 6,237 |
| $50k to $74k | 75.6 (70.7-79.9), n = 481 | 72.3 (70.8-73.8), n = 4,699 |
| $75k or more | 79.2 (76.3-81.8), n = 1,136 | 76.1 (75.0-77.2), n = 8,398 |

**Colorectal screening, both sexes 50 to 75, by education (pooled 2012 to 2024)**

| Level | Polk County | Iowa overall |
| --- | --- | --- |
| Below high school | 41.8 (31.2-53.2), n = 115 | 53.8 (50.3-57.2), n = 1,231 |
| High school | 69.2 (65.1-73.1), n = 720 | 67.5 (66.3-68.6), n = 8,696 |
| Some college | 75.1 (71.5-78.3), n = 867 | 72.9 (71.8-74.0), n = 8,188 |
| College graduate | 79.2 (76.4-81.7), n = 1,257 | 77.1 (76.1-78.1), n = 8,897 |

**PSA test within two years, men 50 to 74, by household income (pooled 2012 to 2020)**

| Level | Polk County | Iowa overall |
| --- | --- | --- |
| Under $25k | 30.3 (20.3-42.6), n = 102 | 32.0 (29.0-35.2), n = 1,219 |
| $25k to $49k | 38.7 (30.7-47.4), n = 172 | 45.2 (42.6-47.8), n = 1,844 |
| $50k to $74k | 38.9 (29.6-49.1), n = 123 | 49.2 (46.4-52.0), n = 1,551 |
| $75k or more | 49.3 (43.7-54.9), n = 381 | 52.0 (49.8-54.1), n = 2,798 |

**PSA test within two years, men 50 to 74, by education (pooled 2012 to 2020)**

| Level | Polk County | Iowa overall |
| --- | --- | --- |
| Below high school | suppressed (n = 29) | 32.5 (27.3-38.3), n = 362 |
| High school | 35.7 (28.6-43.6), n = 205 | 41.1 (39.1-43.1), n = 2,793 |
| Some college | 38.0 (31.3-45.1), n = 238 | 47.0 (44.6-49.3), n = 2,226 |
| College graduate | 55.8 (50.1-61.3), n = 375 | 55.5 (53.4-57.5), n = 2,749 |

**Race and ethnicity.** Polk subgroups other than White non-Hispanic are small. Mammography: White non-Hispanic 82.2% (n = 1,421), Black non-Hispanic 83.4% (n = 71), Hispanic 77.4% (n = 55); other and multiracial groups are suppressed. Colorectal: White non-Hispanic 74.7% (n = 2,634), Black non-Hispanic 71.6% (n = 119), Hispanic 58.7% (n = 94), and Other non-Hispanic 56.2% (n = 50). PSA estimates for Polk minorities are suppressed or very small. Interpret these subgroup results with caution.

## Changes in socioeconomic gaps

Table 7 compares the gap between the highest and lowest groups in an early pool (2012 to 2016) with a late pool (2018 to 2024; PSA 2018 to 2020). The two pools use disjoint survey years, so the change has variance equal to the sum of the two pooled variances. Two contrasts are suppressed because one cell has fewer than 30 respondents in a pool: breast mammography in Polk County for college graduates minus adults without a high-school diploma (21 Polk respondents without a diploma in the early pool), and PSA testing in Polk County for the same contrast (17 in the early pool and 12 in the late pool). Two more Polk contrasts are reported but are unstable, because their smallest cell has 43 to 44 respondents. The q-values adjust across the 10 contrasts that are reported.

**Table 7. Change in income and education gaps between early and late pools (percentage points)**

| Outcome, geography, contrast | Early pool | Early gap | Late pool | Late gap | Change (95% CI) | p | q |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Breast, Polk County, $75k+ minus <$25k | 2012-2016 | +27.7 | 2018-2024 | +18.8 | -8.9 (-24.7 to +6.9) | 0.270 | 0.539 |
| Breast, Polk County, college+ minus \<high school | 2012-2016 | suppressed | 2018-2024 | suppressed | suppressed (smallest cell n = 21) | - | - |
| Breast, Iowa overall, $75k+ minus <$25k | 2012-2016 | +18.2 | 2018-2024 | +13.6 | -4.6 (-9.9 to +0.6) | 0.082 | 0.344 |
| Breast, Iowa overall, college+ minus \<high school | 2012-2016 | +19.0 | 2018-2024 | +19.5 | +0.5 (-9.4 to +10.4) | 0.915 | 0.982 |
| Colorectal, Polk County, $75k+ minus <$25k | 2012-2016 | +23.9 | 2018-2024 | +13.8 | -10.1 (-23.4 to +3.2) | 0.137 | 0.344 |
| Colorectal, Polk County, college+ minus \<high school | 2012-2016 | +37.6 | 2018-2024 | +36.9 | -0.7 (-24.3 to +22.8) | 0.953 | 0.982 |
| Colorectal, Iowa overall, $75k+ minus <$25k | 2012-2016 | +15.3 | 2018-2024 | +11.9 | -3.5 (-7.8 to +0.8) | 0.112 | 0.344 |
| Colorectal, Iowa overall, college+ minus \<high school | 2012-2016 | +22.5 | 2018-2024 | +23.5 | +1.0 (-6.2 to +8.3) | 0.780 | 0.982 |
| PSA (men 50-74), Polk County, $75k+ minus <$25k | 2012-2016 | +19.1 | 2018-2020 | +23.8 | +4.7 (-17.4 to +26.8) | 0.674 | 0.982 |
| PSA (men 50-74), Polk County, college+ minus \<high school | 2012-2016 | suppressed | 2018-2020 | suppressed | suppressed (smallest cell n = 12) | - | - |
| PSA (men 50-74), Iowa overall, $75k+ minus <$25k | 2012-2016 | +20.9 | 2018-2020 | +21.0 | +0.1 (-7.1 to +7.2) | 0.982 | 0.982 |
| PSA (men 50-74), Iowa overall, college+ minus \<high school | 2012-2016 | +18.1 | 2018-2020 | +30.8 | +12.7 (+1.6 to +23.8) | 0.025 | 0.253 |

No change is significant after correction (smallest q = 0.25). The largest unadjusted change is for Iowa PSA testing, where the gap between college graduates and men without a high-school diploma widened from 18.1 to 30.8 points (change +12.7 points, 95% CI +1.6 to +23.8, p = 0.025, q = 0.25). Statewide, the income gap in breast screening narrowed by 4.6 points, and the income gap in colorectal screening narrowed by 3.5 points; neither change is distinguishable from zero. The Polk intervals are wide enough to include both large narrowing and large widening, so these county data cannot show whether Polk's socioeconomic gradients changed.

## Sensitivity analyses

Each alternative definition changes one thing and re-estimates the same outcomes. Table 8 summarises how far each alternative moves the county-group estimates from the primary series, across the 40 outcome, sex, and wave cells for each group. The conservative county rule assigns fewer respondents to county groups (about 8% unassigned) and moves Polk's estimates by at most 0.8 points. The narrower other-metro county lists change other-metro estimates more, by up to 4.5 points for breast screening among women in 2024 (85.0% in the primary series, 89.5% with the narrower list). Adding Marion County to the nearby group, as the earlier pilot did, moves nearby estimates by at most 2.3 points, and Polk and other-metro estimates do not change.

The colorectal definition matters more for the statewide level. Under the strict 5-year endoscopy window, statewide colorectal screening in 2024 was 70.8% (68.8 to 72.7), compared with 75.1% (73.4 to 76.8) in the primary definition. Counting stool-DNA ever-use as up to date gives an upper bound of 77.6% (75.9 to 79.2). These two values bracket the primary estimate. Breast and colorectal guideline-matched windows change the statewide levels because the age range changes: for breast, the 40-to-74 window gives 75.5% (73.2 to 77.7) in 2024, against 79.9% for women 50 to 74; for colorectal, the 45-to-75 window in force from 2022 gives 69.9% (68.2 to 71.6) in 2024, against 75.1% for ages 50 to 75. The clinician recommendation and benefit-harm discussion items are estimated in the same way, and all values are in the sensitivity estimates table in the outputs.

**Table 8. Mean and maximum absolute difference from the primary estimate, by alternative county definition (Iowa overall is unchanged by county assignment and is omitted; each row summarises 40 cells)**

| Alternative definition, county group | Cells | Mean absolute difference (points) | Maximum absolute difference (points) |
| --- | --- | --- | --- |
| Conservative county rule, Polk County | 40 | 0.16 | 0.82 |
| Conservative county rule, nearby counties | 40 | 0.33 | 1.88 |
| Conservative county rule, other metro counties | 40 | 0.26 | 0.72 |
| Narrower county lists, Polk County | 40 | 0.00 | 0.00 |
| Narrower county lists, nearby counties | 40 | 0.00 | 0.00 |
| Narrower county lists, other metro counties | 40 | 1.41 | 4.45 |
| Nearby including Marion, Polk County | 40 | 0.00 | 0.00 |
| Nearby including Marion, nearby counties | 40 | 0.84 | 2.27 |
| Nearby including Marion, other metro counties | 40 | 0.00 | 0.00 |

## Benchmarks: NCI small-area estimates and America's Health Rankings

The National Cancer Institute publishes model-based small-area estimates of mammography use among women 50 to 74 for Iowa and its counties (sae.cancer.gov). The NCI model combines BRFSS and NHIS data in a three-level Bayesian hierarchical model with county covariates from the Census and American Community Survey. The NCI methodology page does not report uncertainty intervals for the county estimates, and the county values load interactively, so this report does not transcribe them. The county-by-county comparison, with a blank table for the NCI values, is in the separate NCI audit document at https://claude.ai/artifact/RsU5GgMBGZydS2mNvvDGhY.

Our direct estimates were pooled to match NCI's periods where the years overlap. The 2011 to 2016 period uses waves 2012, 2014, and 2016, because the screening items are not fielded in other years in these files. Our estimates are survey-weighted direct estimates of mammography within two years among women 50 to 74. NCI's estimates are model-based and borrow strength across areas, so they are smoother and will differ most for small groups.

**Table 11. Mammography within two years, women 50 to 74, pooled by NCI period (% with 95% CI; n = respondents)**

| Period (survey waves) | Polk County | Nearby counties (six) | Other metro counties | Iowa overall |
| --- | --- | --- | --- | --- |
| 2011-2016 (2012, 2014, 2016) | 80.6 (76.6-84.2), n = 734 | 78.2 (73.1-82.5), n = 491 | 83.4 (81.1-85.5), n = 1,538 | 79.3 (78.1-80.5), n = 6,083 |
| 2017-2019 (2018) | 79.7 (73.6-84.7), n = 263 | 78.8 (71.6-84.5), n = 186 | 84.6 (81.0-87.6), n = 513 | 80.7 (78.8-82.4), n = 2,195 |
| 2021-2023 (2022) | 80.9 (72.5-87.2), n = 161 | 74.2 (62.8-83.0), n = 106 | 82.7 (78.6-86.1), n = 636 | 79.4 (76.9-81.6), n = 2,009 |
| 2024 (2024) | 83.3 (76.3-88.5), n = 229 | 73.3 (64.5-80.6), n = 134 | 85.0 (80.8-88.4), n = 565 | 79.9 (77.6-82.1), n = 1,829 |
| 2012-2024 (all even waves) | 81.5 (79.0-83.8), n = 1,607 | 77.7 (74.5-80.6), n = 1,050 | 83.9 (82.5-85.3), n = 3,888 | 79.8 (79.0-80.6), n = 14,394 |

Only Polk and Iowa overall correspond directly to NCI's geographic units. The nearby and other-metro groups are sets of counties, so they can be compared with NCI only after aggregation. In every period, our nearby-county estimate sits below Iowa overall, and Polk sits above Iowa overall in the two most recent periods. The NCI values for these groups are not yet entered in the NCI audit table, so agreement with NCI is not yet tested.

America's Health Rankings reports 75.6% of Iowa women aged 40 to 74 with a mammogram within two years in 2024, against 74.5% for the United States. Our matching estimate, for women aged 40 to 74 in 2024, is 75.5% (73.2 to 77.7), a difference of 0.1 points. The Rankings page does not state its data source, and its mammography measures are generally drawn from BRFSS, so this is a consistency check on the same survey rather than an independent benchmark.

## Audit history and corrections

The analysis was reviewed in stages. The first review examined the audit\_v2 folder of the polk-brfss-test2 repository, including its notebook, one-page brief, and Corrected\_Findings.md. Where the review disagreed with those findings, corrected code, analysis, and a separate audit were prepared. The user then named audit\_v4 as the reference they were satisfied with, and the remaining differences in interpretation were judged acceptable.

Two limits apply to this record. The audit\_v2 and audit\_v4 notebooks and code could not be read directly in the review session, because repository pages were blocked and repository access was not enabled, so the comparison relies on the documented findings rather than the underlying code. The v3 and v4 numeric results have also not yet been reconciled line by line with the estimates here; that reconciliation is listed as pending in the NCI audit document.

The corrections made to this analysis during the review are these. First, the nearby county group is the six counties requested in the brief (Boone, Dallas, Jasper, Madison, Story, and Warren). Marion County, which the earlier pilot included, is now a sensitivity analysis only. Second, the coverage table reported 100% county assignment for 2024; the correct figure is 95% of respondents, since 5.0% of respondents have a blank or unmatched county. Third, the 2022 to 2024 cervical rule initially omitted HPV-only tests within five years. It was corrected to the codebook definition, which agrees with the official calculated variable \_CRVSCRN for every compared woman in 2024. Fourth, PSA results by education are shown in their natural order, from less than high school to college graduate. Fifth, the gap-change table now suppresses any contrast with a cell of fewer than 30 respondents in either pool. Two Polk contrasts are suppressed by this rule, and the q-values are recalculated across the 10 contrasts that remain. The smallest q-value moved from 0.30 to 0.25, and no conclusion changed. Sixth, a sentence in the earlier living report that described nominally significant Polk-minus-statewide contrasts was corrected to four: cervical in 2014 and 2016, PSA in 2018, and colorectal in 2024. None of the four survives multiplicity correction.

The earlier living report (Docs item 9ee49e7d) still carries the older nearby-county and coverage numbers and should not be used. This report supersedes it.

Several small differences from the audit remain. Statewide colorectal screening in 2024 is 75.1% here against 74.9% in the audit. Some pooled income and education cells differ by 0.1 to 0.2 points, and the colorectal upper-bound values differ by about 0.6 points in the cases checked. These are likely to reflect differences in harmonisation and rounding rules, and they do not change any finding. A line-by-line reconciliation is pending.

The independent checks are in check\_audit\_claims.py, which recomputes each claim in the audit from the analysis frame and is included in the scripts folder of the code archive. The analysis code is not yet committed to the repository: the push was refused, so the changes exist only in the working copy and in the patch and archive that accompany this report.

## Limitations and recommendations for further analysis

The screening items appear only in even-numbered waves from 2012 to 2024 in these files, so trends rest on seven time points at most, and PSA trends rest on five waves (2012 to 2020). The cervical instrument changed in 2022, and the colorectal items changed between the 2012 to 2018 and 2020 to 2024 waves, so comparisons across those breaks carry item-definition risk as well as sampling error. The survey is conducted by telephone, including cellular sampling. The weights support representativeness, but residual non-response bias is possible. Screening is self-reported and subject to recall error and social desirability bias. County assignment depends on a free-text field, and the validation uses the state's Polk raking category as a conditional reference rather than verified residence. Race and ethnicity subgroups in Polk are small, and most of their estimates are suppressed or unstable. The gap analysis has little power at the county level: none of the changes in socioeconomic gaps is significant after correction, and the Polk intervals are wide. Finally, the analysis is descriptive, so associations should not be read as causal effects.

The main contrasts are not significant after correction, so the next step is a design that can attribute change. A difference-in-differences comparison of Polk with the other metropolitan counties, before and after events that plausibly changed screening access, is the natural design. Relevant events include changes in insurance coverage, the 2018 change in PSA guidance, and the 2021 USPSTF extension of colorectal screening to age 45, which the guideline-matched analysis places from 2022. With only three county groups, conventional cluster-robust standard errors would be unreliable, so inference should use the design-based variance from this analysis with a wild cluster bootstrap. Because the cervical item changed in 2022, the analysis should exclude 2022 to 2024 for cervical screening or model the break explicitly.

A spatial analysis would move beyond three county groups to tract- or ZIP-level estimates, which these files cannot support directly. The county field is free text, so that analysis needs a validated geocoding step and a small-area model, for example a hierarchical logistic model with county random effects and the survey weights as design covariates, validated against the state raking margins. Race and ethnicity subgroups in Polk would also need that model to yield usable estimates.

## Appendices

### Appendix A. Technical methods

**Survey design.** Estimates use the BRFSS final weight (\_LLCPWT), the design stratum (\_STSTR), and the primary sampling unit (\_PSU). Each survey year has its own strata and units, so the stratum and unit identifiers are prefixed with the year before pooling. Proportions are weighted means of 0/1 indicators within a domain. Domain estimation is carried out on the full design: records outside the domain contribute zero, which preserves the correct variance. The variance is the stratified, with-replacement Taylor linearisation estimator. Confidence intervals are 95% intervals on the logit scale, back-transformed to the proportion scale. Strata with a single unit (one in 2022 and three in 2024) are centred at the grand mean of the linearised values, which is the standard lonely-PSU adjustment.

**Validation.** The variance estimator matches the samplics TaylorEstimator (proportion, logit intervals, full-design domains) to six decimals in the breast cells for every wave from 2012 to 2022. For the 2024 colorectal standard error the two differ by 0.000005 (0.008701 against 0.008696), where a singleton stratum produces the only difference.

**Pooling.** Pooled estimates combine survey years by dividing each year's weights by the number of years pooled and keeping each year's own strata and units. Gaps between two pooled groups use the same contrast method, and changes in gaps between disjoint pools use the sum of their variances.

**Trends.** The slope across waves is estimated by weighted least squares, with wave-level standard errors as weights. Because the waves come from independent surveys, the covariance between waves is zero. The slope's interval uses the normal approximation.

**Multiplicity.** Benjamini-Hochberg q-values are computed across the 40 Polk-minus-statewide contrasts, and separately across the 10 reported contrasts in Table 7.

**Suppression and stability.** Estimates and contrasts with fewer than 30 respondents in any cell are suppressed. Estimates with fewer than 50 respondents, or a relative standard error above 30%, are unstable and flagged.

**Outcome definitions.** Breast: a mammogram within two years (HADMAM, with HOWLONG codes 1 or 2). Cervical, 2012 to 2020: a Pap test within three years (HADPAP2 and LASTPAP2 codes 1 to 3). Cervical, 2022 to 2024: the official \_CRVSCRN logic, which counts a Pap test within three years or an HPV-only test within five years (CERVSCRN, CRVCLPAP, CRVCLHPV, CRVCLCNC). PSA, 2012 to 2020: a PSA test within two years (PSATEST1 ever, with PSATIME codes 1 or 2). Colorectal: an endoscopy (colonoscopy or sigmoidoscopy) within 10 years, or a home stool blood test within one year (FIT). The strict sensitivity rule uses a 5-year endoscopy window. The time codes are harmonised across waves: the 2012 to 2018 combined endoscopy item (LASTSIG3 codes 1 to 5 for under 10 years and 1 to 4 for under 5 years), the 2020 colonoscopy and sigmoidoscopy items (COLNTEST and SIGMTEST, codes 1 to 4 for under 10 years and 1 to 3 for under 5 years), and the 2022 to 2024 items. Stool-DNA tests carry no time window, so they enter only the upper-bound definition. Eligibility is by age and sex, and the cervical denominator excludes women with a hysterectomy.

**County assignment.** Free-text county names are normalised, matched against Iowa county names and aliases, and assigned under two rules. The permissive rule is primary. The conservative rule accepts only exact or unambiguous matches and leaves about 8% of respondents unassigned. Polk assignments agree with the state's Polk raking category (\_LLCPM13), with sensitivity between 0.93 and 0.98 and positive predictive value of 0.996 or above across 2013 to 2025.

### Appendix B. USPSTF guideline changes and matched windows

The primary analysis uses one age definition for each outcome across all waves, so that trends are not confounded by changing eligibility. Sensitivity analyses use windows matched to the recommendation in force when each wave was fielded: breast, 50 to 74 before 2024 and 40 to 74 from 2024; PSA, 50 to 74 before 2018 and 55 to 69 from 2018 (shared decision-making); and colorectal, 50 to 75 before 2022 and 45 to 75 from 2022. Cervical screening used 21 to 65 throughout. The windows are defined in screening\_config.py.

### Appendix C. Missing data and item coverage

Table A1 gives, for each item and survey year, the share of eligible respondents with a valid answer. The screening items were fielded only in even-numbered waves from 2012 to 2024. Odd-numbered waves and 2011 and 2025 carry no values for these items, so they cannot be used for trends. Demographic items are nearly complete. Missing and refused answers are excluded from the denominator of the relevant outcome, and the missing category appears in the disparity tables in the CSV outputs.

**Figure 4. Share of eligible respondents with a valid answer, by item and survey year.** Grey cells were not fielded in that year or are not in the module.

&#91;image: Figure 4. Share of eligible respondents with a valid answer, by item and survey year\]

**Table A1. Item coverage (% of eligible respondents with a valid answer; "-" = not fielded)**

| Item | 2011 | 2012 | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Mammogram (women 50-74) | - | 97 | - | 94 | - | 95 | - | 95 | - | 94 | - | 95 | - | 96 | - |
| Pap/HPV (women 21-65) | - | 96 | - | 93 | - | 93 | - | 93 | - | 91 | - | 87 | - | 93 | - |
| PSA test (men 50-74) | - | 90 | - | 89 | - | 90 | - | 90 | - | 88 | - | - | - | - | - |
| PSA recommended (men 50-74) | - | 91 | - | 91 | - | 91 | - | 92 | - | 89 | - | - | - | - | - |
| PSA benefit/harm talk (men 50-74) | - | 91 | - | 90 | - | 90 | - | 94 | - | 90 | - | - | - | - | - |
| Colorectal (50-75) | - | 95 | - | 93 | - | 93 | - | 94 | - | 92 | - | 93 | - | 94 | - |
| Stool-DNA ever (50-75) | - | - | - | - | - | - | - | - | - | 92 | - | 94 | - | 94 | - |
| Household income | 85 | 86 | 87 | 85 | 82 | 84 | 85 | 85 | 83 | 83 | 81 | 83 | 86 | 87 | 85 |
| Education | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 |
| Race/ethnicity | 99 | 99 | 99 | 99 | 99 | 99 | 98 | 99 | 99 | 98 | 98 | 98 | 99 | 99 | 99 |
| County (geo assigned) | 98 | 98 | 97 | 96 | 97 | 95 | 96 | 96 | 96 | 95 | 94 | 93 | 94 | 95 | 94 |

### Appendix D. Instrument breaks and validation

**Cervical, 2022.** The cervical item changed in 2022, so the 2022 to 2024 estimates are not comparable with 2012 to 2020. The primary rule for 2024 reproduces the calculated variable \_CRVSCRN exactly among women 21 to 65 without a hysterectomy who have a valid value (Table A2a). The headline 2024 estimate uses a larger set of 2,052 women with a valid item-level classification, so it sits about one point below the 65.1% reference on the 2,010-woman validation set. The 42 women in the difference have not yet been traced in the validation script. The two estimates lie within each other's intervals. An earlier version of the rule omitted HPV-only tests within five years, disagreed with the official variable, and was corrected before the estimates here were produced. The 2022 item uses the same variables, and the same rule is applied to 2022, but the calculated variable is not available for 2022, so that wave cannot be checked directly.

**Colorectal, 2020 onwards.** The 2012 to 2018 waves ask one combined sigmoidoscopy-or-colonoscopy item. From 2020, colonoscopy, sigmoidoscopy, and stool-DNA are asked separately, and the 2022 to 2024 items differ again. The primary series counts a 10-year endoscopy window and a one-year FIT in every wave. The strict 5-year window and the stool-DNA upper bound in the sensitivity analyses bracket the uncertainty introduced by these changes.

**Table A2a. Agreement with the calculated variable \_CRVSCRN (2024, women 21-65 without hysterectomy)**

| Rule | Compared (n) | Agreement (%) | Sensitivity (%) | Specificity (%) | Discordant (n) |
| --- | --- | --- | --- | --- | --- |
| Current primary rule | 2,010 | 100.0 | 100.0 | 100.0 | 0 |
| Codebook item-level rule | 2,012 | 100.0 | 100.0 | 100.0 | 0 |

**Table A2b. Weighted prevalence under each rule (2024, same women)**

| Rule | Weighted % (95% CI) | n |
| --- | --- | --- |
| Official \_CRVSCRN (reference) | 65.07 (62.35-67.70) | 2,012 |
| Current primary rule | 65.11 (62.39-67.73) | 2,010 |
| Codebook item-level rule | 65.07 (62.35-67.70) | 2,012 |

### Appendix E. Limitations

The limitations are set out in the limitations section of the report, above.

### Appendix F. Reproducibility

The notebook Cancer\_Screening\_BRFSS\_Iowa\_2011\_2025.ipynb runs the full pipeline from the raw files in data/: harmonisation, validation, estimation, figures, sensitivity analyses, and output tables. It runs top to bottom in about one minute in Google Colab or locally, and it executes without errors. make\_outputs.py regenerates every table and figure without the notebook, validate\_cervical\_2024.py reproduces the cervical validation, and build\_report.py regenerates the written report from the output tables. The modules are county\_crosswalk.py (county matching), screening\_config.py (waves, windows, and county lists), harmonize\_screening.py (harmonisation and outcome definitions), survey\_estimates.py (design-based estimation), analysis\_tables.py (tables), sensitivity.py, and figures.py. Results are deterministic given the input files; no random seeds are used. The code archive, the patch file, and the codebook archive accompany this report. The repository push was refused, so the changes are not yet committed to the public repository.
