from gen import *
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
plt.rcParams.update({'font.size':11,'axes.spines.top':False,'axes.spines.right':False})
colors=['#15497a','#bf4a1f']
f=np.geomspace(1,2499.99,3000)
fig,ax=plt.subplots(2,1,figsize=(8,6),layout='constrained')
for j,name in enumerate(['Bilinear19','Impulse19']):
 b,c,d,u,v=coef(j)
 q=np.exp(-2j*np.pi*f*T)
 H=(b+c*q+d*q*q)/(1-u*q-v*q*q)
 print(name,1/(1-u-v)*(b+c+d),np.roots([1,-u,-v]),f[np.argmin(abs(abs(H)-abs(H[0])/2**.5))])
 for a,z in zip(ax,[abs(H),np.unwrap(np.angle(H))*180/np.pi]):
  a.semilogx(f,z,['-','--'][j],color=colors[j],label=['Билинейное преобразование','Инвариантная ИХ'][j]);a.grid(alpha=.24);a.set_xlim(1,2500)
 x,y,w=[np.loadtxt(name+'_'+k+'.dat')[:,1] for k in 'xyw']
 t=np.arange(1001)*T
 r=np.zeros(1003)
 for i in range(1001):r[i]=b*x[i]+c*x[i-1]+d*(x[i-2] if i>=2 else 0)+u*r[i-1]+v*r[i-2]
 print(max(abs(x-np.sin(40*np.pi*t)-np.sin(800*np.pi*t))),max(abs(y-w)),max(abs(y-r[:1001])))
 assert max(abs(y-r[:1001]))<1e-10 and max(abs(y-w))<1e-10
 g,aa=plt.subplots(3,1,figsize=(8,6.6),layout='constrained')
 for i,z in enumerate([x,y]):
  aa[i].plot(t[:501]*1000,z[:501],color=colors[i],lw=1.5);aa[i].set(xlim=(0,100),ylabel=['Вход, В','Выход, В'][i],xlabel='Время, мс')
  spec=abs(np.fft.rfft(z[500:1000]))/250
  print(spec[[2,40]])
  for m in [2,40]:
   xx=m*10+12*i-6
   aa[2].vlines(xx,0,spec[m],colors[i],lw=3,label=['Вход','Выход'][i] if m==2 else None)
   aa[2].plot(xx,spec[m],'o',color=colors[i])
   aa[2].text(xx+6,spec[m]+(.06 if not i else -.015),f'{spec[m]:.4f}',color=colors[i])
 aa[2].set(xlim=(0,500),ylim=(0,1.22),xticks=[20,100,200,300,400,500],xlabel='Частота, Гц',ylabel='Амплитуда, В');aa[2].legend(loc='upper center',ncol=2)
 for a in aa:a.grid(alpha=.23)
 g.savefig(f'work/g{j}.png',dpi=200)
ax[0].legend();ax[0].set_ylabel('Модуль H');ax[1].set(ylabel='Фаза, градусы',xlabel='Частота, Гц')
fig.savefig('work/f.png',dpi=200)
for j in range(2):
 fig,a=plt.subplots(figsize=(9,3.8))
 a.axis('off');a.set(xlim=(-1,11),ylim=(-.6,4.5))
 def box(x,y,t):
  a.add_patch(Rectangle((x-.51,y-.34),1.02,.68,facecolor='#e4eff7',edgecolor=colors[0],zorder=3));a.text(x,y,t,ha='center',va='center',fontsize=14,zorder=4)
 def line(x,y,X,Y):
  a.annotate('',(X,Y),(x,y),arrowprops=dict(arrowstyle='->',color='#173856',lw=1.4,shrinkA=0,shrinkB=0))
 def dot(x,y):a.plot(x,y,'o',color='#173856',ms=4)
 for i in range(3):
  y=4-2*i
  if i:
   box(2,y+1,'z⁻¹');line(2,y+2-(.34 if j and i==1 else 0),2,y+1.34);line(2,y+.66,2,y)
  dot(2,y);box(4,y,['b₀','b₁','b₂'][i]);line(2,y,3.49,y);line(4.51,y,6 if j and i==2 else 5.49,y)
  if i<2 or not j:box(6,y,'Σ')
  if i:line(6,y+(.34 if i==1 or not j else 0),6,y+1.66)
 a.text(-.9,3.9,'x[n]',fontsize=13);line(-.1,4,1.49 if j else 2,4)
 if j:box(2,4,'Σ');a.text(2.7,4.2,'w[n]')
 line(6.51,4,10,4);a.text(9.4,4.2,'y[n]',fontsize=13)
 for i in [1,2]:
  y=4-2*i;xx=0 if j else 10
  if not j:
   box(10,y+1,'z⁻¹');line(10,y+2,10,y+1.34);line(10,y+.66,10,y)
  box(xx if j else 8,y,['','g₁','g₂'][i])
  if j:line(2,y,.51,y);line(0,y+.34,0,2.86) if i==1 else a.plot([0,-.8,-.8,-.51],[.34,.6,3.2,3.2],color=colors[0])
  else:line(10,y,8.51,y);line(7.49,y,6.51,y)
 if j:
  box(0,3.2,'Σ');a.plot([-1/1.5,-1/1.5,0],[0,3.2,3.2],color='white',alpha=0)
  line(0,3.54,1.5,3.8)
 fig.savefig(f'work/s{j}.png',dpi=180,bbox_inches='tight')

