# Cancer-screening audit v4

December 1, 2026. Review of published test_v3 and audit v2.

## Judgment

The published test_v3 reproduces the previously attached revision: the ten analytical helper modules shared with the attachment are byte-identical, and all twelve published CSVs have the same numerical values. I agree with the six-county nearby definition and the county-coverage correction. I do not agree that the 72.2%/70.2% cervical figures are unreproducible or that the 75.1% colorectal figure should replace 74.9%. Those discrepancies can now be traced to explicit definitions. Both PSA q-values are correct for their stated testing families.

All 11 main uploaded CSV tables reproduce numerically at a 1e-10 tolerance. This verifies execution, not the clinical definitions. Audit v4 retains v2’s corrected outcome definitions, changes the primary nearby group to the six requested counties, adds a Marion sensitivity, and regenerates the findings from tables. It also exposes the denominator differences hidden by the uploaded cervical validation.

## Claim-by-claim resolution

| Claim | Decision | Evidence |
| --- | --- | --- |
| Cervical 72.2% Polk / 70.2% Iowa cannot reproduce | Disagree | Reproduced as age-specific Pap-or-HPV proxy, with reported no hysterectomy. It is not _CRVSCRN. |
| Stored _CRVSCRN gives 65.1% Iowa | Agree, with scope | 65.07% using the upload’s exclude-yes-only eligibility; 64.88% requiring HADHYST2=2. |
| Uploaded cervical rule matches on every validated record | Narrowly true | Shared classified sample agrees, but 36 eligible records are classified by the upload while the stored variable is missing. |
| PSA 2014 q about 0.008 versus 0.037 | Both correct | Five-wave family: 0.007948; all 23 supplementary contrasts: 0.036559. |
| CRC 2024 Iowa 75.1% versus 74.9% | Keep corrected 74.9% | The upload credits sigmoidoscopy 5–10 years ago; the corrected common-test window is 5 years. Unknown-type classification also changes the denominator. |
| Breast primary and 40–74 sensitivity | Agree | Primary is unchanged; expanded 2024 age cohort reproduces 77.7% Polk and 75.5% Iowa. |
| Six nearby counties; Marion sensitivity | Agree | Only nearby estimates change versus v2; maximum across all published outcome/sex cells 2.51 points. |
| County assignment about 95% in 2024 | Agree, unweighted | 94.97% assigned; unassigned 5.03% unweighted and 5.78% weighted. |
| No primary geographic or gap-change finding survives BH | Agree | Primary family: 40 contrasts, minimum q=0.279. Gap changes retain no q below .05. |

## Why the cervical numbers differ

The CDC _CRVSCRN SAS branches credit a recent Pap test, or recent HPV when no Pap test was reported. They do not credit the 3–5-year Pap-plus-HPV branch when Pap is also reported. The guideline-oriented proxy accepts a five-year HPV pathway at ages 30–65, including cotesting, and keeps unknown applicable pathways missing unless another pathway establishes a positive result. The stored variable is useful for code validation but is not an interchangeable gold standard for that clinical proxy. The [2018 USPSTF recommendation](https://www.uspreventiveservicestaskforce.org/uspstf/recommendation/cervical-cancer-screening) allows five-year HPV-based strategies at ages 30–65.

Among women 21–65 reporting no hysterectomy, 51 jointly classified records have Pap and HPV reported with the last screen in the 3–5-year timing category; the proxy credits them, while _CRVSCRN does not. Three other discordances involve HPV-only results at ages below 30, which the age-specific proxy does not credit. The upload also treats some unknown Pap/HPV patterns as negative. These are definitional and missingness differences, not a failure to reproduce 70.2%.

| Rule | Hysterectomy eligibility | Polk % | Polk n | Iowa % | Iowa n |
| --- | --- | --- | --- | --- | --- |
| Uploaded mixed rule | Exclude yes only | 63.83 | 352 | 64.05 | 2052 |
| Uploaded mixed rule | Require reported no | 63.67 | 339 | 63.96 | 1988 |
| Stored _CRVSCRN | Exclude yes only | 64.92 | 346 | 65.07 | 2012 |
| Stored _CRVSCRN | Require reported no | 64.53 | 335 | 64.88 | 1954 |
| Pap within 3 years | Exclude yes only | 62.57 | 348 | 63.85 | 2026 |
| Pap within 3 years | Require reported no | 62.08 | 337 | 63.62 | 1968 |
| Age-specific Pap/HPV | Exclude yes only | 72.32 | 329 | 70.35 | 1934 |
| Age-specific Pap/HPV | Require reported no | 72.19 | 319 | 70.24 | 1877 |

Agreement on a jointly classified subset does not establish agreement in denominators: the upload’s rule classifies 36 records whose stored _CRVSCRN is missing under strict eligibility. The literal CDC rule agrees with the stored variable on all 1,954 jointly classified strict-eligibility records. The script’s label “official” therefore needs qualification; its negative branch is not the complete CDC missingness logic. Unknown hysterectomy is also not evidence of an intact cervix.

## Why the colorectal numbers differ

| Definition | Polk % | Polk n | Iowa % | Iowa n |
| --- | --- | --- | --- | --- |
| Uploaded: sigmoidoscopy 10y | 79.487 | 475 | 75.141 | 3602 |
| Tighten sigmoidoscopy only | 79.487 | 475 | 74.940 | 3602 |
| Corrected common tests | 79.507 | 480 | 74.926 | 3617 |
| Expanded dated modalities | 81.052 | 479 | 77.019 | 3613 |

Tightening only the sigmoidoscopy window moves Iowa from 75.141% to 74.940%. The final unknown-exam-type treatment moves it to 74.926%, with 15 more classified records. Colonoscopy remains a ten-year pathway. The corrected Polk–Iowa difference is 4.581 points, rather than 4.345 under the upload. Three jointly classified 2024 observations differ in screening status because of sigmoidoscopy in the 5–10-year category. These are aggregated counts; respondent identifiers are not published.

Keeping county-unassigned respondents in Iowa overall is correct. Restricting to assigned counties changes both estimates and does not resolve the timing-definition dispute. The CRC bridge table retains both samples for inspection. Dated stool DNA and CT colonography also exist; the uploaded statement that those dates are unavailable is incorrect.

## Further corrections and confirmations

The uploaded primary no-hysterectomy rule includes unknown/refused hysterectomy answers. Audit v4 requires HADHYST2=2. PSA use is utilization rather than universal recommended screening. Small-cell suppression is enforced in public outputs. Three-valued OR keeps unresolved histories missing. County resolution remains a fallible reconstruction from respondent text; a raking-category cross-check cannot prove residence.

The published check script contains hard-coded /home/claude paths and requires an undistributed cached frame. Its claim checks reuse the original survey module. Audit v4 replaces that dependency with portable raw-data checks and compares the corrected estimator with a separate explicit grouped-score implementation. The maximum absolute mean and standard-error discrepancies across 160 primary cells are 1.1e-16 and 6.9e-18 on the proportion scale. Synthetic timing and missingness tests, full-design variance checks, source checksums, and notebook execution supplement this comparison; they do not validate self-report or clinical risk eligibility.

The test_v3 report also calls the across-wave estimator weighted least squares even though the code uses ordinary least squares. It retains obsolete claims that stool-DNA timing is unavailable. Its README and report link to outputs subfolders while the uploaded tables and figures are stored flat. Audit v4 corrects the methods language, supplies dated expanded test measures, and organizes generated outputs and report links consistently.

## Delivery and remaining limits

New files are confined to audit_v4 in polk-brfss-test2; earlier folders are preserved. REPORT.md is synchronized with the findings. Exact notebook cells were verified in one shared Python process. Local socket restrictions prevented native Jupyter startup; Colab itself was not tested.

Self-report, nonresponse, reconstructed county text, sparse groups, the 2022 instrument break and incomplete clinical histories remain limitations. Numerical reconciliation does not eliminate measurement uncertainty.

## Sources

Raw files: [Iowa BRFSS source snapshot b504a897](https://github.com/jsemprini/polk-brfss-test/tree/b504a8979ef87bc128c07adb03f4cadcb2c29eea/data). Audit v2: [reviewed audit-v2 snapshot 520411bb](https://github.com/jsemprini/polk-brfss-test2/tree/520411bb29ab817e098d3984fa64f047bb995e5d/audit_v2). The reviewed [test_v3 snapshot 8ebeb3ce](https://github.com/jsemprini/polk-brfss-test2/tree/8ebeb3ce8c322f835d728bf5afb4f8b8a03e2d48/test_v3) contains the same helpers and numerical CSV values as the attached update. File hashes are recorded in source_versions.json.

Cervical definitions were checked against the [CDC 2024 calculated-variable specification, pages 22–25](https://www.cdc.gov/brfss/annual_data/2024/pdf/2024-calculated-variables-version4-508.pdf), the [Iowa 2024 codebook](https://github.com/jsemprini/polk-brfss-test/blob/b504a8979ef87bc128c07adb03f4cadcb2c29eea/code/IA24CODE_LLCP_VER1.docx), and the [2018 USPSTF cervical recommendation](https://www.uspreventiveservicestaskforce.org/uspstf/recommendation/cervical-cancer-screening). Definitions concern the analyzed survey years, not individualized screening advice.
