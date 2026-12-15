import xml.etree.ElementTree as E, re
exec(open('tmp/verifynewG.py',encoding='utf8').read().split('root=P')[0])
def read(n):return E.parse(next(P('tmp/guiwork').glob(str(n)+'_*.xprt')))
def q(x):return chr(96)+str(x)+chr(96)
def val(x):return x.strip(chr(96))
r=read(5);p=r.find('project/page')
for o in p.findall('object'):p.remove(o)
for k,v in dict(scalex=.68,scaley=.68,width=1750,height=1400).items():p.find(k).text=q(v)
def prop(o,cat,name):return next(x for x in o.find(cat) if x.findtext('name')==q(name)).find('value')
for j in range(1,7):
 off=len(p.findall('object'));dx=(j>3)*856+(88 if j in (1,4) else 0)+32;dy=[8,256,776][(j-1)%3]
 for z,o in enumerate(read(j).findall('project/page/object')):
  name=val(o.findtext('name'));prefix=f'M{j}_'
  for k in ('name','start_bl_name','end_bl_name'):
   if o.findtext(k):o.find(k).text=q(prefix+val(o.findtext(k)))
  prop(o,'visual_props','Name').text=q(prefix+name)
  for k in ('uid','indexstr','start_bl_index','end_bl_index','parent_wire_index','start_x','end_x','start_y','end_y'):
   if o.findtext(k):
    n=int(val(o.findtext(k)))
    if n>=0:o.find(k).text=q(n+(dx if k.endswith('_x') else dy if k.endswith('_y') else off))
  for k in ('points/value','base_points/value'):
   x=o.find(k)
   if x is not None:x.text=re.sub(r'\((\d+) , (\d+)\)',lambda m:f'({int(m[1])+dx} , {int(m[2])+dy})',x.text)
  prop(o,'visual_props','Points').text=o.findtext('points/value')
  if name in ['Impulse','SinA','FIR','Delay','Scale','PlotH']:
   l=prop(o,'visual_props','LabelText');s=val(l.text)
   if name in ['Impulse','SinA']:s=f'{j}.  '+s
   if name=='Delay' and j<4:s='FIFO   66';prop(o,'custom_props','Size').text=q(66)
   if name=='Scale':
    v=1000 if j==1 else 2000;s=f'× {v}';prop(o,'custom_props','a').text=q(v)
   l.text=q(s)
  if name=='FFTH':prop(o,'custom_props','size').text=q(2000 if j==1 else 4000)
  p.append(o)
path=P('tmp/merged.xprt').resolve();r.write(path,encoding='utf-8',xml_declaration=True)
f=P('tmp/merged.prt').resolve();i=a.OpenProject(str(path));print('loaded',i);a.SaveProjectBinary(i,str(f));a.CloseProject(i)
i=a.OpenProject(str(f));a.ProjectRun(i)
for _ in range(300):
 time.sleep(.1)
 if a.GetProjectTime(i)>=1.99999:break
print('time',a.GetProjectTime(i))
for j in range(1,7):
 def arr(k):return np.fromstring(a.ReadAsString(a.FindProjectData(f'M{j}_'+k,i,0)),sep=' ')
 h=arr('FIR.PulseRespArray')
 print(j,len(h),max(abs(h-np.load('tmp/gui'+('1' if j<4 else '4')+'.npy'))))
 if j in (1,4):
  b=arr('AmpH.Y');print(len(b),max(b),max(abs(b-np.abs(np.fft.rfft(h,2*(len(b)+1)))[1:-1])))
 else:
  b=arr('AmpOut.Y');print(len(b),max(abs(b-np.load(f'tmp/guiwork/{j}.npz')['AmpOut'])),arr('Delayed.Y')[:2])
a.CloseProject(i)
