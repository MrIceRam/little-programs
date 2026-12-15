from pathlib import Path
import numpy as np
from scipy.signal import lfilter,welch
from scipy.optimize import brentq
import shutil
root=Path('_check');out=Path('Защита 19');out.mkdir(exist_ok=True)
A=2.524284e-6;B=.003519
p,q=sorted(np.roots([A,B,1]),reverse=True)
def coef(T,i):
 k=2/T;D=A*k*k+B*k+1;r,t=np.exp(np.array([p,q])*T)
 if i:return [0,T*(r-t)/A/(p-q),0],[1,-r-t,r*t]
 return [1/D,2/D,1/D],[1,(2-2*A*k*k)/D,(A*k*k-B*k+1)/D]
def H(f,T=0,i=0):
 s=2j*np.pi*f
 if not T:return 1/(1+A*s*s+B*s)
 b,a=coef(T,i);z=np.exp(s*T)
 return np.polyval(b,z)/np.polyval(a,z)
data={}
for j,(name,dirname) in enumerate(zip(['k2','Freq','Step','White'],['01 Основной','02 Частота 60 Гц','03 Шаг 0,5 мс','04 Белый шум'])):
 folder=root if j==0 else root/'build'/name
 T=.0005 if j==2 else .0002
 dest=out/dirname;dest.mkdir(exist_ok=True)
 for i,n in enumerate(['Bilinear19','Impulse19']):
  records=[np.loadtxt(folder/(n+'_'+k+'.dat')) for k in 'xyw']
  x,y,w=[r[:,1] for r in records];time=records[0][:,0]
  err=max(abs(y-lfilter(*coef(T,i),x)));e=max(abs(y-w))
  print(name,n,len(x),time[-1],err,e,np.std(x),np.std(y))
  assert len(x)==[1001,1001,401,10001][j] and all(np.allclose(r[:,0],np.arange(len(x))*T) for r in records)
  assert max(err,e)<1e-10
  if j!=3:assert np.max(abs(x-np.sin(40*np.pi*time)-np.sin(2*np.pi*(60 if j==1 else 400)*time)))<1e-10
  data[j,i]=time,x,y
 shutil.copyfile(folder/(name+'.prt'),dest/(name+'.prt'))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from docx import Document
from docx.shared import Cm,Pt,RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
doc=Document('Курсовая работа 2.docx');ps=doc.paragraphs
ps[17].runs[0].text='Выполнил:'
ps[11].runs[0].text='Курсовая работа. Часть 2'
ps[12].text='по дисциплине «Основы цифровой фильтрации сигналов в автоматических системах»'
for r in ps[12].runs:r.font.size=Pt(14);r.font.name='Times New Roman'
ps[27].text='Цель работы — синтезировать цифровой ФНЧ методами билинейного преобразования и инвариантной импульсной характеристики (ИИХ), сравнить его с аналоговым прототипом и проверить обе структуры фильтра в SimInTech.'
for r in ps[27].runs:r.font.name='Times New Roman';r.font.size=Pt(14)
for ix,fr,to in [(103,'8.','11.'),(105,'Таблица 2','Таблица 4'),(124,'Таблица 3','Таблица 5'),(107,'2 ·','5 ·')]:
 for r in ps[ix].runs:r.text=r.text.replace(fr,to)
anchor=ps[103]
def para(t,size=13,align=3,bold=False,head=False):
 p=anchor.insert_paragraph_before();p.alignment=align
 if head:p.style='Heading 1';p.paragraph_format.page_break_before=True
 r=p.add_run(t);r.font.size=Pt(size);r.font.name='Times New Roman';r.bold=bold;r.font.color.rgb=RGBColor(0,0,0)
 f=p.paragraph_format;f.space_before=Pt(0);f.space_after=Pt(7);f.line_spacing=1.12
 if align==3:f.first_line_indent=Cm(1.25)
def head(t):para(t,16,0,True,True)
def num(x,k=3):return f'{x:.{k}f}'.replace('.',',').replace('-','−')
def table(rows):
 tab=doc.add_table(rows=0,cols=len(rows[0]));tab.style='Table Grid';anchor._p.addprevious(tab._tbl)
 for j,row in enumerate(rows):
  for c,t in zip(tab.add_row().cells,row):
   p=c.paragraphs[0];p.alignment=1;p.paragraph_format.space_before=Pt(3);p.paragraph_format.space_after=Pt(3)
   r=p.add_run(t);r.bold=not j;r.font.name='Times New Roman';r.font.size=Pt(11)
   if not j:
    sh=OxmlElement('w:shd');sh.set(qn('w:fill'),'DFEBF4');c._tc.get_or_add_tcPr().append(sh)
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.grid':True,'grid.alpha':.22})
colors=['#135487','#bc481b','#222733'];names=['Билинейный','ИИХ','Аналоговый']
def pic(fig,n,caption):
 path=root/f'fig{n}.png';fig.savefig(path,dpi=205);plt.close(fig)
 p=anchor.insert_paragraph_before();p.alignment=1;p.paragraph_format.space_after=Pt(1);p.add_run().add_picture(str(path),width=Cm(16.2))
 para(f'Рисунок {n}. '+caption,12,1)
T=.0002;U=.0005
head('8. Сравнение с аналоговым прототипом')
para('Для сравнения используем физическую частоту f в герцах. Аналоговую характеристику вычисляем при p = j2πf. Импульсный отклик цифровой цепи делим на T, чтобы сопоставить его с hₐ(t) в с⁻¹.')
fig,ax=plt.subplots(3,1,figsize=(8,7.5),layout='constrained')
f=np.geomspace(1,2499,2000);tt=np.linspace(0,.015,500)
def ha(t):return (np.exp(p*t)-np.exp(q*t))/A/(p-q)
for i in [2,0,1]:
 h=H(f,0 if i==2 else T,i)
 for a,v in zip(ax,[20*np.log10(abs(h)),np.angle(h,deg=True)]):
  a.semilogx(f,v,['--',':','-'][i],color=colors[i],label=names[i],lw=[1.6,2,1.1][i]);a.set_xlim(1,2500)
 if i==2:ax[2].plot(tt*1000,ha(tt),color=colors[i],label=names[i])
 else:
  t=np.arange(76)*T;y=lfilter(*coef(T,i),np.eye(1,len(t))[0])/T
  ax[2].plot(t*1000,y,['+','o'][i],mfc='none',ms=4,color=colors[i],label=names[i])
ax[0].set(ylim=(-85,4),ylabel='Передача, дБ');ax[0].legend(loc='lower left')
ax[1].set(xlabel='Частота, Гц',ylabel='Фаза, °');ax[2].set(xlabel='Время, мс',ylabel='Отклик, с⁻¹',xlim=(0,15));ax[2].legend()
pic(fig,6,'АЧХ, ФЧХ и импульсные характеристики при T = 0,2 мс')
para('Для единичного импульса x[0] = 1 и x[n] = 0 при n > 0. В методе ИИХ h[n]/T совпадает с hₐ(nT). При билинейном преобразовании h[0]/T ≈ 17,32 с⁻¹, тогда как hₐ(0) = 0. Различие особенно заметно в первом отсчёте.')
para('Частота среза прототипа равна 55,854 Гц. Для билинейного метода получено 55,831 Гц, для ИИХ — 55,896 Гц. У частоты Найквиста билинейный фильтр подавляет сигнал сильнее из-за нелинейного преобразования частоты.')
head('9. Влияние шага дискретизации')
para('В проекте Step.prt увеличим шаг до 0,5 мс. Теперь частота дискретизации составляет 2000 Гц, граница Найквиста — 1000 Гц. Подставим новый шаг в формулы разделов 2 и 3. Знаки g₁ и g₂ соответствуют разделу 1.')
para('Таблица 2 — Коэффициенты при T = 0,5 мс',12,0)
rows=[['Метод','b₀ = b₂','b₁','g₁','g₂']]
for i in range(2):
 b,a=coef(U,i);rows.append([names[i]]+[num(z,8) for z in [b[0],b[1],-a[1],-a[2]]])
table(rows)
fig,ax=plt.subplots(2,2,figsize=(8,5.25),layout='constrained',sharex=True)
f=np.geomspace(1,999.99,1200)
for i in range(2):
 ax[0,i].set_title(names[i])
 for k,V in enumerate([0,T,U]):
  h=H(f,V,i)
  for a,v in zip(ax[:,i],[abs(h),np.angle(h,deg=True)]):a.semilogx(f,v,['-','--',':'][k],color=colors[k-1],lw=[1,1.6,2][k],label=['Прототип','0,2 мс','0,5 мс'][k]);a.set_xlim(1,1000)
 ax[0,i].legend(fontsize=8);ax[1,i].set_xlabel('Частота, Гц')
ax[0,0].set_ylabel('Модуль H');ax[1,0].set_ylabel('Фаза, °')
pic(fig,7,'Сравнение на общей полосе до 1000 Гц')
for i in range(2):
 b,a=coef(U,i);poles=sorted(np.roots(a),reverse=True);fc=brentq(lambda f:abs(H(f,U,i))-abs(H(0,U,i))/np.sqrt(2),0,999)
 para(f'{names[i]}{[" метод",""][i]}. Полюса {num(poles[0],6)} и {num(poles[1],6)} лежат внутри единичной окружности. Частота среза равна {num(fc)} Гц. На 400 Гц модуль передачи меняется с {num(abs(H(400,T,i)),5)} до {num(abs(H(400,U,i)),5)}.')
para('Нули сохраняются. При большем шаге билинейное преобразование сильнее растягивает шкалу аналоговых частот. В методе ИИХ спектральные копии сближаются, и их наложение усиливается. Вблизи среза различия малы, а на высоких частотах становятся заметны.')
head('10. Проверка на гармониках и белом шуме')
para('В k2.prt заданы частоты 20 и 400 Гц, в Freq.prt — 20 и 60 Гц. Для каждой частоты берём 500 отсчётов с n = 500 до n = 999. Входные синусоиды имеют амплитуду 1 В и начальную фазу 0°. По комплексным коэффициентам ДПФ находим K = |Y[k]/X[k]| и Δφ = arg(Y[k]/X[k]).')
para('Таблица 3 — Передача и сдвиг фаз при T = 0,2 мс',12,0)
rows=[['f, Гц','K бил.','Δφ бил., °','K ИИХ','Δφ ИИХ, °']]
for f in [20,60,400]:
 row=[str(f)]
 for i in [0,1]:
  _,x,y=data[int(f==60),i];k=f//10;v=np.fft.rfft(y[500:1000])[k]/np.fft.rfft(x[500:1000])[k]
  assert abs(v-H(f,T,i))<1e-10
  row.extend([num(abs(v),5),num(np.angle(v,deg=True),2)])
 rows.append(row)
table(rows)
para('На 60 Гц сигнал уже выше частоты среза. Амплитуда падает ниже 0,707 В, а отставание фазы растёт. Измеренные отношения амплитуд и сдвиги фаз совпадают с расчётом по H(z) в пределах округления.',12)
fig,ax=plt.subplots(2,2,figsize=(8,4.7),layout='constrained')
std=[]
for i in [0,1]:
 t,x,y=data[3,i];std.append((np.std(x),np.std(y)));ax[0,i].set_title(names[i])
 for k,v in enumerate([x,y]):
  ax[0,i].plot(t[:501]*1000,v[:501],color=colors[k],lw=[.7,1.4][k],label=['Вход','Выход'][k])
  f,S=welch(v,5000,nperseg=512);ax[1,i].plot(f,10*np.log10(S),color=colors[k],lw=1)
 ax[0,i].set(xlim=(0,100),xlabel='Время, мс');ax[0,i].legend(fontsize=8,ncol=2)
 ax[1,i].set(xlim=(0,2500),xlabel='Частота, Гц',ylim=(-140,-20))
ax[0,0].set_ylabel('Напряжение, В');ax[1,0].set_ylabel('СПМ, дБ от 1 В²/Гц')
pic(fig,8,'Белый шум и оценка спектральной плотности мощности (СПМ)')
para(f'В White.prt два генератора нормального шума с нулевым средним и σ = 1 В дают разные реализации. За 2 с получен 10 001 отсчёт на канал. Стандартное отклонение снизилось с {num(std[0][0])} до {num(std[0][1])} В для билинейного метода и с {num(std[1][0])} до {num(std[1][1])} В для ИИХ. СПМ оценена методом Уэлча с окном Ханна длиной 512 и перекрытием 50 %. Спектр входа близок к равномерному, на выходе преобладают низкие частоты.',12)
doc.save(out/'Курсовая работа 2.docx')

