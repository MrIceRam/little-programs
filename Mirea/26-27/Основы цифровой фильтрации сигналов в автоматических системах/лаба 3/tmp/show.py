import comtypes.client as c, pathlib,time
P=pathlib.Path
m=c.GetModule('C:/SimInTech64/source/exe/mmain.tlb')
a=c.CreateObject('mmain.MVTU_Server',interface=m.IMVTU_Server)
a.SetSilentMode(1)
a.WaitForAllLoading()
print('ready')
ids=[]
for f in sorted(P('Вариант 19').glob('[13]*.prt')):
 i=a.OpenProject(str(f.resolve()));ids.append(i);a.FormShow(i)
for j in range(150):
 if P('tmp/done').exists():break
 time.sleep(1)
for i in ids:a.CloseProject(i)
