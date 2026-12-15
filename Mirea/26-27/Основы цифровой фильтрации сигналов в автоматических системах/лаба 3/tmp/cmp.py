import re,xml.etree.ElementTree as E
from copy import deepcopy as cp
from pathlib import Path as P
r=E.parse('tmp/merged.xprt');p=r.find('project/page');obs=p.findall('object')
q=lambda s:chr(96)+str(s)+chr(96)
def put(o,**kw):
 for k,v in kw.items():o.find(k).text=q(v)
def prop(o,name):return next(x for x in o.find('visual_props') if x.findtext('name')==q(name))
def move(o,dx,dy):
 for k in ('points/value','base_points/value'):
  x=o.find(k)
  if x is not None:x.text=re.sub(r'\((\d+) , (\d+)\)',lambda m:f'({int(m[1])+dx} , {int(m[2])+dy})',x.text)
 for k in ('start_x','end_x','start_y','end_y'):
  if o.findtext(k):put(o,**{k:int(o.findtext(k).strip(chr(96)))+(dx if k.endswith('x') else dy)})
 prop(o,'Points').find('value').text=o.findtext('points/value')
for i,o in enumerate(obs):
 if i in range(84,96):move(o,-856,240)
 elif i>=12:move(o,0,240)
put(p,height=1700,scalex=.72,scaley=.72)
def add(o,name):
 put(o,name=name);put(prop(o,'Name'),value=name);p.append(o);obs.append(o)
 if o.findtext('uid'):put(o,uid=len(obs),indexstr=len(obs))
 return len(obs)-1
for freq in [False,True]:
 o=cp(obs[5 if freq else 2]);move(o,400 if freq else 88,112 if freq else 176)
 title='АЧХ' if freq else 'Импульсные характеристики'
 put(prop(o,'LabelText'),value='Сравнение АЧХ' if freq else 'Сравнение h(t)')
 put(o.find('custom_props')[0],value=2)
 a=o.find('ports');a.extend([cp(x) for x in a])
 if freq:
  for i,v in enumerate(a):put(v,name=['X1','Y1','X2','Y2'][i],y=(i-1.5)/4)
 else:
  for i,v in enumerate(a):put(v,name='inport_'+str(i+1),y=(-.25,.25)[i])
 t=o.find('enginedata/plot');put(o.find('enginedata'),name=title+' — ФНЧ и ПФ')
 put(t,title=title,legend=1,left=70,top=140,right=940,bottom=565)
 put(t.find('bottomaxis'),auto=0,max=500 if freq else .075)
 if freq:put(t.find('leftaxis'),auto=0,min=-110,max=5)
 s=t.find('series');s.append(cp(s[0]))
 for n,v in enumerate(s):put(v,title=['ФНЧ','ПФ'][n],titlenotdefault=1,color=[255,16711680][n],serclass=0,axisindex=-1)
 add(o,'JointFreq' if freq else 'JointImpulse')
def points(v):return '['+','.join('(%s , %s)'%i for i in v)+']'
def branch(i,start,mid,end,port,target):
 old=obs[i];w=cp(obs[8]);put(w,parent_wire_index=i,parent_wire_name=old.findtext('name').strip(chr(96)),start_x=start[0],start_y=start[1],end_x=end[0],end_y=end[1],end_port_index=port,end_bl_index=target,end_bl_name=obs[target].findtext('name').strip(chr(96)),point_count=len(mid))
 put(w.find('points'),value=points(mid));put(prop(w,'Points'),value=points(mid));put(w.find('base_points'),value=points([start]+mid+[end]))
 add(w,'Link'+str(i))
for j in range(2):
 z=84*j;y=240*j
 branch(z+7,(392,168+y),[(392,240+j*16)],(504,240+j*16),j,168)
 for k in range(2):
  i=z+10+k;w=obs[i];h=160+y+16*k;x=600+24*(1-k if j else k);v=268+16*j+8*k
  put(w,point_count=1);put(w.find('points'),value=points([(x,h)]));put(prop(w,'Points'),value=points([(x,h)]));put(w.find('base_points'),value=points([(584,h),(x,h),(652,h)]))
  branch(i,(x,h),[(x,v)],(1052,v),2*j+k,169)
print(len(obs),obs[168].findtext('name'))
r.write('tmp/cmp.xprt',encoding='utf-8',xml_declaration=True)
exec(open('tmp/viewmerge.py',encoding='utf8').read().split('ids=[]')[0])
i=a.OpenProject(str(P('tmp/cmp.xprt').resolve()))
a.SaveProjectXML(i,str(P('tmp/backcmp.xprt').resolve()));a.SaveProjectBinary(i,str(P('tmp/cmp.prt').resolve()));a.CloseProject(i)
i=a.OpenProject(str(P('tmp/cmp.prt').resolve()));a.FormShow(i);a.FormBringToFront(i);a.ProjectRun(i)
for j in range(600):
 if j==16:print(a.GetProjectTime(i))
 if P('tmp/doneCMP2').exists():break
 time.sleep(1)
a.CloseProject(i)
