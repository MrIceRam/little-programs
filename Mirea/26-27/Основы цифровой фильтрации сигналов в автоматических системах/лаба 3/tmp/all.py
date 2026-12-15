import comtypes.client as c, pathlib,time
P=pathlib.Path
m=c.GetModule('C:/SimInTech64/source/exe/mmain.tlb')
a=c.CreateObject('mmain.MVTU_Server',interface=m.IMVTU_Server)
a.SetSilentMode(0)
a.WaitForAllLoading()
print('ready')
import xml.etree.ElementTree as E
a.SetMainFormVisible(1);ids=[]
for j in [2,3,5,6]:
 path=next(P('tmp/new').glob(str(j)+'_*.xprt'));r=E.parse(path)
 for o in r.iter('object'):
  if o.findtext('name').strip('`') in ['Compare','PlotIn','PlotOut']+(['PlotA','PlotB','TimeA','TimeB'] if j==3 else []):
   o.find('enginedata/plot/visible').text='`1`'
 z=P('tmp/all'+str(j)+'.xprt').resolve();r.write(str(z),encoding='utf-8',xml_declaration=True)
 i=a.OpenProject(str(z));ids.append(i);a.FormShow(i);a.ProjectRun(i)
 for _ in range(150):
  if a.GetProjectTime(i)>1.999999:break
  time.sleep(.1)
 print(j,a.GetProjectTime(i))
for _ in range(1600):
 if P('tmp/endAll').exists():break
 time.sleep(.6)
for i in ids:a.CloseProject(i)

