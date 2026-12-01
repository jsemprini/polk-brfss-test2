"""Re-run exactly the supplied v1 code, then compare all delivered numeric CSVs.
The ZIP is fetched at the audited target commit, never from a moving branch.
"""
from pathlib import Path
import argparse,subprocess,sys,urllib.request,zipfile
import numpy as np
import pandas as pd
from analysis import TARGET_BASE
URL=f'https://raw.githubusercontent.com/jsemprini/polk-brfss-test2/{TARGET_BASE}/test_v1/cancer_screening_brfss_2011_2025.zip'
def replicate(data_dir,out_dir,cache_dir):
 out=Path(out_dir).resolve();cache=Path(cache_dir).resolve();cache.mkdir(parents=True,exist_ok=True)
 z=cache/'v1_delivered.zip'
 if not z.exists():urllib.request.urlretrieve(URL,z)
 # Only known analysis files are extracted under a controlled prefix.
 with zipfile.ZipFile(z) as f:
  prefix='polk-brfss-test/cancer_screening/'
  for n in f.namelist():
   if n.startswith(prefix) and not n.endswith('/'):
    rel=Path(n[len(prefix):])
    if '..' in rel.parts or rel.is_absolute():raise ValueError('Unsafe archive path')
    p=cache/'delivered'/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(f.read(n))
 src=cache/'delivered'
 rerun=cache/'rerun'
 subprocess.run([sys.executable,str(src/'make_outputs.py'),'--data-dir',str(Path(data_dir).resolve()),'--out-dir',str(rerun)],check=True)
 subprocess.run([sys.executable,str(src/'validate_cervical_2024.py'),'--data-dir',str(Path(data_dir).resolve()),'--out-dir',str(rerun)],check=True)
 rows=[]
 for p in sorted((src/'outputs/tables').glob('*.csv')):
  bpath=rerun/'tables'/p.name
  x=pd.read_csv(p);y=pd.read_csv(bpath)
  same=list(x.columns)==list(y.columns) and x.shape==y.shape
  diff=[]
  if same:
   for c in x.select_dtypes('number'):
    xv=x[c].to_numpy(float);yv=y[c].to_numpy(float)
    if not np.array_equal(np.isnan(xv),np.isnan(yv)):diff.append(np.inf)
    v=np.abs(xv-yv);diff.append(np.nanmax(v) if np.isfinite(v).any() else 0.)
  rows.append(dict(file=p.name,same_structure=same,rows=len(x),max_abs_numeric_difference=max(diff,default=0) if same else np.inf,exact_csv_bytes=p.read_bytes()==bpath.read_bytes()))
 checks=pd.DataFrame(rows);assert checks.exact_csv_bytes.all(),checks
 td=out/'tables';td.mkdir(parents=True,exist_ok=True);checks.to_csv(td/'v1_replication_checks.csv',index=False)
 orig=pd.read_csv(src/'outputs/tables/estimates_long.csv');new=pd.read_csv(td/'estimates_long.csv')
 comp=orig.merge(new,on=['outcome','sex','geo','year'],suffixes=('_v1','_audit'),validate='one_to_one')
 comp['change_pp']=comp.weighted_pct_audit-comp.weighted_pct_v1
 assert len(comp)==160
 comp.to_csv(td/'v1_vs_corrected.csv',index=False)
 return checks
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--data-dir',required=True);p.add_argument('--out-dir',default='outputs');p.add_argument('--cache-dir',default='replication_cache');x=p.parse_args();print(replicate(x.data_dir,x.out_dir,x.cache_dir).to_string(index=False))
