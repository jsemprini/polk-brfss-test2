"""Run the archived v3 implementation in a separate interpreter (module isolation)."""
from pathlib import Path
import sys, json
import numpy as np, pandas as pd
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE/'reference_v3'))
import harmonize_screening as hs
import analysis_tables as at
import survey_estimates as se

def main(data_dir,out):
 out=Path(out);out.mkdir(parents=True,exist_ok=True)
 d=hs.build_analysis_frame(data_dir)
 actual=at.estimate_grid(d);expected=pd.read_csv(HERE/'reference_v3/estimates_long.csv')
 actual.to_csv(out/'v3_annual_recomputed.csv',index=False)
 keys=['outcome','year','sex','geo'];m=actual.merge(expected,on=keys,suffixes=('_run','_saved'),validate='one_to_one')
 fields=['weighted_pct','se_pct','lcl_pct','ucl_pct','n_eligible','n_analysed']
 checks=[dict(version='v3',field=f,rows=len(m),max_absolute_difference=float((m[f+'_run']-m[f+'_saved']).abs().max())) for f in fields]
 pd.DataFrame(checks).to_csv(out/'v3_reproduction.csv',index=False)
 assert len(m)==len(actual)==len(expected)
 assert max(x['max_absolute_difference'] for x in checks)<1e-10
 rows=[]
 for period,years in [('2011-2016',[2012,2014,2016]),('2017-2019',[2018]),('2021-2023',[2022])]:
  x=d[d.year.isin(years)].copy();x['w']/=len(years)
  for spec in at.OUTCOME_SPECS:
   if spec['key']=='psa' and period=='2021-2023':continue
   for geo,gm in [('Polk County',x.geo.eq('Polk County')),('Iowa overall',np.ones(len(x),bool))]:
    mask=gm & x[spec['elig']]
    r=se.domain_proportion(x,spec['y'],mask)
    rows.append(dict(version='v3',period=period,waves=','.join(map(str,years)),outcome=spec['key'],geo=geo,
      weighted_pct=100*r['est'],lcl_pct=100*r['lcl'],ucl_pct=100*r['ucl'],n_analysed=r['n']))
 pd.DataFrame(rows).to_csv(out/'native_v3_pooled.csv',index=False)
 print('v3 reproduced',len(actual),'rows; max difference',max(c['max_absolute_difference'] for c in checks),flush=True)
if __name__=='__main__':main(sys.argv[1],sys.argv[2])
