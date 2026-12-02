"""Build audit text and editable Word reports from the computed CSV tables."""
from pathlib import Path
import re
import pandas as pd
from docx import Document
from docx.shared import Inches,Pt,RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
HERE=Path(__file__).resolve().parent
T=HERE/'tables';R=HERE/'reports'
NCI='https://sae.cancer.gov/nhis-brfss/'
LABEL={'mammo50':'Mammography 50–74','mammo40':'Mammography 40+','pap':'Pap within 3y¹','fobt':'FOBT conditional²','colon':'Colonoscopy 10y','guidance_crc':'Guidance CRC','psa':'PSA 1y, ages 55–69'}
def table(headers,rows):return '\n'.join(['| '+' | '.join(headers)+' |','| '+' | '.join(['---']*len(headers))+' |']+['| '+' | '.join(map(str,row))+' |' for row in rows])
def f(v):return f'{v:.1f}'
def est(r,source='direct'):
 return f'{r.weighted_pct:.1f} ({r.lcl_pct:.1f}–{r.ucl_pct:.1f})' if source=='direct' else f'{r.nci_pct:.1f} ({r.nci_lcl:.1f}–{r.nci_ucl:.1f})'
def hyperlink(p,text,url):
 rel=p.part.relate_to(url,'http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink',is_external=True)
 h=OxmlElement('w:hyperlink');h.set(qn('r:id'),rel);r=OxmlElement('w:r');pr=OxmlElement('w:rPr');color=OxmlElement('w:color');color.set(qn('w:val'),'1F4E79');pr.append(color);r.append(pr);t=OxmlElement('w:t');t.text=text;r.append(t);h.append(r);p._p.append(h)
def inline(p,text):
 pattern=r'\[([^\]]+)\]\(([^)]+)\)|\*\*([^*]+)\*\*|`([^`]+)`'
 pos=0
 for m in re.finditer(pattern,text):
  p.add_run(text[pos:m.start()])
  if m.group(1):hyperlink(p,m.group(1),m.group(2))
  else:p.add_run(m.group(3) or m.group(4)).bold=bool(m.group(3))
  pos=m.end()
 p.add_run(text[pos:])
def word(md,path,brief=False):
 doc=Document();sec=doc.sections[0];sec.page_width=Inches(8.5);sec.page_height=Inches(11)
 sec.top_margin=sec.bottom_margin=sec.left_margin=sec.right_margin=Inches(1)
 for name in ['Normal','Title','Heading 1','Heading 2','Caption']:
  s=doc.styles[name];s.font.name='Times New Roman';s.font.color.rgb=RGBColor(0,0,0)
  for attr in ['asciiTheme','hAnsiTheme','eastAsiaTheme','cstheme']:
   rf=s.element.find('.//'+qn('w:rFonts'))
   if rf is not None:rf.attrib.pop(qn('w:'+attr),None)
 doc.styles['Normal'].font.size=Pt(12);doc.styles['Normal'].paragraph_format.line_spacing=1.1;doc.styles['Normal'].paragraph_format.space_after=Pt(6)
 doc.styles['Title'].font.size=Pt(18);doc.styles['Title'].paragraph_format.space_after=Pt(10)
 doc.styles['Heading 1'].font.size=Pt(15);doc.styles['Heading 1'].paragraph_format.space_before=Pt(12);doc.styles['Heading 1'].paragraph_format.space_after=Pt(6)
 doc.styles['Heading 2'].font.size=Pt(13)
 doc.styles['Caption'].font.size=Pt(10)
 for border in doc.styles['Title'].element.xpath('./w:pPr/w:pBdr/w:bottom'):border.set(qn('w:val'),'nil')
 footer=sec.footer.paragraphs[0];footer.alignment=1;footer.style='Caption';field=OxmlElement('w:fldSimple');field.set(qn('w:instr'),'PAGE');footer._p.append(field)
 lines=md.splitlines();i=0;pending_break=False
 while i<len(lines):
  line=lines[i].strip()
  if not line:i+=1;continue
  if line=='<!-- PAGEBREAK -->':pending_break=True;i+=1;continue
  if line.startswith('| '):
   block=[]
   while i<len(lines) and lines[i].strip().startswith('| '):block.append(lines[i]);i+=1
   rows=[[v.strip() for v in l.strip().strip('|').split('|')] for l in block if not re.match(r'^\|\s*---',l)]
   tb=doc.add_table(rows=1,cols=len(rows[0]));tb.style='Table Grid';tb.autofit=False
   total=6.5;cols=len(rows[0]);widths=([1.45,1.85,1.85,.65,.70] if 'Direct (95% CI)' in rows[0] else [2.1,1.1,1.1,1.1,1.1]) if cols==5 else ([3.5,1.5,1.5] if cols==3 else [1.3,5.2])
   for c,w in zip(tb.columns,widths):c.width=Inches(w)
   for ridx,row in enumerate(rows):
    cells=tb.rows[0].cells if ridx==0 else tb.add_row().cells
    for k,(cell,txt) in enumerate(zip(cells,row)):
     cell.width=Inches(widths[k]);cell.vertical_alignment=1
     p=cell.paragraphs[0];p.paragraph_format.line_spacing=1.0;p.paragraph_format.space_after=Pt(3);p.paragraph_format.space_before=Pt(3);inline(p,txt)
     for run in p.runs:run.font.size=Pt(10);run.font.name='Times New Roman';run.bold=ridx==0
     if ridx==0:
      shade=OxmlElement('w:shd');shade.set(qn('w:fill'),'E7E6E6');cell._tc.get_or_add_tcPr().append(shade)
    if ridx==0:
     repeat=OxmlElement('w:tblHeader');tb.rows[0]._tr.get_or_add_trPr().append(repeat)
    keep=OxmlElement('w:cantSplit');tb.rows[ridx]._tr.get_or_add_trPr().append(keep)
   continue
  if line.startswith('!['):
   match=re.match(r'!\[([^\]]*)\]\(([^)]+)\)',line);img=(R/match.group(2)).resolve()
   doc.add_picture(str(img),width=Inches(6.5));p=doc.add_paragraph(style='Caption');inline(p,match.group(1));i+=1;continue
  if line.startswith('# '):p=doc.add_paragraph(style='Title');inline(p,line[2:])
  elif line.startswith('## '):p=doc.add_paragraph(style='Heading 1');inline(p,line[3:])
  elif line.startswith('### '):p=doc.add_paragraph(style='Heading 2');inline(p,line[4:])
  elif line.startswith('- '):p=doc.add_paragraph(style='List Bullet');inline(p,line[2:])
  else:p=doc.add_paragraph();inline(p,line)
  if pending_break:
   p.paragraph_format.page_break_before=True;pending_break=False
  i+=1
 doc.save(path)

def build():
 R.mkdir(exist_ok=True)
 c=pd.read_csv(T/'nci_comparison.csv');a=pd.read_csv(T/'direct_definition_reconstructions.csv');native=pd.read_csv(T/'native_v3_v4_pooled.csv');hist=pd.read_csv(T/'historical_no_overlap.csv')
 def get(key,geo='Polk County',period='2021-2023'):return c[(c.measure==key)&(c.geo==geo)&(c.period==period)].iloc[0]
 def alt(key,geo,period='2021-2023'):return a[(a.measure==key)&(a.geo==geo)&(a.period==period)].iloc[0]
 recent=[]
 for k in ['mammo50','mammo40','pap','colon','guidance_crc']:
  p=get(k);s=get(k,'Iowa overall');recent.append([LABEL[k],f(p.weighted_pct),f(p.nci_pct),f(s.weighted_pct),f(s.nci_pct)])
 overview=table(['Measure','Polk direct','Polk NCI','Iowa direct','Iowa NCI'],recent)
 md=f'''# NCI benchmark audit of Iowa BRFSS
December 1, 2026. NCI data retrieved December 2, 2026 UTC.

## The results reproduce; external agreement is mixed
Both archived implementations reproduce: all 160 v3 and 160 v4 primary outcome rows, including denominators, prevalence, standard errors and confidence limits, match the saved tables to numerical precision (maximum difference below 1.5 × 10⁻¹⁴). This confirms reproducibility of the audited calculations. It does not establish that every measure estimates the same population quantity as NCI.

Recent statewide mammography is close to NCI: 79.4% versus 78.5% at ages 50–74. The reconstructed full CRC measure is {get('guidance_crc','Iowa overall').weighted_pct:.1f}% versus {get('guidance_crc','Iowa overall').nci_pct:.1f}%. Three large discrepancies remain: Polk mammography at ages 50–74 (80.9% versus 58.0%), Polk guidance CRC (79.2% versus 67.6%), and Iowa Pap testing (50.3% versus 63.0%). The NCI values for recent Polk mammography, Pap, FOBT, colonoscopy and CRC were independently confirmed in NCI’s linked State Cancer Profiles exports.

{overview}

Percentages. Direct estimates use BRFSS 2022; NCI estimates cover 2021–2023. Pap¹ uses the v4 no-hysterectomy denominator. Guidance CRC is a new reconstruction of NCI’s period-specific definition, distinct from v4’s primary common-test CRC series.

Across 40 overlapping geographic, period and measure comparisons, 26 point differences are within 5 percentage points and 34 pairs of published intervals overlap. These are descriptive checks, not a pass rate, a test of equivalence or evidence that one source is correct. Pap and FOBT retain denominator uncertainties described below. NCI combines NHIS, BRFSS and auxiliary data in a model; the estimates are related to, but different from, direct BRFSS estimates.

<!-- PAGEBREAK -->
## Scope and definition matching
The comparison retains the native v3/v4 series and separately reconstructs the NCI definitions. The [NCI methodology]({NCI}methodology.html) describes its combined-survey model, including changes after 2011; its [FAQs]({NCI}faqs.html) describe adjustment of county estimates to modeled state estimates. NCI is a useful external benchmark, with shared BRFSS inputs, rather than an independent validation sample.

{table(['Published measure','Comparison used in this audit'],[
 ['Mammography','Within 2 years, women 50–74; women 40+ assessed separately. The default 40+ map is not the same denominator as 40–74.'],
 ['Pap smear','Pap within 3 years, ages 21–65. v4 excludes reported hysterectomy; all-women sensitivity is provided because NCI’s measure page does not specify hysterectomy handling.'],
 ['FOBT','Annual home test, ages 50–75, with a colonoscopy-10y exclusion. Conditional-denominator and joint-event interpretations are both tabulated.'],
 ['Colonoscopy','Within 10 years, both sexes ages 50–75. Separate from any endoscopy.'],
 ['Guidance CRC','2011–2019: annual FOBT, colonoscopy 10y, or sigmoidoscopy 5y AND FOBT 3y. 2021–2023 adds timely DNA and CT testing and sigmoidoscopy 5y alone.'],
 ['PSA','Within 1 year, men 55–69; native v3/v4 uses within 2 years at ages 50–74. Utilization, not screening compliance.'],
 ['Endoscopy / CRC test ever','Published historical measures end in 2010. No temporal overlap with the supplied files beginning in 2011.']])}

{table(['NCI period','BRFSS waves actually used'],[['2011–2016','2012, 2014, 2016'],['2017–2019','2018'],['2021–2023','2022']])}

For PSA the NCI labels are 2012–2016 and 2018–2019, although the service stores them in its 2011–2016 and 2017–2019 tables. Screening questions are not available every year. The 2024/2025 files cannot validate an NCI series ending in 2023. NCI’s published CRC benchmarks combine sexes; they do not validate the local sex-specific CRC estimates. Nearby and other-metro groups also lack a directly matching NCI benchmark here.

<!-- PAGEBREAK -->
## Recent comparisons and remaining discrepancies
![Figure 1. Direct BRFSS 2022 and NCI 2021–2023 estimates. Definitions and denominator caveats are stated in the figure and preceding table.](../figures/01_recent_comparison.png)

The largest point difference is Polk mammography at ages 50–74: {get('mammo50').difference_pp:.1f} percentage points. The direct 95% interval is {get('mammo50').lcl_pct:.1f}–{get('mammo50').ucl_pct:.1f}; NCI publishes {get('mammo50').nci_lcl:.1f}–{get('mammo50').nci_ucl:.1f}. Both the SAE service and State Cancer Profiles publish 58.0%. This verifies retrieval, not the underlying model’s accuracy.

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
The [NCI FOBT page]({NCI}estimates/fobt.html) specifies annual home testing with an exclusion for colonoscopy within 10 years. It also states that a processing error in the 2017–2019 release was corrected in September 2025. This audit uses the currently served estimates and freezes their retrieval.

The website does not provide executable denominator code. The primary reconstruction interprets the exclusion as a conditional denominator: annual testing among respondents known not to have recent colonoscopy. A joint-event alternative instead measures annual testing AND no recent colonoscopy among all age-eligible respondents; an unrestricted annual-test alternative is also retained. None is selected because it happens to match NCI better.

{table(['BRFSS 2022 construction','Polk (%)','Iowa (%)'],[
 ['FOBT, conditional no-colonoscopy denominator',f(alt('fobt','Polk County').weighted_pct),f(alt('fobt','Iowa overall').weighted_pct)],
 ['FOBT AND no colonoscopy, all ages 50–75',f(alt('fobt_joint','Polk County').weighted_pct),f(alt('fobt_joint','Iowa overall').weighted_pct)],
 ['FOBT, unrestricted ages 50–75',f(alt('fobt_all','Polk County').weighted_pct),f(alt('fobt_all','Iowa overall').weighted_pct)],
 ['NCI published FOBT, 2021–2023',f(get('fobt').nci_pct),f(get('fobt','Iowa overall').nci_pct)],
 ['Pap 3y, reported no hysterectomy',f(alt('pap','Polk County').weighted_pct),f(alt('pap','Iowa overall').weighted_pct)],
 ['Pap 3y, all women ages 21–65',f(alt('pap_allwomen','Polk County').weighted_pct),f(alt('pap_allwomen','Iowa overall').weighted_pct)]])}

{table(['Historical NCI measure','2004–2007 Polk / Iowa','2008–2010 Polk / Iowa'],[[label, ' / '.join(f(hist[(hist.measure==key)&(hist.geo==geo)&(hist.period=='2004-2007')].iloc[0].nci_pct) for geo in ['Polk County','Iowa overall']), ' / '.join(f(hist[(hist.measure==key)&(hist.geo==geo)&(hist.period=='2008-2010')].iloc[0].nci_pct) for geo in ['Polk County','Iowa overall'])] for key,label in [('endoscopy','Ever endoscopy, ages 50+'),('crc_ever','CRC ever / FOBT within 2y')]])}

The endoscopy and CRC-ever links are accounted for above. Their definitions and periods cannot validate post-2011 colonoscopy or guidance-sufficient CRC. Complete historical intervals are in `historical_no_overlap.csv`.

<!-- PAGEBREAK -->
## Complete overlapping comparisons: Iowa
All percentages are shown as estimate (95% interval). Difference is direct minus NCI in percentage points. BRFSS sample sizes are unweighted, analyzed denominators.

'''
 for gi,geo in enumerate(['Iowa overall','Polk County']):
  if gi:md+='\n<!-- PAGEBREAK -->\n## Complete overlapping comparisons: Polk\n\n'
  for period in ['2011-2016','2017-2019','2021-2023']:
   sub=c[(c.period==period)&(c.geo==geo)]
   rows=[[LABEL[x.measure],est(x),est(x,'nci'),f'{x.difference_pp:+.1f}',int(x.n_analysed)] for x in sub.itertuples()]
   md+='### '+period+'\n\n'+table(['Measure','Direct (95% CI)','NCI (95% interval)','Δ pp','n'],rows)+'\n\n'
  md+='¹ Direct Pap uses reported no hysterectomy; NCI page does not specify its handling. ² FOBT uses a conditional denominator, with alternatives in the sensitivity table. PSA NCI periods are 2012–2016 and 2018–2019.\n'
 md+='''
<!-- PAGEBREAK -->
## Technical appendix and audit disposition
The analysis reads all 124,819 records in the supplied 2011–2025 files, verifies their SHA-256 checksums, and uses the available even-year screening waves for comparison. Archived v3 and v4 code and saved tables are included. All 320 primary annual rows reproduce, including county groups and sex-specific CRC estimates; external comparisons are limited to Polk and Iowa where the geographic units correspond.

Direct estimates use _LLCPWT with the full annual _STSTR and _PSU design retained during domain estimation. Pooled strata and PSUs are nested within survey year, and weights are divided by the number of included waves. The weighted proportion is the sum of weighted positive responses divided by the sum of weights for valid domain responses. Taylor linearization sums PSU scores within strata; the inherited centered adjustment is used for singleton strata. Confidence intervals use a logit transformation and a normal 1.96 critical value. These reproduce the prior analytic convention; they are not NCI’s model intervals.

A composite is positive if any qualifying modality is positive and negative if all are known negative; otherwise it is missing. Counts, weighted missingness and extreme missing-response bounds are exported. Pre-2020 endoscopy questions identify the latest exam type, so cannot recover every prior colonoscopy. NCI’s restricted NHIS inputs and modeling code are not reproduced.

County assignment uses CPCOUNTY free text, not verified public county FIPS. Conservative parsing changes the 29 Polk reconstructions by less than 0.83 points. It does not resolve missing county data, frame coverage or the suitability of statewide weights for county estimates.

No independent-sample z-tests are performed: NCI and direct estimates share BRFSS inputs, and their covariance is unavailable. Interval overlap is descriptive and cannot establish equivalence. No local values are calibrated to NCI, and no NCI values are silently corrected. The exceptionally narrow published Polk mammography interval and the large recent point discrepancy warrant checking with NCI before treating either source as definitive for that county.

Numerical reproducibility is confirmed; external consistency is strongest for recent statewide mammography and CRC. The recent Polk mammography and CRC gaps and statewide Pap gap remain unresolved. The audit does not externally validate all v3/v4 findings.

### Sources and reproducibility
'''
 for name,label in [('mammography','Mammography'),('pap-smear','Pap smear'),('fobt','FOBT'),('colonoscopy','Colonoscopy'),('endoscopy','Endoscopy'),('crc','CRC test ever'),('guidance-sufficient-crc','Guidance sufficient CRC'),('psa','PSA')]:md+=f'[{label}]({NCI}estimates/{name}.html). '
 md+='\n\nThe frozen service is `Public_SAE/BRFSS_RY2025/MapServer`; the release name is not a claim that estimates include survey year 2025. `sources/manifest.json` records all query URLs and hashes. Six recent Polk measures (18 numeric values including interval endpoints) agree exactly between the SAE service and State Cancer Profiles exports. `validation.json`, `reproduction_checks.csv` and `nci_source_crosscheck.csv` document verification. Run `audit.py`, `figures.py` and `build_reports.py`, or use the accompanying Colab notebook.\n'
 (R/'NCI_Audit_Report.md').write_text(md);word(md,R/'NCI_Audit_Report.docx')
 brief=f'''# NCI benchmark audit: highlights
December 1, 2026. Iowa and Polk County BRFSS versus published NCI small-area estimates.

**The calculations reproduce.** All 160 v3 and 160 v4 primary estimate rows match their saved prevalence, standard errors, confidence limits and denominators to numerical precision. External agreement is mixed, so the NCI comparison supports selected findings rather than validating the full analysis.

{overview}

Percentages. Direct BRFSS uses 2022; NCI uses 2021–2023. Pap¹ is Pap-only among women reporting no hysterectomy; NCI’s page does not specify that exclusion. Guidance CRC is reconstructed using NCI’s definition, distinct from native v4 common-test CRC.

**Statewide mammography and CRC are close.** Differences are {get('mammo50','Iowa overall').difference_pp:+.1f} and {get('guidance_crc','Iowa overall').difference_pp:+.1f} percentage points. Polk mammography differs by +22.9 points, Polk guidance CRC by +11.6 points, and Iowa Pap testing by −12.7 points. Recent Polk NCI values were confirmed against NCI’s linked State Cancer Profiles exports. Conservative county parsing does not explain the large gaps.

**Definition matching matters.** NCI PSA is within 1 year at ages 55–69; native v3/v4 uses 2 years at ages 50–74. Matching reduces the early Iowa gap from +15.0 to +8.5 points and the 2018 gap from +1.8 to −1.2 points. FOBT retains conditional-denominator and joint-event alternatives because NCI does not publish its executable exclusion rule.

**Limits of the check.** The eight requested links are covered. Endoscopy and CRC-ever end in 2010, before the local files. Recent NCI series stop in 2023. NCI combines NHIS and BRFSS in a model, so agreement with direct BRFSS is not expected to be exact. The 40 overlapping comparisons include 34 overlapping interval pairs; overlap is not a test of equivalence. Large county discrepancies remain unresolved.

[Full report and reproducible package](https://github.com/jsemprini/polk-brfss-test2/tree/main/final_v6). Source URLs, frozen NCI data, comparison tables, figures, Python workflow and a Colab notebook are included.
'''
 (R/'One_Page_Brief.md').write_text(brief);word(brief,R/'One_Page_Brief.docx',brief=True)
 print('Created reports in Markdown and Word')
if __name__=='__main__':build()
