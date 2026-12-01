# Iowa BRFSS cancer screening: audit v2

The original `test_v1` code reproduces exactly, but several clinical definitions, missing-value rules, and interpretations require correction. This folder is the completed independent audit and corrected analysis. The source `test_v1` files are preserved.

## Read the results

- [Audit report](reports/Audit_Report.pdf) — reproduced accuracies, flaws, quantified corrections, and validation.
- [Corrected findings and technical appendix](reports/Corrected_Findings.pdf) — full results, tables, figures, methods, and limitations.
- [One-page highlights brief](reports/One_Page_Brief.pdf).

Each report is also available as editable DOCX and Markdown in `reports/`.

## Reproduce the analysis

Open the [executed self-contained notebook](Iowa_BRFSS_Cancer_Screening_Audit_v2.ipynb), or [run it in Google Colab](https://colab.research.google.com/github/jsemprini/polk-brfss-test2/blob/main/audit_v2/Iowa_BRFSS_Cancer_Screening_Audit_v2.ipynb).

The notebook writes its embedded helper sources, downloads pinned raw inputs, runs the corrected workflow, reruns the delivered v1 program, checks original tables byte for byte, and regenerates reports. It does not rely on a helper folder being present on a moving branch. No token is required. Its final ZIP excludes raw respondent files and temporary original-analysis caches.

For a local run, from this folder:

```bash
python -m pip install -r requirements.txt
python analysis.py --download --data-dir data --out-dir outputs
python replicate_v1.py --data-dir data --out-dir outputs --cache-dir replication_cache
python build_reports.py --out-dir outputs --report-dir reports
```

The local workflow generates Markdown and DOCX. Delivered PDFs were rendered and visually reviewed separately; regeneration of PDF requires a document renderer such as LibreOffice.

## Scope and definitions

The 2011-2025 data contain 124,819 adults. The seven screening waves, 2012-2024 even years, contain 59,027 respondents before eligibility restrictions. PSA ends in 2020. Unfielded years are not interpolated or coded zero.

- Breast: mammogram within two years among women 50-74; 40-74 sensitivity in 2024.
- Cervical: Pap within three years among women 21-65 reporting no hysterectomy; separate age-eligible HPV five-year pathways from 2018, with a 2022 questionnaire break.
- PSA: testing within two years at ages 50-74 is utilization, not universal guideline compliance. A 55-69 sensitivity cohort and clinician-discussion measures are separate.
- CRC common tests: colonoscopy within ten years, sigmoidoscopy within five years, or stool blood testing within one year, ages 50-75. The expanded measure adds dated stool DNA within three years and CT colonography within five years from 2020. The age-window sensitivity expands to 45-75 from 2022.

The primary county resolver is inherited from v1 to isolate outcome corrections. Conservative assignment and the user's narrower example groups are sensitivity analyses. Reconstructed county groups remain uncertain; they are not a verified official FIPS measure. Final statewide survey weights do not guarantee calibration of every reconstructed local domain.

## Delivered outputs and checks

`outputs/tables/` includes annual weighted/unweighted prevalence, eligible/analyzed counts, pooled and annual disparities for all geographic groups, CRC by sex, explicit primary/supplementary contrasts, multiplicity adjustment, gap changes, age standardization, missing-outcome bounds, county and age-window sensitivities, and replication comparisons. Numeric screening estimates are blanked below 30 observations; counts and flags remain.

`variance_validation.csv` checks all 160 primary annual cells against a separate slow PSU-by-stratum formula. `statsmodels_mean_validation.csv` checks the weighted means with Statsmodels; survey standard errors use the explicit full-design Taylor implementation rather than an independent-observation variance. `official_variable_validation.csv` compares jointly classified records with CDC calculated variables, documenting the one recent unknown-exam-type exception. `quality_checks.json` records logic and timing checks. The executed notebook has no error outputs.

The 40 primary annual Polk-Iowa contrasts have no q-value below 0.05. This statement does not include the separate supplementary discussion-item family, where one historical contrast survives adjustment. Large crude income/education gradients do not establish causality, and gap changes are not significant after adjustment.

`replication_v1/` holds the unedited Python modules extracted from the audited ZIP. These are preserved for verification, not endorsed as corrected methods. Original unsuppressed subgroup estimates and obsolete clinical labels remain in that archived source; corrected public tables apply the stated suppression rule.

## Provenance

Data repository: [`jsemprini/polk-brfss-test`, commit b504a897](https://github.com/jsemprini/polk-brfss-test/tree/b504a8979ef87bc128c07adb03f4cadcb2c29eea).

Audit target: [`test_v1`, commit 77759d6](https://github.com/jsemprini/polk-brfss-test2/tree/77759d6b9fb110f7acd79a972f85a48686f37e61/test_v1).

`outputs/provenance.json` records input SHA-256 hashes, sizes, source commits, and runtime versions. `source_codebooks.csv` records the annual state codebooks reviewed. No credentials, raw respondent records, or caches are included in this folder. Statistical estimates are descriptive and based on the supplied public extracts.
