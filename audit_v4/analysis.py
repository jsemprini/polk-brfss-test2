"""Reproducible audit of Iowa BRFSS screening, 2011-2025.
Primary definitions and estimation are explicit here. County name resolver inherited
from test_v1; its uncertainty is evaluated, not treated as verified residence.
"""
from pathlib import Path
import argparse, hashlib, json, platform, urllib.request, zipfile, sys
import numpy as np
import pandas as pd
from scipy.stats import norm
import county_crosswalk as cc

SOURCE_COMMIT='b504a8979ef87bc128c07adb03f4cadcb2c29eea'
TARGET_BASE='77759d6b9fb110f7acd79a972f85a48686f37e61'
RAW=f'https://raw.githubusercontent.com/jsemprini/polk-brfss-test/{SOURCE_COMMIT}/'
WAVES=list(range(2012,2025,2))
GEOS=['Polk County','Nearby counties','Other metro counties','Iowa overall']
LEVELS={'income4':{1:'<$25k',2:'$25-49k',3:'$50-74k',4:'$75k+'},
        'educ4':{1:'<High school',2:'High school',3:'Some college',4:'College+'},
        'race5':{1:'White NH',2:'Black NH',3:'Other NH',4:'Multiracial NH',5:'Hispanic'}}
SPECS={
 'breast':('Mammogram within 2 years, women 50-74','breast_elig',WAVES,'Women'),
 'cervical':('Pap within 3 years, women 21-65, reported no hysterectomy','cervical_elig',WAVES,'Women'),
 'psa':('PSA within 2 years, men 50-74; utilization','psa_elig',WAVES[:5],'Men'),
 'crc':('CRC common tests: colonoscopy 10y, sigmoidoscopy 5y, stool blood 1y; ages 50-75','crc_elig',WAVES,'Both sexes'),
 'crc_all':('CRC all measured recommended modalities, ages 50-75','crc_elig',[2020,2022,2024],'Both sexes'),
 'cervical_hpv':('Pap 3y or age-eligible HPV 5y, women 21-65','cervical_elig',[2018,2020,2022,2024],'Women'),
 'psa_recommended':('Clinician ever recommended PSA, men 50-74','psa_elig',WAVES[:5],'Men'),
 'psa_both_talk':('Clinician discussed both PSA benefits and harms, men 50-74','psa_elig',WAVES[:5],'Men')}
PRIMARY=['breast','cervical','psa','crc']


def col(d,c): return pd.to_numeric(d[c],errors='coerce') if c in d else pd.Series(np.nan,index=d.index)
def state(yes,no): return np.select([yes,no],[1.,0.],default=np.nan)
def any_yes(*states):
 a=np.asarray(states,float)
 return np.where((a==1).any(axis=0),1.,np.where((a==0).all(axis=0),0.,np.nan))
def timed(d,ever,time,positive,valid):
 e,t=col(d,ever),col(d,time)
 return state(e.eq(1)&t.isin(positive),e.eq(2)|(e.eq(1)&t.isin(set(valid)-set(positive))))
def bh(p):
 p=np.asarray(p,float); ok=np.isfinite(p); q=np.full(len(p),np.nan)
 o=np.argsort(p[ok]); a=p[ok][o]*ok.sum()/np.arange(1,ok.sum()+1)
 b=np.minimum.accumulate(a[::-1])[::-1]; v=np.empty(len(o)); v[o]=np.minimum(b,1);q[ok]=v
 return q


def download_inputs(data_dir):
 data_dir=Path(data_dir);data_dir.mkdir(parents=True,exist_ok=True)
 from concurrent.futures import ThreadPoolExecutor
 def get(y):
  p=data_dir/f'iadata{y%100:02d}_main.csv'
  if not p.exists(): urllib.request.urlretrieve(RAW+'data/'+p.name,p)
 with ThreadPoolExecutor(max_workers=4) as ex: list(ex.map(get,range(2011,2026)))


def load_data(data_dir):
 # Explicit complete list of analyzed items, including modality type and test dates.
 needed=set('''_STATE _STSTR _PSU _LLCPWT _LLCPWT2 _REGION _LLCPM13 CPCOUNTY SEQNO
 _AGE80 SEX SEX1 _SEX SEXVAR RACE2 HISPANC2 _RACEGR3 _RACEGR4 _HISPANC INCOME2 INCOME3 _EDUCAG
 HADHYST2 HADMAM HOWLONG HADPAP2 LASTPAP2 CERVSCRN CRVCLCNC CRVCLPAP CRVCLHPV _CRVSCRN
 HPVTEST HPLSTTST PSATEST1 PSATIME PCPSARE1 PCPSAAD1 PCPSAAD2 PCPSAAD3 PCPSADI1
 HADSIGM3 HADSGCO1 LASTSIG3 BLDSTOOL LSTBLDS3 COLNSCPY COLNTEST SIGMSCPY SIGMTEST
 BLDSTOL1 LSTBLDS4 STOOLDNA SDNATEST VIRCOLON VCLNTEST HADSIGM4 COLNSIGM COLNTES1 SIGMTES1
 LASTSIG4 COLNCNCR _RFBLDS5 _RFBLDS6 STOOLDN2 SDNATES1 VIRCOLO1 VCLNTES2 BLDSTFIT
 _CRCREC _CRCREC1 _CRCREC2 _CRCREC3 _MAM5023 _MAM402Y _RFPAP37 _HPV5YR1 _PAPHPV1'''.split())
 expected=json.loads((Path(__file__).parent/'reference_v2/provenance.json').read_text())['inputs']
 for item in expected:
  file=Path(data_dir)/item['name']
  if hashlib.sha256(file.read_bytes()).hexdigest()!=item['sha256']:raise ValueError('Input checksum mismatch: '+item['name'])
 out=[]
 for y in range(2011,2026):
  d=pd.read_csv(Path(data_dir)/f'iadata{y%100:02d}_main.csv',usecols=lambda c:c in needed,encoding='latin1',low_memory=False,dtype={'CPCOUNTY':str})
  d.insert(0,'year',y);out.append(d)
 d=pd.concat(out,ignore_index=True)
 if not col(d,'_STATE').eq(19).all(): raise ValueError('Unexpected non-Iowa records; verify source files.')
 for c in ['_LLCPWT','_STSTR','_PSU']:
  if col(d,c).isna().any(): raise ValueError(f'Missing design variable {c}')
 if not col(d,'_LLCPWT').gt(0).all():raise ValueError('Nonpositive survey weight')
 return d


def harmonize(raw):
 d=raw.copy();y=d.year
 sex=pd.Series(np.select([y.le(2017),y.eq(2018)],[col(d,'SEX'),col(d,'SEX1')],default=col(d,'_SEX')),index=d.index)
 d['female']=sex.eq(2);d['male']=sex.eq(1);d['age']=col(d,'_AGE80')
 r=col(d,'RACE2');h=col(d,'HISPANC2')
 early=np.select([h.eq(1)|r.eq(8),r.eq(1),r.eq(2),r.isin([3,4,5,6]),r.eq(7)],[5,1,2,3,4],default=np.nan)
 later=np.where(y.eq(2022),col(d,'_RACEGR4'),col(d,'_RACEGR3'))
 d['race5']=pd.Series(np.where(y.le(2012),early,later),index=d.index).where(lambda x:x.isin([1,2,3,4,5]))
 inc=pd.Series(np.where(y.le(2020),col(d,'INCOME2'),col(d,'INCOME3')),index=d.index)
 d['income4']=np.select([inc.isin([1,2,3,4]),inc.isin([5,6]),inc.eq(7),inc.isin([8,9,10,11])],[1,2,3,4],default=np.nan)
 d['educ4']=col(d,'_EDUCAG').where(lambda x:x.isin([1,2,3,4]))
 for rule in ['permissive','conservative']:
  x=cc.assign_county(d[['year','CPCOUNTY','_REGION']].copy(),rule=rule)
  suffix='' if rule=='permissive' else '_conservative'
  d['county_fips'+suffix]=x.county_fips
  d['county_method'+suffix]=x.county_method
 d['geo']=geography(d.county_fips)
 d['w']=col(d,'_LLCPWT')
 # Preserve full annual design; tuple identifiers avoid collisions when pooling years.
 d['stratum']=list(zip(d.year,col(d,'_STSTR')))
 d['psu']=list(zip(d.year,col(d,'_STSTR'),col(d,'_PSU')))
 d['breast_elig']=d.female&d.age.between(50,74)
 d['cervical_elig']=d.female&d.age.between(21,65)&col(d,'HADHYST2').eq(2)
 d['psa_elig']=d.male&d.age.between(50,74)
 d['crc_elig']=d.age.between(50,75)
 d['breast_state']=timed(d,'HADMAM','HOWLONG',[1,2],range(1,6))
 d['psa_state']=timed(d,'PSATEST1','PSATIME',[1,2],range(1,6))
 d['psa_recommended_state']=state(col(d,'PCPSARE1').eq(1),col(d,'PCPSARE1').eq(2))
 adv=pd.Series(np.select([y.eq(2012),y.isin([2014,2016]),y.isin([2018,2020])],[col(d,'PCPSAAD1'),col(d,'PCPSAAD2'),col(d,'PCPSAAD3')],default=np.nan),index=d.index)
 dis=col(d,'PCPSADI1')
 d['psa_both_talk_state']=state(adv.eq(1)&dis.eq(1),adv.eq(2)|dis.eq(2))
 oldpap=timed(d,'HADPAP2','LASTPAP2',[1,2,3],range(1,6))
 cerv,pap,hpv,t=[col(d,c) for c in ['CERVSCRN','CRVCLPAP','CRVCLHPV','CRVCLCNC']]
 newpap=state(cerv.eq(1)&pap.eq(1)&t.isin([1,2,3]),cerv.eq(2)|(cerv.eq(1)&(pap.eq(2)|(pap.eq(1)&t.isin([4,5])))))
 newhpv=state(cerv.eq(1)&hpv.eq(1)&t.isin([1,2,3,4]),cerv.eq(2)|(cerv.eq(1)&(hpv.eq(2)|(hpv.eq(1)&t.eq(5)))))
 d['cervical_state']=np.where(y.le(2020),oldpap,newpap)
 oldhpv=timed(d,'HPVTEST','HPLSTTST',[1,2,3,4],range(1,6))
 hstate=np.where(y.le(2020),oldhpv,newhpv)
 d['cervical_hpv_state']=any_yes(d.cervical_state,np.where(d.age.ge(30),hstate,0.))
 # CRC: resolve the exam TYPE in the pre-2020 combined question.
 ever,typ,t=[col(d,c) for c in ['HADSIGM3','HADSGCO1','LASTSIG3']]
 scope_old=state(ever.eq(1)&(t.isin([1,2,3,4])|(typ.eq(2)&t.eq(5))),ever.eq(2)|(ever.eq(1)&(t.eq(6)|(typ.eq(1)&t.eq(5)))))
 fit_old=timed(d,'BLDSTOOL','LSTBLDS3',[1],range(1,6))
 scope20=any_yes(timed(d,'COLNSCPY','COLNTEST',[1,2,3,4],range(1,6)),timed(d,'SIGMSCPY','SIGMTEST',[1,2,3],range(1,6)))
 fit20=timed(d,'BLDSTOL1','LSTBLDS4',[1],range(1,6))
 ever,typ,ct,st,ut=[col(d,c) for c in ['HADSIGM4','COLNSIGM','COLNTES1','SIGMTES1','LASTSIG4']]
 colon=state(ever.eq(1)&typ.isin([1,3])&ct.isin([1,2,3,4]),ever.eq(2)|(ever.eq(1)&(typ.eq(2)|(typ.isin([1,3])&ct.eq(5)))))
 sig=state(ever.eq(1)&typ.isin([2,3])&st.isin([1,2,3]),ever.eq(2)|(ever.eq(1)&(typ.eq(1)|(typ.isin([2,3])&st.isin([4,5])))))
 scope_new=any_yes(colon,sig)
 # Unknown exam type: LASTSIG4 <5 years suffices for either modality; >=10 years fails both.
 unknown_type=ever.eq(1)&~typ.isin([1,2,3])
 scope_new=np.where(unknown_type&ut.isin([1,2,3]),1.,np.where(unknown_type&ut.eq(5),0.,scope_new))
 rf=pd.Series(np.where(y.eq(2022),col(d,'_RFBLDS5'),col(d,'_RFBLDS6')),index=d.index)
 fitnew=state(rf.eq(1),rf.isin([2,3]))
 d['crc_state']=np.select([y.le(2018),y.eq(2020)],[any_yes(scope_old,fit_old),any_yes(scope20,fit20)],default=any_yes(scope_new,fitnew))
 # VCLNTEST uses the 1/2/3/5-year scale in 2020; VCLNTES2 uses the 1/2/5/10-year scale.
 dna20=timed(d,'STOOLDNA','SDNATEST',[1,2,3],range(1,6));ct20=timed(d,'VIRCOLON','VCLNTEST',[1,2,3,4],range(1,6))
 dnnew=timed(d,'STOOLDN2','SDNATES1',[1,2,3],range(1,6));ctnew=timed(d,'VIRCOLO1','VCLNTES2',[1,2,3],range(1,6))
 noneother=col(d,'COLNCNCR').eq(2)
 dnnew=np.where(noneother,0.,dnnew);ctnew=np.where(noneother,0.,ctnew)
 d['crc_all_state']=np.where(y.eq(2020),any_yes(d.crc_state,dna20,ct20),np.where(y.ge(2022),any_yes(d.crc_state,dnnew,ctnew),np.nan))
 for key,(_,elig,years,_) in SPECS.items(): d[key]=np.where(d[elig]&y.isin(years),d[key+'_state'],np.nan)
 return d


def geography(f,narrow=False):
 nearby=[15,49,99,121,169,181]  # six counties in the request; Marion is sensitivity only
 metro=[13,103,113,163] if narrow else [13,61,103,113,155,163,193]
 return np.select([f.eq(153).fillna(False).to_numpy(bool),f.isin(nearby).to_numpy(),f.isin(metro).to_numpy(),f.isna().to_numpy()],GEOS[:3]+['County unassigned'],default='Rest of Iowa')


class Design:
 """Full-design stratified with-replacement Taylor ratio estimator.
 PSU totals are grouped before within-stratum centering. Singleton adjustment is
 (PSU score - mean of all PSU scores)^2, matching the documented v1 convention.
 """
 def __init__(self,d):
  self.d=d;self.w=d.w.to_numpy(float)
  self.c,self.units=pd.factorize(d.psu,sort=False)
  ph=pd.Series(d.stratum.to_list(),index=d.index).groupby(self.c,sort=True).first()
  self.h,self.strata=pd.factorize(ph,sort=False)
  self.nh=np.bincount(self.h);self.npsu=len(self.units);self.df=self.npsu-len(self.strata)
 def var(self,z,singleton='center'):
  u=np.bincount(self.c,weights=np.asarray(z,float),minlength=self.npsu)
  hm=np.bincount(self.h,weights=u)/self.nh
  dev=u-hm[self.h];n=self.nh[self.h];ok=n>1
  v=np.sum(n[ok]/(n[ok]-1)*dev[ok]**2)
  if singleton=='center': v+=np.sum((u[~ok]-u.mean())**2)
  return float(v)
 def scores(self,y,mask=None):
  y=np.asarray(y,float); m=np.isfinite(y)
  if mask is not None:m &= np.asarray(mask,bool)
  w=self.w*m;W=w.sum()
  if W<=0:return np.nan,np.zeros(len(y)),m
  p=np.sum(w*np.nan_to_num(y))/W
  return p,w*(np.nan_to_num(y)-p)/W,m
 def estimate(self,y,mask=None):
  p,z,m=self.scores(y,mask);n=int(m.sum());se=np.sqrt(self.var(z)) if n else np.nan
  if 0<p<1 and se>0:
   l=np.log(p/(1-p));delta=norm.ppf(.975)*se/(p*(1-p));lo,hi=1/(1+np.exp(-np.array([l-delta,l+delta])))
  else:lo,hi=np.nan,np.nan
  rse=se/p if p>0 else np.nan
  flag='suppressed (n<30)' if n<30 else ('unstable' if n<50 or (np.isfinite(rse) and rse>.30) or p in (0,1) else 'ok')
  return dict(weighted_pct=100*p,se_pct=100*se,lcl_pct=100*lo,ucl_pct=100*hi,n_analysed=n,
   unweighted_pct=100*np.mean(np.asarray(y,float)[m]) if n else np.nan,weighted_denominator=float(self.w[m].sum()),
   kish_n=float(self.w[m].sum()**2/np.sum(self.w[m]**2)) if n else np.nan,rse=rse,flag=flag)
 def difference(self,y,a,b):
  pa,za,ma=self.scores(y,a);pb,zb,mb=self.scores(y,b);se=np.sqrt(self.var(za-zb));v=pa-pb
  valid=ma.sum()>=30 and mb.sum()>=30
  return dict(gap_pct_points=100*v,se_pct_points=100*se,lcl_pct_points=100*(v-1.95996398454*se),
   ucl_pct_points=100*(v+1.95996398454*se),p_value=2*norm.sf(abs(v/se)) if se>0 and valid else np.nan,
   n_a=int(ma.sum()),n_b=int(mb.sum()),flag='ok' if valid else 'suppressed (n<30)')


def geomask(d,g): return np.ones(len(d),bool) if g=='Iowa overall' else d.geo.eq(g).to_numpy()
def sexes(d,key):
 return [('Both sexes',np.ones(len(d),bool)),('Women',d.female.to_numpy()),('Men',d.male.to_numpy())] if key.startswith('crc') else [(SPECS[key][3],np.ones(len(d),bool))]


def estimate_grid(d,keys=None):
 rows=[]
 for year,dy in d.groupby('year'):
  ds=Design(dy)
  for key in keys or SPECS:
   label,elig,years,_=SPECS[key]
   if year not in years:continue
   for sex,sm in sexes(dy,key):
    for geo in GEOS:
     m=geomask(dy,geo)&sm&dy[elig].to_numpy()
     r=ds.estimate(dy[key],m)
     rows.append(dict(outcome=key,outcome_label=label,year=year,sex=sex,geo=geo,n_eligible=int(m.sum()),**r))
 return pd.DataFrame(rows)


def gap_grid(d,keys=PRIMARY):
 rows=[]
 for year,dy in d.groupby('year'):
  ds=Design(dy)
  for key in keys:
   if year not in SPECS[key][2]:continue
   for sex,sm in sexes(dy,key):
    rows.append(dict(outcome=key,year=year,sex=sex,**ds.difference(dy[key],sm&geomask(dy,'Polk County'),sm)))
 a=pd.DataFrame(rows);a['q_value']=bh(a.p_value);return a


def trend_table(est,gaps):
 rows=[]
 for k,g in est[est.outcome.isin(PRIMARY)&(~est.outcome.eq('cervical')|est.year.le(2020))].groupby(['outcome','sex','geo']):
  x=g.year.to_numpy(float);a=(x-x.mean())/np.sum((x-x.mean())**2)
  b=float(a@g.weighted_pct);se=float(np.sqrt(np.sum((a*g.se_pct)**2)))
  rows.append(dict(outcome=k[0],sex=k[1],geo=k[2],waves=len(g),slope_pp_per_year=b,se=se,lcl=b-1.96*se,ucl=b+1.96*se,p_value=2*norm.sf(abs(b/se))))
 for k,g in gaps[(~gaps.outcome.eq('cervical')|gaps.year.le(2020))].groupby(['outcome','sex']):
  x=g.year.to_numpy(float);a=(x-x.mean())/np.sum((x-x.mean())**2)
  b=float(a@g.gap_pct_points);se=float(np.sqrt(np.sum((a*g.se_pct_points)**2)))
  rows.append(dict(outcome=k[0],sex=k[1],geo='Polk minus Iowa slope',waves=len(g),slope_pp_per_year=b,se=se,lcl=b-1.96*se,ucl=b+1.96*se,p_value=2*norm.sf(abs(b/se))))
 a=pd.DataFrame(rows);a['q_value']=bh(a.p_value);return a


def disparity_tables(d):
 pooled=[];annual=[];contrasts=[];changes=[]
 # Primary cervical disparities stop before the item break. Other primary outcomes use all available waves.
 for key in PRIMARY+['crc_all','cervical_hpv']:
  years=[y for y in SPECS[key][2] if key!='cervical' or y<=2020]
  if key=='cervical_hpv':years=[2022,2024] # separate recent-instrument pool
  dp=d[d.year.isin(years)].copy();dp['w']/=len(years);ds=Design(dp)
  for geo in GEOS:
   for sex,sm in sexes(dp,key):
    base=geomask(dp,geo)&sm
    for by,levels in LEVELS.items():
     for code,label in list(levels.items())+[(None,'Missing / refused')]:
      m=base&(dp[by].isna().to_numpy() if code is None else dp[by].eq(code).to_numpy())
      r=ds.estimate(dp[key],m);pooled.append(dict(outcome=key,sex=sex,geo=geo,factor=by,level=label,years_pooled=','.join(map(str,years)),**r))
     if by in ['income4','educ4']:
      r=ds.difference(dp[key],base&dp[by].eq(4).to_numpy(),base&dp[by].eq(1).to_numpy())
      contrasts.append(dict(outcome=key,sex=sex,geo=geo,factor=by,**r))
  # Annual subgroups, retain full year design and publish suppression flag.
  for year in years:
   dy=dp[dp.year.eq(year)];des=Design(dy)
   for geo in GEOS:
    for sex,sm in sexes(dy,key):
     for by,levels in LEVELS.items():
      for code,label in levels.items():
       r=des.estimate(dy[key],geomask(dy,geo)&sm&dy[by].eq(code).to_numpy())
       annual.append(dict(outcome=key,year=year,sex=sex,geo=geo,factor=by,level=label,**r))
  if key not in PRIMARY:continue
  early=[y for y in years if y<=2016];late=[y for y in years if y>=2018]
  for geo in GEOS:
   for by in ['income4','educ4']:
    vals=[]
    for pool in [early,late]:
     x=d[d.year.isin(pool)].copy();x['w']/=len(pool);de=Design(x);base=geomask(x,geo)
     vals.append(de.difference(x[key],base&x[by].eq(4).to_numpy(),base&x[by].eq(1).to_numpy()))
    a,b=vals;diff=b['gap_pct_points']-a['gap_pct_points'];se=np.hypot(a['se_pct_points'],b['se_pct_points'])
    valid=a['flag']==b['flag']=='ok'
    changes.append(dict(outcome=key,geo=geo,factor=by,early_gap=a['gap_pct_points'],late_gap=b['gap_pct_points'],change=diff,se=se,lcl=diff-1.96*se,ucl=diff+1.96*se,p_value=2*norm.sf(abs(diff/se)) if valid and se>0 else np.nan,flag='ok' if valid else 'suppressed (n<30)',min_n=min(a['n_a'],a['n_b'],b['n_a'],b['n_b'])))
 c=pd.DataFrame(contrasts);c['q_value']=bh(c.p_value)
 g=pd.DataFrame(changes);g['q_value']=bh(g.p_value)
 return pd.DataFrame(pooled),pd.DataFrame(annual),c,g


def diagnostics(d,raw):
 rows=[];pop=[];cover=[];bounds=[];official=[];design=[]
 for year,dy in d.groupby('year'):
  des=Design(dy)
  design.append(dict(year=year,respondents=len(dy),psus=des.npsu,strata=len(des.strata),singleton_strata=int((des.nh==1).sum()),design_df=des.df,weight_total=dy.w.sum(),county_unassigned=int(dy.county_fips.isna().sum()),county_unassigned_weighted_pct=100*np.sum(dy.w*dy.county_fips.isna())/dy.w.sum()))
  for key,(label,elig,years,_) in SPECS.items():
   for geo in GEOS:
    m=dy[elig].to_numpy()&geomask(dy,geo);n=int(m.sum());v=dy[key].notna().to_numpy()&m
    cover.append(dict(year=year,outcome=key,geo=geo,n_eligible=n,n_valid=int(v.sum()),valid_pct=100*v.sum()/n if n else np.nan,fielded=year in years))
    if year not in years:continue
    w=dy.w.to_numpy();W=w[m].sum();yes=(dy[key].eq(1).to_numpy()&m);miss=m&~v
    bounds.append(dict(year=year,outcome=key,geo=geo,missing_weight_pct=100*w[miss].sum()/W if W else np.nan,all_missing_no_pct=100*w[yes].sum()/W if W else np.nan,all_missing_yes_pct=100*(w[yes].sum()+w[miss].sum())/W if W else np.nan))
    for by,levels in LEVELS.items():
     for code,label0 in levels.items():
      mm=m&dy[by].eq(code).to_numpy()
      pop.append(dict(year=year,outcome=key,geo=geo,factor=by,level=label0,n=int(mm.sum()),unweighted_pct=100*mm.sum()/n if n else np.nan,weighted_pct=100*w[mm].sum()/W if W else np.nan))
    rows.append(dict(year=year,outcome=key,geo=geo,n_eligible=n,n_valid=int(v.sum()),mean_age_unweighted=dy.loc[m,'age'].mean(),mean_age_weighted=np.average(dy.loc[m,'age'],weights=w[m]) if n else np.nan))
  refs={ 'crc_all':('_CRCREC1' if year==2020 else '_CRCREC2' if year==2022 else '_CRCREC3'), 'breast':('_MAM402Y' if year==2024 else '_MAM5023')}
  for key,ref in refs.items():
   if ref not in dy or year not in SPECS[key][2] or not col(dy,ref).notna().any():continue
   rv=col(dy,ref);r=state(rv.eq(1),rv.isin([2,3]) if key=='crc_all' else rv.eq(2))
   # Compare only the same fixed age/sex eligibility and jointly classified records.
   m=dy[SPECS[key][1]].to_numpy()&np.isfinite(r)&dy[key].notna().to_numpy()
   official.append(dict(year=year,outcome=key,reference=ref,n_compared=int(m.sum()),discordant=int((np.asarray(dy[key])[m]!=r[m]).sum()),official_pct_same_sample=des.estimate(r,m)['weighted_pct'],audit_pct_same_sample=des.estimate(dy[key],m)['weighted_pct'],official_pct_available=des.estimate(r,dy[SPECS[key][1]])['weighted_pct']))
 return pd.DataFrame(rows),pd.DataFrame(pop),pd.DataFrame(cover),pd.DataFrame(bounds),pd.DataFrame(official),pd.DataFrame(design)


def sensitivity(d):
 rows=[]
 for name in ['conservative_county','four_other_metros','nearby_plus_marion','age_windows']:
  x=d.copy()
  if name=='conservative_county':x['geo']=geography(x.county_fips_conservative)
  elif name=='four_other_metros':x['geo']=geography(x.county_fips,narrow=True)
  elif name=='nearby_plus_marion':x.loc[x.county_fips.eq(125).fillna(False),'geo']='Nearby counties'
  else:
   x['breast_elig']=x.female&x.age.between(np.where(x.year.ge(2024),40,50),74)
   x['crc_elig']=x.age.between(np.where(x.year.ge(2022),45,50),75)
   x['psa_elig']=x.male&x.age.between(55,69) # descriptive throughout; no pre-2018 compliance claim
   for key in SPECS:
    x[key]=np.where(x[SPECS[key][1]]&x.year.isin(SPECS[key][2]),x[key+'_state'],np.nan)
  t=estimate_grid(x);t['scenario']=name;rows.append(t)
 return pd.concat(rows,ignore_index=True)


def validate_engine(d):
 # Independent slow PSU-by-stratum implementation verifies every primary annual cell.
 checks=[]
 for year,dy in d.groupby('year'):
  if year not in WAVES:continue
  de=Design(dy)
  for key in PRIMARY:
   if year not in SPECS[key][2]:continue
   for sex,sm in sexes(dy,key):
    for geo in GEOS:
     p,z,m=de.scores(dy[key],geomask(dy,geo)&sm)
     t=pd.DataFrame({'h':dy.stratum.to_list(),'c':dy.psu.to_list(),'z':z})
     u=t.groupby(['h','c'],sort=False).z.sum().reset_index()
     v=0.;grand=u.z.mean()
     for _,g in u.groupby('h'):
      v+=len(g)/(len(g)-1)*np.sum((g.z-g.z.mean())**2) if len(g)>1 else float(np.sum((g.z-grand)**2))
     checks.append(dict(year=year,outcome=key,sex=sex,geo=geo,variance_fast=de.var(z),variance_reference=v,abs_diff=abs(de.var(z)-v)))
 a=pd.DataFrame(checks)
 assert a.abs_diff.max()<1e-12
 return a


def suppress_public(t):
 t=t.copy()
 if 'flag' not in t:return t
 bad=t.flag.str.startswith('suppressed')
 preserve={'n_analysed','n_eligible','n_a','n_b','min_n','year','waves'}
 for c in t.select_dtypes('number'):
  if c not in preserve:t.loc[bad,c]=np.nan
 return t


def run(data_dir,out_dir):
 out=Path(out_dir);td=out/'tables';td.mkdir(parents=True,exist_ok=True)
 raw=load_data(data_dir);d=harmonize(raw);print(f'Loaded {len(d):,} Iowa records',flush=True)
 est=estimate_grid(d);gap=gap_grid(d);trend=trend_table(est,gap)
 print('Computing disparities',flush=True)
 dis,annual,dc,gc=disparity_tables(d)
 sample,composition,coverage,bounds,refs,design=diagnostics(d,raw)
 sens=sensitivity(d);checks=validate_engine(d)
 tables={'estimates_long':est,'polk_vs_iowa_gap':gap,'trends':trend,'disparities_pooled':dis,'disparities_annual':annual,
  'disparity_contrasts':dc,'gap_change':gc,'study_population':sample,'sample_composition':composition,
  'coverage':coverage,'missing_outcome_bounds':bounds,'official_variable_validation':refs,'design_diagnostics':design,
  'sensitivity_estimates':sens,'variance_validation':checks}
 for name,t in tables.items():suppress_public(t).to_csv(td/f'{name}.csv',index=False)
 from additional_checks import additional
 additional(d,out)
 # Input manifest supports exact provenance even without git installed in Colab.
 manifest={'source_repository':'jsemprini/polk-brfss-test','source_commit':SOURCE_COMMIT,'test_v1_commit':TARGET_BASE,'audit_revision':'audit_v4','test_v3_commit':json.loads((Path(__file__).parent/'source_versions.json').read_text())['test_v3_commit'],'audit_v2_commit':json.loads((Path(__file__).parent/'source_versions.json').read_text())['audit_commit'],'nearby_fips':[15,49,99,121,169,181],'python':platform.python_version(),'numpy':np.__version__,'pandas':pd.__version__,'inputs':[]}
 for p in sorted(Path(data_dir).glob('iadata*_main.csv')):manifest['inputs'].append({'name':p.name,'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
 (out/'provenance.json').write_text(json.dumps(manifest,indent=2))
 from plots import make_figures
 make_figures(est,dis,gap,out/'figures')
 print('Finished corrected estimates',flush=True)
 return d,tables

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--data-dir',default='data');p.add_argument('--out-dir',default='outputs');p.add_argument('--download',action='store_true');a=p.parse_args()
 if a.download:download_inputs(a.data_dir)
 run(a.data_dir,a.out_dir)
