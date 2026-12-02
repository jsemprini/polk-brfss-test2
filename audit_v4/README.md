# Cancer-screening audit v4: final corrected package

This folder finalizes the published `test_v3` revision against the cancer-screening `audit_v2` in this repository. The separate `jsemprini/polk-brfss-test` repository supplies pinned Iowa BRFSS data. Earlier folders are preserved.

Start with **reports/Final_Findings.pdf**, **reports/Audit_Report.pdf**, or **reports/One_Page_Brief.pdf**. Editable DOCX and Markdown versions accompany them. `REPORT.md` is generated from the same tables as the findings report.

## Resolved issues

- The disputed 72.2% Polk / 70.2% Iowa cervical figures reproduce as an age-specific Pap-or-HPV proxy. They do not estimate the stored `_CRVSCRN` variable. The bridge tables expose all definitions and denominators; unknown hysterectomy is excluded in corrected estimates.
- The 2014 PSA benefit/harm gap has q=0.00795 across its five waves and q=0.03656 across all 23 supplementary contrasts. Both are correct for different families.
- The corrected 2024 statewide common-test CRC estimate is 74.93%, rather than the upload's 75.14%. The main correction is a five-year sigmoidoscopy interval; unknown-exam-type classification also changes the denominator.
- Nearby means Boone, Dallas, Jasper, Madison, Story and Warren. Marion is a separate sensitivity. Other metros retain the seven-county definition; a four-metro sensitivity is separate.
- 2024 county assignment is 94.97% unweighted, not 100%. The unassigned weighted share is 5.78%.

## Reproduce

Open `Cancer_Screening_Audit_v4.ipynb` in Google Colab and run all cells. It embeds helpers and reference tables, downloads checksum-verified pinned public inputs, executes the corrected analysis, reproduces the uploaded revision, performs independent checks, and regenerates reports. It needs no unpublished frame cache or credentials. The delivered notebook contains outputs from running its exact code cells sequentially in one shared Python process. Local TCP/IPC socket restrictions prevented native Jupyter startup; Colab itself was not tested. This execution method is recorded in notebook metadata. `execute_notebook.py` reproduces that transparent fallback. PDF generation requires an external DOCX renderer; analysis and DOCX/Markdown generation do not.

For local execution, install requirements, then from this folder:

```bash
python analysis.py --download --data-dir data --out-dir outputs
python reproduce_update.py --data-dir data --out-dir outputs
python audit_checks.py --data-dir data --out-dir outputs
python build_reports.py --out-dir outputs --report-dir reports
python validate_delivery.py --out-dir outputs --report-dir reports
```

All source data are public, pinned to commit `b504a8979ef87bc128c07adb03f4cadcb2c29eea`. `source_versions.json`, `reference_v2/provenance.json` and `outputs/provenance.json` identify inputs and revisions. No raw respondent records are delivered.

## Checks and limitations

`outputs/tables/uploaded_table_reproduction.csv` records all 11 main uploaded tables reproducing at 1e-10 tolerance. `independent_engine_validation.csv` checks all 160 primary annual cells against an independent grouped-score estimator. The variance check, official-variable checks, definition bridges, response coverage, small-cell suppression and numerical-report checks are separate outputs. A common-sample agreement test does not establish identical missingness, clinical eligibility or measurement validity.

`reference_update/` is an archived reproduction target, not the corrected workflow. `reference_v2/` contains only the prior published table and provenance needed for portable comparisons. `analysis.py`, `audit_checks.py` and `build_reports.py` are the corrected workflow. Sample tables blank numeric estimates below 30 observations; counts and reliability flags remain. Data are descriptive, self-reported and limited by sparse local samples and the 2022 cervical instrument break.
