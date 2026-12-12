import xml.etree.ElementTree as E, numpy as np,os
from copy import deepcopy as cp
blocks=E.parse('blocks.xprt').findall('project/page/object')
demo=E.parse('demo.xprt').findall('project/page/object')
def put(a,k,v):
 d=a.find(k)
 if d is None:d=E.SubElement(a,k)
 d.text=f'`{v}`'
def props(obj,kind,**kw):
 for d in obj.findall(kind+'/data'):
  k=d.findtext('name').strip('`')
  if k in kw: put(d,'value',kw[k])
def pts(a):return '['+','.join(f'({x} , {y})' for x,y in a)+']'
def mat(m):return '['+';'.join('['+', '.join('%.15g'%x for x in row)+']' for row in np.atleast_2d(m))+']'
def state(A,B,C):
 return dict(xc=len(A),A=mat(np.array(A).T),B=mat(B),C=mat(np.array(C)[:,None]),y0=str([0]*len(A)))
def model(i):
 global page,objs
 root=E.parse('blank.xprt')
 p=root.find('project');page=p.find('page');objs=[]
 for k,v in dict(left=20,top=150,right=1140,bottom=880,visible=1,showmsgs=0).items():put(p,k,v)
 for k,v in dict(x=0,y=0,width=1120,height=730,scalex=1.5,scaley=1.5,grid=0).items():put(page,k,v)
 props(p.find('layers/layer'),'parameters',endtime=16 if i==1 else 10,hmin=0.00001,hmax=0.001,intmet=3)
 if i==1:
  den=[1,3,2,1];num=[2,1,1/3];r,z,_=np.roots(den[::-1])[::-1];r=r.real;a=z.real;b=abs(z.imag)
  k=np.polyval(num[::-1],r)/(3*r*r+4*r+3);l=1/3-k;m=(1-2/3-r*k-a*l)/b
  print(r,a,b,k,l,m)
  alt=state([[r,0,0],[0,a,-b],[0,b,a]],[1,1,0],[k,l,m])
 else:den=[275,565,476,235,73,13,1];num=[700,920,463,105,9,0]
 n=len(num);A=np.vstack((np.eye(n)[1:],-np.array(den[:-1])));B=np.eye(n)[-1]
 fro=state(A,B,num)
 if i==2:alt=state(A.T,num,B)
 def add(j,name,label,x,y,w,h,**kw):
  a=cp(blocks[j]);page.append(a);objs.append(name)
  ps=pts([(x,y),(x+w//2,y),(x,y-h//2),(x,y+h//2+6)])
  for key,val in dict(name=name,width=w,height=h,uid=len(objs),indexstr=len(objs)).items():put(a,key,val)
  put(a,'points/value',ps)
  props(a,'visual_props',Name=name,LabelText=label,Width=w,Height=h,Points=ps,UID=len(objs),BlockIndex=len(objs)-1)
  props(a,'custom_props',**kw)
  if j==3:
   ports=a.find('ports')
   for ii in [2,3]:
    d=cp(ports[0]);put(d,'name','inport_'+str(ii));ports.append(d)
  for ii,d in enumerate(a.findall('ports/port')):
   if j==3:put(d,'y',(ii-1)/3)
   put(d,'x_glob',x+int(float(d.findtext('x').strip('`'))*w));put(d,'y_glob',y+((ii-1)*24 if j==3 else 0))
 add(0,'Step','Ступенька',64,184,48,48,t='[0]')
 add(2,'Transfer','Передаточная функция',320,64,352,44 if i==2 else 64,a=mat([3,9,6,3] if i==1 else den),b=mat([6,3,1] if i==1 else num[:-1]))
 add(1,'Frob','Форма Фробениуса' if i==1 else 'Форма Коши – Фробениуса',320,184,112,56,**fro)
 add(1,'Other','Форма Жордана' if i==1 else 'Форма Люинбергера',320,304,112,56,**alt)
 add(3,'Scope','Отклики',616,184,96,72,InPortCount=3)
 def wire(s,e,sp,ep,ps):
  a=cp(demo[3 if s>=0 else 12]);page.append(a);name='Line'+str(len(objs));objs.append(name)
  for key,val in dict(name=name,point_count=len(ps)-2,start_bl_index=s,end_bl_index=e,start_port_index=sp,end_port_index=ep,start_x=ps[0][0],start_y=ps[0][1],end_x=ps[-1][0],end_y=ps[-1][1],end_bl_name=objs[e]).items():put(a,key,val)
  if s>=0:put(a,'start_bl_name',objs[s])
  else:put(a,'parent_wire_index',5);put(a,'parent_wire_name','Line5')
  put(a,'points/value',pts(ps[1:-1]));put(a,'base_points/value',pts(ps));props(a,'visual_props',Name=name,Points=pts(ps[1:-1]))
 wire(0,2,0,0,[(88,184),(120,184),(264,184)])
 wire(-1,1,-1,0,[(120,184),(120,64),(144,64)])
 wire(-1,3,-1,0,[(120,184),(120,304),(264,304)])
 wire(1,4,1,0,[(496,64),(528,64),(528,160),(568,160)])
 wire(2,4,1,1,[(376,184),(568,184)])
 wire(3,4,1,2,[(376,304),(528,304),(528,208),(568,208)])
 E.indent(root,space=' ')
 root.write(f'm{i}.xprt',encoding='utf-8',xml_declaration=True)
 path=os.getcwd()
 open(f's{i}.txt','w',encoding='cp1251').write(f'savescreenshot("{path}\\scheme{i}.png",2);\ngid=getgraphicidbyengine(getengineofblock(Scope));\nsetgraphicname(gid,0,"W(s)");setgraphicname(gid,1,"Фробениус");setgraphicname(gid,2,"{['','Жордан','Люинбергер'][i]}");setgraphiclinewidth(gid,0,6);setgraphiclinewidth(gid,1,4);setgraphiclinewidth(gid,2,2);redrawgraphic(gid);savegraphicscreenshot(gid,2,"{path}\\plot{i}.png");')
for i in [1,2]:model(i)





