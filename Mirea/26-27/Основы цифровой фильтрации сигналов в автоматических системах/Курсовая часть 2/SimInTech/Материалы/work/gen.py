from pathlib import Path
import math,numpy as np,sys
root=Path.cwd()
T=.0002
A=.001431*.001764
B=.003519
p=np.roots([A,B,1])
def coef(j):
 if j:
  r=np.exp(p*T)
  return [0,T*(r[0]-r[1])/(A*(p[0]-p[1])),0,sum(r),-np.prod(r)]
 k=2/T; d=A*k*k+B*k+1
 return [1/d,2/d,1/d,(2*A*k*k-2)/d,-(A*k*k-B*k+1)/d]
def generate(j,phase):
 b,c,d,u,v=coef(j)
 names=['Bilinear19','Impulse19']
 blocks=[]
 def add(n,x,y,**kw):
  blocks.append((n,x,y,kw))
 for i,f in enumerate([20,400]):add('Синусоида',-400,-168+i*80,w=f'[{2*math.pi*f}]')
 add('Сумматор',-312,-128)
 D='Задержка на шаг интегрирования';S='Сумматор';G='Усилитель'
 add(D,-208,-64);add(D,-104,0)
 for i,k in enumerate([b,c,d,u,v]):add(G,48,-192+i*64,a=k,formula_visible=0)
 add(S,328,-64)
 add(D,-208,64);add(D,-104,128)
 add(S,-184,264)
 add(D,-48,328);add(D,80,392)
 for i,k in enumerate([b,c,d]):add(G,200,232+i*80,a=k,formula_visible=0)
 add(S,352,312)
 add(G,200,464,a=u,formula_visible=0);add(G,200,536,a=v,formula_visible=0)
 for i in range(3):add('Временной график',472,[-264,-112,280][i])
 for i in range(3):add('В файл',472,[-200,-24,360][i],filename=names[j]+['_x','_y','_w'][i]+'.dat',step='[0.0002]')
 for x,y in [(144,-160),(224,-112),(144,32),(304,504),(272,272)]:add(S,x,y)
 a=['var pid,ll,ii,ww,'+','.join('bb'+str(i) for i in range(len(blocks)))+':integer;','pid=getcurrentprojectid;','ll=createstringlist;']
 def log(e):a.append(f'addstringlist(ll,datatostr({e}),0);')
 for i,(n,x,y,kw) in enumerate(blocks):
  z=f'bb{i}'
  if not phase:
   a.append(f'{z}=createblock(pid,"{n}");')
   for k,val in kw.items():log(f'setpropasstring({z},"{k}","{val}")')
   for l,(dx,dy) in enumerate([(0,0),(24 if i in (22,23,24) else 16,0),(0,-16),(0,20)]):
    a.append(f'setobjpoint({z},{l+1},({x+dx},{y+dy-160}));')
  else:
   a.append(f'{z}=getobj({i+1+sum(t[0]==G for t in blocks[:i])});')
   log(f'getobjclassname({z})');log(f'getblockportcount({z})');log(f'getportpoint(getblockportid({z},0))')
 if phase:
  a.append(f'savestringlisttofile(ll,"{root}\\work\\ports.txt");')
  def wire(i,k,l=1):
   x,y=blocks[i][1:3]; x+=16
   X,Y=blocks[k][1:3]; X-=24 if k in (22,23,24) else 16
   if blocks[k][0]==S:Y+=8 if l==2 else -8
   mid=(x+X)//16*8
   mid={3:-256,4:-152,14:-112,15:16,5:-232,6:-16,7:0,8:-40,9:-16,16:-136,17:0,18:152,20:-16,21:128,13:-272,22:-280,25:-280,23:392,26:392,24:408,27:408}.get(k,mid)
   pts=[] if y==Y else [(mid,y),(mid,Y)]
   if k in [22,25]:pts=[(-280,y),(-280,-264),(400,-264),(400,Y)]
   if k==11:pts=[(368,y),(368,176),(-256,176),(-256,Y)]
   if k==13 and i==31:pts=[(376,y),(376,592),(-240,592),(-240,Y)]
   if k==6:pts=[(-168,y),(-168,-128)]
   if k==7:pts=[(-64,y),(-64,-64)]
   if k==8:pts=[(-40,y),(-40,0)]
   if k==17:pts=[(0,y),(0,Y)]
   if k==20:pts=[(0,y),(0,Y)]
   if k==16:pts=[(-136,y),(-136,Y)]
   if k==5:pts=[(-256,y),(-256,Y)]
   if k==29 and i==7:pts=[(120,y),(120,Y)]
   if k==10 and i==30:pts=[(272,y),(272,Y)]
   if k==19 and i==18:pts=[(312,y),(312,Y)]
   a.append(f'ww=createwire(pid,0,0,0,getblockportid(bb{i},{int(blocks[i][0]==D)}),getblockportid(bb{k},{l}),{len(pts)});')
   for idx,(px,py) in enumerate(pts):a.append(f'setobjpoint(ww,{idx+1},({px},{py-160}));')
   log('ww')
  wire(0,2);wire(1,2,2)
  for i,k in [(2,3),(3,4),(10,11),(11,12),(13,14),(14,15)]:wire(i,k,0)
  for i,k in enumerate([2,3,4,11,12]):
   wire(k,5+i)
  for h,k,m in [(5,6,28),(28,7,29),(8,9,30),(29,30,10),(20,21,31),(2,31,13),(16,17,32),(32,18,19)]:
   wire(h,m);wire(k,m,2)
  for i,k in enumerate([13,14,15]):
   wire(k,16+i)
  for i in range(2):wire(14+i,20+i)
  for i,k in enumerate([2,10,19]):wire(k,22+i,0);wire(k,25+i,0)

 a.append(f'savestringlisttofile(ll,"{root}\\work\\info{j}{phase}.txt");')
 out=root/(names[j]+'.prt') if phase else root/f'work/stage{j}.prt'
 a.append(f'saveproject(pid,"{out}");')
 Path(f'work/b{j}{phase}.txt').write_text('\n'.join(a),encoding='cp1251')
if __name__=='__main__':
 for j in range(2):
  print(p,coef(j))
  for phase in range(2):generate(j,phase)


