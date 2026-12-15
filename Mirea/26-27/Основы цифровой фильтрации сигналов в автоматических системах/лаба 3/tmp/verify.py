import comtypes.client as c, pathlib,time
P=pathlib.Path
m=c.GetModule('C:/SimInTech64/source/exe/mmain.tlb')
a=c.CreateObject('mmain.MVTU_Server',interface=m.IMVTU_Server)
a.SetSilentMode(1)
a.WaitForAllLoading()
print('ready')
import numpy as np
for f in sorted(P('tmp').glob('[1-6]_*.xprt')):
 out=P('Вариант 19',f.stem+'.prt').resolve();out.parent.mkdir(exist_ok=True)
 i=a.OpenProject(str(f.resolve())); print(f,i)
 a.SaveProjectBinary(i,str(out));a.CloseProject(i)
 i=a.OpenProject(str(out))
 a.SaveProjectXML(i,str(P('tmp','check'+f.name).resolve()))
 a.ProjectStart(i)
 def data(k):return a.FindProjectData(k+'.Y',i,0)
 def arr(k):return np.fromstring(a.ReadAsString(data(k)),sep=' ')
 imp='АЧХ' in f.name
 keys=['InputFIR','OutputFIR']+([] if imp else ['Delayed'])
 dd=[data(k) for k in keys]
 fs=1000 if 'ФНЧ' in f.name else 2000
 samples=[]
 for j in range(90 if imp else fs//4+1):
  samples.append([a.GetProjectTime(i)]+[float(a.ReadAsString(d)) for d in dd]);a.ProjectStep(i)
 a.ProjectRun(i);time.sleep(.4)
 print('time',a.GetProjectTime(i))
 results={k:arr(k) for k in (['AmpH','FreqH'] if imp else ['AmpIn','AmpOut','FreqOut','AmpA','AmpB'])}
 if imp:print('gain',results['AmpH'].max(),samples[:2])
 else:
  u,v=map(int,f.stem.split('_')[2:]);print(results['AmpOut'][[u-1,v-1]])
 np.savez('tmp/'+f.name[0],samples=samples,**results)
 a.CloseProject(i)
