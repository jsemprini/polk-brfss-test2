"""Generate reconciled narrative, audit, appendix and one-page brief from delivered tables."""
from pathlib import Path
import argparse,re,json,shutil
import numpy as np
import pandas as pd
from docx import Document
from docx.shared import Inches,Pt,RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
HERE=Path(__file__).resolve().parent
LABEL={'breast':'Mammogram within 2 years','cervical':'Pap within 3 years','psa':'PSA use within 2 years','crc':'CRC common tests','crc_all':'CRC all measured modalities','cervical_hpv':'Age-specific Pap-or-HPV proxy'}
GEOS=['Polk County','Nearby counties','Other metro counties','Iowa overall']
def table(headers,rows):return '\n'.join(['| '+' | '.join(headers)+' |','| '+' | '.join(['---']*len(headers))+' |']+['| '+' | '.join(str(x) for x in r)+' |' for r in rows])
def build(out_dir='outputs',report_dir='reports'):
 out=Path(out_dir);rd=Path(report_dir);rd.mkdir(parents=True,exist_ok=True);td=out/'tables';read=lambda n:pd.read_csv(td/(n+'.csv'))
 e=read('estimates_long');g=read('polk_vs_iowa_gap');tr=read('trends');di=read('disparities_pooled');gc=read('gap_change');sg=read('supplementary_polk_gaps');bridge=read('cervical_definition_bridge');crc=read('crc_definition_bridge');psa=read('psa_multiplicity_families');cov=read('county_assignment_coverage');sens=read('sensitivity_estimates');recon=read('v2_v4_primary_reconciliation');valid=json.loads((out/'audit_validation.json').read_text())
 def cell(key,geo='Polk County',year=None,sex=None):
  year=year or (2020 if key=='psa' else 2024);sex=sex or ('Both sexes' if key.startswith('crc') else 'Men' if key=='psa' else 'Women')
  return e[e.outcome.eq(key)&e.geo.eq(geo)&e.year.eq(year)&e.sex.eq(sex)].iloc[0]
 def fmt(r,n=False):return 'Suppressed' if str(r.get('flag','')).startswith('suppressed') else f'{r.weighted_pct:.1f} ({r.lcl_pct:.1f}–{r.ucl_pct:.1f})'+(f'; n={int(r.n_analysed)}' if n else '')
 def slope(key,geo):
  r=tr[tr.outcome.eq(key)&tr.geo.eq(geo)&tr.sex.eq('Both sexes' if key=='crc' else 'Men' if key=='psa' else 'Women')].iloc[0]
  return f'{r.slope_pp_per_year:+.2f} ({r.lcl:+.2f} to {r.ucl:+.2f})'
 def bridgecell(rule,elig,geo):return bridge[bridge.rule.eq(rule)&bridge.eligibility.eq(elig)&bridge.geo.eq(geo)].iloc[0]
 c24=cov[cov.year.eq(2024)].iloc[0];p14=psa[psa.year.eq(2014)].iloc[0];maxnear=abs(recon[recon.geo.eq('Nearby counties')].difference_pp).max()
 src=json.loads((HERE/'source_versions.json').read_text());commit=src['audit_commit']
 sources=f'''Raw files: [Iowa BRFSS source snapshot b504a897](https://github.com/jsemprini/polk-brfss-test/tree/b504a8979ef87bc128c07adb03f4cadcb2c29eea/data). Audit v2: [reviewed audit-v2 snapshot {commit[:8]}](https://github.com/jsemprini/polk-brfss-test2/tree/{commit}/audit_v2). The reviewed [test_v3 snapshot 8ebeb3ce](https://github.com/jsemprini/polk-brfss-test2/tree/8ebeb3ce8c322f835d728bf5afb4f8b8a03e2d48/test_v3) contains the same helpers and numerical CSV values as the attached update. File hashes are recorded in source_versions.json.

Cervical definitions were checked against the [CDC 2024 calculated-variable specification, pages 22–25](https://www.cdc.gov/brfss/annual_data/2024/pdf/2024-calculated-variables-version4-508.pdf), the [Iowa 2024 codebook](https://github.com/jsemprini/polk-brfss-test/blob/b504a8979ef87bc128c07adb03f4cadcb2c29eea/code/IA24CODE_LLCP_VER1.docx), and the [2018 USPSTF cervical recommendation](https://www.uspreventiveservicestaskforce.org/uspstf/recommendation/cervical-cancer-screening). Definitions concern the analyzed survey years, not individualized screening advice.'''
 highlights=f'''Mammography remains broadly stable; common colorectal testing increased over the observed waves. Polk’s 2024 estimates were {cell('breast').weighted_pct:.1f}% for mammography at ages 50–74 and {cell('crc').weighted_pct:.1f}% for the historical common-test colorectal measure at ages 50–75. Their statewide counterparts were {cell('breast','Iowa overall').weighted_pct:.1f}% and {cell('crc','Iowa overall').weighted_pct:.1f}%.

Lower-income and less-educated groups have lower uptake of recommended breast and colorectal testing. These are useful outreach signals even though no primary annual Polk–Iowa contrast survives adjustment for multiple testing. PSA use fell, but higher PSA use is not intrinsically better care; informed decisions are the appropriate focus.

The disputed 2024 cervical figures both reproduce under different definitions. The age-specific Pap-or-HPV proxy is {cell('cervical_hpv').weighted_pct:.1f}% in Polk and {cell('cervical_hpv','Iowa overall').weighted_pct:.1f}% statewide. These are not estimates of the stored _CRVSCRN variable. Pap-only uptake is {cell('cervical').weighted_pct:.1f}% and {cell('cervical','Iowa overall').weighted_pct:.1f}%, respectively. Keep these measures separate and do not connect the pre-2022 and recent instruments as one trend.'''
 defs=table(['Measure','Population','Rule'],[
 ['Breast','Women 50–74','Mammogram within 2 years; 40–74 sensitivity in 2024'],
 ['Cervical, primary','Women 21–65, HADHYST2=2','Pap within 3 years; primary slope through 2020'],
 ['Cervical, expanded','Same, age-specific','Pap within 3 years OR HPV within 5 years at ages 30–65; recent pool 2022/2024'],
 ['PSA','Men 50–74','Test within 2 years; utilization, not guideline compliance'],
 ['CRC common tests','Adults 50–75, both sexes and by sex','Colonoscopy 10 years OR sigmoidoscopy 5 years OR stool blood 1 year'],
 ['CRC expanded','Adults 50–75, from 2020','Common tests plus dated stool DNA 3 years and CT colonography 5 years']])
 annual=''
 for key in ['breast','cervical','psa','crc']:
  years=sorted(e.loc[e.outcome.eq(key),'year'].unique());rows=[]
  for y in years:rows.append([str(y)]+[fmt(cell(key,geo,int(y)),True) for geo in GEOS])
  annual+='\n### '+LABEL[key]+'\n\n'+table(['Year',*GEOS],rows)+'\n'
  if key=='cervical':annual+='\nRecent Pap measurement uses the type and timing of the most recent cervical screen. The questionnaire changed in 2022; the split is substantive, not a missing wave.\n'
 descriptive=[]
 for key in ['breast','cervical','psa','crc','crc_all','cervical_hpv']:
  for geo in ['Polk County','Iowa overall']:
   r=cell(key,geo);descriptive.append([LABEL[key],r.year,geo,f'{r.weighted_pct:.1f}',f'{r.unweighted_pct:.1f}',int(r.n_analysed)])
 gradient=[]
 for key in ['breast','crc','psa']:
  for fac,lev in [('income4',['<$25k','$75k+']),('educ4',['<High school','College+'])]:
   z=di[di.outcome.eq(key)&di.geo.eq('Polk County')&di.factor.eq(fac)&di.level.isin(lev)]
   if key=='crc':z=z[z.sex.eq('Both sexes')]
   for _,r in z.iterrows():gradient.append([LABEL[key],r.level,fmt(r),int(r.n_analysed),r.flag])
 br=[]
 for rule in ['uploaded_rule','CDC_CRVSCRN_field','Pap_3y','age_specific_Pap_or_HPV']:
  for elig in ['exclude_yes_only_uploaded','reported_no_hysterectomy']:
   a=bridgecell(rule,elig,'Polk County');b=bridgecell(rule,elig,'Iowa overall');br.append([{'uploaded_rule':'Uploaded mixed rule','CDC_CRVSCRN_field':'Stored _CRVSCRN','Pap_3y':'Pap within 3 years','age_specific_Pap_or_HPV':'Age-specific Pap/HPV'}[rule],{'exclude_yes_only_uploaded':'Exclude yes only','reported_no_hysterectomy':'Require reported no'}[elig],f'{a.weighted_pct:.2f}',int(a.n_analysed),f'{b.weighted_pct:.2f}',int(b.n_analysed)])
 cr=[]
 for rule in crc.rule.unique():
  a=crc[crc.rule.eq(rule)&crc.geo.eq('Polk County')&crc['sample'].eq('all_state_records')].iloc[0];b=crc[crc.rule.eq(rule)&crc.geo.eq('Iowa overall')&crc['sample'].eq('all_state_records')].iloc[0];cr.append([{'uploaded_sigmoidoscopy_10y':'Uploaded: sigmoidoscopy 10y','tighten_sigmoidoscopy_only':'Tighten sigmoidoscopy only','corrected_sigmoidoscopy_5y':'Corrected common tests','expanded_dated_modalities':'Expanded dated modalities'}[rule],f'{a.weighted_pct:.3f}',int(a.n_analysed),f'{b.weighted_pct:.3f}',int(b.n_analysed)])
 audit=f'''# Cancer-screening audit v4

December 1, 2026. Review of published test_v3 and audit v2.

## Judgment

The published test_v3 reproduces the previously attached revision: the ten analytical helper modules shared with the attachment are byte-identical, and all twelve published CSVs have the same numerical values. I agree with the six-county nearby definition and the county-coverage correction. I do not agree that the 72.2%/70.2% cervical figures are unreproducible or that the 75.1% colorectal figure should replace 74.9%. Those discrepancies can now be traced to explicit definitions. Both PSA q-values are correct for their stated testing families.

All 11 main uploaded CSV tables reproduce numerically at a 1e-10 tolerance. This verifies execution, not the clinical definitions. Audit v4 retains v2’s corrected outcome definitions, changes the primary nearby group to the six requested counties, adds a Marion sensitivity, and regenerates the findings from tables. It also exposes the denominator differences hidden by the uploaded cervical validation.

## Claim-by-claim resolution

{table(['Claim','Decision','Evidence'],[
 ['Cervical 72.2% Polk / 70.2% Iowa cannot reproduce','Disagree','Reproduced as age-specific Pap-or-HPV proxy, with reported no hysterectomy. It is not _CRVSCRN.'],
 ['Stored _CRVSCRN gives 65.1% Iowa','Agree, with scope','65.07% using the upload’s exclude-yes-only eligibility; 64.88% requiring HADHYST2=2.'],
 ['Uploaded cervical rule matches on every validated record','Narrowly true','Shared classified sample agrees, but 36 eligible records are classified by the upload while the stored variable is missing.'],
 ['PSA 2014 q about 0.008 versus 0.037','Both correct',f'Five-wave family: {p14.q_five_PSA_waves:.6f}; all 23 supplementary contrasts: {p14.q_supplementary_23:.6f}.'],
 ['CRC 2024 Iowa 75.1% versus 74.9%','Keep corrected 74.9%','The upload credits sigmoidoscopy 5–10 years ago; the corrected common-test window is 5 years. Unknown-type classification also changes the denominator.'],
 ['Breast primary and 40–74 sensitivity','Agree','Primary is unchanged; expanded 2024 age cohort reproduces 77.7% Polk and 75.5% Iowa.'],
 ['Six nearby counties; Marion sensitivity','Agree',f'Only nearby estimates change versus v2; maximum across all published outcome/sex cells {maxnear:.2f} points.'],
 ['County assignment about 95% in 2024','Agree, unweighted',f'{c24.assigned_unweighted_pct:.2f}% assigned; unassigned {c24.unassigned_unweighted_pct:.2f}% unweighted and {c24.unassigned_weighted_pct:.2f}% weighted.'],
 ['No primary geographic or gap-change finding survives BH','Agree',f'Primary family: 40 contrasts, minimum q={g.q_value.min():.3f}. Gap changes retain no q below .05.']])}

## Why the cervical numbers differ

The CDC _CRVSCRN SAS branches credit a recent Pap test, or recent HPV when no Pap test was reported. They do not credit the 3–5-year Pap-plus-HPV branch when Pap is also reported. The guideline-oriented proxy accepts a five-year HPV pathway at ages 30–65, including cotesting, and keeps unknown applicable pathways missing unless another pathway establishes a positive result. The stored variable is useful for code validation but is not an interchangeable gold standard for that clinical proxy. The [2018 USPSTF recommendation](https://www.uspreventiveservicestaskforce.org/uspstf/recommendation/cervical-cancer-screening) allows five-year HPV-based strategies at ages 30–65.

Among women 21–65 reporting no hysterectomy, 51 jointly classified records have Pap and HPV reported with the last screen in the 3–5-year timing category; the proxy credits them, while _CRVSCRN does not. Three other discordances involve HPV-only results at ages below 30, which the age-specific proxy does not credit. The upload also treats some unknown Pap/HPV patterns as negative. These are definitional and missingness differences, not a failure to reproduce 70.2%.

{table(['Rule','Hysterectomy eligibility','Polk %','Polk n','Iowa %','Iowa n'],br)}

Agreement on a jointly classified subset does not establish agreement in denominators: the upload’s rule classifies 36 records whose stored _CRVSCRN is missing under strict eligibility. The literal CDC rule agrees with the stored variable on all {valid['CDC_rule_common_n']:,} jointly classified strict-eligibility records. The script’s label “official” therefore needs qualification; its negative branch is not the complete CDC missingness logic. Unknown hysterectomy is also not evidence of an intact cervix.

## Why the colorectal numbers differ

{table(['Definition','Polk %','Polk n','Iowa %','Iowa n'],cr)}

Tightening only the sigmoidoscopy window moves Iowa from 75.141% to 74.940%. The final unknown-exam-type treatment moves it to 74.926%, with 15 more classified records. Colonoscopy remains a ten-year pathway. The corrected Polk–Iowa difference is 4.581 points, rather than 4.345 under the upload. Three jointly classified 2024 observations differ in screening status because of sigmoidoscopy in the 5–10-year category. These are aggregated counts; respondent identifiers are not published.

Keeping county-unassigned respondents in Iowa overall is correct. Restricting to assigned counties changes both estimates and does not resolve the timing-definition dispute. The CRC bridge table retains both samples for inspection. Dated stool DNA and CT colonography also exist; the uploaded statement that those dates are unavailable is incorrect.

## Further corrections and confirmations

The uploaded primary no-hysterectomy rule includes unknown/refused hysterectomy answers. Audit v4 requires HADHYST2=2. PSA use is utilization rather than universal recommended screening. Small-cell suppression is enforced in public outputs. Three-valued OR keeps unresolved histories missing. County resolution remains a fallible reconstruction from respondent text; a raking-category cross-check cannot prove residence.

The published check script contains hard-coded /home/claude paths and requires an undistributed cached frame. Its claim checks reuse the original survey module. Audit v4 replaces that dependency with portable raw-data checks and compares the corrected estimator with a separate explicit grouped-score implementation. The maximum absolute mean and standard-error discrepancies across {valid['engine_cells']} primary cells are {valid['max_mean_abs_diff']:.2g} and {valid['max_se_abs_diff']:.2g} on the proportion scale. Synthetic timing and missingness tests, full-design variance checks, source checksums, and notebook execution supplement this comparison; they do not validate self-report or clinical risk eligibility.

The test_v3 report also calls the across-wave estimator weighted least squares even though the code uses ordinary least squares. It retains obsolete claims that stool-DNA timing is unavailable. Its README and report link to outputs subfolders while the uploaded tables and figures are stored flat. Audit v4 corrects the methods language, supplies dated expanded test measures, and organizes generated outputs and report links consistently.

## Delivery and remaining limits

New files are confined to audit_v4 in polk-brfss-test2; earlier folders are preserved. REPORT.md is synchronized with the findings. Exact notebook cells were verified in one shared Python process. Local socket restrictions prevented native Jupyter startup; Colab itself was not tested.

Self-report, nonresponse, reconstructed county text, sparse groups, the 2022 instrument break and incomplete clinical histories remain limitations. Numerical reconciliation does not eliminate measurement uncertainty.

## Sources

{sources}
'''
 full=f'''# Cancer screening in Polk County and Iowa

Final corrected findings and technical appendix, audit v4. December 1, 2026.

## Executive highlights

{highlights}

## Study population and definitions

The files contain 124,819 adult respondents across 2011–2025. The seven even-year screening waves, 2012–2024, contain 59,027 respondents before outcome-specific eligibility restrictions. PSA items are available through 2020 in these extracts. Unfielded waves remain missing; nothing is interpolated.

Nearby counties are Boone, Dallas, Jasper, Madison, Story and Warren. Marion is included only in the wider-nearby sensitivity. Other metros are Black Hawk, Dubuque, Johnson, Linn, Pottawattamie, Scott and Woodbury; the narrower four-metro group is a separate sensitivity. Polk is FIPS 153. Iowa overall includes county-unassigned respondents. The reporting groups are not a partition of Iowa; residual counties are outside the three named local groups.

{defs}

The recent cervical proxy reflects age-specific pathways in the [2018 USPSTF recommendation](https://www.uspreventiveservicestaskforce.org/uspstf/recommendation/cervical-cancer-screening). It is neither the stored _CRVSCRN variable nor full medical-record confirmation of average-risk screening. Unknown hysterectomy answers are excluded. PSA testing at ages 50–74 is a descriptive cohort; shared decisions, not maximizing testing, are the appropriate interpretation. Source links appear in the appendix.

## Annual weighted estimates

Values are percentages with survey-design 95% confidence intervals; n is the unweighted valid-response count. These are weighted descriptions of each domain, not automatically age-adjusted comparisons. Cervical results after 2020 use a different instrument.

{annual}

## Trends and geographic comparisons

{table(['Measure','Polk slope, points/year (95% CI)','Iowa slope, points/year (95% CI)'],[[LABEL[k],slope(k,'Polk County'),slope(k,'Iowa overall')] for k in ['breast','cervical','psa','crc']])}

Cervical slopes use 2012–2020 only; other slopes use their available primary waves. These are ordinary least-squares slopes across wave estimates, with uncertainty propagated from survey-design variances. They are not inverse-variance weighted regressions. The CRC slope difference, Polk minus Iowa, is {slope('crc','Polk minus Iowa slope')} points/year. A faster observed increase in Polk is descriptive; its uncertainty does not establish a different underlying rate of change.

No primary annual Polk-minus-Iowa contrast survives Benjamini–Hochberg adjustment across 40 contrasts (minimum q={g.q_value.min():.3f}). No income- or education-gap change survives its separate family adjustment. These results do not demonstrate equivalence or remove the case for outreach. Practical burden, unmet screening and uncertainty matter alongside hypothesis tests.

## Recent expanded measures and unweighted checks

{table(['Measure','Year','Area','Weighted %','Unweighted %','Valid n'],descriptive)}

The expanded 2024 CRC measure is {cell('crc_all').weighted_pct:.1f}% in Polk and {cell('crc_all','Iowa overall').weighted_pct:.1f}% statewide; it adds stool-DNA and CT pathways available from 2020 and should not be appended to the historical common-test series without labeling the change. The 2024 mammography 40–74 sensitivity is 77.7% in Polk and 75.5% statewide. Its lower rates reflect a different age cohort, not a correction to the 50–74 estimate.

The recent age-specific cervical proxy is {fmt(cell('cervical_hpv'))}% in Polk and {fmt(cell('cervical_hpv','Iowa overall'))}% statewide. Pap-only values remain in the annual table. The audit’s definition bridge explains why the stored _CRVSCRN estimate differs; neither percentage should be substituted for the other without its denominator and rule.

## Groups to prioritize for discussion and outreach

{table(['Measure','Polk group','Weighted % (95% CI)','Valid n','Reliability'],gradient)}

Breast and colorectal screening are lower in the lowest-income and least-educated groups. These pooled estimates identify populations for further discussion about cost, scheduling, transportation, access and follow-up; the data do not establish which barriers explain the differences. Pools are 2012–2024 even waves for breast and CRC, and 2012–2020 even waves for PSA. They describe average uptake over those waves, not 2024 alone.

Use lower breast/CRC uptake as an outreach signal without requiring a statistically significant county contrast. Maintain follow-up after abnormal tests and explicit age eligibility. For PSA, emphasize understanding benefits and harms and informed decisions. Race/ethnicity results remain in the CSV tables with counts and suppression flags; small local samples should not be interpreted as evidence that a group has no unmet need. Separate demographic estimates are not intersectional profiles.

The 2014 Polk–Iowa PSA benefit-and-harm discussion gap is {p14.gap_pct_points:.2f} points (95% CI {p14.lcl_pct_points:.2f} to {p14.ucl_pct_points:.2f}; p={p14.p_value:.5f}). Its q-value is {p14.q_five_PSA_waves:.4f} across five waves of that measure and {p14.q_supplementary_23:.4f} across all 23 supplementary contrasts. Both are below .05. This historical supplementary finding must not be included in a statement that no primary screening contrast survives adjustment.

## Figures

![Annual weighted trends](../outputs/figures/screening_trends.png)

Figure 1. Weighted prevalence and 95% confidence intervals. Cervical lines are split at the 2022 instrument change. CRC common tests exclude stool DNA and CT colonography. PSA is utilization.

![Expanded measures](../outputs/figures/expanded_measures.png)

Figure 2. Dated expanded CRC tests and the age-specific cervical proxy. Do not connect the two cervical instruments as one continuous series.

![Income gradients](../outputs/figures/income_disparities.png)

Figure 3. Pooled income-group estimates for Polk and Iowa. Different outcomes use their available wave pools; this is not a current-year subgroup ranking.

## Technical appendix

### Survey design and denominators

Analyses use _LLCPWT, _STSTR and _PSU. Taylor linearization aggregates scores within PSU, then computes within-stratum variance. Full annual designs are retained with zero scores outside each outcome/domain; Polk–Iowa covariance is retained because Polk is included in Iowa. Singleton strata are centered at the grand mean of PSU scores under the stated convention. Logit-transformed 95% intervals use the normal critical value. These weights do not guarantee calibration to every reconstructed county domain.

Pooled years nest strata and PSUs within year and divide weights by the number of included waves. Missing, refused and unknown responses are not automatically negative. A multi-pathway outcome is positive if any applicable pathway establishes a positive; negative requires all applicable pathways to be known negative. Thus expanded measures can have different denominators. Hysterectomy eligibility requires an explicit no response; it does not resolve all clinical exclusions.

### Coverage, county definitions and sensitivity

In 2024, {int(c24.unassigned):,} of {int(c24.respondents):,} respondents have no assigned county: {c24.unassigned_unweighted_pct:.2f}% unweighted and {c24.unassigned_weighted_pct:.2f}% survey-weighted. Assigned coverage is {c24.assigned_unweighted_pct:.2f}% unweighted. The 100% coverage bug is corrected. County assignment uses free text and region checks, with a conservative alternative. Do not call this error-free official residence.

The six-county nearby definition is primary. Adding Marion changes only nearby results; Polk, Iowa overall and the metro group do not change. Four-metro and conservative county scenarios are reported separately. V4 primary estimates outside Nearby reproduce v2 to numerical precision. These checks do not identify a true county for ambiguous records. Age-window and age-standardized estimates remain sensitivity analyses; the latter condition on the fixed 2012 Iowa age distribution and suppress sparse age cells.

The cervical definition bridge distinguishes the uploaded mixed rule, the stored calculated variable, Pap alone, and the age-specific proxy. The CRC bridge isolates the overly long sigmoidoscopy interval and the added classification of unknown exam type using reported timing. All CRC variants keep unassigned respondents in the statewide primary denominator.

### Multiplicity and reliability

Primary annual geographic contrasts form one 40-test family, including CRC both sexes and sex-specific contrasts. Supplementary contrasts form a separate 23-test family: expanded CRC, age-specific cervical proxy, PSA recommendation, and PSA benefit/harm discussions. The five PSA discussion waves are shown as a narrower sensitivity family, not selected to overturn a result. Disparity contrasts, gap changes and slopes each retain their explicitly separate families in the delivered tables.

Numeric screening estimates are blanked below 30 valid responses. Cells below 50 or with relative standard error above 30% are flagged unstable. Boundary estimates are also flagged. Counts and flags are retained. Suppression is not a zero estimate. Large intervals and sparse race/ethnicity cells constrain interpretation. A nonsignificant contrast does not prove equality; an isolated small p-value is not an outreach criterion.

### Reproducibility and verification

The self-contained notebook embeds helper code, the reference update modules and the v2 reference table. It downloads pinned public files, checks their SHA-256 hashes, generates all corrected tables, runs audit_checks.py, and rebuilds Markdown/DOCX reports. PDF regeneration requires a renderer. Every notebook code cell was executed sequentially in one shared Python process and checked for errors. Jupyter startup was blocked by local TCP/IPC socket restrictions; Colab and a native Jupyter kernel were not tested here. The notebook records this execution method explicitly.

Independent grouped-score checks cover {valid['engine_cells']} primary annual cells; maximum absolute standard-error discrepancy is {valid['max_se_abs_diff']:.2g} on the proportion scale. Literal CDC _CRVSCRN logic matches all {valid['CDC_rule_common_n']:,} jointly classified strict-eligibility records. The uploaded 11 main tables reproduce numerically, but the clinical corrections described above remain necessary. The final numerical-claim checks are recorded in delivery_validation.json; they verify selected report claims and core invariants rather than every possible analytical decision.

### Limits and continued monitoring

Self-report, nonresponse, ambiguous county text, changing test availability, incomplete screening histories and clinical eligibility proxies all remain. The pre-2022 Pap series does not measure all guideline-compatible cervical options. Recent Pap/HPV questions concern the most recent screen; older qualifying histories may be unobserved. Guideline changes and expanded age windows alter the population at risk and the meaning of a trend.

For continued monitoring, retain stable age-specific measures alongside expanded cohorts, separate questionnaire instruments, report response coverage, and improve sampling or pool a limited number of comparable waves for sparse groups. Focus local discussion on reaching underserved populations and supporting informed decisions and follow-up. These descriptive data do not establish causes of disparities.

### Sources

{sources}
'''
 brief=f'''# Cancer screening: Polk County highlights

Final audit v4, December 1, 2026. Iowa BRFSS screening waves, 2012–2024.

**Where uptake stands.** In 2024, mammography within two years among women 50–74 was {cell('breast').weighted_pct:.1f}% in Polk versus {cell('breast','Iowa overall').weighted_pct:.1f}% statewide. Common colorectal tests among adults 50–75 reached {cell('crc').weighted_pct:.1f}% versus {cell('crc','Iowa overall').weighted_pct:.1f}%. The broader CRC measure, adding dated stool DNA and CT colonography, was {cell('crc_all').weighted_pct:.1f}% versus {cell('crc_all','Iowa overall').weighted_pct:.1f}%.

**Who outreach should reach.** In pooled Polk waves, breast screening was 66.4% among women with household income below $25,000 versus 89.8% at $75,000 or more. Common colorectal testing was 60.0% versus 79.2%; by education it was 41.8% without a high-school diploma versus 79.1% for college graduates. These are pooled descriptive estimates, not current-year or causal comparisons.

**Cervical figures need labels.** The 2024 age-specific Pap-or-HPV proxy was 72.2% in Polk and 70.2% statewide. The different stored _CRVSCRN measure is not a gold standard for that proxy. Pap-only uptake was 62.1% and 63.6%. The instrument changed in 2022; do not present one uninterrupted cervical trend.

**PSA is a decision measure.** Testing among men 50–74 fell to 35.7% in Polk and 36.3% statewide in 2020. Higher use is not automatically better care. Discuss benefits and harms and support informed choices.

**What the audit settled.** The requested six nearby counties are primary; Marion is a sensitivity. In 2024, county assignment covered 95.0% of respondents unweighted; unassigned respondents represented 5.8% of the weighted population. The CRC 74.9% statewide result correctly uses a five-year sigmoidoscopy interval. The disputed cervical and PSA-adjustment figures reproduce once definitions and test families are made explicit.

**Use results to guide discussion.** Lower breast and CRC uptake among lower-income and less-educated adults warrants attention to access and follow-up. No primary annual Polk–Iowa contrast survives multiple-testing adjustment; this does not mean all groups are equally well served. Wide intervals, self-report and small local samples still matter.

Source: pinned Iowa BRFSS files and audit_v4 corrected tables. The full report provides confidence intervals, denominators, methods and independent checks.
'''
 for name,text in [('Audit_Report',audit),('Final_Findings',full),('One_Page_Brief',brief)]:
  (rd/(name+'.md')).write_text(text);write_docx(text,rd/(name+'.docx'),rd,brief=name=='One_Page_Brief')
 (HERE/'REPORT.md').write_text(full.replace('../outputs/','outputs/'))
 return dict(audit=audit,findings=full,brief=brief)

def inline(par,text):
 for token in re.split(r'(\*\*.*?\*\*|\[[^]]+\]\([^)]+\))',text):
  if token.startswith('**') and token.endswith('**'):par.add_run(token[2:-2]).bold=True
  elif re.match(r'\[.*\]\(.*\)',token):
   m=re.match(r'\[(.*?)\]\((.*?)\)',token);h=OxmlElement('w:hyperlink');h.set(qn('r:id'),par.part.relate_to(m[2],'http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink',is_external=True));r=OxmlElement('w:r');pr=OxmlElement('w:rPr');c=OxmlElement('w:color');c.set(qn('w:val'),'175873');pr.append(c);r.append(pr);t=OxmlElement('w:t');t.text=m[1];r.append(t);h.append(r);par._p.append(h)
  else:par.add_run(token)

def write_docx(md,path,base,brief=False):
 doc=Document();sec=doc.sections[0];sec.page_width=Inches(8.5);sec.page_height=Inches(11)
 sec.top_margin=sec.bottom_margin=sec.left_margin=sec.right_margin=Inches(1)
 for name in ['Normal','Title','Heading 1','Heading 2','Heading 3','Caption']:
  st=doc.styles[name];st.font.name='Times New Roman';st.font.color.rgb=RGBColor(0,0,0);st.font.size=Pt(12 if name=='Normal' else 18 if name=='Title' else 15 if name=='Heading 1' else 13 if name.startswith('Heading') else 10)
  fonts=st.element.xpath('./w:rPr/w:rFonts')
  for font in fonts:
   for attr in list(font.attrib):
    if 'theme' in attr.lower():del font.attrib[attr]
  st.paragraph_format.space_after=Pt(5 if brief else 6);st.paragraph_format.line_spacing=1.05 if brief else 1.1
 for b in doc.styles['Title'].element.xpath('./w:pPr/w:pBdr/w:bottom'):b.set(qn('w:val'),'nil')
 footer=sec.footer.paragraphs[0];footer.alignment=2;footer.add_run('Audit v4    ');fld=OxmlElement('w:fldSimple');fld.set(qn('w:instr'),'PAGE');footer._p.append(fld)
 lines=md.splitlines();i=0
 while i<len(lines):
  line=lines[i].strip()
  if not line:i+=1;continue
  if line.startswith('|'):
   block=[]
   while i<len(lines) and lines[i].strip().startswith('|'):
    cells=[x.strip() for x in lines[i].strip().strip('|').split('|')]
    if not all(re.fullmatch(r':?-+:?',x) for x in cells):block.append(cells)
    i+=1
   t=doc.add_table(rows=1,cols=len(block[0]));t.style='Table Grid';t.autofit=False
   widths=[6.5/len(block[0])]*len(block[0])
   if block[0][0]=='Claim':widths=[2,1,3.5]
   elif block[0][0]=='Year':widths=[.5,1.5,1.5,1.5,1.5]
   elif block[0][:2]==['Measure','Population']:widths=[1.3,1.8,3.4]
   elif block[0][0]=='Rule':widths=[1.6,1.5,.9,.7,1,.8]
   elif block[0][0]=='Definition':widths=[2.7,1,.7,1,.9]
   for col,w in zip(t.columns,widths):col.width=Inches(w)
   borders=OxmlElement('w:tblBorders')
   for name in ['top','left','bottom','right','insideH','insideV']:
    edge=OxmlElement('w:'+name);edge.set(qn('w:val'),'single');edge.set(qn('w:sz'),'4');edge.set(qn('w:color'),'D9D9D9');borders.append(edge)
   t._tbl.tblPr.append(borders)
   for rowno,vals in enumerate(block):
    cells=t.rows[0].cells if rowno==0 else t.add_row().cells
    for j,(c,txt) in enumerate(zip(cells,vals)):
     c.width=Inches(widths[j]);p=c.paragraphs[0];inline(p,txt);p.paragraph_format.space_after=Pt(3)
     for run in p.runs:run.font.size=Pt(9);run.bold=rowno==0
     if rowno==0:
      shade=OxmlElement('w:shd');shade.set(qn('w:fill'),'EDEDED');c._tc.get_or_add_tcPr().append(shade)
    cant=OxmlElement('w:cantSplit');t.rows[rowno]._tr.get_or_add_trPr().append(cant)
    if rowno==0:
     repeat=OxmlElement('w:tblHeader');t.rows[0]._tr.get_or_add_trPr().append(repeat)
   doc.add_paragraph();continue
  if line.startswith('!['):
   m=re.match(r'!\[(.*?)\]\((.*?)\)',line);img=(base/m[2]).resolve()
   doc.add_picture(str(img),width=Inches(6.45));i+=1;continue
  if line.startswith('#'):
   n=len(line)-len(line.lstrip('#'));p=doc.add_paragraph(style='Title' if n==1 else 'Heading '+str(min(n-1,3)));inline(p,line[n:].strip())
   for run in p.runs:run.font.name='Times New Roman'
  else:
   para=line
   while i+1<len(lines) and lines[i+1].strip() and not lines[i+1].startswith(('#','|','![')):
    i+=1;para+=' '+lines[i].strip()
   p=doc.add_paragraph();inline(p,para)
  i+=1
 doc.save(path)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--out-dir',default='outputs');p.add_argument('--report-dir',default='reports');x=p.parse_args();build(x.out_dir,x.report_dir)
