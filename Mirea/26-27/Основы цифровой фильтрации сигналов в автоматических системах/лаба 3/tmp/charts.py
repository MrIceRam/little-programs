import numpy as np, matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from scipy.signal import freqz,lfilter
mpl.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#81929e','axes.grid':True,'grid.alpha':.22,'axes.axisbelow':True,'lines.linewidth':1.4})
blue='#155482';orange='#ca5223';green='#00776e'
def save(fig,key):
 fig.savefig('tmp/'+str(key)+'.png',dpi=230,bbox_inches='tight',pad_inches=.08);plt.close(fig)
for j in range(1,7):
 d=np.load(f'tmp/{j}.npz');fs=1000 if j<=3 else 2000;h=np.load(f'tmp/h{fs}.npy');t,x,y,*r=d['samples'].T
 mask=t<=.20
 assert max(abs(y[mask]-lfilter(h,[1],x[mask])))<1e-10
 if not r:
  fig,ax=plt.subplots(3,1,figsize=(7.1,6.45),layout='constrained',height_ratios=[1,1.35,1])
  a,b,c=ax;idx=np.arange(len(h));a.vlines(idx,0,y[:len(h)],color=blue);a.scatter(idx,y[:len(h)],s=8,color=blue);a.axhline(0,color='#567',lw=.6)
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
  a.plot(t[z]*1000,y[z],color=orange,label='Выход',lw=1.35,ls='--')
  a.set(xlabel='Время, мс',ylabel='Амплитуда',ylim=(-2.2,2.2));a.legend(ncol=2,fontsize=8,loc='lower center',bbox_to_anchor=(.5,1.01),frameon=False)
  k=np.where(d['AmpIn']>.5)[0];ind=np.arange(2)
  for q,col,name,off in [('AmpIn',blue,'Вход',-.17),('AmpOut',orange,'Выход',.17)]:
   b.bar(ind+off,d[q][k],width=.33,color=col,label=name)
  b.set(xticks=ind,xticklabels=k+1,ylim=(0,1.15),xlabel='Частота, Гц',ylabel='Амплитуда')
  b.legend(ncol=2,fontsize=8,loc='lower center',bbox_to_anchor=(.5,1.01),frameon=False)
 save(fig,j)
fig,ax=plt.subplots(figsize=(8,3.55));ax.set(xlim=(0,10),ylim=(0,5));ax.axis('off')
def box(x,y,s,w=1.55,col=blue):
 ax.add_patch(FancyBboxPatch((x-w/2,y-.34),w,.68,boxstyle='round,pad=0.02,rounding_size=.07',ec=col,fc='#f2f7fa',lw=1.1))
 ax.text(x,y,s,ha='center',va='center',color=col,fontsize=10)
def line(*p):
 x,y=zip(*p);ax.plot(x,y,color='#46596b',lw=1.1);ax.annotate('',p[-1],p[-2],arrowprops=dict(arrowstyle='-|>',color='#46596b',shrinkB=0))
for i,y0 in enumerate([3.6,1.4]):
 box(1,y0,'Синус '+str(i+1));box(3.55,4.55 if i==0 else .45,'Время и спектр',2.18)
 line((1.8,y0),(2.18,y0),(2.18,2.75-i*.5),(2.9,2.75-i*.5))
 line((2.02,y0),(2.02,4.55 if i==0 else .45),(2.44,4.55 if i==0 else .45))
box(3.55,2.5,'Сумма',1.25);box(6.12,2.5,'КИХ',1.52,green);box(6.12,4.55,'FIFO');box(6.12,.45,'Спектр входа',2);box(8.82,.45,'Спектр выхода',2.2);box(8.82,3.53,'Сравнение',2.2)
line((4.2,2.5),(5.34,2.5));line((4.86,2.5),(4.86,4.55),(5.32,4.55));line((4.86,2.5),(4.86,.45),(5.1,.45));line((6.92,4.55),(8.82,4.55),(8.82,3.89));line((6.9,2.5),(8.82,2.5),(8.82,3.17));line((7.43,2.5),(7.43,.45),(7.7,.45))
save(fig,'scheme')

