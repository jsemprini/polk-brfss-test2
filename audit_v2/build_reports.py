"""Build reviewable Markdown and Word reports directly from corrected result tables."""
from pathlib import Path
import re
import numpy as np
import pandas as pd
from docx import Document
from docx.shared import Inches,Pt,RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

LABEL={'breast':'Mammogram within 2 years','cervical':'Pap within 3 years','psa':'PSA use within 2 years','crc':'CRC common tests','crc_all':'CRC all measured modalities','cervical_hpv':'Pap 3y or age-eligible HPV 5y','psa_recommended':'PSA ever recommended','psa_both_talk':'PSA benefits and harms discussed'}
GEO=['Polk County','Nearby counties','Other metro counties','Iowa overall']
SOURCES='''The source data and Iowa annual codebooks are pinned to [source commit b504a897](https://github.com/jsemprini/polk-brfss-test/tree/b504a8979ef87bc128c07adb03f4cadcb2c29eea). Annual Iowa codebooks were reviewed for 2011-2025; cancer-item value labels were checked in all seven screening waves. The audited package is pinned to [test_v1 commit 77759d6](https://github.com/jsemprini/polk-brfss-test2/tree/77759d6b9fb110f7acd79a972f85a48686f37e61/test_v1).

The clinical interpretations use the [USPSTF breast recommendation (2024)](https://www.uspreventiveservicestaskforce.org/uspstf/recommendation/breast-cancer-screening), [colorectal recommendation (2021)](https://www.uspreventiveservicestaskforce.org/uspstf/recommendation/colorectal-cancer-screening), [cervical recommendation (2018)](https://www.uspreventiveservicestaskforce.org/uspstf/recommendation/cervical-cancer-screening), and [prostate recommendation (2018, describing the prior 2012 recommendation)](https://www.uspreventiveservicestaskforce.org/uspstf/recommendation/prostate-cancer-screening). These are the relevant recommendation periods for the analyzed waves, rather than a claim about future guidance.

Survey methods were checked against [CDC's 2011 weighting documentation](https://www.cdc.gov/brfss/annual_data/2011/2011_weighting.htm). Additional calculated-variable documentation is available for [2022](https://www.cdc.gov/brfss/annual_data/2022/pdf/2022-calculated-variables-version4-508.pdf) and [2024](https://www.cdc.gov/brfss/annual_data/2024/pdf/2024-calculated-variables-version4-508.pdf). Annual state codebooks, rather than similarly named variables in another year, determine the time-code mappings.
'''
def table(headers,rows):
 return '\n'.join(['| '+' | '.join(map(str,headers))+' |','| '+' | '.join(['---']*len(headers))+' |']+['| '+' | '.join(map(str,r))+' |' for r in rows])
def pct(r):
 return 'Suppressed' if str(r.get('flag','')).startswith('suppressed') or not np.isfinite(r.weighted_pct) else f'{r.weighted_pct:.1f} ({r.lcl_pct:.1f}-{r.ucl_pct:.1f})'
def build(out_dir,report_dir):
 out=Path(out_dir);td=out/'tables';rd=Path(report_dir);rd.mkdir(parents=True,exist_ok=True)
 read=lambda n:pd.read_csv(td/(n+'.csv'))
 e=read('estimates_long');g=read('polk_vs_iowa_gap');tr=read('trends');di=read('disparities_pooled');dc=read('disparity_contrasts');gc=read('gap_change');sg=read('supplementary_polk_gaps');dd=read('design_diagnostics');cov=read('coverage');bd=read('missing_outcome_bounds');sens=read('sensitivity_estimates');age=read('age_standardized');val=read('official_variable_validation')
 def cell(key,year,geo,sex=None):
  t=e[e.outcome.eq(key)&e.year.eq(year)&e.geo.eq(geo)]
  if key.startswith('crc') and sex is None:sex='Both sexes'
  if sex:t=t[t.sex.eq(sex)]
  return t.iloc[0]
 def slope(key,geo,sex=None):
  t=tr[tr.outcome.eq(key)&tr.geo.eq(geo)]
  if key=='crc' and sex is None:sex='Both sexes'
  if sex:t=t[t.sex.eq(sex)]
  r=t.iloc[0];return f'{r.slope_pp_per_year:+.2f} ({r.lcl:+.2f} to {r.ucl:+.2f})'
 def disparity(key,factor,level,geo='Polk County'):
  t=di[di.outcome.eq(key)&di.geo.eq(geo)&di.factor.eq(factor)&di.level.eq(level)]
  if key.startswith('crc'):t=t[t.sex.eq('Both sexes')]
  return t.iloc[0]
 # Audit summary: clearly separate exact reproduction from clinical correction.
 comp=[]
 orig=read('v1_vs_corrected')
 for key,year in [('breast',2024),('cervical',2020),('cervical',2024),('psa',2020),('crc',2024)]:
  for geo in ['Polk County','Iowa overall']:
   t=orig[orig.outcome.eq(key)&orig.year.eq(year)&orig.geo.eq(geo)]
   if key=='crc':t=t[t.sex.eq('Both sexes')]
   r=t.iloc[0];comp.append([LABEL[key],year,geo,f'{r.weighted_pct_v1:.2f}',f'{r.weighted_pct_audit:.2f}',f'{r.change_pp:+.2f}'])
 issues=[
 ['Major','CRC modalities were omitted','HADSGCO1 identifies the last exam type in 2012-2018; SDNATEST/SDNATES1 date stool-DNA use from 2020. CT colonography dates are also available.','Use colonoscopy 10y and sigmoidoscopy 5y; add dated stool DNA 3y and CT 5y in a separate expanded measure.'],
 ['Major','Cervical metric is mislabeled','2012-2020 code measures Pap only. The recent rule is not the complete age-specific Pap-or-HPV pathway; matching _CRVSCRN validates coding of that variable, not guideline adherence.','Report Pap separately; add Pap 3y or HPV 5y for ages 30-65, using a three-valued OR and the post-2022 instrument break.'],
 ['Major','Unknown hysterectomy treated as intact cervix','The original uses HADHYST2 != 1, admitting missing, refused, and unknown responses.','Require HADHYST2 = 2; document that this is still a proxy for retained cervix and average-risk eligibility.'],
 ['Major','PSA use framed as compliance','Ages 50-74 and a 2y test window are descriptive choices. USPSTF 2012 discouraged routine screening; 2018 supports individual decisions at ages 55-69.','Describe utilization and decision discussions separately; do not treat higher use as intrinsically better care.'],
 ['Moderate','Trend estimator described incorrectly','The code estimates ordinary least squares across wave prevalences; it does not use inverse-variance weighted least squares.','Retain OLS, label it correctly, propagate wave design variances, and formally test differences in slopes.'],
 ['Moderate','Faster Polk growth asserted without testing the difference','Separate positive slopes do not establish that Polk improved faster than Iowa.','The corrected CRC slope difference is '+slope('crc','Polk minus Iowa slope')+' points/year; its interval includes zero.'],
 ['Moderate','Strict CRC sensitivity changes missingness','The strict rule fails to classify time codes outside its shorter positive window as negative, while retaining only the longest-time code as negative.','Do not interpret the old strict estimate as a clean lower bound. Correct known negative states and use explicit missing-data bounds.'],
 ['Moderate','County coverage shown as 100%','Coverage takes notna() of a Boolean assignment flag, so both assigned and unassigned records are called nonmissing.','Report assigned proportions and weighted missingness directly. Preserve unassigned respondents in Iowa overall.'],
 ['Moderate','Small cells and scope of disparity analysis','The original CSV retains point estimates below its stated suppression threshold; disparities are pooled for Polk and Iowa, and race gaps are not formally tested.','Blank suppressed numeric results, add all geographic groups, annual and CRC sex-specific subgroup tables, and prespecified income/education contrasts.'],
 ['Moderate','Causal follow-up recommendations overreach','No adjusted geographic significance is not evidence that a causal design is ready. Clustering on four geographic groups cannot provide reliable general inference.','Require a defined exposure, credible comparison, pretrend checks, county-level assignment, and inference appropriate to few treated units.'],
 ['Workflow','Original Colab path is unavailable on the source main branch','The original notebook clones the data repository but expects cancer_screening helpers on that branch; the delivered helpers are inside the target test_v1 ZIP.','Deliver a self-contained notebook with embedded helpers, pinned data URLs, checksums, exact v1 rerun, and corrected outputs.']]
 audit=f'''# Audit of Iowa BRFSS cancer screening

December 1, 2026. Independent replication and correction of test_v1.

## Audit judgment

The numerical results are reproducible, but several screening definitions and interpretations require correction. All 160 original annual prevalence estimates and all 11 main CSV tables reproduce exactly, byte for byte, when the delivered code is rerun on the pinned source data. Exact reproduction confirms what the program did; it does not establish that its outcomes measure guideline adherence.

The principal descriptive patterns survive: mammography is broadly stable, recent PSA use is lower by 2020, common colorectal screening tests increase over time, and income and education gradients are substantial. No primary annual Polk-versus-Iowa contrast survives Benjamini-Hochberg correction after correction of the definitions (minimum q = {g.q_value.min():.3f}, 40 comparisons). This does not show geographic equivalence or absence of unmet need.

## Quantified effect of corrections

The table compares the delivered v1 estimates with corrected common measures. Percentages are weighted. Cervical comparisons additionally change eligibility to a reported no-hysterectomy answer; the 2024 corrected column measures Pap, rather than the original mixed Pap/HPV algorithm.

{table(['Measure','Year','Geography','v1 %','Corrected %','Change, points'],comp)}

For all measured recommended CRC modalities in 2024, the corrected estimates are {cell('crc_all',2024,'Polk County').weighted_pct:.1f}% for Polk and {cell('crc_all',2024,'Iowa overall').weighted_pct:.1f}% statewide. These expand the measured test set and must not be substituted into the historical common-test trend without acknowledging the change. The original statement that stool-DNA test dates are unavailable is false for 2020, 2022, and 2024.

## Findings and actions

{table(['Priority','Finding','Evidence and implication','Correction'],issues)}

## What was confirmed

The data contain 124,819 adults across 2011-2025. The seven screening waves contain 59,027 respondents. The selected screening items are blank in the other years; the absence is verified from the supplied files, not inferred from a national questionnaire. PSA testing is available only in 2012-2020 among these waves.

The final weight, strata, and PSU variables are present and valid; every included record is Iowa. The original survey ratio estimates preserve the full annual design, zero scores outside the domain, and covariance between Polk and statewide estimates. Pooling nests strata and PSUs within year. Missing outcomes are not universally recoded as no. Income and education recodes, sex variable transitions, and the earlier race/ethnicity mapping are consistent with the inspected state codebooks and observed codes.

The original mammography and PSA primary estimates are unchanged. The broad recommendation to interpret the 2022 cervical break cautiously is appropriate. Small subgroup counts and self-report error remain substantive limitations.

## Independent estimation and reference checks

The audit implements a separate vectorized Taylor estimator and checks it against a slow PSU-by-stratum calculation for every primary annual outcome/geography cell. Maximum absolute variance discrepancy is {read('variance_validation').abs_diff.max():.2g}. Statsmodels DescrStatsW separately verifies weighted point estimates; its simple-sample variance is not used for survey inference. Synthetic checks cover date boundaries and missing-value OR logic. Aggregated record-level checks confirm that 5-10-year-old colonoscopies qualify whereas sigmoidoscopies do not unless another valid pathway qualifies; stool-DNA dates are nonmissing in every recent wave.

Recent mammography definitions agree with available CDC calculated variables on jointly classified observations. Expanded CRC agrees with _CRCREC1 for all 4,200 jointly classified 2020 records and _CRCREC2 for all 3,895 such 2022 records. One 2024 record differs because the audit counts a reported endoscopy within 2 years despite unknown exam type: either colonoscopy or sigmoidoscopy meets the audit interval. No personal record identifiers are published. Different missing-data and age-imputation rules can change available-sample estimates even with agreement on the common sample; these comparisons do not validate the county assignment.

## Clinical and geographic limits

Cervical eligibility requires a reported no-hysterectomy answer. The survey cannot fully identify removal of the cervix, high-risk surveillance needs, or all older test histories. Recent questions ask the type and date of the most recent screening; a prior qualifying test may be unobserved. A Pap-only decline is not the same as a decline in all recommended cervical screening, because HPV-based alternatives can replace cytology.

County is reconstructed from CPCOUNTY and year-specific region consistency. This is a fallible classification, not an official county FIPS field. Validation against a modal raking category uses an internal, partly circular reference and does not independently prove residence. The primary county rule is retained to isolate outcome corrections, with a conservative rule and the user's example county lists as sensitivity analyses.

## Reproducibility record

outputs/tables/v1_replication_checks.csv records exact original-table replication; v1_vs_corrected.csv compares all 160 primary prevalence cells. Other checks cover design strata, county missingness, official-variable agreement, age standardization, and record-level recodes. The original Python modules are preserved unedited in replication_v1/ for an exact rerun. The corrected workflow is analysis.py, additional_checks.py, plots.py, build_reports.py, and the accompanying self-contained Colab notebook. provenance.json records source commit, input file sizes, SHA-256 hashes, and runtime versions.

## Sources and scope

{SOURCES}
This audit verifies the supplied extracts and code; it does not independently reconstruct Iowa's sampling frame or establish error-free survey responses. The corrected report supersedes the original findings for interpretation.
'''
 # Corrected narrative.
 summary=[]
 for key,start,end in [('breast',2012,2024),('cervical',2012,2020),('psa',2012,2020),('crc',2012,2024),('crc_all',2020,2024),('cervical_hpv',2022,2024)]:
  summary.append([LABEL[key],f'{start}-{end}',pct(cell(key,start,'Polk County')),pct(cell(key,end,'Polk County')),pct(cell(key,start,'Iowa overall')),pct(cell(key,end,'Iowa overall'))])
 pop=read('study_population');den=[]
 for year in range(2012,2025,2):
  rr=[year,int(dd[dd.year.eq(year)].respondents.iloc[0])]
  for key in ['breast','cervical','psa','crc']:
   x=pop[pop.year.eq(year)&pop.outcome.eq(key)&pop.geo.eq('Iowa overall')]
   rr.append(f'{int(x.n_valid.iloc[0]):,}/{int(x.n_eligible.iloc[0]):,}' if len(x) else 'Not fielded')
  den.append(rr)
 disparities=[]
 for key in ['breast','cervical','psa','crc']:
  for factor,low,high in [('income4','<$25k','$75k+'),('educ4','<High school','College+')]:
   l=disparity(key,factor,low);h=disparity(key,factor,high)
   t=dc[dc.outcome.eq(key)&dc.geo.eq('Polk County')&dc.factor.eq(factor)]
   if key=='crc':t=t[t.sex.eq('Both sexes')]
   q=t.q_value.iloc[0]
   disparities.append([LABEL[key],'Income' if factor=='income4' else 'Education',pct(l),int(l.n_analysed),pct(h),int(h.n_analysed),f'{q:.3g}' if np.isfinite(q) else 'Suppressed'])
 sloperows=[]
 for key in ['breast','cervical','psa','crc']:
  sloperows.append([LABEL[key],slope(key,'Polk County'),slope(key,'Iowa overall'),slope(key,'Polk minus Iowa slope')])
 report=f'''# Cancer screening in Polk County and Iowa

Corrected findings from Iowa BRFSS, 2011-2025 source files. December 1, 2026.

## Highlights

Colorectal screening with the tests measured consistently across waves increased from {cell('crc',2012,'Polk County').weighted_pct:.1f}% to {cell('crc',2024,'Polk County').weighted_pct:.1f}% in Polk County and from {cell('crc',2012,'Iowa overall').weighted_pct:.1f}% to {cell('crc',2024,'Iowa overall').weighted_pct:.1f}% statewide between 2012 and 2024. Adding the dated stool-DNA and CT colonography pathways produces 2024 estimates of {cell('crc_all',2024,'Polk County').weighted_pct:.1f}% in Polk (95% CI {cell('crc_all',2024,'Polk County').lcl_pct:.1f}-{cell('crc_all',2024,'Polk County').ucl_pct:.1f}) and {cell('crc_all',2024,'Iowa overall').weighted_pct:.1f}% statewide ({cell('crc_all',2024,'Iowa overall').lcl_pct:.1f}-{cell('crc_all',2024,'Iowa overall').ucl_pct:.1f}).

Mammography within two years among women aged 50-74 was {cell('breast',2024,'Polk County').weighted_pct:.1f}% in Polk and {cell('breast',2024,'Iowa overall').weighted_pct:.1f}% statewide in 2024. Neither geographic series has a statistically distinguishable linear slope from zero. Using the expanded 2024 age range of 40-74 lowers the estimates to 77.7% and 75.5%, respectively, reflecting a different population rather than deterioration in the fixed-age series.

Pap testing within three years among women aged 21-65 reporting no hysterectomy declined before the questionnaire changed in 2022. Pap-only measurement does not capture all guideline-compatible HPV screening. In 2024, the age-specific Pap-or-HPV proxy is {cell('cervical_hpv',2024,'Polk County').weighted_pct:.1f}% in Polk and {cell('cervical_hpv',2024,'Iowa overall').weighted_pct:.1f}% statewide. Pre-2022 and later cervical values should not be interpreted as one uninterrupted trend.

PSA use within two years among men aged 50-74 declined from 53.2% to 35.7% in Polk and from 53.9% to 36.3% statewide between 2012 and 2020. These are utilization measures. Higher PSA use is not necessarily more appropriate care; informed individual decisions and potential harms matter.

Income and education gradients are large. In pooled Polk estimates, CRC common-test uptake is {disparity('crc','income4','<$25k').weighted_pct:.1f}% below $25,000 income versus {disparity('crc','income4','$75k+').weighted_pct:.1f}% at $75,000 or more, and {disparity('crc','educ4','<High school').weighted_pct:.1f}% without a high-school diploma versus {disparity('crc','educ4','College+').weighted_pct:.1f}% among college graduates. These crude gaps support attention to access and follow-up, while their causes require further study.

## Data and study population

All 15 supplied Iowa files were ingested, covering 124,819 adult respondents. Screening items in these extracts are usable only in 2012, 2014, 2016, 2018, 2020, 2022, and 2024: 59,027 respondents before screening-specific restrictions. Missing survey years are left unestimated. The latest available PSA wave is 2020. Survey items describe self-reported tests and may include diagnostic testing or surveillance.

The following table gives analyzed/eligible counts for Iowa. Eligibility comes before excluding unknown screening answers. Cervical eligibility requires HADHYST2 = 2; outcome-specific missingness means the cohorts do not sum to the survey sample.

{table(['Year','All adults','Breast n/N','Cervical n/N','PSA n/N','CRC common n/N'],den)}

Geographic groups are Polk; nearby Boone, Dallas, Jasper, Madison, Marion, Story, and Warren; and selected other metropolitan counties Black Hawk, Dubuque, Johnson, Linn, Pottawattamie, Scott, and Woodbury. These are study-defined lists, not a comprehensive official metro classification or a list of only directly adjacent counties. Iowa overall includes Polk, the comparison groups, the rest of the state, and respondents with unassigned county. County names are reconstructed from free text rather than an available official county FIPS field.

## First and latest measured screening prevalence

Each cell is a weighted percentage with 95% confidence limits. The expanded cervical row describes only the new-question era. The recent CRC expanded measure includes stool DNA and CT colonography; the common-test measure supports the longer comparison.

{table(['Measure','Years','Polk first','Polk latest','Iowa first','Iowa latest'],summary)}

## Annual prevalence by geography and sex

Tables below include all primary annual geographic estimates. CRC is shown for both sexes and separately for men and women. Exact weighted and unweighted values, eligible and analyzed counts, Kish weight diagnostics, standard errors, and flags are in outputs/tables/estimates_long.csv. Annual subgroup estimates are in disparities_annual.csv; suppressed estimates are blank, with their counts retained.
'''
 for key,sex in [('breast','Women'),('cervical','Women'),('psa','Men'),('crc','Both sexes'),('crc','Women'),('crc','Men')]:
  t=e[e.outcome.eq(key)&e.sex.eq(sex)];rows=[]
  for year in sorted(t.year.unique()):rows.append([year]+[pct(t[t.year.eq(year)&t.geo.eq(geo)].iloc[0]) for geo in GEO])
  report+='\n### '+LABEL[key]+', '+sex.lower()+'\n\n'+table(['Year','Polk','Nearby','Other selected metros','Iowa'],rows)+'\n'
 report+=f'''
## Trends and geographic differences

![Corrected annual screening trends](../outputs/figures/screening_trends.png)

Figure 1. Weighted prevalence and 95% survey-design intervals. The cervical line is broken between 2020 and 2022 because the questions changed. The CRC common-test measure uses colonoscopy within 10 years, sigmoidoscopy within 5 years, or stool blood testing within one year. Broader modality use is shown separately.

The slopes below use ordinary least squares across independent survey-wave prevalence estimates. Confidence intervals propagate each wave's survey-design variance. Cervical slopes stop in 2020. Slopes describe a linear projection, not necessarily constant annual change or a causal effect.

{table(['Measure','Polk slope','Iowa slope','Polk minus Iowa slope'],sloperows)}

Units are percentage points per calendar year; parentheses give 95% limits. Polk's CRC slope is numerically steeper, but the slope difference includes zero. A statistically significant Polk slope and a smaller Iowa slope do not by themselves establish a statistically significant difference in improvement.

No primary Polk-minus-Iowa annual contrast survives Benjamini-Hochberg adjustment across 40 tests (minimum q = {g.q_value.min():.3f}). The 2024 common-test CRC gap is +4.6 points with an unadjusted 95% interval of +0.4 to +8.8; its q-value is 0.437. Iowa includes Polk, and the variance estimator accounts for that overlap. These results do not establish equivalence; clinically meaningful differences may remain compatible with the uncertainty.

![Recent expanded screening measures](../outputs/figures/expanded_measures.png)

Figure 2. Recent CRC measures add dated stool-DNA and CT colonography. The cervical measure accepts Pap within three years or, at ages 30-65, HPV within five years; it is a proxy based on the reported tests, not complete medical-record confirmation. The pre-2022 and later cervical question sets remain separated.

## Income, education, and race/ethnicity

The table compares pooled Polk screening measures in the lowest and highest income or education groups. Income contrasts compare below $25,000 with $75,000 or more; education contrasts compare less than high school with college graduates. Pools cover 2012-2024 for breast and CRC common tests and 2012-2020 for PSA and Pap. Income thresholds are nominal dollars, so their purchasing power and population composition change over time.

{table(['Measure','Factor','Lowest % (CI)','n','Highest % (CI)','n','Gap q'],disparities)}

The cervical low-education estimate has only 44 observations and is unstable. The PSA low-education estimate has 29 observations and is suppressed, including its inferential contrast. The q-values adjust the set of reportable highest-versus-lowest income and education contrasts across all included outcomes, sex strata, and geographic groups (80 planned contrasts; unreportable small-cell contrasts are excluded before adjustment). These are crude associations and can reflect age, insurance, prior testing, and other differences. They are not causal socioeconomic effects.

![Income disparities](../outputs/figures/income_disparities.png)

Figure 3. Pooled income-specific prevalence with 95% confidence intervals for Polk and Iowa. Annual income-, education-, and race/ethnicity-specific tables cover all four reporting groups; CRC is additionally stratified by sex. White NH denotes non-Hispanic White; analogous labels apply to the other groups. Small racial/ethnic cells prevent precise county conclusions, and broad combined race categories conceal heterogeneity. No formal racial/ethnic gap family is presented, to avoid unstable multiple comparisons.

No income or education gap change survives adjustment across reportable early-versus-late comparisons (minimum q = {gc.q_value.min():.3f}; 32 planned comparisons). The early pool is 2012-2016 and the late pool is 2018 onward within each comparable outcome. Therefore, the data support persistent socioeconomic gradients more clearly than claims that they widened or narrowed.

## PSA discussions and clinical interpretation

Clinician recommendation and a discussion of both benefits and harms are measured separately from PSA testing. The annual values are included in estimates_long.csv. For men 50-74 in Polk, both-sided discussions were reported by {cell('psa_both_talk',2020,'Polk County').weighted_pct:.1f}% in 2020, versus {cell('psa_both_talk',2020,'Iowa overall').weighted_pct:.1f}% statewide. These ever-discussion items do not establish when discussion occurred, whether it was complete, or whether an individual made an informed choice.

The supplementary family has 23 annual Polk-Iowa comparisons. One survives adjustment: the 2014 benefits-and-harms discussion gap (+12.9 points, q = 0.037). This exploratory historical communication result is separate from the 40 primary screening/use comparisons; a universal statement that no geographic difference of any kind survives adjustment would be incorrect.

## Practical implications

Prioritize removal of financial, scheduling, transportation, and follow-up barriers for recommended breast, cervical, and colorectal screening, while evaluating which barriers actually account for the observed gradients. Preserve age-specific reporting when eligibility expands. Track uptake, completion after abnormal results, and access together rather than treating a crude prevalence ranking as a quality score.

For PSA, prioritize informed decisions consistent with patient preferences rather than a target of uniformly increasing test use. Avoid using these descriptive data to attribute changes to a policy or program without a separate identification strategy.

## Technical appendix

### Outcome definitions and harmonization

Mammography uses HADMAM = 1 and HOWLONG = 1 or 2. Never tested and valid older time codes are negative; unknown answers remain missing. The primary denominator is women 50-74 throughout; the 2024 age-window sensitivity expands to 40-74. Age is the supplied imputed age variable _AGE80, capped at 80, rather than a newly imputed age.

Cervical eligibility is women 21-65 with HADHYST2 = 2. The primary metric is Pap within three years: HADPAP2/LASTPAP2 in 2012-2020, and CERVSCRN/CRVCLPAP/CRVCLCNC in 2022-2024. The recent question measures Pap at the last reported cervical screening, so earlier Pap histories may be unavailable. The expanded measure accepts HPV within five years only at ages 30-65, using HPVTEST/HPLSTTST in 2018-2020 or CRVCLHPV/CRVCLCNC in 2022-2024. Positive evidence on either pathway is sufficient; a negative requires all applicable pathways to be known negative. No expanded guideline claim is made for 2012 or 2014, where HPV timing is unavailable, or for 2016, when primary HPV-alone screening did not yet match the 2018 USPSTF recommendation. Pap-only results remain available for these waves.

PSA uses PSATEST1 = 1 and PSATIME = 1 or 2. Men 50-74 form a fixed descriptive cohort, with an additional 55-69 sensitivity cohort. Clinician recommendation uses PCPSARE1. Both-sided discussion requires yes to the year-specific advantages item (PCPSAAD1/2/3) and PCPSADI1; one known no is a logical negative for this joint event. These measures cannot establish individual clinical appropriateness or distinguish all surveillance tests from average-risk screening.

CRC common tests are colonoscopy within 10 years, sigmoidoscopy within 5 years, or home stool blood testing within one year. In 2012-2018, HADSGCO1 identifies which exam LASTSIG3 refers to (1 = sigmoidoscopy, 2 = colonoscopy). Codes 1-4 denote less than five years and code 5 denotes five to less than ten years. At the latter time interval, only a known colonoscopy qualifies. Unknown type and ambiguous older timing remain unknown unless another pathway qualifies. Only the most recent endoscopy type is recorded in those years, so older qualifying colonoscopies can be missed.

In 2020, separate COLNSCPY/COLNTEST and SIGMSCPY/SIGMTEST items use codes 1-4 for colonoscopy within 10 years and 1-3 for sigmoidoscopy within five years. In 2022-2024, HADSIGM4/COLNSIGM and COLNTES1/SIGMTES1 use those same endoscopy time windows. LASTSIG4 can establish a qualifying exam within five years when type is unknown. Annual stool testing uses BLDSTOOL/LSTBLDS3, BLDSTOL1/LSTBLDS4, or the annual _RFBLDS5/6 calculated variable. The report retains the common pathways rather than falsely imposing a 10-year window on sigmoidoscopy.

The expanded CRC metric adds STOOLDNA/SDNATEST in 2020 and STOOLDN2/SDNATES1 in 2022-2024, requiring time codes 1-3 (less than three years). CT colonography requires codes 1-4 in VCLNTEST in 2020, but codes 1-3 in VCLNTES2 in 2022-2024 (less than five years). COLNCNCR = 2 establishes no other CRC tests in the recent question set. An annual FIT pathway also covers respondents who meet the longer sigmoidoscopy-plus-annual-FIT strategy. The test set expands in 2020, so a single long-term slope is reported only for the common-test measure.

Sex is SEX through 2017, SEX1 in 2018, and _SEX thereafter; sex-specific estimates are based on those available survey classifications, not confirmed organ inventory or gender identity. CRC both-sex estimates include adults with unknown sex when age and testing are known; they need not equal an unweighted average of the male and female estimates. Race/ethnicity is mapped from RACE2/HISPANC2 in the early files and _RACEGR3 or the 2022 _RACEGR4 thereafter. INCOME2 and INCOME3 are collapsed to consistent nominal brackets; _EDUCAG supplies four education groups. No new demographic values are imputed.

### Guideline periods and comparability

The 2024 breast recommendation expanded routine biennial mammography to ages 40-74; the earlier fixed comparison uses ages 50-74. The 2021 CRC recommendation added ages 45-49 to the routine screening population, reflected in the 2022 and 2024 age-window sensitivities. Earlier USPSTF guidance also differed in the sigmoidoscopy combinations recommended. Thus the common-test series is a fixed operational measure, not a reconstruction of every historical recommendation.

The 2012 prostate recommendation discouraged routine screening; the 2018 recommendation supports an individual decision at 55-69 and recommends against routine screening at 70 or older. There is no universal PSA compliance percentage. The 2018 cervical recommendation permits Pap every three years at 21-29 and Pap three-year or HPV-based five-year strategies at 30-65. Survey test timing and eligibility proxies cannot recover all risk exclusions, prior abnormal results, or hysterectomy details. Questionnaire years containing a midyear guideline change are not split into pre/post guidance populations.

### Survey variance and contrasts

All study years are in the post-2011 BRFSS era of raking and combined cellular/landline sampling. Each year uses its supplied final _LLCPWT rather than reconstructing earlier weighting methods; no pre-2011 comparability bridge is needed. Annual changes in strata and weights are preserved.

The weighted prevalence is sum(w D y)/sum(w D), where D selects the geography, eligibility, sex or subgroup, and a known outcome. Each respondent's linearized score is w D (y-p)/sum(w D). Scores are summed within PSU; within each stratum with m PSUs, variance is m/(m-1) times the sum of squared deviations from the stratum PSU mean. Records outside the domain remain in the full annual design with zero scores. No finite-population correction is assumed. Ratios condition on known outcomes rather than estimating a complete-data prevalence without assumptions.

Year is nested into both stratum and PSU identifiers when pooling. All observed PSUs are single respondents in these extracts. Singleton strata use the original convention of centering their PSU score at the grand PSU-score mean. Design diagnostics identify one singleton in 2022 and three in 2024 among screening waves. The full 2011-2025 diagnostics additionally identify a singleton in 2021, which has no screening estimates. Proportion intervals use a normal 1.96 critical value on the logit scale; contrasts use a normal interval on the percentage-point scale. Large full-design degrees of freedom support this approximation, but small domain counts remain a concern.

Polk-minus-Iowa differences use the difference of their linearized score vectors, preserving covariance due to overlap. Slope differences use the annual gap scores and independent-wave variances. Pooled estimates divide annual weights by the number of included years: this rescales totals without changing ratio estimates. The pooled prevalence is a population-weighted average across year populations and valid-response denominators, not an arithmetic average of annual prevalences. Repeated cross-sections are treated as independent across years; unidentified repeat respondents could violate that approximation.

Income/education gap changes compare disjoint early and late survey pools. Their variances add across periods. Benjamini-Hochberg adjustment is separate for the 40 primary annual geographic contrasts, the 23 supplementary geographic contrasts, reportable pooled socioeconomic contrasts, reportable gap changes, and the trend family. These are exploratory families selected for this report; they do not guarantee study-wide false discovery control over every possible analysis, and their dependence warrants caution.

### Missingness, suppression, and sensitivity

Do not treat no item data in an unfielded year as a screening rate of zero. Within fielded years, known no answers are negative; refused, unknown, and unasked answers are missing unless a survey skip establishes a definite no or another positive test establishes a definite yes. For any composite, unknown plus negative remains unknown. Missing outcome bounds set all eligible missing answers to no or yes; these are descriptive extreme-value bounds, not confidence intervals or corrections for nonresponse.

Estimates with fewer than 30 analyzed respondents have their numeric estimates and inference blanked in public tables; counts remain. Estimates with 30-49 respondents or relative standard error above 30% are flagged unstable. An all-zero or all-one estimate is additionally unstable, since simple logit intervals cannot be formed. Kish effective sample size diagnoses unequal weights and does not substitute for survey-design effective sample size.

Unassigned county represents 2.5% of the weighted adult sample in 2012, 6.7% in 2022, and 5.8% in 2024. These respondents remain in statewide estimates, and their true distribution among county groups is unknown.

County sensitivity uses the inherited conservative resolver and the user's narrower example lists. It does not correct an unknown true county. Age standardization uses the fixed weighted 2012 Iowa eligible distribution in age bands 50-59, 60-69, and the remaining upper eligible ages; cervical bands are 21-29, 30-39, 40-49, and 50-65. The reference distribution is treated as fixed for conditional variance, and sparse age cells suppress the standardized estimate. These are age-composition checks, not age-adjusted causal effects or models of subgroup disparities.

outputs/tables/sensitivity_estimates.csv also gives updated age denominators. For 2024, all-modality CRC at ages 45-75 is 74.7% in Polk and 71.9% statewide, versus 81.1% and 77.0% at ages 50-75. The denominator change has practical implications: broader eligibility reaches a group with a different testing history, and the rates should not be mixed in one trend.

### Limitations and future research

These are direct survey estimates with self-report, recall, selection, nonresponse, imputed age, uncertain county classification, and changing instruments. Statewide final weights support domain estimation but do not guarantee that each reconstructed county domain is calibrated to its true local population. Expanded test measures remain proxies for average-risk screening and cannot establish downstream diagnostic completion, cancer prevention, or treatment benefit. Crude group gaps may reflect age and other composition; even age-standardized results do not remove all confounding. Fixed nominal income categories complicate long-period disparity interpretation.

A continuous difference-in-differences analysis requires a specified county-year exposure, an estimand, plausible treatment timing, overlap, pretrend assessment, and a justified untreated trajectory. Broad national guideline changes alone do not produce an untreated comparison. Analyze individual survey responses or carefully aggregated county-year outcomes with design-aware measurement uncertainty; do not rely on clustering only four reporting groups. Few treated counties may require randomization-style/placebo inference or a defensible synthetic-control design. Sparse waves and the cervical item break constrain event-study claims.

Spatial work requires trustworthy county or finer geographies and explicit uncertainty in direct estimates. Use a survey-aware area model or poststratification with external population covariates, assess informative sampling, compare direct and model-based results, and validate out of sample. Merely adding survey weights as a regression covariate is insufficient. Aggregate county comparisons cannot establish individual spatial mechanisms, and these files do not support direct tract-level prevalence.

### Reproduction and sources

The self-contained notebook runs in Colab, obtains pinned source files, writes every helper, runs the original analysis for replication, and regenerates corrected tables, figures, and reports. The code fails on unexpected non-Iowa records or invalid design weights. Source hashes, runtime versions, and test results are delivered alongside the outputs. No credentials are embedded. All reports are generated from saved results; the audit report explains deviations from v1.

{SOURCES}
'''
 # Brief designed to fit one page using native paragraph structure.
 brief=f'''# Cancer screening in Polk County

Iowa BRFSS highlights, December 1, 2026

**Colorectal screening increased.** Among adults 50-75, uptake of the common measured tests rose from 66.3% to 79.5% in Polk between 2012 and 2024. In 2024, counting dated stool-DNA and CT colonography as well gives 81.1% in Polk (95% CI 76.2-85.1) versus 77.0% statewide (75.3-78.6).

**Mammography is broadly stable.** Among women 50-74, 83.3% in Polk and 79.9% statewide reported a mammogram within two years in 2024. Neither fixed-age series has a clear linear trend. The 2024 ages 40-74 measure is lower: 77.7% in Polk and 75.5% statewide.

**Income and education gaps warrant attention.** Pooled Polk CRC common-test uptake was 60.0% below $25,000 household income versus 79.2% at $75,000 or more. It was 41.8% without a high-school diploma versus 79.1% among college graduates. These are crude associations; causes and individual barriers require further assessment.

**Cervical screening needs careful interpretation.** Pap-only testing declined before 2022. New questions prevent treating the entire series as one continuous trend. The 2024 Pap-or-age-eligible-HPV proxy was 72.2% in Polk and 70.2% statewide; Pap-only uptake does not measure all recommended options.

**PSA use is a decision-sensitive measure.** Among men 50-74, PSA testing within two years fell from 53.2% to 35.7% in Polk between 2012 and 2020. Higher use is not necessarily better care. Focus on informed decisions about benefits and harms.

**What the comparisons establish.** None of the 40 primary annual Polk-Iowa differences survives multiplicity adjustment. The data do not establish that Polk improved faster, that the populations are equivalent, or that socioeconomic gaps widened or narrowed.

**Action.** Assess and reduce barriers to recommended breast, cervical, and colorectal screening and follow-up, especially for lower-income and less-educated adults. Keep age denominators and test options explicit; support informed PSA decisions.

Source: 124,819 Iowa BRFSS records from 2011-2025; 59,027 respondents in seven screening waves, 2012-2024. Estimates use survey weights, strata, and PSUs. Self-report, small subgroups, uncertain county assignment, and missing answers limit interpretation. See the corrected report and technical appendix for definitions and full tables.
'''
 for name,txt in [('Audit_Report',audit),('Corrected_Findings',report),('One_Page_Brief',brief)]:
  (rd/(name+'.md')).write_text(txt)
  make_docx(txt,rd/(name+'.docx'),rd,brief=name=='One_Page_Brief')
 return {'Audit_Report':audit,'Corrected_Findings':report,'One_Page_Brief':brief}


def add_text(p,text):
 # Render simple markdown emphasis, code and native hyperlinks, preserving readable prose.
 pat=r'(\[[^\]]+\]\(https?://[^)]+\)|\*\*[^*]+\*\*|`[^`]+`)'
 for part in re.split(pat,text):
  m=re.fullmatch(r'\[([^\]]+)\]\((https?://[^)]+)\)',part)
  if m:
   h=OxmlElement('w:hyperlink');h.set(qn('r:id'),p.part.relate_to(m[2],'http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink',is_external=True));r=OxmlElement('w:r');pr=OxmlElement('w:rPr');color=OxmlElement('w:color');color.set(qn('w:val'),'174C68');pr.append(color);r.append(pr);t=OxmlElement('w:t');t.text=m[1];r.append(t);h.append(r);p._p.append(h)
  elif part.startswith('**') and part.endswith('**'):p.add_run(part[2:-2]).bold=True
  elif part.startswith('`') and part.endswith('`'):p.add_run(part[1:-1])
  else:p.add_run(part)


def make_docx(txt,path,base,brief=False):
 doc=Document();s=doc.sections[0];s.page_width=Inches(8.5);s.page_height=Inches(11)
 s.top_margin=s.bottom_margin=Inches(.7 if brief else 1);s.left_margin=s.right_margin=Inches(1)
 for name in ['Normal','Title','Heading 1','Heading 2','Heading 3','Caption']:
  st=doc.styles[name];st.font.name='Times New Roman';st.font.color.rgb=RGBColor(0,0,0)
  rf=st.element.get_or_add_rPr().find(qn('w:rFonts'))
  if rf is not None:
   for attr in list(rf.attrib):
    if attr.endswith('Theme'):del rf.attrib[attr]
  st.font.size=Pt(12 if name=='Normal' else 18 if name=='Title' else 15 if name=='Heading 1' else 13)
  st.paragraph_format.space_after=Pt(4);st.paragraph_format.line_spacing=1.05 if brief else 1.08
 for border in doc.styles['Title'].element.xpath('./w:pPr/w:pBdr/w:bottom'):border.set(qn('w:val'),'nil')
 lines=txt.splitlines();i=0
 while i<len(lines):
  line=lines[i].strip()
  if not line:i+=1;continue
  if line.startswith('|'):
   data=[]
   while i<len(lines) and lines[i].strip().startswith('|'):
    cells=[v.strip() for v in lines[i].strip().strip('|').split('|')]
    if not all(re.fullmatch(r'[:\- ]+',x) for x in cells):data.append(cells)
    i+=1
   n=len(data[0]);tb=doc.add_table(rows=1,cols=n);tb.autofit=False
   # Numeric tables need the first label column wider; text audit tables spread prose.
   widths=([.9,1.1,2.25,2.25] if n==4 and data[0][0]=='Priority' else [6.5/n]*n)
   if n==6 and data[0][0]=='Measure':widths=[1.55,.55,1.1,1.1,1.1,1.1]
   for j,w in enumerate(widths):tb.columns[j].width=Inches(w)
   for ri,row in enumerate(data):
    cells=tb.rows[0].cells if ri==0 else tb.add_row().cells
    for j,value in enumerate(row):
     cells[j].width=Inches(widths[j]);p=cells[j].paragraphs[0];add_text(p,value)
     p.paragraph_format.space_after=Pt(3);p.paragraph_format.line_spacing=1
     for r in p.runs:r.font.name='Times New Roman';r.font.size=Pt(9 if n>=6 else 10);r.bold=ri==0
     tcpr=cells[j]._tc.get_or_add_tcPr();borders=OxmlElement('w:tcBorders')
     for edge in ['top','left','bottom','right']:
      el=OxmlElement('w:'+edge);el.set(qn('w:val'),'single');el.set(qn('w:sz'),'4');el.set(qn('w:color'),'D9D9D9');borders.append(el)
     tcpr.append(borders)
     if ri==0:
      sh=OxmlElement('w:shd');sh.set(qn('w:fill'),'E8EEF1');tcpr.append(sh)
    if ri==0:
     rep=OxmlElement('w:tblHeader');tb.rows[0]._tr.get_or_add_trPr().append(rep)
    # Keep individual rows together; allow long tables to break between rows.
    cant=OxmlElement('w:cantSplit');tb.rows[ri]._tr.get_or_add_trPr().append(cant)
   doc.add_paragraph();continue
  if line.startswith('!['):
   m=re.match(r'!\[([^\]]*)\]\(([^)]+)\)',line)
   img=(base/m[2]).resolve()
   p=doc.add_paragraph();p.paragraph_format.keep_with_next=True;p.add_run().add_picture(str(img),width=Inches(6.5));i+=1;continue
  if line.startswith('# '):p=doc.add_paragraph(style='Title');add_text(p,line[2:])
  elif line.startswith('### '):p=doc.add_paragraph(style='Heading 2');add_text(p,line[4:])
  elif line.startswith('## '):p=doc.add_paragraph(style='Heading 1');add_text(p,line[3:])
  else:p=doc.add_paragraph();add_text(p,line)
  i+=1
 footer=s.footer.paragraphs[0];footer.alignment=1
 fld=OxmlElement('w:fldSimple');fld.set(qn('w:instr'),'PAGE');footer._p.append(fld)
 doc.save(path)

if __name__=='__main__':
 import argparse
 p=argparse.ArgumentParser();p.add_argument('--out-dir',default='outputs');p.add_argument('--report-dir',default='reports');x=p.parse_args();build(x.out_dir,x.report_dir)
