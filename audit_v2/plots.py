from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
COLORS={'Polk County':'#174c68','Nearby counties':'#d47728','Other metro counties':'#6e6c9e','Iowa overall':'#333333'}
def make_figures(est,dis,gap,out):
 out=Path(out);out.mkdir(parents=True,exist_ok=True)
 plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False})
 specs=[('breast','Women','Mammogram within 2 years, women 50-74'),('cervical','Women','Pap within 3 years, women 21-65'),('psa','Men','PSA use within 2 years, men 50-74'),('crc','Both sexes','CRC common tests, adults 50-75'),('crc','Women','CRC common tests, women 50-75'),('crc','Men','CRC common tests, men 50-75')]
 fig,axes=plt.subplots(3,2,figsize=(12,11),sharex=True)
 for ax,(key,sex,title) in zip(axes.flat,specs):
  for j,(geo,color) in enumerate(COLORS.items()):
   t=est[(est.outcome==key)&(est.sex==sex)&(est.geo==geo)].sort_values('year')
   # Never connect across the cervical instrument change.
   pieces=[t[t.year<=2020],t[t.year>=2022]] if key=='cervical' else [t]
   for i,x in enumerate(pieces):
    ax.errorbar(x.year+(j-1.5)*.12,x.weighted_pct,yerr=[x.weighted_pct-x.lcl_pct,x.ucl_pct-x.weighted_pct],fmt='o-',lw=1.4,ms=3,capsize=2,color=color,label=geo if i==0 else None)
  if key=='cervical':ax.axvspan(2021,2025,color='#dddddd',alpha=.5);ax.text(2021.3,18,'New questions',fontsize=8)
  ax.set(title=title,ylim=(15,100),xticks=range(2012,2025,2));ax.yaxis.set_major_formatter(PercentFormatter());ax.grid(axis='y',alpha=.2)
 axes[0,0].legend(fontsize=8,loc='lower left');fig.suptitle('Iowa BRFSS: corrected screening measures',fontsize=17,y=.995)
 fig.text(.5,.005,'Bars: 95% survey-design confidence intervals. CRC common tests exclude stool DNA and CT colonography. Cervical series breaks in 2022.',ha='center',fontsize=8)
 fig.tight_layout(rect=[0,.02,1,.975]);fig.savefig(out/'screening_trends.png',dpi=220);fig.savefig(out/'screening_trends.pdf');plt.close(fig)
 fig,axes=plt.subplots(2,2,figsize=(11,7))
 recent=[('crc_all','Both sexes','CRC all measured modalities, adults 50-75'),('crc_all','Women','CRC all measured modalities, women 50-75'),('crc_all','Men','CRC all measured modalities, men 50-75'),('cervical_hpv','Women','Pap 3y or age-eligible HPV 5y')]
 for ax,(key,sex,title) in zip(axes.flat,recent):
  for j,(geo,color) in enumerate(COLORS.items()):
   t=est[(est.outcome==key)&(est.sex==sex)&(est.geo==geo)].sort_values('year')
   for i,x in enumerate([t[t.year<=2020],t[t.year>=2022]] if key=='cervical_hpv' else [t]):
    ax.errorbar(x.year+(j-1.5)*.12,x.weighted_pct,yerr=[x.weighted_pct-x.lcl_pct,x.ucl_pct-x.weighted_pct],fmt='o-',capsize=2,ms=3,color=color,label=geo if i==0 else None)
  ax.set(title=title,ylim=(30,100),xticks=[2018,2020,2022,2024]);ax.yaxis.set_major_formatter(PercentFormatter());ax.grid(axis='y',alpha=.2)
 axes[0,0].legend(fontsize=8,loc='lower left');fig.tight_layout();fig.savefig(out/'expanded_measures.png',dpi=220);fig.savefig(out/'expanded_measures.pdf');plt.close(fig)
 fig,axes=plt.subplots(1,3,figsize=(12,5),sharex=True)
 for ax,key,title in zip(axes,['breast','crc','psa'],['Mammogram 2y','CRC common tests','PSA use 2y']):
  t=dis[(dis.outcome==key)&dis.factor.eq('income4')&dis.sex.isin(['Women' if key=='breast' else 'Men' if key=='psa' else 'Both sexes'])&dis.geo.isin(['Polk County','Iowa overall'])]
  for j,geo in enumerate(['Polk County','Iowa overall']):
   x=t[t.geo.eq(geo)&~t.flag.str.startswith('suppressed')&~t.level.eq('Missing / refused')]
   levels=['<$25k','$25-49k','$50-74k','$75k+'];pos=np.array([levels.index(a) for a in x.level])+(j-.5)*.12
   ax.errorbar(x.weighted_pct,pos,xerr=[x.weighted_pct-x.lcl_pct,x.ucl_pct-x.weighted_pct],fmt='o',capsize=3,color=COLORS[geo],label=geo)
  ax.set(title=title,yticks=range(4),yticklabels=['<$25k','$25-49k','$50-74k','$75k+'],xlim=(10,100));ax.xaxis.set_major_formatter(PercentFormatter());ax.grid(axis='x',alpha=.2)
 axes[0].legend(fontsize=8);fig.suptitle('Pooled screening measures by household income',fontsize=16);fig.tight_layout(rect=[0,0,1,.94]);fig.savefig(out/'income_disparities.png',dpi=220);fig.savefig(out/'income_disparities.pdf');plt.close(fig)
