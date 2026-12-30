"""Расчёт варианта 19 по файлам SimInTech. Запуск: python Проверка.py"""
import os, math, csv
from pathlib import Path
base=Path(__file__).resolve().parent
result=base/'Расчёты'
result.mkdir(exist_ok=True)
os.environ['MPLCONFIGDIR']=str(result/'mpl')
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
A=900*4900*1.59e-6*.36e-6
B=900*1.59e-6+5800*.36e-6
p1,p2=sorted(np.roots([A,B,1]),reverse=True)
freq=[10,55,120]
Fs=[280,560,1120]
names=['Билинейный','ИИХ','Эйлер']
files=['Bilinear19','Impulse19','Euler19']
project=['Main19','Step19','Fast19']
def coeff(F,j):
    k=2*F
    D=A*k*k+B*k+1
    u,v=np.exp([p1/F,p2/F])
    e=A*F*F+B*F+1
    return [(1/D,2/D,1/D,(2-2*A*k*k)/D,(A*k*k-B*k+1)/D),
            (0,(u-v)/(F*A*(p1-p2)),0,-u-v,u*v),
            (1/e,0,0,(-2*A*F*F-B*F)/e,A*F*F/e)][j]
def analog(f):
    p=2j*np.pi*f
    return 1/(A*p*p+B*p+1)
def H(F,j,f):
    b,c,d,a,g=coeff(F,j)
    q=np.exp(-2j*np.pi*f/F)
    return (b+c*q+d*q*q)/(1+a*q+g*q*q)
def cutoff(h,right):
    l,r=0,right
    for _ in range(60):
        m=(l+r)/2
        if abs(h(m))>abs(h(0))/math.sqrt(2):l=m
        else:r=m
    return (l+r)/2
def model(F,j,x):
    b,c,d,a,g=coeff(F,j)
    y=np.zeros(len(x)+2)
    x=np.r_[0.,0.,x]
    for n in range(2,len(x)):
        y[n]=b*x[n]+c*x[n-1]+d*x[n-2]-a*y[n-1]-g*y[n-2]
    return y[2:]
def load(tag,j,F):
    arrays=[]
    for suffix in 'xyw':
        file=base/'SimInTech'/tag/(files[j]+'_'+suffix+'.dat')
        a=np.loadtxt(file)
        if len(a)<5*F or not np.allclose(a[:5*F,0],np.arange(5*F)/F):
            raise ValueError(f'Проверьте шаг и длительность 5 с в {file}')
        arrays.append(a[:,1])
    return arrays
def table(path,rows):
    with open(result/(path+'.csv'),'w',newline='',encoding='utf-8-sig') as file:
        csv.writer(file,delimiter=';').writerows([[str(x).replace('.',',') for x in r] for r in rows])
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.grid':True,'grid.alpha':.28,'axes.axisbelow':True,'axes.edgecolor':'#64748b','lines.linewidth':1.9,'legend.frameon':False})
colors=['#1b6498','#b54a27','#26836d','#734991']
def pair(y1,y2,x='Частота, Гц',size=(8,3.55)):
    fig,ax=plt.subplots(1,2,figsize=size,layout='constrained')
    for a,l in zip(ax,[y1,y2]):
        a.set_xlabel(x);a.set_ylabel(l);a.margins(x=.015)
        a.yaxis.set_major_formatter(FuncFormatter(lambda y,_:f'{y:g}'.replace('.',',')))
    return fig,ax
def save(fig,file):
    fig.savefig(result/(file+'.png'),dpi=240,bbox_inches='tight',pad_inches=.05)
    plt.close(fig)
def draw(ax,f,h,label,c=0):
    for a,y in zip(ax,[abs(h),np.unwrap(np.angle(h))*180/np.pi]):
        a.plot(f,y,['-','--','-.',':'][c],color=colors[c],label=label)
        a.legend(fontsize=8,loc='best')
def run():
    print('A, B, p1, p2, fc',A,B,p1,p2,cutoff(analog,500))
    print('Прототип',[(f,abs(analog(f)),np.angle(analog(f),deg=True)) for f in freq])
    co=[['Метод','Fд, Гц','b0','b1','b2','a1','a2','Полюс 1','Полюс 2','K(0)','Срез, Гц']]
    peaks=[['Метод','Fд, Гц','f, Гц','Вход, В','Выход, В','Фаза входа, °','Фаза выхода, °','K по ДПФ','K по АЧХ','Сдвиг по ДПФ, °','Сдвиг по ФЧХ, °']]
    errors=[['Проект','Метод','Формы, В','Отклонение от расчёта, В']]
    f=np.linspace(0,139.99,1200)
    t=np.linspace(0,.022,420)
    ha=lambda t:(np.exp(p1*t)-np.exp(p2*t))/(A*(p1-p2))
    fig,ax=pair('Модуль','Фаза, °')
    ff=np.linspace(0,350,1200)
    draw(ax,ff,analog(ff),'Аналоговая цепь')
    fc=cutoff(analog,500)
    for a in ax:a.axvline(fc,color=colors[1],ls=':',lw=1.4)
    ax[0].plot(fc,2**-.5,'o',color=colors[1])
    save(fig,'analog')
    fig,ax=pair('Im p, с⁻¹','hₐ(t), с⁻¹')
    ax[0].set_xlabel('Re p, с⁻¹');ax[0].set(xlim=(-1150,80),ylim=(-1,1))
    ax[0].axhline(0,color='gray',lw=.8);ax[0].axvline(0,color='gray',lw=.8)
    for p in (p1,p2):
        ax[0].plot(p,0,'x',color=colors[1],ms=10,mew=2)
        ax[0].text(p,.12,('%.2f'%p).replace('.',','),ha='center')
    ax[1].set_xlabel('Время, мс');ax[1].plot(1000*t,ha(t),color=colors[0])
    save(fig,'poles')
    for j in range(3):
        ii=Fs[:2] if j==2 else Fs
        fig,ax=pair('|H|','Фаза, °')
        draw(ax,f,analog(f),'Прототип')
        for k,F in enumerate(ii):
            draw(ax,f,H(F,j,f),f'{F} Гц',k+1)
        save(fig,'freq'+str(j))
        fig,ax=plt.subplots(1,len(ii),figsize=(8,3.15),layout='constrained',sharey=True)
        for k,F in enumerate(ii):
            b=coeff(F,j)
            roots=np.roots([1,*b[3:]])
            cut=cutoff(lambda x:H(F,j,x),F/2)
            co.append([names[j],F,*b,*roots,abs(H(F,j,0)),cut])
            print(names[j],F,np.round(b,8),np.round(roots,7),round(abs(H(F,j,0)),6),round(cut,4))
            tt=np.arange(int(.022*F)+1)/F
            hh=F*model(F,j,np.r_[1.,np.zeros(len(tt)-1)])
            a=ax[k];a.plot(t*1000,ha(t),color=colors[0],label='Прототип')
            a.vlines(tt*1000,0,hh,color=colors[1],lw=.95)
            a.plot(tt*1000,hh,'o',ms=4,color=colors[1],label='h[n] / T')
            a.set_title(str(F)+' Гц',fontsize=11);a.set_xlabel('Время, мс')
            if k==0:a.set_ylabel('Отклик, с⁻¹');a.legend(fontsize=8)
            tag='Euler'+str(F) if j==2 else project[k]
            x,y,w=load(tag,j,F)
            errors.append([tag,names[j],max(abs(y-w)),max(abs(y-model(F,j,x)))])
            X,Y=[np.fft.rfft(v[4*F:5*F])*2/F for v in (x,y)]
            if j<2:
                bins=np.arange(F//2+1)
                fig,ab=pair('Амплитуда, В','Амплитуда, В')
                for a,v,title in zip(ab,(X,Y),('Вход','Выход')):
                    amp=abs(v).copy()
                    amp[[0,-1]]/=2
                    a.vlines(bins,0,amp,color=colors[j],lw=1.5)
                    a.set_title(title+' · '+names[j]+' · '+str(F)+' Гц',fontsize=10)
                save(fig,'Спектр_'+files[j]+'_'+str(F))
            for r in sorted(set(freq+list(np.where(abs(X)>max(abs(X))*.15)[0]))):
                z=Y[r]/X[r] if abs(X[r])>1e-8 else complex(np.nan,np.nan)
                peaks.append([names[j],F,r,abs(X[r]),abs(Y[r]),np.angle(1j*X[r],deg=True),np.angle(1j*Y[r],deg=True),abs(z),abs(H(F,j,r)),np.angle(z,deg=True),np.angle(H(F,j,r),deg=True)])
            print('K, фаза',[(round(a[7],5),round(a[9],2)) for a in peaks[-3:]])
        save(fig,'imp'+str(j))
    for j in range(2):
        x,y,w=load('Noise19',j,280)
        errors.append(['Noise19',names[j],max(abs(y-w)),max(abs(y-model(280,j,x)))])
        print('Шум',j,np.std(x),np.std(y),np.std(y)/np.std(x))
    table('Коэффициенты',co);table('Гармоники',peaks);table('Контроль',errors)
    print('Максимум расхождений',np.max(np.array(errors[1:])[:,2:].astype(float),axis=0))
    fig,ax=pair('Амплитуда, В','Амплитуда, В')
    for j,a in enumerate(ax):
        for k,F in enumerate(Fs):
            x,y,w=load(project[k],j,F)
            v=abs(np.fft.rfft(y[4*F:5*F]))*2/F
            a.bar(np.arange(3)+.24*(k-1),v[freq],.23,label=str(F)+' Гц',color=colors[k])
        a.set_xticks(range(3),freq);a.set_ylim(0,1.27);a.set_title(names[j],fontsize=11);a.legend(ncol=3,fontsize=8,columnspacing=.75,handlelength=1)
    save(fig,'amps')
if __name__=='__main__':run()
