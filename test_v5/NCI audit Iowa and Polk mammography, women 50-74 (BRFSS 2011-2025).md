# NCI audit: Iowa and Polk mammography, women 50-74 (BRFSS 2011-2025)

Dec 1, 2026 · @Jason Semprini

## Bottom line

Our mammography definition matches NCI's: women 50 to 74 with a mammogram in the past two years. Our 2024 Iowa estimate for women 40 to 74 is 75.5% (95% CI 73.2 to 77.7). America's Health Rankings reports 75.6% for the same measure and year, so the two agree closely.

I could not retrieve NCI's own Iowa or Polk County values. The NCI page draws its county estimates interactively, and neither its text nor the pages it links to contain them. The direct comparison therefore stays open until those values are entered in Section 5. NCI's estimates are model-based and borrow strength across counties, so its Polk values should vary less than ours. Our Polk estimates for 2017 to 2023 rest on 161 to 263 respondents per period.

## How NCI's estimates differ from ours

The NCI page and its methodology page describe the method. The table sets each feature against our analysis and says what the difference means for the comparison.

| Feature | NCI (small-area estimates) | Our analysis | What it means for the comparison |
| --- | --- | --- | --- |
| Outcome | Ever had a mammogram, and the most recent one was within two years | Mammogram within two years (HADMAM with HOWLONG codes 1 or 2) | Same definition |
| Population | Women 50 to 74 from 2011 onward | Women 50 to 74 in all waves; women 40 to 74 in the 2024 sensitivity analysis | Same in the primary series |
| Data | BRFSS and NHIS combined | BRFSS only | NCI uses NHIS to correct BRFSS nonresponse; we do not |
| Method | Three-level hierarchical Bayesian model, with county covariates from the Census and American Community Survey | Design-based direct estimates with Taylor linearization; no model | NCI values are pulled toward model predictions, so small-county estimates can differ more |
| Periods | 2011 to 2016, 2017 to 2019, 2021 to 2023 | Even waves: 2012, 2014 and 2016 pooled; 2018; 2022; 2024 | Approximate matching; the 2024 wave is not in the period list I could read |
| Geography | States, health service areas, counties | Polk, six nearby counties, seven other metro counties, and Iowa overall | Our county groups are not NCI's units, so only Polk and Iowa overall match NCI units directly |
| Uncertainty | Not stated on the methodology page | 95% intervals on the logit scale | Interval definitions cannot yet be matched |

## Our estimates on NCI's period grid

The table pools our even-year waves to match NCI's periods as closely as the screening items allow. Each cell is the weighted percentage of women 50 to 74 with a mammogram in the past two years, with its 95% interval and the number of respondents. The 2011 to 2016 pool combines 2012, 2014 and 2016. The 2017 to 2019 and 2021 to 2023 periods are represented by 2018 and 2022 alone, so those cells rest on a single wave.

| Period (our waves) | Polk County | Nearby counties (six) | Other metro counties | Iowa overall |
| --- | --- | --- | --- | --- |
| 2011 to 2016 (2012, 2014, 2016) | 80.6 (76.6 to 84.2), n = 734 | 78.2 (73.1 to 82.5), n = 491 | 83.4 (81.1 to 85.5), n = 1,538 | 79.3 (78.1 to 80.5), n = 6,083 |
| 2017 to 2019 (2018) | 79.7 (73.6 to 84.7), n = 263 | 78.8 (71.6 to 84.5), n = 186 | 84.6 (81.0 to 87.6), n = 513 | 80.7 (78.8 to 82.4), n = 2,195 |
| 2021 to 2023 (2022) | 80.9 (72.5 to 87.2), n = 161 | 74.2 (62.8 to 83.0), n = 106 | 82.7 (78.6 to 86.1), n = 636 | 79.4 (76.9 to 81.6), n = 2,009 |
| 2024 | 83.3 (76.3 to 88.5), n = 229 | 73.3 (64.5 to 80.6), n = 134 | 85.0 (80.8 to 88.4), n = 565 | 79.9 (77.6 to 82.1), n = 1,829 |
| 2012 to 2024 (all even waves) | 81.5 (79.0 to 83.8), n = 1,607 | 77.7 (74.5 to 80.6), n = 1,050 | 83.9 (82.5 to 85.3), n = 3,888 | 79.8 (79.0 to 80.6), n = 14,394 |

In every period Polk's interval overlaps Iowa's, so no period separates Polk from the state. Other metro counties sit above Iowa in every period. The six nearby counties sit below Iowa in every period, most clearly in 2022 and 2024 (74.2% and 73.3%). Their intervals are wide, and this is the least stable of the four groups.

## Independent benchmark: America's Health Rankings, Iowa 2024

America's Health Rankings reports 75.6% for Iowa in 2024, and 74.5% for the United States. Its measure is the percentage of women aged 40 to 74 who reported a mammogram in the past two years. Our 2024 Iowa estimate for the same age group and measure is 75.5% (95% CI 73.2 to 77.7; n = 2,425). The difference is 0.1 points, well inside our interval.

The page does not state its data source, so I have not confirmed that it uses BRFSS. If it does, the check tests our weights and definition but not NCI's model. The age groups also differ: the benchmark is 40 to 74, and our 50 to 74 estimate for 2024 is 79.9%. The benchmark therefore supports the 40 to 74 sensitivity analysis rather than the primary series.

## NCI values still to enter

The NCI page loads its county and state estimates interactively, so I could not read them. Enter the NCI values in the blank cells below. Our values are already filled in from the regenerated outputs.

| Period | NCI Polk County | Our Polk County | NCI Iowa | Our Iowa |
| --- | --- | --- | --- | --- |
| 2011 to 2016 | to enter | 80.6 (76.6 to 84.2) | to enter | 79.3 (78.1 to 80.5) |
| 2017 to 2019 | to enter | 79.7 (73.6 to 84.7) | to enter | 80.7 (78.8 to 82.4) |
| 2021 to 2023 | to enter | 80.9 (72.5 to 87.2) | to enter | 79.4 (76.9 to 81.6) |

To fill the NCI cells, open the NCI mammography page at sae.cancer.gov and select the county-level view. Choose Iowa, then Polk County, then women 50 to 74 with a mammogram within two years, if that option is offered. Copy each period's estimate and interval. If only the 40-plus measure is available, record that in the cell and treat the comparison as approximate. NCI's county estimates are also released through State Cancer Profiles, which may show the same values in a table.

## Audit v3 and v4 reconciliation

I could not read the audit\_v3 or audit\_v4 folders. GitHub's robots rules block the folder listing for this session, and the file pages I could open gave summaries rather than tables. I therefore have no v3 or v4 numbers to set against NCI.

What I can check is the v2 numbers I reviewed earlier. Those agree with ours on breast screening (2024 Polk 83.3%, Iowa 79.9%; ages 40 to 74 at 77.7% and 75.5%) and on PSA. The 2024 Iowa cervical figure of 70.2% does not agree with BRFSS's calculated variable (65.1%), and the Iowa colorectal figure of 74.9% differs slightly from ours (75.1%). I cannot say whether v3 or v4 changed those numbers.

To complete this reconciliation, upload the audit\_v4 folder as a zip, or paste the Corrected\_Findings and one-page brief text. I will then add v3 and v4 columns beside our figures and NCI's.

## Next steps

- [ ] Enter NCI's Polk and Iowa values for 2011 to 2016, 2017 to 2019 and 2021 to 2023 in Section 5.
- [ ] Upload the audit\_v4 folder as a zip, or paste its results text, so v3 and v4 can be reconciled.
- [ ] Confirm whether America's Health Rankings draws this measure from BRFSS before citing the 2024 benchmark as a BRFSS check.
- [ ] Keep NCI's estimates as a comparison, not a replacement. Our direct Polk estimates remain the primary series, and any difference from NCI should be reported with both intervals.
