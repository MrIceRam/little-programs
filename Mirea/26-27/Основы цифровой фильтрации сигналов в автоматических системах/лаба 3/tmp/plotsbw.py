import numpy as np, matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from scipy.signal import freqz,lfilter
mpl.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#888888','axes.grid':True,'grid.alpha':.22,'axes.axisbelow':True,'lines.linewidth':1.4})
blue='#222222';orange='#777777';green='#333333'
def save(fig,key):
 fig.savefig('tmp/'+str(key)+'.png',dpi=230,bbox_inches='tight',pad_inches=.08);plt.close(fig)
for j in range(1,7):
 d=np.load(f'tmp/{j}.npz');fs=1000 if j<=3 else 2000;h=np.load(f'tmp/h{fs}.npy');t,x,y,*r=d['samples'].T
 mask=t<=.20
 assert max(abs(y[mask]-lfilter(h,[1],x[mask])))<1e-10
 if not r:
  fig,ax=plt.subplots(3,1,figsize=(7.1,6.45),layout='constrained',height_ratios=[1,1.35,1])
  a,b,c=ax;idx=np.arange(len(h));a.vlines(idx,0,y[:len(h)],color=blue);a.scatter(idx,y[:len(h)],s=8,color=blue);a.axhline(0,color='#666',lw=.6)
  a.set(xlabel='Номер отсчёта n',ylabel='h[n]',xlim=(-1,len(h)))
  f,H=freqz(h,fs=fs,worN=100001,include_nyquist=True);l=20*np.log10(abs(H))
  lo,hi,lim=(0,25,80) if j==1 else (150,250,60)
  b.plot(f,l,color=blue,lw=1.1);b.axvspan(lo,hi,color=green,alpha=.12)
  for m,n in ([(75,500)] if j==1 else [(0,75),(325,1000)]):
   b.hlines(-lim,m,n,color=orange,ls='--',lw=1.5)
  b.set(xlabel='Частота, Гц',ylabel='АЧХ, дБ',xlim=(0,fs//2),ylim=(-110,8),xticks=[0,25,75,150,250,350,450,500] if j==1 else [0,75,150,250,325,500,700,850,1000])
  c.plot(f,l,color=green);c.scatter(d['FreqH'],20*np.log10(d['AmpH']),s=7,color=blue)
  c.set(xlim=(lo,hi),ylim=(-.3,.3),xlabel='Частота в полосе пропускания, Гц',ylabel='АЧХ, дБ')
 else:
  fig,(a,b)=plt.subplots(1,2,figsize=(7.3,2.38),layout='constrained',width_ratios=[1.6,1])
  z=(t>=.08)&(t<=(.2 if j<4 else .108))
  a.plot(t[z]*1000,r[0][z],color=blue,label='Вход с задержкой',lw=1.4)
  a.plot(t[z]*1000,y[z],color=orange,label='Выход',lw=1.75,ls='--')
  a.set(xlabel='Время, мс',ylabel='Амплитуда',ylim=(-2.2,2.2));a.legend(ncol=2,fontsize=8,loc='lower center',bbox_to_anchor=(.5,1.01),frameon=False)
  k=np.where(d['AmpIn']>.5)[0];ind=np.arange(2)
  for q,col,name,off in [('AmpIn',blue,'Вход',-.17),('AmpOut',orange,'Выход',.17)]:
   b.bar(ind+off,d[q][k],width=.33,color=col,label=name)
  b.set(xticks=ind,xticklabels=k+1,ylim=(0,1.15),xlabel='Частота, Гц',ylabel='Амплитуда')
  b.legend(ncol=2,fontsize=8,loc='lower center',bbox_to_anchor=(.5,1.01),frameon=False)
 save(fig,'bw'+str(j))

