# External NCI benchmark audit, final_v6

This package compares the **test_v3** and **audit_v4** Iowa BRFSS analyses with all eight requested NCI small-area-estimate pages. It adds an external benchmark audit; it preserves the earlier implementations and estimates.

- [Audit report, PDF](reports/NCI_Audit_Report.pdf) · [Word](reports/NCI_Audit_Report.docx) · [Markdown](reports/NCI_Audit_Report.md)
- [One-page brief, PDF](reports/One_Page_Brief.pdf) · [Word](reports/One_Page_Brief.docx) · [Markdown](reports/One_Page_Brief.md)
- [Executed notebook](NCI_Benchmark_Audit.ipynb) · [Open in Colab](https://colab.research.google.com/github/jsemprini/polk-brfss-test2/blob/main/final_v6/NCI_Benchmark_Audit.ipynb)
- [40 overlapping comparisons](tables/nci_comparison.csv) · [Native v3/v4 versus NCI](tables/native_v3_v4_vs_nci.csv)

## Findings

The 160 v3 and 160 v4 primary annual rows reproduce, including denominators, prevalence, standard errors and confidence limits (maximum absolute difference <1.5e-14). Recent statewide mammography at ages 50–74 is 79.4% direct versus 78.5% NCI; reconstructed full CRC is 75.8% versus 73.7%.

Large differences remain for recent Polk mammography at ages 50–74 (80.9% direct versus 58.0% NCI), Polk guidance CRC (79.2% versus 67.6%), and statewide Pap testing (50.3% versus 63.0%). The six recent Polk NCI measures were independently cross-checked against State Cancer Profiles exports: all 18 values, including interval endpoints, agree. These are real published discrepancies, not blank placeholders or values inferred from a chart.

Comparisons use BRFSS 2022 against NCI 2021–2023, BRFSS 2018 against NCI 2017–2019, and pooled BRFSS 2012/2014/2016 against NCI 2011–2016. PSA's NCI labels are 2012–2016 and 2018–2019. NCI combines NHIS and BRFSS in a model, so its estimates do not have the same interpretation as direct BRFSS estimates.

Definition matching reduces PSA gaps. Pap hysterectomy scope and the executable FOBT colonoscopy-exclusion rule are not fully specified on NCI's measure pages; alternatives remain explicit. Historical endoscopy and CRC-ever measures end in 2010 and cannot validate the supplied post-2011 data. Native v3/v4 estimates remain separately available. Interval overlap is descriptive and is not an equivalence test.

## Reproduce

Python 3.12 was used. The raw CSV files are downloaded from the immutable source-data commit and verified by SHA-256. Existing copies may be reused. No GitHub credentials are required to run the public workflow.

```bash
python -m pip install -r final_v6/requirements.txt
python final_v6/audit.py --data-dir /path/to/iowa_csvs
python final_v6/figures.py
python final_v6/build_reports.py
```

The notebook executes these same scripts and provides a Colab bootstrap. By default it fetches `main`; set `BRFSS_AUDIT_REF` to the delivered commit SHA to rerun this exact release. Its saved execution was verified as exact Python cells in one interpreter, with outputs recorded; the Colab UI and an actual Jupyter kernel were not tested. `execute_notebook.py` documents this verification method.

Run `python final_v6/check_delivery.py --verify-hashes` to verify a downloaded frozen package before rebuilding. Its checks also compare every detailed Word table row with the CSV exports.

Word/Markdown generation needs no office software. To regenerate PDFs, install LibreOffice Writer and run:

```bash
python final_v6/export_pdf.py
```

The supplied PDFs were rendered and every page visually inspected. Fonts and pagination can differ on other systems. Optional Colab PDF installation is included in the notebook.

To retrieve current NCI data **without overwriting the frozen audit evidence**:

```bash
python final_v6/fetch_sources.py --out /tmp/nci_live
```

The default numerical audit always uses the frozen snapshot. New data should be reviewed and versioned before replacement.

## Files and provenance

| Location | Contents |
| --- | --- |
| `audit.py`, `run_v3.py` | Recompute archived analyses; derive NCI comparisons and sensitivity tables |
| `figures.py`, `build_reports.py`, `export_pdf.py` | Generate all figures and text reports |
| `NCI_Benchmark_Audit.ipynb`, `execute_notebook.py` | Colab notebook and transparent local cell-execution verifier |
| `reference_v3/`, `reference_v4/` | Unmodified archived scripts, expected tables and input checksums |
| `sources/manifest.json` | Query URLs, source hashes and input repository commit |
| `sources/nci/` | Frozen Iowa/Polk SAE responses, NCI page text and six State Cancer Profiles exports |
| `tables/nci_comparison.csv` | 40 reconstructed direct comparisons with NCI and interval-overlap indicators |
| `tables/native_v3_v4_vs_nci.csv` | 44 comparisons of the native primary series, with definition notes |
| `tables/direct_definition_reconstructions.csv` | All 58 reconstructions, denominator variants, missingness and extreme response bounds |
| `tables/county_rule_sensitivity.csv` | 29 Polk reconstructions with conservative county parsing |
| `tables/nci_published.csv` | All 60 extracted published values, including historical context |
| `tables/historical_no_overlap.csv` | Eight historical endoscopy/CRC-ever records with no temporal overlap |
| `tables/reproduction_checks.csv` | Six numerical fields checked across 160 rows in each version |
| `tables/nci_source_crosscheck.csv` | 18 recent Polk values confirmed through two NCI publication routes |
| `figures/` | Three figures in PNG, SVG and PDF |
| `reports/` | Nine-page audit report and one-page brief in Markdown, Word and PDF |
| `validation.json`, `logic_checks.json`, `delivery_manifest.json` | Analysis checks and delivered-file hashes |

The input target repository was pinned to `7c810daf80a3d798da95f7317809e3ce0d943dd9`. The data repository was pinned to `b504a8979ef87bc128c07adb03f4cadcb2c29eea`. The test_v5 ZIP primary estimates, sensitivity table and coverage table match test_v3; its prior NCI audit text supplies context but not the published values used here.

NCI retrieval occurred December 2, 2026 UTC (December 1 in Iowa). The official pages advertise the `Public_SAE/BRFSS_RY2025/MapServer` service. That service name does not mean the screening estimates extend through survey year 2025. Each NCI table ID and outcome field is recorded, with geography checks for Iowa and Polk FIPS 19153.

Nearby-county and other-metro estimates, sex-specific CRC results and disparity estimates have no directly corresponding published comparator in this package. Reproducing the primary rows does not externally validate those other results. County estimates retain the limitations of free-text residence assignment and statewide survey weights.
