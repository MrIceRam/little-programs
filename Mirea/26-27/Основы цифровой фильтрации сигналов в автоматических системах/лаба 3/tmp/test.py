import comtypes.client as c, pathlib,time
P=pathlib.Path
m=c.GetModule('C:/SimInTech64/source/exe/mmain.tlb')
a=c.CreateObject('mmain.MVTU_Server',interface=m.IMVTU_Server)
a.SetSilentMode(1)
a.WaitForAllLoading()
print('ready')
for f in sorted(P('tmp').glob('[1-6]_*.xprt')):
 i=a.OpenProject(str(f.resolve())); print(f,i)
 if not i:break
 a.SaveProjectXML(i,str(P('tmp','check'+f.name).resolve()))
 a.ProjectRun(i);time.sleep(.45)
 print('time',a.GetProjectTime(i),a.GetProjectStateFlag(i))
 for key in ['OutputFIR.Y','FIR.PulseRespArray','AmpOut.Y','Delayed.Y','AmpH.Y']:
  try:
   d=a.FindProjectData(key,i,0);print(key,a.GetArrayCount(d),str(a.ReadAsString(d))[:60])
  except Exception as e: print(str(e)[:90])
 a.CloseProject(i)
 if f.name[0]=='2':break
