"""Create all audit figures from exported tables; no manual values."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import numpy as np
import pandas as pd
HERE=Path(__file__).resolve().parent
DIRECT='#1f5a85';NCI='#b45f24'
LABELS={'mammo50':'Mammogram, women 50–74','mammo40':'Mammogram, women 40+','pap':'Pap 3y, women 21–65¹','fobt':'FOBT 1y, no colonoscopy²','colon':'Colonoscopy 10y, ages 50–75','guidance_crc':'Guidance sufficient CRC'}
def save(fig,name):
 for ext in ['png','svg','pdf']:fig.savefig(HERE/'figures'/f'{name}.{ext}',dpi=220,bbox_inches='tight')
 plt.close(fig)
def draw(ax,t,col,y,fmt,color,label=None):
 low,high=('lcl_pct','ucl_pct') if col=='weighted_pct' else ('nci_lcl','nci_ucl')
 ax.errorbar(t[col],y,xerr=np.vstack([t[col]-t[low],t[high]-t[col]]),fmt=fmt,color=color,ecolor=color,capsize=3,ms=5,label=label,lw=1.2)
def main():
 (HERE/'figures').mkdir(exist_ok=True)
 plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False})
 d=pd.read_csv(HERE/'tables/nci_comparison.csv');native=pd.read_csv(HERE/'tables/native_v3_v4_pooled.csv');r=pd.read_csv(HERE/'tables/direct_definition_reconstructions.csv')
 keys=list(LABELS);fig,axes=plt.subplots(1,2,figsize=(10,5.6),sharey=True)
 for ax,geo in zip(axes,['Polk County','Iowa overall']):
  t=d[(d.period=='2021-2023')&(d.geo==geo)].set_index('measure').loc[keys];y=np.arange(len(t))
  draw(ax,t,'weighted_pct',y-.12,'o',DIRECT,'Direct BRFSS 2022');draw(ax,t,'nci_pct',y+.12,'s',NCI,'NCI 2021–2023')
  ax.set_title(geo);ax.set_xlabel('Prevalence (%)');ax.set_xlim(0,100);ax.grid(axis='x',alpha=.2);ax.set_yticks(y,[LABELS[k] for k in keys]);
 axes[0].invert_yaxis()
 axes[0].legend(loc='lower left',bbox_to_anchor=(0,-.25),ncol=2,frameon=False)
 fig.suptitle('Recent direct estimates and published NCI estimates',fontsize=14)
 fig.text(.01,-.06,'¹ Direct Pap-only excludes reported hysterectomy; NCI page does not specify that exclusion.\n² Direct FOBT uses a conditional denominator; joint-event and unrestricted alternatives are tabulated.\nBars: direct survey 95% CI and NCI published 95% interval. Different data periods and estimators.',fontsize=9)
 fig.tight_layout(rect=[0,.03,1,.95]);save(fig,'01_recent_comparison')
 fig,axes=plt.subplots(2,3,figsize=(10,6.7),sharex=True)
 periods=['2011-2016','2017-2019','2021-2023'];xx=np.arange(3)
 for row,geo in enumerate(['Polk County','Iowa overall']):
  for col,key in enumerate(['mammo50','pap','guidance_crc']):
   ax=axes[row,col];t=d[(d.geo==geo)&(d.measure==key)].set_index('period').loc[periods]
   for field,lo,hi,color,marker,label,offset in [('weighted_pct','lcl_pct','ucl_pct',DIRECT,'o','Direct BRFSS',-.035),('nci_pct','nci_lcl','nci_ucl',NCI,'s','NCI SAE',.035)]:
    ax.errorbar(xx+offset,t[field],yerr=np.vstack([t[field]-t[lo],t[hi]-t[field]]),fmt=marker+'-',color=color,capsize=3,ms=4,label=label,lw=1.1)
   ax.set_ylim(35,100);ax.grid(axis='y',alpha=.2);ax.set_title(LABELS[key].replace('¹',''));ax.set_ylabel(geo+' (%)' if col==0 else '');ax.set_xticks(xx,['2012/14/16','2018','2022'],rotation=20)
 axes[0,0].legend(loc='lower left',fontsize=9,frameon=False)
 fig.suptitle('Available BRFSS waves compared with corresponding NCI periods',fontsize=13)
 fig.text(.03,.0,'NCI periods: 2011–2016, 2017–2019, 2021–2023. Pap instrument and CRC guidance definition change.\nThe connected points summarize different periods; they do not establish a continuous comparable trend.',fontsize=9)
 fig.tight_layout(rect=[0,.06,1,.94]);save(fig,'02_period_comparison')
 fig,axes=plt.subplots(1,2,figsize=(10,5.3),sharex=True)
 for ax,geo in zip(axes,['Polk County','Iowa overall']):
  for i,period in enumerate(['2011-2016','2017-2019']):
   n=native[(native.geo==geo)&(native.period==period)&(native.outcome=='psa')&(native.version=='v4')].iloc[0]
   a=d[(d.geo==geo)&(d.period==period)&(d.measure=='psa')].iloc[0]
   for offset,value,label,color,mark in [(-.18,n.weighted_pct,'Native: 2y, ages 50–74',DIRECT,'o'),(0,a.weighted_pct,'Reconstructed: 1y, ages 55–69','#489680','D'),(.18,a.nci_pct,'NCI: 1y, ages 55–69',NCI,'s')]:
    ax.plot(value,i+offset,mark,color=color,label=label if i==0 else None,ms=6)
  ax.set_yticks([0,1],['2012–2016','2018–2019']);ax.set_title(geo);ax.set_xlim(0,65);ax.set_xlabel('PSA utilization (%)');ax.grid(axis='x',alpha=.2);ax.invert_yaxis()
 axes[0].legend(loc='upper left',bbox_to_anchor=(0,-.16),frameon=False,fontsize=9)
 fig.suptitle('PSA: changing the age range and lookback window changes the comparison',fontsize=13)
 fig.text(.05,-.10,'Direct observations: 2012/2014/2016 and 2018. Native v3 and v4 PSA estimates are identical.\nPSA utilization is not a measure of guideline compliance.',fontsize=9)
 fig.tight_layout(rect=[0,.10,1,.92]);save(fig,'03_psa_definition_bridge')
 print('Created 3 figures in PNG, SVG and PDF')
if __name__=='__main__':main()
