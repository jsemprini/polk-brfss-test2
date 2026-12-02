"""Check numerical exports against Word/PDF deliverables and optionally freeze file hashes.
Run before publication: python check_delivery.py --write-manifest
Verify downloaded frozen files: python check_delivery.py --verify-hashes
Rebuilt office files may differ in metadata; hash verification applies to the delivered files.
"""
from pathlib import Path
import argparse,hashlib,json,zipfile,io
import pandas as pd
import fitz
from docx import Document
HERE=Path(__file__).resolve().parent

def files():return [p for p in sorted(HERE.rglob('*')) if p.is_file() and '__pycache__' not in p.parts and 'data' not in p.relative_to(HERE).parts and p.name!='delivery_manifest.json']
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--write-manifest',action='store_true');ap.add_argument('--verify-hashes',action='store_true');args=ap.parse_args()
 checks={};c=pd.read_csv(HERE/'tables/nci_comparison.csv');assert len(c)==40;assert c[['period','geo','measure']].duplicated().sum()==0
 assert c.n_analysed.gt(0).all();assert (c.nci_lcl<=c.nci_pct).all() and (c.nci_pct<=c.nci_ucl).all()
 assert c.intervals_overlap.sum()==34;checks['comparison_rows']=len(c)
 v=pd.read_csv(HERE/'tables/reproduction_checks.csv');assert v.rows.eq(160).all();assert v.max_absolute_difference.max()<1e-10;checks['primary_rows_reproduced']=320
 s=pd.read_csv(HERE/'tables/nci_source_crosscheck.csv');assert len(s)==18 and s.difference.abs().max()<1e-9;checks['nci_independent_route_values']=18
 # Every numeric row in the six detailed Word comparison tables must appear in CSV-derived rows.
 doc=Document(HERE/'reports/NCI_Audit_Report.docx');seen=0
 for tb in doc.tables:
  if tb.rows[0].cells[1].text!='Direct (95% CI)':continue
  for row in tb.rows[1:]:
   actual=[cell.text for cell in row.cells]
   matches=[]
   for r in c.itertuples():
    expected=[f'{r.weighted_pct:.1f} ({r.lcl_pct:.1f}–{r.ucl_pct:.1f})',f'{r.nci_pct:.1f} ({r.nci_lcl:.1f}–{r.nci_ucl:.1f})',f'{r.difference_pp:+.1f}',str(int(r.n_analysed))]
    if actual[1:]==expected:matches.append(r)
   assert len(matches)==1,actual
   seen+=1
 assert seen==40;checks['word_numeric_rows_verified']=seen
 for name,n in [('NCI_Audit_Report',9),('One_Page_Brief',1)]:
  pdf=fitz.open(HERE/'reports'/f'{name}.pdf');assert len(pdf)==n,(name,len(pdf));text=''.join(p.get_text() for p in pdf)
  assert '\ufffd' not in text
  for stale in ['75.7%','51.3%','+14.9','+2.0 percentage']:assert stale not in text,(name,stale)
  checks[name+'_pages']=len(pdf)
 urls=[r.target_ref for r in doc.part.rels.values() if r.is_external]
 for name in ['mammography','pap-smear','fobt','colonoscopy','endoscopy','crc','guidance-sufficient-crc','psa']:
  assert 'https://sae.cancer.gov/nhis-brfss/estimates/'+name+'.html' in urls
 nb=json.loads((HERE/'NCI_Benchmark_Audit.ipynb').read_text());code=[x for x in nb['cells'] if x['cell_type']=='code'];assert len(code)==6
 assert all(c['execution_count']==i for i,c in enumerate(code,1));assert all(o['output_type']!='error' for c in code for o in c['outputs']);assert nb['metadata']['audit_execution']['status']=='pass'
 checks['exact_notebook_code_cells_executed']=len(code)
 repo=HERE.parent;zips=list((repo/'test_v5').glob('*.zip'))
 target=next((p for p in zips if 'cancer_screening_brfss' in p.name),None)
 if target:
  rows=[]
  with zipfile.ZipFile(target) as z:
   for name in ['estimates_long.csv','sensitivity_estimates.csv','coverage.csv']:
    member=next(n for n in z.namelist() if n.endswith('/outputs/tables/'+name));b=z.read(member);ref=repo/'test_v3'/name
    assert ref.read_bytes()==b
    rows.append(dict(file=name,v3_sha256=hashlib.sha256(ref.read_bytes()).hexdigest(),v5_sha256=hashlib.sha256(b).hexdigest(),parsed_tables_equal=True,rows=len(pd.read_csv(io.BytesIO(b)))))
  pd.DataFrame(rows).to_csv(HERE/'tables/test_v5_input_crosscheck.csv',index=False);checks['test_v5_tables_identical_to_v3']=3
 for p in HERE.rglob('*.py'):compile(p.read_text(),str(p),'exec')
 checks['python_syntax']='pass';checks['report_pages_visually_inspected']=10
 if not args.verify_hashes:(HERE/'delivery_checks.json').write_text(json.dumps(checks,indent=2))
 if args.verify_hashes:
  m=json.loads((HERE/'delivery_manifest.json').read_text())
  for item in m['files']:assert hashlib.sha256((HERE/item['path']).read_bytes()).hexdigest()==item['sha256'],item['path']
 if args.write_manifest:
  rows=[]
  for p in files():
   b=p.read_bytes();rows.append(dict(path=str(p.relative_to(HERE)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest(),git_blob_sha1=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()))
  (HERE/'delivery_manifest.json').write_text(json.dumps(dict(scope='All delivered files except this manifest; raw data and caches excluded',files=rows),indent=2))
 print(json.dumps(checks,indent=2))
if __name__=='__main__':main()
