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
 i=a.OpenProject(str(f.resolve()));ids.append(i);a.FormShow(i);a.FormBringToFront(i)
print(ids)
for j in range(1200):
 if P('tmp/finishpics').exists():break
 time.sleep(1)
for i in ids:a.CloseProject(i)

