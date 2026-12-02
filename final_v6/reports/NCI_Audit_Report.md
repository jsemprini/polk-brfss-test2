# NCI benchmark audit of Iowa BRFSS
December 1, 2026. NCI data retrieved December 2, 2026 UTC.

## The results reproduce; external agreement is mixed
Both archived implementations reproduce: all 160 v3 and 160 v4 primary outcome rows, including denominators, prevalence, standard errors and confidence limits, match the saved tables to numerical precision (maximum difference below 1.5 × 10⁻¹⁴). This confirms reproducibility of the audited calculations. It does not establish that every measure estimates the same population quantity as NCI.

Recent statewide mammography is close to NCI: 79.4% versus 78.5% at ages 50–74. The reconstructed full CRC measure is 75.8% versus 73.7%. Three large discrepancies remain: Polk mammography at ages 50–74 (80.9% versus 58.0%), Polk guidance CRC (79.2% versus 67.6%), and Iowa Pap testing (50.3% versus 63.0%). The NCI values for recent Polk mammography, Pap, FOBT, colonoscopy and CRC were independently confirmed in NCI’s linked State Cancer Profiles exports.

| Measure | Polk direct | Polk NCI | Iowa direct | Iowa NCI |
| --- | --- | --- | --- | --- |
| Mammography 50–74 | 80.9 | 58.0 | 79.4 | 78.5 |
| Mammography 40+ | 66.9 | 61.9 | 71.4 | 69.3 |
| Pap within 3y¹ | 53.4 | 51.7 | 50.3 | 63.0 |
| Colonoscopy 10y | 75.1 | 62.9 | 69.9 | 64.8 |
| Guidance CRC | 79.2 | 67.6 | 75.8 | 73.7 |

Percentages. Direct estimates use BRFSS 2022; NCI estimates cover 2021–2023. Pap¹ uses the v4 no-hysterectomy denominator. Guidance CRC is a new reconstruction of NCI’s period-specific definition, distinct from v4’s primary common-test CRC series.

Across 40 overlapping geographic, period and measure comparisons, 26 point differences are within 5 percentage points and 34 pairs of published intervals overlap. These are descriptive checks, not a pass rate, a test of equivalence or evidence that one source is correct. Pap and FOBT retain denominator uncertainties described below. NCI combines NHIS, BRFSS and auxiliary data in a model; the estimates are related to, but different from, direct BRFSS estimates.

<!-- PAGEBREAK -->
## Scope and definition matching
The comparison retains the native v3/v4 series and separately reconstructs the NCI definitions. The [NCI methodology](https://sae.cancer.gov/nhis-brfss/methodology.html) describes its combined-survey model, including changes after 2011; its [FAQs](https://sae.cancer.gov/nhis-brfss/faqs.html) describe adjustment of county estimates to modeled state estimates. NCI is a useful external benchmark, with shared BRFSS inputs, rather than an independent validation sample.

| Published measure | Comparison used in this audit |
| --- | --- |
| Mammography | Within 2 years, women 50–74; women 40+ assessed separately. The default 40+ map is not the same denominator as 40–74. |
| Pap smear | Pap within 3 years, ages 21–65. v4 excludes reported hysterectomy; all-women sensitivity is provided because NCI’s measure page does not specify hysterectomy handling. |
| FOBT | Annual home test, ages 50–75, with a colonoscopy-10y exclusion. Conditional-denominator and joint-event interpretations are both tabulated. |
| Colonoscopy | Within 10 years, both sexes ages 50–75. Separate from any endoscopy. |
| Guidance CRC | 2011–2019: annual FOBT, colonoscopy 10y, or sigmoidoscopy 5y AND FOBT 3y. 2021–2023 adds timely DNA and CT testing and sigmoidoscopy 5y alone. |
| PSA | Within 1 year, men 55–69; native v3/v4 uses within 2 years at ages 50–74. Utilization, not screening compliance. |
| Endoscopy / CRC test ever | Published historical measures end in 2010. No temporal overlap with the supplied files beginning in 2011. |

| NCI period | BRFSS waves actually used |
| --- | --- |
| 2011–2016 | 2012, 2014, 2016 |
| 2017–2019 | 2018 |
| 2021–2023 | 2022 |

For PSA the NCI labels are 2012–2016 and 2018–2019, although the service stores them in its 2011–2016 and 2017–2019 tables. Screening questions are not available every year. The 2024/2025 files cannot validate an NCI series ending in 2023. NCI’s published CRC benchmarks combine sexes; they do not validate the local sex-specific CRC estimates. Nearby and other-metro groups also lack a directly matching NCI benchmark here.

<!-- PAGEBREAK -->
## Recent comparisons and remaining discrepancies
![Figure 1. Direct BRFSS 2022 and NCI 2021–2023 estimates. Definitions and denominator caveats are stated in the figure and preceding table.](../figures/01_recent_comparison.png)

The largest point difference is Polk mammography at ages 50–74: 22.9 percentage points. The direct 95% interval is 72.5–87.2; NCI publishes 56.9–59.2. Both the SAE service and State Cancer Profiles publish 58.0%. This verifies retrieval, not the underlying model’s accuracy.

For women 40+, the Polk gap is smaller: 66.9% direct versus 61.9% NCI. These two age-specific comparisons must remain distinct. A conservative county-name resolver changes Polk’s recent 50–74 estimate by only +0.5 points, so that sensitivity does not explain the 22.9-point gap. County selection and model assumptions remain possible contributors; the supplied evidence does not identify a cause.

<!-- PAGEBREAK -->
## Comparisons across the published periods
![Figure 2. Available BRFSS screening waves versus corresponding NCI periods. Pap and CRC definitions change across periods; connected points are not estimates of a common longitudinal trend.](../figures/02_period_comparison.png)

For mammography at ages 50–74, Polk differences are +3.4, +1.3 and +22.9 points across the three periods. Iowa differences are +5.1, +5.6 and +0.9 points. Earlier broad agreement does not resolve the recent Polk discrepancy.

For Pap-only testing, the recent Polk estimates are close (53.4% direct; 51.7% NCI), while Iowa differs by −12.7 points. In 2018, Iowa direct Pap testing instead exceeds NCI by 10.7 points. The 2022 instrument change and uncertainty about NCI’s hysterectomy handling prevent this from being treated as validation of a single continuous cervical-screening trend.

<!-- PAGEBREAK -->
## PSA discrepancies shrink after definition matching
![Figure 3. Native PSA utilization versus the one-year, age-55–69 reconstruction and NCI. Direct observations are 2012/2014/2016 and 2018.](../figures/03_psa_definition_bridge.png)

At ages 50–74 with a two-year lookback, native v3 and v4 estimate 48.9% in Polk and 51.4% in Iowa for the early period. Restricting to men 55–69 with a one-year lookback gives 39.2% and 44.9%; NCI gives 33.3% and 36.4%.

For 2018, the matched direct estimates are 29.2% in Polk and 36.8% in Iowa, compared with NCI’s 24.4% and 38.0% for 2018–2019. The statewide point difference is −1.2 points after matching. The early statewide difference remains +8.5 points. These are utilization measures and cannot confirm shared decision-making or individual screening appropriateness.

The code does not substitute the matched values into the historical v3/v4 reports. All native estimates, and their differences from NCI, remain in `native_v3_v4_vs_nci.csv` with explicit definition notes.

<!-- PAGEBREAK -->
## Denominator sensitivity and historical limits
The [NCI FOBT page](https://sae.cancer.gov/nhis-brfss/estimates/fobt.html) specifies annual home testing with an exclusion for colonoscopy within 10 years. It also states that a processing error in the 2017–2019 release was corrected in September 2025. This audit uses the currently served estimates and freezes their retrieval.

The website does not provide executable denominator code. The primary reconstruction interprets the exclusion as a conditional denominator: annual testing among respondents known not to have recent colonoscopy. A joint-event alternative instead measures annual testing AND no recent colonoscopy among all age-eligible respondents; an unrestricted annual-test alternative is also retained. None is selected because it happens to match NCI better.

| BRFSS 2022 construction | Polk (%) | Iowa (%) |
| --- | --- | --- |
| FOBT, conditional no-colonoscopy denominator | 6.0 | 9.3 |
| FOBT AND no colonoscopy, all ages 50–75 | 1.4 | 2.6 |
| FOBT, unrestricted ages 50–75 | 4.6 | 5.1 |
| NCI published FOBT, 2021–2023 | 5.5 | 5.9 |
| Pap 3y, reported no hysterectomy | 53.4 | 50.3 |
| Pap 3y, all women ages 21–65 | 50.4 | 47.0 |

| Historical NCI measure | 2004–2007 Polk / Iowa | 2008–2010 Polk / Iowa |
| --- | --- | --- |
| Ever endoscopy, ages 50+ | 48.3 / 52.0 | 69.0 / 62.4 |
| CRC ever / FOBT within 2y | 63.2 / 59.2 | 73.6 / 64.7 |

The endoscopy and CRC-ever links are accounted for above. Their definitions and periods cannot validate post-2011 colonoscopy or guidance-sufficient CRC. Complete historical intervals are in `historical_no_overlap.csv`.

<!-- PAGEBREAK -->
## Complete overlapping comparisons: Iowa
All percentages are shown as estimate (95% interval). Difference is direct minus NCI in percentage points. BRFSS sample sizes are unweighted, analyzed denominators.

### 2011-2016

| Measure | Direct (95% CI) | NCI (95% interval) | Δ pp | n |
| --- | --- | --- | --- | --- |
| Mammography 50–74 | 79.3 (78.1–80.5) | 74.2 (69.1–79.2) | +5.1 | 6083 |
| Mammography 40+ | 74.6 (73.5–75.7) | 69.6 (64.7–74.6) | +5.0 | 10039 |
| Pap within 3y¹ | 84.3 (83.0–85.5) | 81.5 (77.6–85.4) | +2.8 | 5959 |
| FOBT conditional² | 6.4 (5.5–7.4) | 4.0 (2.9–5.5) | +2.4 | 3566 |
| Colonoscopy 10y | 64.4 (63.3–65.5) | 61.3 (56.4–66.4) | +3.1 | 10861 |
| Guidance CRC | 66.9 (65.8–68.0) | 62.8 (57.9–67.7) | +4.1 | 10849 |
| PSA 1y, ages 55–69 | 44.9 (42.8–46.9) | 36.4 (32.1–41.0) | +8.5 | 2945 |

### 2017-2019

| Measure | Direct (95% CI) | NCI (95% interval) | Δ pp | n |
| --- | --- | --- | --- | --- |
| Mammography 50–74 | 80.7 (78.8–82.4) | 75.1 (70.1–80.0) | +5.6 | 2195 |
| Mammography 40+ | 74.1 (72.4–75.7) | 68.5 (63.2–73.9) | +5.6 | 3479 |
| Pap within 3y¹ | 81.0 (79.0–82.8) | 70.3 (67.3–73.2) | +10.7 | 2301 |
| FOBT conditional² | 8.5 (7.0–10.4) | 6.0 (4.8–7.5) | +2.5 | 1309 |
| Colonoscopy 10y | 67.9 (66.3–69.4) | 63.8 (58.9–68.7) | +4.1 | 4228 |
| Guidance CRC | 70.9 (69.3–72.4) | 66.2 (61.1–71.4) | +4.7 | 4226 |
| PSA 1y, ages 55–69 | 36.8 (33.9–39.9) | 38.0 (33.0–43.5) | -1.2 | 1241 |

### 2021-2023

| Measure | Direct (95% CI) | NCI (95% interval) | Δ pp | n |
| --- | --- | --- | --- | --- |
| Mammography 50–74 | 79.4 (76.9–81.6) | 78.5 (73.6–83.3) | +0.9 | 2009 |
| Mammography 40+ | 71.4 (69.3–73.4) | 69.3 (64.7–73.9) | +2.1 | 3322 |
| Pap within 3y¹ | 50.3 (47.4–53.1) | 63.0 (56.6–69.5) | -12.7 | 1919 |
| FOBT conditional² | 9.3 (7.3–11.7) | 5.9 (4.3–7.9) | +3.4 | 1066 |
| Colonoscopy 10y | 69.9 (68.1–71.7) | 64.8 (60.3–69.2) | +5.1 | 3997 |
| Guidance CRC | 75.8 (74.0–77.4) | 73.7 (68.9–78.6) | +2.1 | 3949 |

¹ Direct Pap uses reported no hysterectomy; NCI page does not specify its handling. ² FOBT uses a conditional denominator, with alternatives in the sensitivity table. PSA NCI periods are 2012–2016 and 2018–2019.

<!-- PAGEBREAK -->
## Complete overlapping comparisons: Polk

### 2011-2016

| Measure | Direct (95% CI) | NCI (95% interval) | Δ pp | n |
| --- | --- | --- | --- | --- |
| Mammography 50–74 | 80.6 (76.6–84.2) | 77.2 (74.8–79.6) | +3.4 | 734 |
| Mammography 40+ | 74.4 (70.7–77.7) | 74.0 (71.3–76.7) | +0.4 | 1158 |
| Pap within 3y¹ | 87.9 (84.5–90.7) | 84.5 (81.7–87.3) | +3.4 | 754 |
| FOBT conditional² | 5.4 (3.5–8.4) | 3.8 (2.5–5.5) | +1.6 | 386 |
| Colonoscopy 10y | 66.7 (63.3–69.8) | 64.5 (59.8–69.2) | +2.2 | 1274 |
| Guidance CRC | 68.7 (65.4–71.8) | 65.4 (59.5–71.3) | +3.3 | 1271 |
| PSA 1y, ages 55–69 | 39.2 (32.9–45.8) | 33.3 (23.1–46.0) | +5.9 | 288 |

### 2017-2019

| Measure | Direct (95% CI) | NCI (95% interval) | Δ pp | n |
| --- | --- | --- | --- | --- |
| Mammography 50–74 | 79.7 (73.6–84.7) | 78.4 (78.0–78.8) | +1.3 | 263 |
| Mammography 40+ | 76.0 (70.9–80.4) | 66.2 (57.9–74.2) | +9.8 | 406 |
| Pap within 3y¹ | 83.9 (78.8–88.0) | 74.2 (66.1–81.9) | +9.7 | 311 |
| FOBT conditional² | 5.8 (3.1–10.6) | 3.7 (2.1–6.3) | +2.1 | 147 |
| Colonoscopy 10y | 67.6 (62.8–72.1) | 66.6 (57.3–76.1) | +1.0 | 488 |
| Guidance CRC | 69.8 (65.1–74.2) | 68.3 (58.8–77.9) | +1.5 | 490 |
| PSA 1y, ages 55–69 | 29.2 (21.9–37.8) | 24.4 (16.5–33.7) | +4.8 | 132 |

### 2021-2023

| Measure | Direct (95% CI) | NCI (95% interval) | Δ pp | n |
| --- | --- | --- | --- | --- |
| Mammography 50–74 | 80.9 (72.5–87.2) | 58.0 (56.9–59.2) | +22.9 | 161 |
| Mammography 40+ | 66.9 (59.6–73.5) | 61.9 (54.0–69.8) | +5.0 | 289 |
| Pap within 3y¹ | 53.4 (45.6–61.1) | 51.7 (48.0–55.3) | +1.7 | 196 |
| FOBT conditional² | 6.0 (1.9–17.4) | 5.5 (2.8–9.0) | +0.5 | 77 |
| Colonoscopy 10y | 75.1 (69.2–80.2) | 62.9 (55.7–70.0) | +12.2 | 323 |
| Guidance CRC | 79.2 (73.5–84.0) | 67.6 (63.8–71.2) | +11.6 | 317 |

¹ Direct Pap uses reported no hysterectomy; NCI page does not specify its handling. ² FOBT uses a conditional denominator, with alternatives in the sensitivity table. PSA NCI periods are 2012–2016 and 2018–2019.

<!-- PAGEBREAK -->
## Technical appendix and audit disposition
The analysis reads all 124,819 records in the supplied 2011–2025 files, verifies their SHA-256 checksums, and uses the available even-year screening waves for comparison. Archived v3 and v4 code and saved tables are included. All 320 primary annual rows reproduce, including county groups and sex-specific CRC estimates; external comparisons are limited to Polk and Iowa where the geographic units correspond.

Direct estimates use _LLCPWT with the full annual _STSTR and _PSU design retained during domain estimation. Pooled strata and PSUs are nested within survey year, and weights are divided by the number of included waves. The weighted proportion is the sum of weighted positive responses divided by the sum of weights for valid domain responses. Taylor linearization sums PSU scores within strata; the inherited centered adjustment is used for singleton strata. Confidence intervals use a logit transformation and a normal 1.96 critical value. These reproduce the prior analytic convention; they are not NCI’s model intervals.

A composite is positive if any qualifying modality is positive and negative if all are known negative; otherwise it is missing. Counts, weighted missingness and extreme missing-response bounds are exported. Pre-2020 endoscopy questions identify the latest exam type, so cannot recover every prior colonoscopy. NCI’s restricted NHIS inputs and modeling code are not reproduced.

County assignment uses CPCOUNTY free text, not verified public county FIPS. Conservative parsing changes the 29 Polk reconstructions by less than 0.83 points. It does not resolve missing county data, frame coverage or the suitability of statewide weights for county estimates.

No independent-sample z-tests are performed: NCI and direct estimates share BRFSS inputs, and their covariance is unavailable. Interval overlap is descriptive and cannot establish equivalence. No local values are calibrated to NCI, and no NCI values are silently corrected. The exceptionally narrow published Polk mammography interval and the large recent point discrepancy warrant checking with NCI before treating either source as definitive for that county.

Numerical reproducibility is confirmed; external consistency is strongest for recent statewide mammography and CRC. The recent Polk mammography and CRC gaps and statewide Pap gap remain unresolved. The audit does not externally validate all v3/v4 findings.

### Sources and reproducibility
[Mammography](https://sae.cancer.gov/nhis-brfss/estimates/mammography.html). [Pap smear](https://sae.cancer.gov/nhis-brfss/estimates/pap-smear.html). [FOBT](https://sae.cancer.gov/nhis-brfss/estimates/fobt.html). [Colonoscopy](https://sae.cancer.gov/nhis-brfss/estimates/colonoscopy.html). [Endoscopy](https://sae.cancer.gov/nhis-brfss/estimates/endoscopy.html). [CRC test ever](https://sae.cancer.gov/nhis-brfss/estimates/crc.html). [Guidance sufficient CRC](https://sae.cancer.gov/nhis-brfss/estimates/guidance-sufficient-crc.html). [PSA](https://sae.cancer.gov/nhis-brfss/estimates/psa.html). 

The frozen service is `Public_SAE/BRFSS_RY2025/MapServer`; the release name is not a claim that estimates include survey year 2025. `sources/manifest.json` records all query URLs and hashes. Six recent Polk measures (18 numeric values including interval endpoints) agree exactly between the SAE service and State Cancer Profiles exports. `validation.json`, `reproduction_checks.csv` and `nci_source_crosscheck.csv` document verification. Run `audit.py`, `figures.py` and `build_reports.py`, or use the accompanying Colab notebook.
