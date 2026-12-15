import comtypes.client as c, pathlib,time
P=pathlib.Path
m=c.GetModule('C:/SimInTech64/source/exe/mmain.tlb')
a=c.CreateObject('mmain.MVTU_Server',interface=m.IMVTU_Server)
a.SetSilentMode(1)
a.WaitForAllLoading()
print('ready')
import numpy as np
for f in sorted(P('tmp').glob('[12]_*.xprt')):
 i=a.OpenProject(str(f.resolve())); print(f,i)
 a.ProjectStart(i)
 print('start',a.GetProjectTime(i))
 keys=['InputFIR','OutputFIR']+(['Delayed'] if f.name[0]=='2' else [])
 dd=[a.FindProjectData(k+'.Y',i,0) for k in keys]
 for j in range(75):
  a.ProjectStep(i)
  if j<4 or j in (31,32,33,34,35,65,66,67):print(j,a.GetProjectTime(i),*[a.ReadAsString(d) for d in dd])
 a.ProjectRun(i);time.sleep(.4)
 for key in ['FreqH','FreqIn','FreqOut']:
  r=a.ReadAsString(a.FindProjectData(key+'.Y',i,0))
  if r:
   z=np.fromstring(r,sep=' ');print(key,z[:3],z[9],z[19],z[159],z.max())
 a.CloseProject(i)
