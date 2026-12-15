import comtypes.client as c, pathlib,time
P=pathlib.Path
m=c.GetModule('C:/SimInTech64/source/exe/mmain.tlb')
a=c.CreateObject('mmain.MVTU_Server',interface=m.IMVTU_Server)
a.SetSilentMode(0)
a.WaitForAllLoading()
print('ready')
a.SetMainFormVisible(1)
ids=[]
for f in [next(P('tmp').glob('1_*.prt'))]:
 i=a.OpenProject(str(f.resolve()));ids.append(i);a.FormShow(i);a.FormBringToFront(i)
print(ids)
for j in range(1200):
 if P('tmp/finish20').exists():break
 if P('tmp/go.txt').exists():
  for p0 in P('tmp/go.txt').read_text(encoding='utf-8-sig').splitlines():
   z=a.OpenProject(str(P(p0).resolve()));ids.append(z);a.FormShow(z);a.FormBringToFront(z)
  P('tmp/go.txt').unlink()
 time.sleep(1)
for i in ids:a.CloseProject(i)


