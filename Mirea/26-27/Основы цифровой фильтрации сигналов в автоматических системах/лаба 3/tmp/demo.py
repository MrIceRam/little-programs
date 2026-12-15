import comtypes.client as c, pathlib,time
P=pathlib.Path
m=c.GetModule('C:/SimInTech64/source/exe/mmain.tlb')
a=c.CreateObject('mmain.MVTU_Server',interface=m.IMVTU_Server)
a.SetSilentMode(0)
a.WaitForAllLoading()
print('ready')
import sys
a.SetMainFormVisible(1)
ids=[]
def show(j):
 p=next(P('tmp/new').glob(str(j)+'_*.xprt'));i=a.OpenProject(str(p.resolve()));ids.append(i);a.FormShow(i);a.ProjectRun(i)
 time.sleep(2)
 print(p,a.GetProjectTime(i))
show(sys.argv[1])
for _ in range(1800):
 if P('tmp/end'+sys.argv[1]).exists():break
 g=P('tmp/next'+sys.argv[1])
 if g.exists():
  j=g.read_text().strip();g.unlink();show(j)
 time.sleep(.5)
for i in ids:a.CloseProject(i)
