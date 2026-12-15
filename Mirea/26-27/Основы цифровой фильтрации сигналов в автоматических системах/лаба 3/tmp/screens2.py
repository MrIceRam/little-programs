import comtypes.client as c, pathlib,time
P=pathlib.Path
m=c.GetModule('C:/SimInTech64/source/exe/mmain.tlb')
a=c.CreateObject('mmain.MVTU_Server',interface=m.IMVTU_Server)
a.SetSilentMode(0)
a.WaitForAllLoading()
print('ready')
a.SetMainFormVisible(1)
ids=[]
for f in sorted(P('Вариант 19').glob('[1463]*.prt'),key=lambda f:'1463'.index(f.name[0])):
 import xml.etree.ElementTree as ET
 r=ET.parse('tmp/check'+f.stem+'.xprt');r.find('project/right').text='`1250`';r.find('project/bottom').text='`900`'
 path=P('tmp',f.stem+'.xprt').resolve();r.write(str(path),encoding='utf-8',xml_declaration=True)
 i=a.OpenProject(str(path));pr=path.with_suffix('.prt');a.SaveProjectBinary(i,str(pr));a.CloseProject(i);i=a.OpenProject(str(pr));ids.append(i);a.FormShow(i);a.FormBringToFront(i)
print(ids)
for j in range(1200):
 if P('tmp/finish2').exists():break
 time.sleep(1)
for i in ids:a.CloseProject(i)

