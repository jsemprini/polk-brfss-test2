"""Independent claim reconciliation. Aggregate outputs only; no respondent IDs exported."""
from pathlib import Path
import argparse, json, importlib.util, sys
import numpy as np
import pandas as pd
from statsmodels.stats.multitest import multipletests
import analysis as a

HERE=Path(__file__).resolve().parent

def run(data_dir,out_dir):
 out=Path(out_dir);td=out/'tables';td.mkdir(parents=True,exist_ok=True)
 raw=a.load_data(data_dir);d=a.harmonize(raw);r=d[d.year.eq(2024)].copy();de=a.Design(r)
 cerv,pap,hpv,t=[a.col(r,c) for c in ['CERVSCRN','CRVCLPAP','CRVCLHPV','CRVCLCNC']]
 # Independently reproduce the uploaded rule, including its missing -> no behavior.
 cond=(pap.eq(1)&t.isin([1,2,3]))|(pap.eq(2)&hpv.eq(1)&t.isin([1,2,3,4]))
 uploaded=a.state(cerv.eq(1)&cond,cerv.eq(2)|(cerv.eq(1)&t.isin([1,2,3,4,5])&~cond))
 # Literal CDC SAS branch sequence, with missing left missing.
 official=np.full(len(r),np.nan)
 official[cerv.eq(2)]=0
 official[cerv.eq(1)&pap.eq(1)&t.isin([1,2,3])]=1
 official[cerv.eq(1)&pap.eq(1)&t.isin([4,5])]=0
 official[cerv.eq(1)&pap.eq(2)&hpv.eq(1)&t.isin([1,2,3,4])]=1
 official[cerv.eq(1)&pap.eq(2)&hpv.eq(1)&t.eq(5)]=0
 official[cerv.eq(1)&pap.eq(2)&hpv.eq(2)]=0
 rv=a.col(r,'_CRVSCRN');ref=np.where(rv.eq(1),1,np.where(rv.isin([2,3]),0,np.nan))
 masks={'reported_no_hysterectomy':r.female&r.age.between(21,65)&a.col(r,'HADHYST2').eq(2),
        'exclude_yes_only_uploaded':r.female&r.age.between(21,65)&~a.col(r,'HADHYST2').eq(1)}
 metrics={'uploaded_rule':uploaded,'CDC_CRVSCRN_field':ref,'literal_CDC_CRVSCRN':official,'Pap_3y':r.cervical.to_numpy(),'age_specific_Pap_or_HPV':r.cervical_hpv.to_numpy()}
 rows=[]
 for elig,mask in masks.items():
  for name,y in metrics.items():
   # Item-derived states allow a matched eligibility sensitivity for all candidates.
   if name=='Pap_3y':y=r.cervical_state.to_numpy()
   if name=='age_specific_Pap_or_HPV':y=r.cervical_hpv_state.to_numpy()
   for geo in ['Polk County','Iowa overall']:
    m=mask.to_numpy()&a.geomask(r,geo);rows.append(dict(rule=name,eligibility=elig,geo=geo,n_eligible=int(m.sum()),**de.estimate(y,m)))
 pd.DataFrame(rows).to_csv(td/'cervical_definition_bridge.csv',index=False)
 base=masks['reported_no_hysterectomy'].to_numpy();j=base&np.isfinite(ref)&np.isfinite(official)
 assert np.array_equal(ref[j],official[j])
 changed=base&np.isfinite(ref)&r.cervical_hpv.notna().to_numpy()&(ref!=r.cervical_hpv.to_numpy())
 # Keep aggregate test-pattern explanations, not identifiers or individual rows.
 pattern=r.loc[changed,['CERVSCRN','CRVCLPAP','CRVCLHPV','CRVCLCNC']].copy()
 pattern['n']=1;pattern.groupby(list(pattern.columns[:-1]),dropna=False).n.sum().reset_index().to_csv(td/'cervical_discordance_patterns.csv',index=False)
 summaries=[dict(check='Literal CDC rule versus stored CRVSCRN',n_compared=int(j.sum()),discordant=int((ref[j]!=official[j]).sum())),
 dict(check='Uploaded rule versus stored CRVSCRN: shared classified sample',n_compared=int((base&np.isfinite(ref)&np.isfinite(uploaded)).sum()),discordant=int(np.sum(base&np.isfinite(ref)&np.isfinite(uploaded)&(ref!=uploaded)))),
 dict(check='Uploaded classified while CRVSCRN missing',n_compared=int(base.sum()),discordant=int(np.sum(base&~np.isfinite(ref)&np.isfinite(uploaded))))]
 pd.DataFrame(summaries).to_csv(td/'cervical_validation_scope.csv',index=False)
 # CRC: corrected and uploaded timing rules evaluated on the identical full design.
 cs,ct,st,ev=[a.col(r,c) for c in ['COLNSIGM','COLNTES1','SIGMTES1','HADSIGM4']]
 cpos=cs.isin([1,3])&ct.isin([1,2,3,4]);cneg=cs.eq(2)|(cs.isin([1,3])&ct.eq(5))
 spos=cs.isin([2,3])&st.isin([1,2,3,4]);sneg=cs.eq(1)|(cs.isin([2,3])&st.eq(5))
 scope=a.state(ev.eq(1)&(cpos|spos),ev.eq(2)|(ev.eq(1)&cneg&sneg))
 fit=a.state(a.col(r,'_RFBLDS6').eq(1),a.col(r,'_RFBLDS6').isin([2,3]))
 oldcrc=a.any_yes(scope,fit);crcrows=[]
 tight_scope=a.state(ev.eq(1)&(cpos|(cs.isin([2,3])&st.isin([1,2,3]))),ev.eq(2)|(ev.eq(1)&cneg&(cs.eq(1)|(cs.isin([2,3])&st.isin([4,5])))))
 tightcrc=a.any_yes(tight_scope,fit)
 for name,y in [('uploaded_sigmoidoscopy_10y',oldcrc),('tighten_sigmoidoscopy_only',tightcrc),('corrected_sigmoidoscopy_5y',r.crc),('expanded_dated_modalities',r.crc_all)]:
  for geo in ['Polk County','Iowa overall']:
   for sample,known in [('all_state_records',np.ones(len(r),bool)),('assigned_counties_only',r.county_fips.notna().to_numpy())]:
    crcrows.append(dict(rule=name,geo=geo,sample=sample,**de.estimate(y,r.crc_elig.to_numpy()&a.geomask(r,geo)&known)))
 pd.DataFrame(crcrows).to_csv(td/'crc_definition_bridge.csv',index=False)
 x=r.crc_elig.to_numpy()&np.isfinite(oldcrc)&r.crc.notna().to_numpy()&(oldcrc!=r.crc.to_numpy())
 pat=r.loc[x,['HADSIGM4','COLNSIGM','COLNTES1','SIGMTES1']].copy();pat['n']=1
 pat.groupby(list(pat.columns[:-1]),dropna=False).n.sum().reset_index().to_csv(td/'crc_discordance_patterns.csv',index=False)
 sg=pd.read_csv(td/'supplementary_polk_gaps.csv');psa=sg[sg.outcome.eq('psa_both_talk')].copy()
 psa['q_five_PSA_waves']=multipletests(psa.p_value,method='fdr_bh')[1];psa['q_supplementary_23']=sg.loc[psa.index,'q_value'];psa.to_csv(td/'psa_multiplicity_families.csv',index=False)
 assert np.allclose(multipletests(sg.p_value,method='fdr_bh')[1],sg.q_value)
 # Compare every unchanged primary cell against v2; nearby alone may change.
 old=pd.read_csv(HERE/'reference_v2/estimates_long.csv')
 if old is not None:
  new=pd.read_csv(td/'estimates_long.csv');m=new.merge(old,on=['outcome','year','sex','geo'],suffixes=('_v4','_v2'))
  m['difference_pp']=m.weighted_pct_v4-m.weighted_pct_v2
  assert np.nanmax(abs(m.loc[~m.geo.eq('Nearby counties'),'difference_pp']))<1e-10
  m[['outcome','year','sex','geo','difference_pp']].to_csv(td/'v2_v4_primary_reconciliation.csv',index=False)
 # Independent estimator is the uploaded explicit groupby implementation on corrected outcomes.
 sys.path.insert(0,str(HERE/'reference_update'))
 spec=importlib.util.spec_from_file_location('reference_survey',HERE/'reference_update/survey_estimates.py');mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
 checks=[]
 for year,dy in d[d.year.isin(a.WAVES)].groupby('year'):
  des=a.Design(dy)
  for key in a.PRIMARY:
   if year not in a.SPECS[key][2]:continue
   for sex,sm in a.sexes(dy,key):
    for geo in a.GEOS:
     mask=sm&a.geomask(dy,geo);fast=des.estimate(dy[key],mask);slow=mod.domain_proportion(dy,key,mask)
     checks.append(dict(year=year,outcome=key,sex=sex,geo=geo,mean_abs_diff=abs(fast['weighted_pct']/100-slow['est']),se_abs_diff=abs(fast['se_pct']/100-slow['se'])))
 checks=pd.DataFrame(checks);assert checks.mean_abs_diff.max()<1e-12 and checks.se_abs_diff.max()<1e-12
 checks.to_csv(td/'independent_engine_validation.csv',index=False)
 assignment=[]
 for year,dy in d.groupby('year'):
  missing=dy.county_fips.isna();assignment.append(dict(year=year,respondents=len(dy),unassigned=int(missing.sum()),unassigned_unweighted_pct=100*missing.mean(),unassigned_weighted_pct=100*np.average(missing,weights=dy.w),assigned_unweighted_pct=100*(1-missing.mean())))
 pd.DataFrame(assignment).to_csv(td/'county_assignment_coverage.csv',index=False)
 result={'status':'pass','engine_cells':len(checks),'max_mean_abs_diff':checks.mean_abs_diff.max(),'max_se_abs_diff':checks.se_abs_diff.max(),'CDC_rule_common_n':int(j.sum()),'CDC_rule_discordant':int((ref[j]!=official[j]).sum()),'supplementary_family_n':len(sg),'primary_family_n':len(pd.read_csv(td/'polk_vs_iowa_gap.csv'))}
 (out/'audit_validation.json').write_text(json.dumps(result,indent=2));print(result)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--data-dir',required=True);p.add_argument('--out-dir',default='outputs');x=p.parse_args();run(x.data_dir,x.out_dir)
