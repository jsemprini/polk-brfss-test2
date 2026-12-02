"""External NCI benchmark audit. Run: python audit.py --data-dir /path/to/data.
Archived sources are checked against hashes. --refresh-nci saves a separate live snapshot;
by default the frozen, dated NCI snapshot is used for reproducible results.
"""
from pathlib import Path
import argparse, csv, hashlib, io, json, platform, subprocess, sys, urllib.parse, urllib.request
from datetime import datetime, timezone
import numpy as np
import pandas as pd
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE/'reference_v4'))
import analysis as v4
BASE='https://arcgisproxy01.imsweb.com/arcgis/rest/services/Public_SAE/BRFSS_RY2025/MapServer'
PERIODS={'2011-2016':[2012,2014,2016],'2017-2019':[2018],'2021-2023':[2022]}
TABLES={'2004-2007':(190,200),'2008-2010':(191,201),'2011-2016':(3,204),'2017-2019':(4,207),'2021-2023':(6,213)}
MEASURES={'mammo50':('Mammo5074_Female','Mammography 50–74'), 'mammo40':('Mammo_Female','Mammography 40+'),
 'pap':('Pap_Female','Pap within 3 years'), 'fobt':('FOBT_Both','Annual FOBT, no colonoscopy 10y'),
 'colon':('COL10YR5075_Both','Colonoscopy within 10 years'), 'guidance_crc':('COL5075_Both','Guidance sufficient CRC'),
 'psa':('PSA_Male','PSA within 1 year, ages 55–69'), 'endoscopy':('Endo_Both','Ever endoscopy, ages 50+'),
 'crc_ever':('CRC_Both','CRC test ever / FOBT 2y, ages 50+')}

def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def conjunction(a,b):
 a,b=np.asarray(a,float),np.asarray(b,float)
 return np.where((a==0)|(b==0),0.,np.where((a==1)&(b==1),1.,np.nan))
def complement(a):return 1-np.asarray(a,float)

def derive(d):
 """Reconstruct NCI item definitions; retain alternate denominator readings explicitly."""
 c=lambda name:v4.col(d,name)
 y=d.year
 e,t,typ=c('HADSIGM3'),c('LASTSIG3'),c('HADSGCO1')
 colon_old=v4.state(e.eq(1)&typ.eq(2)&t.isin([1,2,3,4,5]),e.eq(2)|(e.eq(1)&(typ.eq(1)|(typ.eq(2)&t.eq(6)))))
 sig_old=v4.state(e.eq(1)&typ.eq(1)&t.isin([1,2,3,4]),e.eq(2)|(e.eq(1)&(typ.eq(2)|(typ.eq(1)&t.isin([5,6])))))
 colon20=v4.timed(d,'COLNSCPY','COLNTEST',[1,2,3,4],range(1,6))
 e,typ,t=c('HADSIGM4'),c('COLNSIGM'),c('COLNTES1')
 colon_new=v4.state(e.eq(1)&typ.isin([1,3])&t.isin([1,2,3,4]),e.eq(2)|(e.eq(1)&(typ.eq(2)|(typ.isin([1,3])&t.eq(5)))))
 d['colon_state']=np.select([y.le(2018),y.eq(2020)],[colon_old,colon20],default=colon_new)
 fit_old=v4.timed(d,'BLDSTOOL','LSTBLDS3',[1],range(1,6))
 fit3_old=v4.timed(d,'BLDSTOOL','LSTBLDS3',[1,2,3],range(1,6))
 fit20=v4.timed(d,'BLDSTOL1','LSTBLDS4',[1],range(1,6))
 rf=pd.Series(np.where(y.eq(2022),c('_RFBLDS5'),c('_RFBLDS6')),index=d.index)
 fitnew=v4.state(rf.eq(1),rf.isin([2,3]))
 d['fit_state']=np.select([y.le(2018),y.eq(2020)],[fit_old,fit20],default=fitnew)
 # NCI's website does not publish an executable rule resolving denominator vs numerator exclusion.
 d['fobt_joint_state']=conjunction(d.fit_state,complement(d.colon_state))
 d['guidance_crc_state']=np.where(y.le(2018),v4.any_yes(colon_old,fit_old,conjunction(sig_old,fit3_old)),d.crc_all_state)
 d['psa1_state']=v4.timed(d,'PSATEST1','PSATIME',[1],range(1,6))
 return d

def nci_table(source):
 rows=[]
 for period,(county,state) in TABLES.items():
  for geo,tid in [('Polk County',county),('Iowa overall',state)]:
   j=json.loads((source/f'table_{tid}.json').read_text());assert 'error' not in j and not j.get('exceededTransferLimit',False)
   assert len(j['features'])==1
   a=j['features'][0]['attributes']
   assert (a.get('FIPSN')==19153 and a.get('State_AB')=='IA') if geo=='Polk County' else a.get('tbl_STATE_AB')=='IA'
   for measure,(field,label) in MEASURES.items():
    if a.get(field+'_EstPct') is None:continue
    if measure=='fobt' and period not in PERIODS:label='Home-based FOBT within 2 years, ages 50+ (legacy)'
    p,lo,hi=[float(a[field+s]) for s in ['_EstPct','_LowCI','_HiCI']]
    assert 0<=lo<=p<=hi<=100
    rows.append(dict(period=period,geo=geo,measure=measure,label=label,nci_pct=p,nci_lcl=lo,nci_ucl=hi,table_id=tid,field=field,source_file=f'sources/nci/table_{tid}.json'))
 return pd.DataFrame(rows)

def crosscheck_scp(source,nci):
 mapping={'mammo40':'scp_mammo40.csv','mammo50':'scp_mammo5074.csv','pap':'scp_pap.csv','colon':'scp_colon.csv','guidance_crc':'scp_crc.csv','fobt':'scp_fobt.csv'}
 rows=[]
 for key,name in mapping.items():
  lines=(source/name).read_text().splitlines();start=next(i for i,l in enumerate(lines) if l.startswith('County,FIPS,'))
  rec=next(x for x in csv.reader(lines[start+1:]) if len(x)>4 and x[1]=='19153')
  n=nci.query("period=='2021-2023' and geo=='Polk County' and measure==@key").iloc[0]
  for field,value in zip(['nci_pct','nci_lcl','nci_ucl'],rec[2:5]):
   rows.append(dict(measure=key,field=field,arcgis_value=n[field],scp_value=float(value),difference=n[field]-float(value),file=name))
 out=pd.DataFrame(rows);assert out.difference.abs().max()<1e-9
 return out

def summarize(d):
 rows=[];native=[]
 for period,years in PERIODS.items():
  x=d[d.year.isin(years)].copy();x['w']/=len(years);design=v4.Design(x)
  age=x.age;f=x.female;crc=age.between(50,75)
  specs={'mammo50':(x.breast_state,f&age.between(50,74)), 'mammo40':(x.breast_state,f&age.ge(40)),
   'pap':(x.cervical_state,x.cervical_elig), 'pap_allwomen':(x.cervical_state,f&age.between(21,65)),
   'fobt':(x.fit_state,crc&x.colon_state.eq(0)), 'fobt_joint':(x.fobt_joint_state,crc),
   'fobt_all':(x.fit_state,crc), 'colon':(x.colon_state,crc),'guidance_crc':(x.guidance_crc_state,crc)}
  if period!='2021-2023':specs['psa']=(x.psa1_state,x.male&age.between(55,69))
  for geo in ['Polk County','Iowa overall']:
   gm=v4.geomask(x,geo)
   for measure,(vals,eligible) in specs.items():
    m=gm&eligible.to_numpy();r=design.estimate(vals,m)
    known=m&np.isfinite(vals);W=x.w.to_numpy();total=W[m].sum();missingW=W[m&~np.isfinite(vals)].sum()
    positiveW=np.sum(W[known]*np.asarray(vals)[known])
    rows.append(dict(period=period,waves=','.join(map(str,years)),geo=geo,measure=measure,n_eligible=int(m.sum()),
      weighted_missing_pct=100*missingW/total,missing_lower_pct=100*positiveW/total,
      missing_upper_pct=100*(positiveW+missingW)/total,**r))
   for key in v4.PRIMARY:
    _,elig,waves,_=v4.SPECS[key]
    if not set(years)&set(waves):continue
    r=design.estimate(x[key],gm&x[elig].to_numpy())
    native.append(dict(version='v4',period=period,waves=','.join(map(str,years)),outcome=key,geo=geo,**r))
 return pd.DataFrame(rows),pd.DataFrame(native)

def refresh(destination):
 destination.mkdir(parents=True,exist_ok=True)
 manifest=[]
 for period,(county,state) in TABLES.items():
  for tid,iscounty in [(county,True),(state,False)]:
   where='FIPSN=19153' if iscounty else "tbl_STATE_AB='IA'"
   url=f'{BASE}/{tid}/query?'+urllib.parse.urlencode(dict(f='json',where=where,outFields='*',returnGeometry='false'))
   p=destination/f'table_{tid}.json';p.write_bytes(urllib.request.urlopen(url).read())
   manifest.append(dict(period=period,table=tid,url=url,sha256=sha(p),retrieved_utc=datetime.now(timezone.utc).isoformat()))
 (destination/'live_manifest.json').write_text(json.dumps(manifest,indent=2))

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--data-dir',type=Path,default=HERE/'data');ap.add_argument('--refresh-nci',type=Path);args=ap.parse_args()
 if args.refresh_nci:refresh(args.refresh_nci);return
 tables=HERE/'tables';tables.mkdir(exist_ok=True)
 source=HERE/'sources/nci'
 manifest=json.loads((HERE/'sources/manifest.json').read_text())
 for item in manifest['files']:assert sha(HERE/item['path'])==item['sha256'],item['path']
 v4.download_inputs(args.data_dir)
 subprocess.run([sys.executable,str(HERE/'run_v3.py'),str(args.data_dir),str(tables)],check=True)
 d=derive(v4.harmonize(v4.load_data(args.data_dir)))
 annual=v4.estimate_grid(d,keys=v4.PRIMARY);annual.to_csv(tables/'v4_annual_recomputed.csv',index=False)
 expected=pd.read_csv(HERE/'reference_v4/expected_estimates.csv');expected=expected[expected.outcome.isin(v4.PRIMARY)]
 m=annual.merge(expected,on=['outcome','year','sex','geo'],suffixes=('_run','_saved'),validate='one_to_one')
 checks=[dict(version='v4',field=f,rows=len(m),max_absolute_difference=float((m[f+'_run']-m[f+'_saved']).abs().max())) for f in ['weighted_pct','se_pct','lcl_pct','ucl_pct','n_eligible','n_analysed']]
 assert len(m)==len(annual)==len(expected);assert max(x['max_absolute_difference'] for x in checks)<1e-10
 validation=pd.concat([pd.read_csv(tables/'v3_reproduction.csv'),pd.DataFrame(checks)]);validation.to_csv(tables/'reproduction_checks.csv',index=False)
 # Logical checks address changes introduced for this external audit.
 assert np.all(~((d.psa1_state==1)&(d.psa_state==0)))
 assert np.all(~((d.fobt_joint_state==1)&(d.fit_state==0)))
 old=d.year.isin([2012,2014,2016,2018])
 assert np.all(~(old & d.guidance_crc_state.eq(1) & d.crc_state.eq(0)))
 logic=dict(psa_one_year_subset_two_year=True,fobt_joint_subset_annual=True,old_guidance_subset_common_crc=True)
 (HERE/'logic_checks.json').write_text(json.dumps(logic,indent=2))
 nci=nci_table(source);nci.to_csv(tables/'nci_published.csv',index=False)
 crosscheck_scp(source,nci).to_csv(tables/'nci_source_crosscheck.csv',index=False)
 direct,native=summarize(d);direct.to_csv(tables/'direct_definition_reconstructions.csv',index=False)
 conservative=d.copy();conservative['geo']=v4.geography(conservative.county_fips_conservative)
 cs,_=summarize(conservative)
 cs=cs[cs.geo.eq('Polk County')].merge(direct[direct.geo.eq('Polk County')][['period','geo','measure','weighted_pct']],on=['period','geo','measure'],suffixes=('_conservative','_primary'),validate='one_to_one')
 cs['county_rule_difference_pp']=cs.weighted_pct_conservative-cs.weighted_pct_primary
 cs.to_csv(tables/'county_rule_sensitivity.csv',index=False)
 native=pd.concat([pd.read_csv(tables/'native_v3_pooled.csv'),native],ignore_index=True);native.to_csv(tables/'native_v3_v4_pooled.csv',index=False)
 compare=direct.merge(nci,on=['period','geo','measure'],validate='one_to_one');compare['difference_pp']=compare.weighted_pct-compare.nci_pct
 compare['intervals_overlap']=(compare.lcl_pct<=compare.nci_ucl)&(compare.ucl_pct>=compare.nci_lcl)
 compare.to_csv(tables/'nci_comparison.csv',index=False)
 bridge=native.copy();bridge['measure']=bridge.outcome.map(dict(breast='mammo50',cervical='pap',psa='psa',crc='guidance_crc'))
 bridge=bridge.merge(nci,on=['period','geo','measure'],validate='many_to_one');bridge['difference_pp']=bridge.weighted_pct-bridge.nci_pct
 bridge['definition_note']=bridge.outcome.map(dict(breast='Same age/test window; direct versus modeled',cervical='v3 mixes HPV in 2022; v4 Pap-only; hysterectomy scope not explicit in NCI measure page',psa='Native ages 50-74 within 2y; NCI ages 55-69 within 1y',crc='Native common-test definition differs from NCI period-specific guidance definition'))
 bridge.to_csv(tables/'native_v3_v4_vs_nci.csv',index=False)
 historical=nci[nci.measure.isin(['endoscopy','crc_ever'])].copy();historical['audit_status']='No temporal overlap: local files start 2011; NCI measure stops 2010';historical.to_csv(tables/'historical_no_overlap.csv',index=False)
 # Record annual county assignment limitations, without treating missing counties as elsewhere.
 cov=[]
 for year,x in d[d.year.isin([2012,2014,2016,2018,2022])].groupby('year'):
  for rule in ['', '_conservative']:
   f=x['county_fips'+rule];cov.append(dict(year=int(year),rule=rule or 'permissive',respondents=len(x),county_known_pct=100*f.notna().mean(),polk_respondents=int(f.eq(153).sum())))
 pd.DataFrame(cov).to_csv(tables/'county_coverage.csv',index=False)
 p=dict(created_utc=datetime.now(timezone.utc).isoformat(),source_data_commit=v4.SOURCE_COMMIT,target_input_commit=manifest['target_input_commit'],python=platform.python_version(),pandas=pd.__version__,numpy=np.__version__,n_respondents=len(d),nci_comparison_rows=len(compare),validation='v3 and v4 primary estimates, denominators, SE and CI reproduced to <1e-10; 18 NCI values independently cross-checked')
 (HERE/'validation.json').write_text(json.dumps(p,indent=2))
 print(json.dumps(p,indent=2),flush=True)
if __name__=='__main__':main()
