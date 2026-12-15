import comtypes.client as c, pathlib,time
P=pathlib.Path
m=c.GetModule('C:/SimInTech64/source/exe/mmain.tlb')
a=c.CreateObject('mmain.MVTU_Server',interface=m.IMVTU_Server)
a.SetSilentMode(1)
a.WaitForAllLoading()
print('ready')
import numpy as np
root=P('tmp/guiout');root.mkdir(exist_ok=True)
for path in sorted(P('tmp/guiwork').glob('*.xprt')):
 j=int(path.name[0]);f=root/path.with_suffix('.prt').name
 i=a.OpenProject(str(path.resolve()));a.SaveProjectBinary(i,str(f.resolve()));a.CloseProject(i)
 i=a.OpenProject(str(f.resolve()));a.ProjectRun(i)
 for _ in range(160):
  time.sleep(.1)
  if a.GetProjectTime(i)>=(1 if j in [1,4] else 2)-1e-8:break
 def arr(k):return np.fromstring(a.ReadAsString(a.FindProjectData(k,i,0)),sep=' ')
 h=arr('FIR.PulseRespArray');assert max(abs(h-np.load('tmp/gui'+('1' if j<4 else '4')+'.npy')))<1e-12
 print(j,a.GetProjectTime(i),len(h))
 if j in (1,4):
  assert max(abs(arr('AmpH.Y')-abs(np.fft.rfft(h,1000 if j==1 else 2000))[1:-1]))<1e-10
 else:
  u,v=map(int,f.stem.split('_')[2:])
  X=arr('AmpIn.Y');Y=arr('AmpOut.Y')
  print(X[[u-1,v-1]],Y[[u-1,v-1]],20*np.log10(Y[[u-1,v-1]]))
  np.savez('tmp/guiwork/'+str(j),AmpIn=X,AmpOut=Y)
 a.CloseProject(i)

