import comtypes.client as c, pathlib,time
P=pathlib.Path
m=c.GetModule('C:/SimInTech64/source/exe/mmain.tlb')
a=c.CreateObject('mmain.MVTU_Server',interface=m.IMVTU_Server)
a.SetSilentMode(1)
a.WaitForAllLoading()
print('ready')
import numpy as np
for f in P('tmp').glob('[14]_*.xprt'):
 import xml.etree.ElementTree as E
 r=E.parse(f);o=r.find('project/page').findall('object')[3];o.find('ports')[0].find('side').text='`2`'
 r.write(str(f),encoding='utf-8',xml_declaration=True)
 i=a.OpenProject(str(f.resolve()));out=P('Вариант 19',f.stem+'.prt').resolve()
 a.SaveProjectBinary(i,str(out));a.CloseProject(i)
 i=a.OpenProject(str(out))
 a.SaveProjectXML(i,str(P('tmp','check'+f.name).resolve()))
 a.ProjectRun(i);time.sleep(1.6)
 z=np.fromstring(a.ReadAsString(a.FindProjectData('AmpH.Y',i,0)),sep=' ')
 print(out.name,a.GetProjectTime(i),max(abs(z-np.load('tmp/'+f.name[0]+'.npz')['AmpH'])))
 a.CloseProject(i)

