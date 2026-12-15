import comtypes.client as c, pathlib,time
P=pathlib.Path
m=c.GetModule('C:/SimInTech64/source/exe/mmain.tlb')
a=c.CreateObject('mmain.MVTU_Server',interface=m.IMVTU_Server)
a.SetSilentMode(1)
a.WaitForAllLoading()
print('ready')
import numpy as np
for out in sorted(P('Вариант 19').glob('*.prt')):
 i=a.OpenProject(str(out.resolve()))
 a.ProjectRun(i)
 fs=1000 if 'ФНЧ' in out.name else 2000
 imp='АЧХ' in out.name
 for _ in range(100):
  time.sleep(.1)
  if a.GetProjectTime(i)>=(1 if imp else 2)-1e-8:break
 print(out,a.GetProjectTime(i))
 def arr(k):return np.fromstring(a.ReadAsString(a.FindProjectData(k+'.Y',i,0)),sep=' ')
 path='tmp/'+out.name[0]+'.npz';samples=np.load(path)['samples']
 results={k:arr(k) for k in (['AmpH','FreqH'] if imp else ['AmpIn','AmpOut','FreqOut','AmpA','AmpB'])}
 if not imp:
  u,v=map(int,out.stem.split('_')[2:]);print(results['AmpOut'][[u-1,v-1]])
 np.savez(path,samples=samples,**results)
 a.CloseProject(i)

