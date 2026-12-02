# NCI benchmark audit: highlights
December 1, 2026. Iowa and Polk County BRFSS versus published NCI small-area estimates.

**The calculations reproduce.** All 160 v3 and 160 v4 primary estimate rows match their saved prevalence, standard errors, confidence limits and denominators to numerical precision. External agreement is mixed, so the NCI comparison supports selected findings rather than validating the full analysis.

| Measure | Polk direct | Polk NCI | Iowa direct | Iowa NCI |
| --- | --- | --- | --- | --- |
| Mammography 50–74 | 80.9 | 58.0 | 79.4 | 78.5 |
| Mammography 40+ | 66.9 | 61.9 | 71.4 | 69.3 |
| Pap within 3y¹ | 53.4 | 51.7 | 50.3 | 63.0 |
| Colonoscopy 10y | 75.1 | 62.9 | 69.9 | 64.8 |
| Guidance CRC | 79.2 | 67.6 | 75.8 | 73.7 |

Percentages. Direct BRFSS uses 2022; NCI uses 2021–2023. Pap¹ is Pap-only among women reporting no hysterectomy; NCI’s page does not specify that exclusion. Guidance CRC is reconstructed using NCI’s definition, distinct from native v4 common-test CRC.

**Statewide mammography and CRC are close.** Differences are +0.9 and +2.1 percentage points. Polk mammography differs by +22.9 points, Polk guidance CRC by +11.6 points, and Iowa Pap testing by −12.7 points. Recent Polk NCI values were confirmed against NCI’s linked State Cancer Profiles exports. Conservative county parsing does not explain the large gaps.

**Definition matching matters.** NCI PSA is within 1 year at ages 55–69; native v3/v4 uses 2 years at ages 50–74. Matching reduces the early Iowa gap from +15.0 to +8.5 points and the 2018 gap from +1.8 to −1.2 points. FOBT retains conditional-denominator and joint-event alternatives because NCI does not publish its executable exclusion rule.

**Limits of the check.** The eight requested links are covered. Endoscopy and CRC-ever end in 2010, before the local files. Recent NCI series stop in 2023. NCI combines NHIS and BRFSS in a model, so agreement with direct BRFSS is not expected to be exact. The 40 overlapping comparisons include 34 overlapping interval pairs; overlap is not a test of equivalence. Large county discrepancies remain unresolved.

[Full report and reproducible package](https://github.com/jsemprini/polk-brfss-test2/tree/main/final_v6). Source URLs, frozen NCI data, comparison tables, figures, Python workflow and a Colab notebook are included.
