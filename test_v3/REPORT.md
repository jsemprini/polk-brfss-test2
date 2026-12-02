# Cancer screening among Iowa adults, BRFSS 2011-2025: Polk County, nearby counties, other metros, and Iowa

Survey-weighted prevalence of breast, cervical, prostate (PSA), and colorectal screening, with Polk-versus-statewide gaps, socioeconomic and racial/ethnic disparities, and sensitivity analyses. Source: public-use Iowa BRFSS files in `data/`. No individual identifiers or protected health information are included.

## Executive highlights

The Iowa BRFSS files contain 124,819 adult respondents from 2011 through 2025. The screening analyses use the 59,027 respondents in the seven waves that carry screening items (even-numbered years, 2012 to 2024), because the screening items are fielded only in those waves in these files, so the trend analysis uses seven waves for breast and colorectal screening, five for PSA (asked 2012-2020), and five comparable waves for cervical screening. All estimates are survey-weighted with the complex design (final weight, strata, and clusters), and 95% confidence intervals use Taylor linearisation.

**Breast screening is high and flat.** Among women 50-74, 79.9% of Iowa women were mammographically screened within two years in 2024, compared with 79.6% in 2012 (the statewide linear trend is +0.03 points per year, 95% CI -0.18 to +0.23). Polk County ran from 76.5% to 83.3%. Polk minus statewide differences range from -3.1 to +3.6 points, and none is statistically distinguishable from zero after multiplicity correction (smallest q = 0.63).

**Cervical screening fell sharply, partly because of an instrument change.** Statewide, the proportion of women 21-65 up to date fell from 87.1% in 2012 to 77.3% in 2020, a slope of -1.17 points per year (2012-2020). In 2022 the item changed, and estimates dropped to 50.1% statewide and 54.0% in Polk; the 2024 values are 64.1% statewide and 63.8% in Polk. The 2022-2024 values are not comparable with earlier waves, and the trend is reported on 2012-2020 only. Polk was higher than the state in 2014 (+5.7 points, 95% CI +1.1 to +10.3) and 2016 (+5.5 points), but these contrasts do not survive multiplicity correction (q = 0.32 and 0.43).

**PSA testing declined among men 50-74.** Statewide PSA use fell from 53.9% in 2012 to 36.3% in 2020 (-2.42 points per year), and Polk followed the same course, from 53.2% to 35.7% (-2.73 points per year). Polk was 8.0 points below the state in 2018 (95% CI 1.8 to 14.3 below, unadjusted p = 0.011), the largest Polk-statewide contrast in the PSA series, but it is not significant after correction (q = 0.32).

**Colorectal screening rose steadily, and Polk rose faster.** Among adults 50-75, the statewide proportion up to date increased from 66.5% in 2012 to 75.1% in 2024 (+0.74 points per year), and Polk increased from 66.3% to 79.5% (+1.09 points per year, 95% CI +0.60 to +1.57). The 2024 Polk-statewide difference of +4.3 points (95% CI +0.1 to +8.6) is the only contrast that reaches nominal significance at the 5% level in the colorectal series (p = 0.043), and it is not significant after correction (q = 0.43).

**Gradients by income and education are large; race and ethnicity estimates are limited by sample size.** Colorectal screening in Polk County was 59.8% among adults with household income below $25,000 and 79.2% among those with $75,000 or more; by education, it was 41.8% for adults without a high-school diploma and 79.2% for college graduates (statewide: 53.8% and 77.1%). PSA testing among Polk men shows a similar income gradient (30.3% versus 49.3%). Polk race and ethnicity subgroups other than White non-Hispanic are small; many estimates are suppressed or unstable and should not be interpreted.

**No Polk-statewide difference is statistically significant after correction for multiplicity.** Across 40 Polk-minus-statewide contrasts, the smallest Benjamini-Hochberg q-value is 0.32. The conservative county rule and narrower county lists leave Polk's estimates nearly unchanged (largest Polk change under the conservative rule: 0.8 points), and the smallest q-value under the conservative rule is 0.31. The socioeconomic gap in PSA testing among college graduates versus adults without a high-school diploma widened in Iowa overall (+12.7 points between 2012-2016 and 2018-2020, q = 0.30), which is also not significant after correction. Changes in other gaps are small and imprecise.


## 1. Data, study population, and methods

The analysis uses the public-use Iowa BRFSS files for 2011 through 2025, read directly from the repository. Each yearly file is harmonised to common variable definitions using the codebook for that year. Demographics are sex, age (top-coded at 80 by the state), race and ethnicity (five groups), household income (four groups), and education (four groups). County is assigned from the free-text county field with the validated rule from earlier audits; the county-group definitions follow the request, with Polk County (FIPS 153), nearby counties (Boone, Dallas, Jasper, Madison, Story, and Warren, as requested; Marion County is kept as a sensitivity analysis), other metropolitan counties (Black Hawk, Dubuque, Johnson, Linn, Pottawattamie, Scott, and Woodbury), and Iowa overall. The full method is in Appendix A.

Table 1 gives the study population by wave. Denominators are the number of respondents eligible for each outcome, before excluding those with missing answers.

**Table 1. Study population and eligible denominators by survey year**

| Survey year | Respondents | Women | Men | Polk | Nearby | Other metro | Unassigned | Breast denominator | Cervical denominator | PSA denominator | CRC denominator | Weighted adults (millions) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2012 | 7,166 | 4,226 | 2,940 | 783 | 631 | 1,965 | 174 | 1,998 | 2,149 | 1,454 | 3,562 | 2.345 |
| 2014 | 8,130 | 4,733 | 3,397 | 922 | 760 | 2,060 | 326 | 2,376 | 2,363 | 1,779 | 4,274 | 2.386 |
| 2016 | 7,257 | 4,052 | 3,204 | 909 | 676 | 1,700 | 353 | 2,030 | 1,942 | 1,669 | 3,803 | 2.419 |
| 2018 | 9,127 | 4,771 | 4,333 | 1,127 | 814 | 2,235 | 406 | 2,317 | 2,515 | 2,053 | 4,510 | 2.434 |
| 2020 | 9,663 | 5,030 | 4,633 | 951 | 644 | 2,773 | 464 | 2,421 | 2,580 | 2,158 | 4,707 | 2.440 |
| 2022 | 8,949 | 4,562 | 4,387 | 801 | 551 | 2,922 | 606 | 2,117 | 2,269 | 0 | 4,252 | 2.482 |
| 2024 | 8,735 | 4,449 | 4,286 | 1,236 | 663 | 2,655 | 439 | 1,911 | 2,214 | 0 | 3,826 | 2.514 |


## 2. Weighted screening prevalence by county group and wave

Table 2 gives survey-weighted prevalence with 95% confidence intervals for each outcome, sex, county group, and survey wave. Table 3 gives the unweighted percentage with the number of analysed respondents. Cells with fewer than 30 respondents are suppressed in the underlying data; none were suppressed among these series. Odd-numbered waves and 2011 and 2025 are not shown because the screening items were not fielded.

**Table 2. Mammogram within 2 years, women 50-74 (weighted %, 95% CI)**

| County group | 2012 | 2014 | 2016 | 2018 | 2020 | 2022 | 2024 |
|---|---|---|---|---|---|---|---|
| Polk County | 76.5 (69.7-82.2) | 84.4 (77.3-89.6) | 80.4 (72.2-86.7) | 79.7 (73.6-84.7) | 84.5 (77.8-89.4) | 80.9 (72.5-87.2) | 83.3 (76.3-88.5) |
| Nearby counties | 76.9 (68.3-83.8) | 84.2 (76.2-89.9) | 74.0 (63.9-82.1) | 78.8 (71.6-84.5) | 83.9 (76.1-89.5) | 74.2 (62.8-83.0) | 73.3 (64.5-80.6) |
| Other metro counties | 85.6 (82.0-88.6) | 82.9 (78.9-86.3) | 81.6 (76.6-85.7) | 84.6 (81.0-87.6) | 85.0 (81.7-87.7) | 82.7 (78.6-86.1) | 85.0 (80.8-88.4) |
| Iowa overall | 79.6 (77.5-81.6) | 80.8 (78.8-82.8) | 77.5 (75.1-79.8) | 80.7 (78.8-82.4) | 80.9 (78.9-82.8) | 79.4 (76.9-81.6) | 79.9 (77.6-82.1) |

**Table 2. Pap or HPV test within 3 years, women 21-65 (no hysterectomy) (weighted %, 95% CI)**

| County group | 2012 | 2014 | 2016 | 2018 | 2020 | 2022 | 2024 |
|---|---|---|---|---|---|---|---|
| Polk County | 86.9 (81.3-91.0) | 90.6 (84.2-94.5) | 87.0 (80.3-91.7) | 84.5 (79.5-88.4) | 75.8 (68.6-81.8) | 54.0 (46.2-61.6) | 63.8 (56.5-70.6) |
| Nearby counties | 92.0 (86.5-95.3) | 86.1 (78.1-91.6) | 78.7 (69.6-85.7) | 78.2 (70.8-84.1) | 77.5 (69.2-84.0) | 49.9 (39.6-60.3) | 61.0 (51.7-69.5) |
| Other metro counties | 89.2 (85.4-92.1) | 86.7 (82.4-90.1) | 84.9 (80.2-88.6) | 84.0 (80.2-87.2) | 80.8 (77.4-83.8) | 50.5 (45.5-55.5) | 65.6 (60.5-70.3) |
| Iowa overall | 87.1 (85.1-88.8) | 84.9 (82.8-86.8) | 81.6 (79.1-83.8) | 80.9 (78.8-82.7) | 77.3 (75.2-79.3) | 50.1 (47.3-53.0) | 64.1 (61.3-66.7) |

**Table 2. PSA test within 2 years, men 50-74 (weighted %, 95% CI)**

| County group | 2012 | 2014 | 2016 | 2018 | 2020 | 2022 | 2024 |
|---|---|---|---|---|---|---|---|
| Polk County | 53.2 (44.2-62.0) | 51.4 (42.4-60.3) | 42.9 (34.1-52.1) | 31.7 (25.5-38.7) | 35.7 (27.7-44.5) | - | - |
| Nearby counties | 49.2 (39.0-59.4) | 52.1 (43.0-61.2) | 58.4 (47.6-68.5) | 43.5 (35.1-52.2) | 31.0 (22.2-41.3) | - | - |
| Other metro counties | 58.1 (52.2-63.8) | 55.6 (49.7-61.3) | 49.2 (43.2-55.3) | 42.3 (37.1-47.6) | 38.7 (34.2-43.5) | - | - |
| Iowa overall | 53.9 (50.9-57.0) | 52.9 (50.0-55.8) | 47.3 (44.4-50.3) | 39.8 (37.3-42.2) | 36.3 (33.9-38.8) | - | - |

**Table 2. Colorectal screening up to date, both sexes 50-75 (weighted %, 95% CI)**

| County group | 2012 | 2014 | 2016 | 2018 | 2020 | 2022 | 2024 |
|---|---|---|---|---|---|---|---|
| Polk County | 66.3 (60.8-71.4) | 67.3 (61.6-72.6) | 73.8 (67.7-79.1) | 71.3 (66.6-75.6) | 74.0 (68.4-78.8) | 77.9 (72.2-82.8) | 79.5 (74.6-83.7) |
| Nearby counties | 66.4 (59.5-72.7) | 71.2 (64.9-76.8) | 75.5 (68.5-81.4) | 78.7 (73.8-83.0) | 75.8 (69.1-81.5) | 74.6 (67.4-80.8) | 78.5 (72.1-83.7) |
| Other metro counties | 72.2 (68.7-75.5) | 71.8 (68.2-75.1) | 73.7 (69.9-77.2) | 76.1 (73.0-78.9) | 76.5 (73.6-79.1) | 77.5 (74.4-80.3) | 80.8 (77.5-83.7) |
| Iowa overall | 66.5 (64.6-68.3) | 68.0 (66.2-69.8) | 68.8 (66.9-70.7) | 71.7 (70.2-73.2) | 72.2 (70.6-73.8) | 74.1 (72.3-75.8) | 75.1 (73.4-76.8) |

**Table 2. Colorectal screening up to date, men 50-75 (weighted %, 95% CI)**

| County group | 2012 | 2014 | 2016 | 2018 | 2020 | 2022 | 2024 |
|---|---|---|---|---|---|---|---|
| Polk County | 64.0 (55.3-71.9) | 69.2 (60.2-76.9) | 74.3 (65.6-81.4) | 68.6 (61.5-74.9) | 74.5 (65.7-81.7) | 76.4 (68.3-83.0) | 78.1 (70.9-83.9) |
| Nearby counties | 62.1 (51.9-71.3) | 69.3 (60.1-77.2) | 80.7 (71.2-87.6) | 79.2 (72.0-85.0) | 76.1 (65.7-84.2) | 73.2 (63.1-81.3) | 84.3 (74.4-90.9) |
| Other metro counties | 70.8 (65.3-75.8) | 68.8 (63.1-74.0) | 73.7 (67.9-78.7) | 74.4 (69.6-78.6) | 74.0 (69.6-78.0) | 77.2 (72.7-81.2) | 79.6 (74.5-83.9) |
| Iowa overall | 63.5 (60.6-66.3) | 66.6 (63.8-69.3) | 68.5 (65.7-71.2) | 69.0 (66.7-71.2) | 70.8 (68.4-73.0) | 73.1 (70.5-75.5) | 74.4 (71.8-76.8) |

**Table 2. Colorectal screening up to date, women 50-75 (weighted %, 95% CI)**

| County group | 2012 | 2014 | 2016 | 2018 | 2020 | 2022 | 2024 |
|---|---|---|---|---|---|---|---|
| Polk County | 68.3 (61.1-74.7) | 65.9 (58.2-72.8) | 73.4 (64.5-80.8) | 73.7 (67.3-79.3) | 73.5 (66.2-79.8) | 79.6 (70.8-86.2) | 81.1 (74.0-86.6) |
| Nearby counties | 71.5 (62.4-79.1) | 73.3 (64.5-80.6) | 69.7 (59.1-78.6) | 78.1 (70.9-83.9) | 75.5 (66.5-82.7) | 76.4 (65.0-84.9) | 73.6 (64.8-80.9) |
| Other metro counties | 73.6 (69.1-77.6) | 74.6 (70.1-78.6) | 73.8 (68.5-78.4) | 77.4 (73.3-81.1) | 78.7 (74.9-82.1) | 77.7 (73.3-81.6) | 81.9 (77.5-85.6) |
| Iowa overall | 69.3 (67.0-71.6) | 69.3 (67.0-71.6) | 69.1 (66.5-71.7) | 74.4 (72.3-76.3) | 73.6 (71.4-75.7) | 75.1 (72.6-77.5) | 75.9 (73.5-78.2) |

**Table 3. Unweighted percentage (number analysed) by series, county group, and wave**

| Series - county group | 2012 | 2014 | 2016 | 2018 | 2020 | 2022 | 2024 |
|---|---|---|---|---|---|---|---|
| Breast (women 50-74) - Polk County | 76.5 (230) | 83.9 (254) | 82.8 (250) | 81.4 (263) | 83.6 (220) | 78.9 (161) | 79.5 (229) |
| Breast (women 50-74) - Nearby counties | 76.9 (143) | 83.4 (181) | 77.2 (167) | 79.0 (186) | 82.7 (133) | 78.3 (106) | 73.1 (134) |
| Breast (women 50-74) - Other metro counties | 85.5 (516) | 83.6 (593) | 82.5 (429) | 83.4 (513) | 83.5 (636) | 82.1 (636) | 83.7 (565) |
| Breast (women 50-74) - Iowa overall | 79.7 (1,930) | 80.6 (2,228) | 79.2 (1,925) | 80.4 (2,195) | 81.1 (2,278) | 80.3 (2,009) | 79.8 (1,829) |
| Cervical (women 21-65) - Polk County | 86.5 (259) | 89.3 (262) | 87.8 (245) | 85.0 (320) | 77.6 (232) | 56.5 (200) | 64.2 (352) |
| Cervical (women 21-65) - Nearby counties | 90.0 (180) | 87.7 (211) | 80.6 (186) | 79.9 (209) | 78.0 (177) | 54.2 (120) | 61.5 (148) |
| Cervical (women 21-65) - Other metro counties | 90.1 (594) | 88.4 (604) | 84.7 (452) | 84.2 (609) | 81.9 (733) | 48.7 (690) | 66.3 (680) |
| Cervical (women 21-65) - Iowa overall | 86.9 (2,062) | 85.1 (2,186) | 82.6 (1,811) | 81.2 (2,348) | 78.1 (2,350) | 49.9 (1,969) | 64.2 (2,052) |
| PSA (men 50-74) - Polk County | 57.7 (142) | 56.0 (175) | 46.4 (168) | 34.8 (204) | 39.2 (158) | - | - |
| PSA (men 50-74) - Nearby counties | 54.9 (122) | 52.5 (162) | 60.3 (131) | 44.5 (173) | 34.0 (103) | - | - |
| PSA (men 50-74) - Other metro counties | 60.6 (353) | 58.8 (398) | 54.0 (354) | 44.4 (410) | 41.6 (526) | - | - |
| PSA (men 50-74) - Iowa overall | 58.0 (1,308) | 55.9 (1,591) | 50.4 (1,497) | 42.1 (1,846) | 39.3 (1,899) | - | - |
| Colorectal, both sexes - Polk County | 68.5 (391) | 71.0 (445) | 77.9 (443) | 73.8 (493) | 75.6 (397) | 77.2 (316) | 78.5 (475) |
| Colorectal, both sexes - Nearby counties | 70.2 (282) | 73.9 (348) | 76.4 (301) | 78.8 (372) | 77.2 (246) | 78.0 (232) | 81.0 (247) |
| Colorectal, both sexes - Other metro counties | 74.7 (905) | 74.4 (1,023) | 75.3 (821) | 76.7 (981) | 77.5 (1,209) | 78.4 (1,218) | 78.1 (1,045) |
| Colorectal, both sexes - Iowa overall | 69.0 (3,392) | 70.6 (3,972) | 71.4 (3,549) | 72.5 (4,258) | 73.6 (4,329) | 75.8 (3,941) | 74.8 (3,602) |
| Colorectal, men - Polk County | 65.8 (155) | 74.1 (189) | 76.3 (186) | 71.2 (226) | 78.0 (173) | 76.8 (155) | 77.3 (242) |
| Colorectal, men - Nearby counties | 67.4 (135) | 71.0 (162) | 79.7 (138) | 78.0 (182) | 77.3 (110) | 75.6 (123) | 86.8 (106) |
| Colorectal, men - Other metro counties | 74.1 (382) | 70.1 (422) | 75.5 (380) | 76.1 (451) | 75.3 (563) | 77.9 (578) | 75.8 (466) |
| Colorectal, men - Iowa overall | 66.7 (1,422) | 69.5 (1,688) | 70.1 (1,586) | 70.5 (2,000) | 72.1 (2,018) | 74.2 (1,905) | 73.0 (1,720) |
| Colorectal, women - Polk County | 70.3 (236) | 68.8 (256) | 79.0 (257) | 76.0 (267) | 73.7 (224) | 77.6 (161) | 79.8 (233) |
| Colorectal, women - Nearby counties | 72.8 (147) | 76.3 (186) | 73.6 (163) | 79.4 (189) | 77.2 (136) | 80.7 (109) | 76.6 (141) |
| Colorectal, women - Other metro counties | 75.1 (523) | 77.4 (601) | 75.1 (441) | 77.1 (528) | 79.4 (646) | 78.9 (640) | 80.0 (579) |
| Colorectal, women - Iowa overall | 70.6 (1,970) | 71.4 (2,284) | 72.5 (1,963) | 74.5 (2,248) | 74.9 (2,311) | 77.3 (2,036) | 76.4 (1,882) |


## 3. Figures

Figure 1 shows the time series for each outcome, with 95% confidence intervals by county group and a legend. The cervical panel shades 2022-2024, when the item changed. Figure 2 shows the Polk-minus-statewide difference by wave with its 95% interval; filled markers mark Benjamini-Hochberg q < 0.05. Figure 4 in Appendix C shows item coverage by year.

![Figure 1. Weighted screening prevalence with 95% CIs, Polk County, nearby counties, other metro counties, and Iowa overall](outputs/figures/fig1_trends.png)

![Figure 2. Polk County minus Iowa overall by survey wave, percentage points with 95% CI](outputs/figures/fig2_polk_gap.png)


## 4. Polk County versus statewide

Table 4 gives the Polk-minus-statewide difference by wave. The contrast accounts for the overlap between Polk and the state (survey_estimates.contrast). The q-values are Benjamini-Hochberg adjusted across all 40 contrasts in the table; none is below 0.05.

**Table 4. Polk County minus Iowa overall, percentage points (95% CI), p, and BH q-value**

| Series | gap | ci | p | q |
|---|---|---|---|---|
| Breast (women 50-74) / 2012 | -3.1 | (-8.9 to +2.6) | 0.287 | 0.633 |
| Breast (women 50-74) / 2014 | +3.6 | (-1.9 to +9.2) | 0.203 | 0.633 |
| Breast (women 50-74) / 2016 | +2.9 | (-3.8 to +9.6) | 0.398 | 0.723 |
| Breast (women 50-74) / 2018 | -1.0 | (-6.0 to +4.0) | 0.705 | 0.982 |
| Breast (women 50-74) / 2020 | +3.5 | (-1.7 to +8.8) | 0.186 | 0.633 |
| Breast (women 50-74) / 2022 | +1.5 | (-5.2 to +8.2) | 0.663 | 0.982 |
| Breast (women 50-74) / 2024 | +3.3 | (-2.4 to +9.0) | 0.251 | 0.633 |
| Cervical (women 21-65) / 2012 | -0.1 | (-4.6 to +4.3) | 0.948 | 0.982 |
| Cervical (women 21-65) / 2014 | +5.7 | (+1.1 to +10.3) | 0.016 | 0.321 |
| Cervical (women 21-65) / 2016 | +5.5 | (+0.2 to +10.7) | 0.041 | 0.429 |
| Cervical (women 21-65) / 2018 | +3.6 | (-0.5 to +7.8) | 0.086 | 0.492 |
| Cervical (women 21-65) / 2020 | -1.5 | (-7.5 to +4.4) | 0.609 | 0.974 |
| Cervical (women 21-65) / 2022 | +3.9 | (-3.1 to +10.8) | 0.273 | 0.633 |
| Cervical (women 21-65) / 2024 | -0.2 | (-6.6 to +6.1) | 0.946 | 0.982 |
| PSA (men 50-74) / 2012 | -0.7 | (-9.3 to +7.8) | 0.865 | 0.982 |
| PSA (men 50-74) / 2014 | -1.5 | (-9.9 to +7.0) | 0.733 | 0.982 |
| PSA (men 50-74) / 2016 | -4.5 | (-12.9 to +4.0) | 0.300 | 0.633 |
| PSA (men 50-74) / 2018 | -8.0 | (-14.3 to -1.8) | 0.011 | 0.321 |
| PSA (men 50-74) / 2020 | -0.6 | (-8.4 to +7.2) | 0.873 | 0.982 |
| Colorectal, both sexes / 2012 | -0.1 | (-5.1 to +4.9) | 0.958 | 0.982 |
| Colorectal, both sexes / 2014 | -0.7 | (-5.8 to +4.4) | 0.792 | 0.982 |
| Colorectal, both sexes / 2016 | +5.0 | (-0.3 to +10.3) | 0.064 | 0.492 |
| Colorectal, both sexes / 2018 | -0.4 | (-4.5 to +3.7) | 0.844 | 0.982 |
| Colorectal, both sexes / 2020 | +1.7 | (-3.0 to +6.4) | 0.474 | 0.825 |
| Colorectal, both sexes / 2022 | +3.9 | (-1.0 to +8.7) | 0.123 | 0.557 |
| Colorectal, both sexes / 2024 | +4.3 | (+0.1 to +8.6) | 0.043 | 0.429 |
| Colorectal, men / 2012 | +0.5 | (-7.4 to +8.4) | 0.903 | 0.982 |
| Colorectal, men / 2014 | +2.6 | (-5.3 to +10.4) | 0.523 | 0.872 |
| Colorectal, men / 2016 | +5.8 | (-1.6 to +13.1) | 0.125 | 0.557 |
| Colorectal, men / 2018 | -0.4 | (-6.6 to +5.8) | 0.900 | 0.982 |
| Colorectal, men / 2020 | +3.7 | (-3.6 to +11.1) | 0.320 | 0.633 |
| Colorectal, men / 2022 | +3.3 | (-3.4 to +10.1) | 0.332 | 0.633 |
| Colorectal, men / 2024 | +3.7 | (-2.2 to +9.7) | 0.221 | 0.633 |
| Colorectal, women / 2012 | -1.0 | (-7.4 to +5.3) | 0.752 | 0.982 |
| Colorectal, women / 2014 | -3.5 | (-10.1 to +3.2) | 0.304 | 0.633 |
| Colorectal, women / 2016 | +4.3 | (-3.3 to +11.8) | 0.269 | 0.633 |
| Colorectal, women / 2018 | -0.7 | (-6.2 to +4.8) | 0.812 | 0.982 |
| Colorectal, women / 2020 | -0.1 | (-6.2 to +6.1) | 0.983 | 0.983 |
| Colorectal, women / 2022 | +4.5 | (-2.6 to +11.6) | 0.215 | 0.633 |
| Colorectal, women / 2024 | +5.2 | (-0.7 to +11.1) | 0.085 | 0.492 |


## 5. Linear trends

Table 5 gives the linear trend in weighted prevalence across waves, in percentage points per year, with 95% confidence intervals. Wave-level standard errors are used, and the surveys are independent across years. Cervical trends use 2012-2020 only. The all-waves version, which mixes the instrument change into the slope, is in outputs/tables/trends_all_waves.csv.

**Table 5. Linear trend, percentage points per year (95% CI)**

| Series - county group | waves | slope | ci |
|---|---|---|---|
| Breast (women 50-74) / Polk County | 7 | +0.31 | (-0.29 to +0.91) |
| Breast (women 50-74) / Nearby counties | 7 | -0.37 | (-1.14 to +0.40) |
| Breast (women 50-74) / Other metro counties | 7 | +0.02 | (-0.33 to +0.36) |
| Breast (women 50-74) / Iowa overall | 7 | +0.03 | (-0.18 to +0.23) |
| Cervical (women 21-65) / Polk County | 5 | -1.42 | (-2.30 to -0.53) |
| Cervical (women 21-65) / Nearby counties | 5 | -1.85 | (-2.83 to -0.87) |
| Cervical (women 21-65) / Other metro counties | 5 | -0.98 | (-1.50 to -0.45) |
| Cervical (women 21-65) / Iowa overall | 5 | -1.17 | (-1.48 to -0.87) |
| PSA (men 50-74) / Polk County | 5 | -2.73 | (-4.09 to -1.38) |
| PSA (men 50-74) / Nearby counties | 5 | -2.26 | (-3.80 to -0.71) |
| PSA (men 50-74) / Other metro counties | 5 | -2.60 | (-3.44 to -1.76) |
| PSA (men 50-74) / Iowa overall | 5 | -2.42 | (-2.85 to -1.98) |
| Colorectal, both sexes / Polk County | 7 | +1.09 | (+0.60 to +1.57) |
| Colorectal, both sexes / Nearby counties | 7 | +0.77 | (+0.18 to +1.37) |
| Colorectal, both sexes / Other metro counties | 7 | +0.71 | (+0.40 to +1.02) |
| Colorectal, both sexes / Iowa overall | 7 | +0.74 | (+0.58 to +0.91) |
| Colorectal, men / Polk County | 7 | +1.01 | (+0.29 to +1.74) |
| Colorectal, men / Nearby counties | 7 | +1.24 | (+0.40 to +2.09) |
| Colorectal, men / Other metro counties | 7 | +0.77 | (+0.31 to +1.24) |
| Colorectal, men / Iowa overall | 7 | +0.85 | (+0.60 to +1.10) |
| Colorectal, women / Polk County | 7 | +1.18 | (+0.52 to +1.83) |
| Colorectal, women / Nearby counties | 7 | +0.33 | (-0.48 to +1.13) |
| Colorectal, women / Other metro counties | 7 | +0.65 | (+0.25 to +1.04) |
| Colorectal, women / Iowa overall | 7 | +0.64 | (+0.42 to +0.86) |


## 6. Disparities by income, education, and race and ethnicity

Table 6 gives pooled-wave estimates within Polk County and statewide. Breast and colorectal pools cover 2012-2024; cervical and PSA pools cover 2012-2020. Suppressed cells (n < 30) are shown without an estimate. Estimates flagged as unstable (n 30-49 or relative standard error above 30%) are marked.

**Mammogram within 2 years, women 50-74, by household income (pooled 2012-2024)**

| Level | Polk County | Iowa overall |
|---|---|---|
| <$25k | 66.4 (58.8-73.3) n=272 | 69.9 (67.6-72.1) n=2,550 |
| $25-49k | 82.7 (76.5-87.5) n=314 | 79.5 (77.8-81.1) n=3,339 |
| $50-74k | 78.8 (72.2-84.1) n=281 | 81.4 (79.4-83.2) n=2,341 |
| $75k+ | 89.8 (86.3-92.5) n=515 | 85.7 (84.4-87.0) n=3,894 |

**Mammogram within 2 years, women 50-74, by education (pooled 2012-2024)**

| Level | Polk County | Iowa overall |
|---|---|---|
| <High school | 57.8 (39.4-74.3) n=53 | 65.2 (60.3-69.8) n=610 |
| High school | 80.0 (74.9-84.3) n=398 | 77.8 (76.3-79.2) n=4,380 |
| Some college | 79.8 (75.2-83.8) n=497 | 80.6 (79.2-81.9) n=4,667 |
| College+ | 87.6 (84.4-90.2) n=658 | 84.5 (83.3-85.7) n=4,717 |

**Mammogram within 2 years, women 50-74, by race and ethnicity (pooled 2012-2024)**

| Level | Polk County | Iowa overall |
|---|---|---|
| White NH | 82.2 (79.6-84.5) n=1,421 | 80.2 (79.3-81.0) n=13,456 |
| Black NH | 83.4 (71.4-91.0) n=71 | 86.5 (79.7-91.2) n=236 |
| Other NH | suppressed (n=25) | 66.9 (55.6-76.6) n=117 |
| Multiracial NH | suppressed (n=15) | 70.9 (55.9-82.3) n=87 |
| Hispanic | 77.4 (60.7-88.4) n=55 | 77.9 (71.8-83.0) n=356 |

**Colorectal screening, both sexes 50-75, by household income (pooled 2012-2024)**

| Level | Polk County | Iowa overall |
|---|---|---|
| <$25k | 59.8 (53.6-65.8) n=430 | 62.0 (60.2-63.8) n=4,319 |
| $25-49k | 71.3 (66.5-75.7) n=576 | 69.1 (67.7-70.5) n=6,237 |
| $50-74k | 75.6 (70.7-79.9) n=481 | 72.3 (70.8-73.8) n=4,699 |
| $75k+ | 79.2 (76.3-81.8) n=1,136 | 76.1 (75.0-77.2) n=8,398 |

**Colorectal screening, both sexes 50-75, by education (pooled 2012-2024)**

| Level | Polk County | Iowa overall |
|---|---|---|
| <High school | 41.8 (31.2-53.2) n=115 | 53.8 (50.3-57.2) n=1,231 |
| High school | 69.2 (65.1-73.1) n=720 | 67.5 (66.3-68.6) n=8,696 |
| Some college | 75.1 (71.5-78.3) n=867 | 72.9 (71.8-74.0) n=8,188 |
| College+ | 79.2 (76.4-81.7) n=1,257 | 77.1 (76.1-78.1) n=8,897 |

**Colorectal screening, both sexes 50-75, by race and ethnicity (pooled 2012-2024)**

| Level | Polk County | Iowa overall |
|---|---|---|
| White NH | 74.7 (72.6-76.6) n=2,634 | 71.8 (71.2-72.5) n=25,173 |
| Black NH | 71.6 (60.5-80.6) n=119 | 71.7 (65.6-77.0) n=418 |
| Other NH | 56.2 (39.7-71.4) n=50 | 54.2 (46.7-61.5) n=259 |
| Multiracial NH | suppressed (n=28) | 69.0 (59.8-76.9) n=186 |
| Hispanic | 58.7 (44.4-71.7) n=94 | 54.0 (49.0-59.0) n=695 |

**PSA test within 2 years, men 50-74, by household income (pooled 2012-2020)**

| Level | Polk County | Iowa overall |
|---|---|---|
| <$25k | 30.3 (20.3-42.6) n=102 | 32.0 (29.0-35.2) n=1,219 |
| $25-49k | 38.7 (30.7-47.4) n=172 | 45.2 (42.6-47.8) n=1,844 |
| $50-74k | 38.9 (29.6-49.1) n=123 | 49.2 (46.4-52.0) n=1,551 |
| $75k+ | 49.3 (43.7-54.9) n=381 | 52.0 (49.8-54.1) n=2,798 |

**PSA test within 2 years, men 50-74, by education (pooled 2012-2020)**

| Level | Polk County | Iowa overall |
|---|---|---|
| <High school | suppressed (n=29) | 32.5 (27.3-38.3) n=362 |
| High school | 35.7 (28.6-43.6) n=205 | 41.1 (39.1-43.1) n=2,793 |
| Some college | 38.0 (31.3-45.1) n=238 | 47.0 (44.6-49.3) n=2,226 |
| College+ | 55.8 (50.1-61.3) n=375 | 55.5 (53.4-57.5) n=2,749 |

**PSA test within 2 years, men 50-74, by race and ethnicity (pooled 2012-2020)**

| Level | Polk County | Iowa overall |
|---|---|---|
| White NH | 45.3 (41.3-49.3) n=772 | 46.9 (45.6-48.2) n=7,643 |
| Black NH | suppressed (n=23) | 45.2 (34.1-56.9) n=96 |
| Other NH | suppressed (n=14) | 26.2 (17.2-37.7) n=87 |
| Multiracial NH | suppressed (n=11) | 38.1 (24.6-53.8) n=63 |
| Hispanic | suppressed (n=16) | 27.1 (19.4-36.5) n=142 |


Figure 3 shows the same disparities graphically for the three primary outcomes.

![Figure 3a. Mammography by income, education, and race and ethnicity](outputs/figures/fig3_disparities_breast.png)

![Figure 3b. Colorectal screening by income, education, and race and ethnicity](outputs/figures/fig3_disparities_crc.png)

![Figure 3c. PSA testing by income, education, and race and ethnicity](outputs/figures/fig3_disparities_psa.png)


## 7. Changes in socioeconomic gaps

Table 7 compares the gap between the highest and lowest groups in an early pool (2012-2016) with a late pool (2018-2024; PSA 2018-2020). Because the two pools use disjoint survey years, the change has variance equal to the sum of the two variances. The q-values are adjusted across all 12 contrasts in the table. No change is significant after correction (smallest q = 0.30).

**Table 7. Change in income and education gaps between early and late pools (percentage points)**

| Outcome, geography, contrast | early | early_gap | late | late_gap | change | p | q |
|---|---|---|---|---|---|---|---|
| breast / Polk County / $75k+ minus <$25k | 2012-2016 | +27.7 | 2018-2024 | +18.8 | -8.9 (-24.7 to +6.9) | 0.270 | 0.539 |
| breast / Polk County / College+ minus <High school | 2012-2016 | +36.9 | 2018-2024 | +24.5 | -12.5 (-50.0 to +25.1) | 0.516 | 0.884 |
| breast / Iowa overall / $75k+ minus <$25k | 2012-2016 | +18.2 | 2018-2024 | +13.6 | -4.6 (-9.9 to +0.6) | 0.082 | 0.327 |
| breast / Iowa overall / College+ minus <High school | 2012-2016 | +19.0 | 2018-2024 | +19.5 | +0.5 (-9.4 to +10.4) | 0.915 | 0.982 |
| Colorectal, both sexes / Polk County / $75k+ minus <$25k | 2012-2016 | +23.9 | 2018-2024 | +13.8 | -10.1 (-23.4 to +3.2) | 0.137 | 0.330 |
| Colorectal, both sexes / Polk County / College+ minus <High school | 2012-2016 | +37.6 | 2018-2024 | +36.9 | -0.7 (-24.3 to +22.8) | 0.953 | 0.982 |
| Colorectal, both sexes / Iowa overall / $75k+ minus <$25k | 2012-2016 | +15.3 | 2018-2024 | +11.9 | -3.5 (-7.8 to +0.8) | 0.112 | 0.330 |
| Colorectal, both sexes / Iowa overall / College+ minus <High school | 2012-2016 | +22.5 | 2018-2024 | +23.5 | +1.0 (-6.2 to +8.3) | 0.780 | 0.982 |
| PSA (men 50-74) / Polk County / $75k+ minus <$25k | 2012-2016 | +19.1 | 2018-2020 | +23.8 | +4.7 (-17.4 to +26.8) | 0.674 | 0.982 |
| PSA (men 50-74) / Polk County / College+ minus <High school | 2012-2016 | +25.1 | 2018-2020 | +50.6 | +25.6 (-2.5 to +53.6) | 0.074 | 0.327 |
| PSA (men 50-74) / Iowa overall / $75k+ minus <$25k | 2012-2016 | +20.9 | 2018-2020 | +21.0 | +0.1 (-7.1 to +7.2) | 0.982 | 0.982 |
| PSA (men 50-74) / Iowa overall / College+ minus <High school | 2012-2016 | +18.1 | 2018-2020 | +30.8 | +12.7 (+1.6 to +23.8) | 0.025 | 0.303 |


## 8. Sensitivity analyses

Table 8 summarises how far each alternative definition moves the county-group estimates from the primary series. The conservative county rule assigns fewer respondents to county groups (about 8% unassigned) and changes Polk's estimates by at most 0.8 points. The narrower county lists change other-metro estimates more; the largest change is +4.5 points for Breast (women 50-74) in 2024. Adding Marion County to the nearby group, as the earlier pilot did, changes nearby estimates by at most 2.3 points. Guideline-matched age windows, the strict 5-year colorectal window, the upper-bound colorectal definition (counting stool-DNA ever-use), and clinician recommendation and discussion items are estimated in the same way; their values are in outputs/tables/sensitivity_estimates.csv.

Statewide colorectal screening under the strict window was 70.8% in 2024 compared with 75.1% in the primary definition, and under the upper bound it was 77.6%. These bound the colorectal estimate between the two definitions.

**Table 8. Mean and maximum absolute difference from the primary estimate, by alternative county definition (Iowa overall is unchanged by county assignment and is omitted)**

| Alternative definition / county group | Cells | Mean absolute difference (points) | Maximum absolute difference (points) |
|---|---|---|---|
| Conservative county rule / Polk County | 40.0 | 0.16 | 0.82 |
| Conservative county rule / Nearby counties | 40.0 | 0.33 | 1.88 |
| Conservative county rule / Other metro counties | 40.0 | 0.26 | 0.72 |
| Narrower county lists / Polk County | 40.0 | 0.0 | 0.0 |
| Narrower county lists / Nearby counties | 40.0 | 0.0 | 0.0 |
| Narrower county lists / Other metro counties | 40.0 | 1.41 | 4.45 |
| Nearby including Marion / Polk County | 40.0 | 0.0 | 0.0 |
| Nearby including Marion / Nearby counties | 40.0 | 0.84 | 2.27 |
| Nearby including Marion / Other metro counties | 40.0 | 0.0 | 0.0 |


## 9. Recommendations for further analysis

The analysis is descriptive, and the main contrasts are not significant after correction, so the next step is a design that can attribute change. Two designs are natural. A difference-in-differences comparison of Polk with the other metropolitan counties before and after events that plausibly changed screening access (for example, changes in insurance coverage, the 2018 change in PSA guidance, and the colorectal age extension of 2021) would use the same survey weights, with standard errors clustered by county group and the design-based variance from this analysis. Because the cervical item changed in 2022, any such analysis should exclude 2022-2024 for cervical screening or model the break explicitly.

A spatial analysis would move beyond the three county groups to tract- or ZIP-level estimates, which these files cannot support directly. The county assignment is free text, so a spatial model would need a validated geocoding step and a small-area estimation model (for example, a hierarchical logistic model with county random effects and the weights as design covariates), validated against the state raking margins. Racial and ethnic subgroups in Polk are too small for direct estimates and would also require that model.


## Appendix A. Technical methods

**Survey design.** Estimates use the BRFSS final weight (`_LLCPWT`), the design stratum (`_STSTR`), and the primary sampling unit (`_PSU`). Each survey year has its own strata and units, so the stratum and unit identifiers are prefixed with the year before pooling. Proportions are estimated as weighted means of 0/1 indicators within a domain, with domain estimation carried out on the full design: records outside the domain contribute zero, which preserves the correct variance. The variance is the stratified, with-replacement Taylor linearisation estimator. Confidence intervals are 95% intervals on the logit scale, back-transformed to the proportion scale. Strata that contain a single unit (one in 2022 and three in 2024) are centred at the grand mean of the linearised values, which is the standard lonely-PSU adjustment.

**Validation.** The variance estimator matches the samplics TaylorEstimator (proportion, logit intervals, full-design domains) to six decimals in the breast cells for every wave from 2012 to 2022. For the 2024 colorectal standard error the two differ by 0.000005 (0.008701 versus 0.008696), where a singleton stratum produces the only difference.

**Pooling.** Pooled estimates combine survey years by dividing each year's weights by the number of years pooled and keeping each year's own strata and units. Gaps between two pooled groups use the same approach (`survey_estimates.contrast`), and changes in gaps between disjoint pools use the sum of their variances.

**Trends.** The slope across waves is estimated by weighted least squares with wave-level standard errors as weights. Because the waves come from independent surveys, the covariance between waves is zero. The slope's confidence interval uses the normal approximation.

**Multiplicity.** Benjamini-Hochberg q-values are computed across all Polk-minus-statewide contrasts in Table 4 (and across the contrasts in Table 7 separately).

**Suppression and stability.** Estimates with n < 30 respondents are suppressed. Estimates with n < 50 or a relative standard error above 30% are unstable.

**Outcome definitions.** Breast: a mammogram within two years (`HADMAM` with `HOWLONG` 1 or 2; `HADMAM` is an ever-had item). Cervical, 2012-2020: a Pap test within three years (`HADPAP2` and `LASTPAP2` codes 1-3). Cervical, 2022-2024: the official `_CRVSCRN` logic, with a Pap test within three years or an HPV-only test within five years (`CERVSCRN`, `CRVCLPAP`, `CRVCLHPV`, `CRVCLCNC`). PSA (2012-2020 waves): a PSA test within two years (`PSATEST1` ever and `PSATIME` codes 1-2, within 2 years). Colorectal: an endoscopy (colonoscopy or sigmoidoscopy) within 10 years, or a home stool blood test within 1 year (FIT). The strict sensitivity rule uses a 5-year endoscopy window. The codebook time scales are harmonised across waves: the 2012-2018 combined endoscopy item (`LASTSIG3` codes 1-5 for under 10 years, 1-4 for under 5 years), the 2020 colonoscopy and sigmoidoscopy items (`COLNTEST` and `SIGMTEST`, codes 1-4 for under 10 years, 1-3 for under 5 years), and the 2022-2024 items. Stool-DNA tests carry no time window, so they enter only the upper-bound sensitivity definition. Eligibility is age and sex, with the cervical denominator excluding women with a hysterectomy.

**County assignment.** Free-text county names are normalised, matched against Iowa county names and aliases, and assigned under two rules. The permissive rule is primary. The conservative rule accepts only exact or unambiguous matches and leaves about 8% of respondents unassigned. The primary assignment agrees with the earlier audit in every record, and Polk assignments agree with the state's own Polk raking category (`_LLCPM13`) with sensitivity between 0.93 and 0.98 and positive predictive value of 0.996 or above across 2013-2025.


## Appendix B. USPSTF guideline changes and matched windows

The primary analysis uses one age definition for each outcome across all waves, so that the trend is not confounded by changing eligibility. Sensitivity analyses use windows matched to the recommendation in force when each wave was fielded: breast, 50-74 before 2024 and 40-74 from 2024; PSA, 50-74 before 2018 and 55-69 from 2018 (shared decision-making); colorectal, 50-75 before 2022 and 45-75 from 2022 for the age extension, and 50-75 in the primary series. Cervical screening used 21-65 throughout. These windows are in `screening_config.py`.


## Appendix C. Missing data and item coverage

Table 9 gives, for each item and survey year, the share of eligible respondents with a valid answer. The screening items were fielded only in even-numbered waves from 2012 to 2024; odd-numbered waves and 2011 and 2025 carry no values for these items, so they cannot be used for trends. Demographic items are nearly complete. Missing and refused answers are excluded from the denominator of the relevant outcome; the missing category appears in the disparity tables in the CSV outputs but is not shown in Table 6.

![Figure 4. Share of eligible respondents with a valid answer, by item and year](outputs/figures/fig4_coverage.png)

**Table 9. Item coverage (% of eligible respondents with a valid answer; "-" = not fielded)**

| Item | 2011 | 2012 | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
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


## Appendix D. Instrument breaks

**Cervical, 2022.** The cervical item changed in 2022. The 2022-2024 estimates are not comparable with 2012-2020. Table 10 shows that the primary rule for 2024 reproduces the calculated variable `_CRVSCRN` exactly among women 21-65 without a hysterectomy with a valid value (agreement 100.0%, sensitivity 100.0%, specificity 100.0%, n = 2,010). The earlier version of the rule had omitted HPV-only tests within five years; that version disagreed with the official variable for 36 women and overstated 2024 by about 1.9 points. The 2022 item uses the same variables, and the same rule is applied to 2022, but the calculated variable is not available for 2022 to check it directly.

**Colorectal, 2020 onwards.** The 2012-2018 waves ask one combined sigmoidoscopy-or-colonoscopy item; from 2020 colonoscopy, sigmoidoscopy, and stool-DNA items are asked separately, and the 2022-2024 items differ again. The primary series counts a 10-year endoscopy window and a 1-year FIT in every wave. The strict 5-year window and the stool-DNA upper bound in Section 8 bracket the uncertainty that the item changes and the undated stool-DNA item introduce.

**Table 10a. Agreement with the calculated variable _CRVSCRN (2024, women 21-65 without hysterectomy)**

| Rule | Compared (n) | Agreement (%) | Sensitivity (%) | Specificity (%) | Discordant (n) |
|---|---|---|---|---|---|
| current primary rule | 2,010 | 100.0 | 100.0 | 100.0 | 0 |
| codebook item-level rule | 2,012 | 100.0 | 100.0 | 100.0 | 0 |

**Table 10b. Weighted prevalence under each rule (2024, same women)**

| Rule | Weighted % (95% CI) | n |
|---|---|---|
| official _CRVSCRN (reference) | 65.07 (62.35-67.70) | 2,012 |
| current primary rule | 65.11 (62.39-67.73) | 2,010 |
| codebook item-level rule | 65.07 (62.35-67.70) | 2,012 |


## Appendix E. Limitations

Screening items are present only in even-numbered waves from 2012 to 2024 in these files; trends therefore rest on seven time points or fewer. The cervical instrument changed in 2022, and the colorectal items changed between the 2012-2018 and 2020-2024 waves, so cross-period comparisons carry item-definition risk as well as sampling error. Telephone survey data (including cellular telephone sampling) rely on weights for representativeness; residual non-response bias is possible. Screening is self-reported and subject to recall and social desirability bias. County assignment depends on a free-text field, and the validation uses the state's own Polk margin, which is a conditional reference rather than verified residence. Race and ethnicity subgroups within Polk are small. The analysis is descriptive, and associations should not be read as causal effects.


## Appendix F. Reproducibility

The notebook `Cancer_Screening_BRFSS_Iowa_2011_2025.ipynb` runs the full pipeline from the raw files in `data/`: harmonisation, validation, estimation, figures, sensitivity analyses, and output tables. It runs top to bottom in about one minute in Google Colab or locally. `make_outputs.py` regenerates every table and figure without the notebook; `validate_cervical_2024.py` reproduces the cervical validation; `build_report.py` regenerates this report from the output tables. The module files are `county_crosswalk.py` (county matching), `screening_config.py` (waves, windows, county lists), `harmonize_screening.py` (harmonisation and outcome definitions), `survey_estimates.py` (design-based estimation), `analysis_tables.py` (tables), `sensitivity.py`, and `figures.py`. Random seeds are not used; all results are deterministic given the input files.
