import xml.etree.ElementTree as E
def read(n):return E.parse('tmp/'+n+'.xprt').getroot().find('project')
b=read('base')
def objs(p):return [o for o in p.find('page') if o.find('class_name')!=None]
O=objs(b); F=objs(read('fft'))
def short(o): print(' '.join(t.tag+str(t.text)[:70] for t in o if not len(t)),[t.tag for t in o if len(t)])
def props(o,k='custom_props'):return {v.findtext('name').strip("`"):v.findtext('value') for v in o.find(k) if v.findtext('name')}
import numpy as np, scipy.signal as sg,copy,pathlib
ex=objs(read('ex'))
fifo=next(o for o in ex if 'FIFO' in o.findtext('class_name'))
dual=next(o for o in ex if 'Временной' in o.findtext('class_name'))
def put(o,k,v):
 t=o.find(k)
 if t is not None:t.text='`'+str(v)+'`' if v!='' else None
def prop(o,k,v,sec='custom_props',expr=''):
 for t in o.find(sec):
  if t.findtext('name')=='`'+k+'`':
   put(t,'value/index' if len(t.find('value')) else 'value',v);put(t,'textvalue',expr);return
 raise KeyError(k)
def vis(o,k,v):prop(o,k,v,'visual_props')
def pts(ps):return '['+','.join('(%s , %s)'%p for p in ps)+']'
def block(src,name,x,y,label,**params):
 o=copy.deepcopy(src);idx=len(items);items.append(o)
 for k,v in [('name',name),('indexstr',idx+1),('uid',idx+1)]:put(o,k,v)
 w=int(o.findtext('width').strip('`'))//2;h=int(o.findtext('height').strip('`'))//2
 if src==fifo:w=h=16;put(o,'width',32);put(o,'height',32);vis(o,'Width',32);vis(o,'Height',32)
 points=pts([(x,y),(x+w,y),(x,y-h),(x,y+h+4)])
 put(o,'points/value',points)
 for k,v in dict(Name=name,Points=points,UID=idx+1,BlockIndex=idx+1,LabelText=label).items():vis(o,k,v)
 for j,p in enumerate(o.find('ports')):
  X=x+round(2*w*float(p.findtext('x').strip('`')));Y=y+round(2*h*float(p.findtext('y').strip('`')))
  ports[name,j]=(X,Y);put(p,'x_glob',X);put(p,'y_glob',Y)
 for k,v in params.items():prop(o,k,v)
 ids[name]=idx
 return o
def wire(name,s,i,t,j,*mid):
 branch=s in wires
 o=copy.deepcopy(O[9 if branch else 5]);idx=len(items);items.append(o)
 a=wires[s][i] if branch else ports[s,i];z=ports[t,j];wires[name]=mid
 for k,v in dict(name=name,start_bl_index=-1 if branch else ids[s],start_bl_name=s,start_port_index=-1 if branch else i,end_bl_index=ids[t],end_bl_name=t,end_port_index=j,start_x=a[0],start_y=a[1],end_x=z[0],end_y=z[1],parent_wire_index=ids[s] if branch else -1,parent_wire_name=s,parentwirenode=i if branch else -1,point_count=len(mid)).items():put(o,k,v)
 ids[name]=idx;vis(o,'Name',name);vis(o,'Points',pts(mid));put(o,'points/value',pts(mid));put(o,'base_points/value',pts([a,*mid,z]))
gainblock=next(o for o in read('gain').iter('object') if 'Усил' in str(o.findtext('class_name')))
vis(gainblock,'Mirror',0)
for j,p0 in enumerate(gainblock.find('ports')):put(p0,'side',1-j);put(p0,'x',.5-j)
O[2].remove(O[2].find('ports'));O[2].append(copy.deepcopy(F[28].find('ports')))
put(O[2],'height',32);vis(O[2],'Height',32)
def spec(key,x,y,label):
 block(O[3],'FFT'+key,x,y,'',size=fs,tau=dt)
 block(O[2],'Plot'+key,x+112,y,label)
def connect(key,x,y):
 wire('Freq'+key,'FFT'+key,1,'Plot'+key,0)
 wire('Amp'+key,'FFT'+key,2,'Plot'+key,1)
def filterblock(x,y):
 o=block(O[4],'FIR',x,y,kind+'   N = '+str(N),Order=N,PulseRespRepresentation=1,PulseRespArray='['+','.join('%.16g'%v for v in h)+']',SamplingPeriod=dt)
 put(o,'invisibleprops','PulseRespFilename');vis(o,'InvisibleProps','PulseRespFilename')
for fs,kind,edges,gain,As,pairs in [(1000,'ФНЧ',[0,25,75,500],[1,0],80,[(10,20),(10,160)]),(2000,'ПФ',[0,75,150,250,325,1000],[0,1,0],60,[(175,225),(175,400)])]:
 dt=1/fs;dp=(10**(.5/20)-1)/(10**(.5/20)+1);ds=10**(-As/20)
 for N in range(50,201,2):
  h=sg.remez(N+1,edges,gain,weight=[1 if g else dp/ds for g in gain],fs=fs,grid_density=64)
  f,H=sg.freqz(h,worN=100001,fs=fs,include_nyquist=True)
  if all(max(abs(abs(H[(f>=l)&(f<=r)])-g)) < (.98*dp if g else .98*ds) for l,r,g in zip(edges[::2],edges[1::2],gain)):break
 print(kind,N,h[0]);np.save('tmp/h'+str(fs),h)
 for case,(u,v) in enumerate([(0,0)]+pairs):
  p=copy.deepcopy(b);page=p.find('page');items=[];ids={};ports={};wires={}
  for o in objs(p):page.remove(o)
  for k,val in dict(hmin=dt,hmax=dt,endtime=2 if case else 1,precise_src_step=0).items():prop(p.find('layers')[0],k,val,'parameters')
  for k,val in dict(x=0,y=0,scalex=1.25 if case else 1.55,scaley=1.25 if case else 1.65,grid=0,name='Lab3').items():put(page,k,val)
  for k,val in dict(left=35,top=120,right=1125,bottom=880,showmsgs=0,visible=1).items():put(p,k,val)
  if not case:
   block(O[0],'Impulse',64,160,'Импульс',t='['+str(dt)+']')
   filterblock(208,160);block(O[1],'Response',320,64,'h[n]');block(gainblock,'Scale',352,160,'× '+str(fs//2),a=str(fs//2));spec('H',448,160,'АЧХ')
   wire('InputFIR','Impulse',0,'FIR',0);wire('OutputFIR','FIR',1,'Scale',1,(272,160));wire('TimeH','OutputFIR',0,'Response',0,(272,64));wire('Scaled','Scale',0,'FFTH',0);connect('H',448,160)
  else:
   for key,y,q,sy,ty in [('A',144,u,64,144),('B',336,v,424,336)]:
    o=block(F[0],'Sin'+key,48,y,str(q)+' Гц');prop(o,'w','['+str(2*np.pi*q)+']',expr='2*pi*'+str(q))
    block(O[1],'Time'+key,240,ty,'Сигнал '+('1' if key=='A' else '2'));spec(key,168,sy,'Спектр '+('1' if key=='A' else '2'))
   block(F[8],'Adder',184,240,'Сумма');filterblock(448,240)
   block(fifo,'Delay',448,144,'FIFO   '+str(N//2),Size=N//2)
   block(dual,'Compare',720,232,'Вход с задержкой и выход')
   spec('In',352,344,'Спектр суммы');spec('Out',600,344,'Спектр выхода')
   for k,y,sy,j in [('A',144,64,1),('B',336,424,2)]:
    wire('Source'+k,'Sin'+k,0,'Adder',j,(104,y),(104,240+(-8 if j==1 else 8)))
    wire('View'+k,'Source'+k,0,'Time'+k,0,(144,y));wire('Sample'+k,'View'+k,0,'FFT'+k,0,(144,sy));connect(k,168,sy)
   wire('InputFIR','Adder',0,'FIR',0,(288,240))
   wire('Ref','InputFIR',0,'Delay',0,(288,144));wire('SumSpec','InputFIR',0,'FFTIn',0,(288,344))
   wire('Delayed','Delay',1,'Compare',0,(624,144),(624,224))
   wire('OutputFIR','FIR',1,'Compare',1,(544,240))
   wire('OutSpec','OutputFIR',0,'FFTOut',0,(544,344))
   connect('In',352,344);connect('Out',600,344)
  page.extend(items);root=E.Element('Header');root.append(p)
  name=str((fs//1000-1)*3+case+1)+'_'+kind+'_'+(f'{u}_{v}' if case else 'АЧХ')
  E.ElementTree(root).write('tmp/'+name+'.xprt',encoding='utf-8',xml_declaration=True)

