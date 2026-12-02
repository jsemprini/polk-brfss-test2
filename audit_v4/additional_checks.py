"""Supplementary audit checks and direct age standardization."""
from pathlib import Path
import json
import numpy as np
import pandas as pd
import analysis as a

def additional(d,out_dir):
 td=Path(out_dir)/'tables';rows=[]
 # Statsmodels verifies weighted means only; its independent-observation variance
 # is deliberately not substituted for the stratified survey Taylor variance.
 from statsmodels.stats.weightstats import DescrStatsW
 smchecks=[]
 for year,dy in d.groupby('year'):
  de=a.Design(dy)
  for key in a.PRIMARY:
   if year not in a.SPECS[key][2]:continue
   for sex,sm in a.sexes(dy,key):
    for geo in a.GEOS:
     mask=sm&a.geomask(dy,geo)&dy[key].notna().to_numpy()
     observed=DescrStatsW(dy.loc[mask,key],weights=dy.loc[mask,'w']).mean
     estimated=de.estimate(dy[key],mask)['weighted_pct']/100
     smchecks.append(dict(year=year,outcome=key,sex=sex,geo=geo,statsmodels_mean=observed,audit_mean=estimated,abs_diff=abs(observed-estimated)))
 smchecks=pd.DataFrame(smchecks)
 assert smchecks.abs_diff.max()<1e-12
 smchecks.to_csv(td/'statsmodels_mean_validation.csv',index=False)
 for key in a.PRIMARY:
  edges=[21,30,40,50,66] if key=='cervical' else [50,60,70,76 if key=='crc' else 75]
  ageband=pd.cut(d.age,edges,right=False,labels=False)
  ref=d.year.eq(2012)&d[a.SPECS[key][1]]
  target=np.array([d.loc[ref&ageband.eq(i),'w'].sum() for i in range(len(edges)-1)]);target/=target.sum()
  for year in a.SPECS[key][2]:
   dy=d[d.year.eq(year)];de=a.Design(dy);bands=ageband.loc[dy.index]
   for sex,sm in a.sexes(dy,key):
    for geo in a.GEOS:
     est=0;z=np.zeros(len(dy));ns=[]
     for i,wt in enumerate(target):
      p,zi,m=de.scores(dy[key],sm&a.geomask(dy,geo)&bands.eq(i).to_numpy());est+=wt*p;z+=wt*zi;ns.append(m.sum())
     se=np.sqrt(de.var(z));valid=min(ns)>=10 and sum(ns)>=30
     rows.append(dict(outcome=key,year=year,sex=sex,geo=geo,age_standardized_pct=100*est,se_pct=100*se,lcl_pct=100*(est-1.96*se),ucl_pct=100*(est+1.96*se),min_age_cell_n=int(min(ns)),n_analysed=int(sum(ns)),flag='ok' if valid else 'suppressed (sparse age cells)',reference='2012 Iowa eligible age distribution; reference weights treated as fixed'))
 a.suppress_public(pd.DataFrame(rows)).to_csv(td/'age_standardized.csv',index=False)
 a.suppress_public(a.gap_grid(d,keys=['crc_all','cervical_hpv','psa_recommended','psa_both_talk'])).to_csv(td/'supplementary_polk_gaps.csv',index=False)
 # Direct record-level confirmation of pivotal corrections, not just agreement with the old program.
 checks=[]
 # Known exam type and five-to-ten-year timing: colonoscopy qualifies; sigmoidoscopy does not.
 z=d[d.year.le(2018)&d.year.isin(a.WAVES)&a.col(d,'HADSIGM3').eq(1)&a.col(d,'LASTSIG3').eq(5)&d.crc_elig]
 for typ in [1,2]:
  x=z[a.col(z,'HADSGCO1').eq(typ)]
  checks.append(dict(check=f'2012-2018 last exam type {typ}, 5-10y ago',n=len(x),crc_positive=int(x.crc.eq(1).sum()),crc_negative=int(x.crc.eq(0).sum()),crc_missing=int(x.crc.isna().sum())))
 for year in [2020,2022,2024]:
  x=d[d.year.eq(year)&d.crc_elig]
  time='SDNATEST' if year==2020 else 'SDNATES1'
  checks.append(dict(check=f'{year} stool-DNA dated responses',n=int(a.col(x,time).isin([1,2,3,4,5]).sum()),crc_positive=int((x.crc_all.eq(1)&~x.crc.eq(1)).sum()),crc_negative=np.nan,crc_missing=np.nan))
 pd.DataFrame(checks).to_csv(td/'record_level_checks.csv',index=False)
 # Synthetic boundary checks exercise the ternary logic and exact time-code windows.
 t=pd.DataFrame({'ever':[1,1,1,2,7,1],'time':[3,4,5,np.nan,1,7]})
 assert np.allclose(a.timed(t,'ever','time',[1,2,3],range(1,6)),[1,0,0,0,np.nan,np.nan],equal_nan=True)
 assert np.allclose(a.any_yes([1,0,np.nan,0],[np.nan,0,0,np.nan]),[1,0,np.nan,np.nan],equal_nan=True)
 ct=pd.DataFrame({'ever':[1,1],'time':[4,5]})
 assert np.allclose(a.timed(ct,'ever','time',[1,2,3,4],range(1,6)),[1,0])
 assert np.allclose(a.timed(ct,'ever','time',[1,2,3],range(1,6)),[0,0])
 # OR is monotone when adding modalities: no known positive may turn negative or missing.
 for key in ['crc','crc_all']:
  assert d.loc[d[key].notna(),key].isin([0,1]).all()
 assert d.loc[d.year.ge(2020)&d.crc.eq(1),'crc_all'].eq(1).all()
 # Hysterectomy nonresponse is excluded explicitly.
 assert a.col(d.loc[d.cervical_elig],'HADHYST2').eq(2).all()
 (Path(out_dir)/'quality_checks.json').write_text(json.dumps({'ternary_logic':'pass','timing_boundaries':'pass','crc_modality_monotonicity':'pass','hysterectomy_eligibility':'pass','variance_reference':'pass','design_filter':'Iowa only; positive complete design variables'},indent=2))
