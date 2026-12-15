import comtypes.client as c, pathlib,time
P=pathlib.Path
m=c.GetModule('C:/SimInTech64/source/exe/mmain.tlb')
a=c.CreateObject('mmain.MVTU_Server',interface=m.IMVTU_Server)
a.SetSilentMode(1)
a.WaitForAllLoading()
print('ready')
import shutil
f=P('tmp/MoveTest.prt').resolve();shutil.copyfile(next(P('Вариант 19').glob('3*.prt')),f)
i=a.OpenProject(str(f))
b=a.GetPageBlockId(i,9);print(a.GetBlockCalcTemplate(b))
if 'FirFilter' in str(a.GetBlockCalcTemplate(b)):
 print(a.SetBlockPosition(b,392,216,48,32,0))
 a.SaveProjectXML(i,str(P('tmp/moved.xprt').resolve()))
 a.ProjectRun(i);time.sleep(2);print(a.GetProjectTime(i),a.GetExtArrayElement(a.FindProjectData('AmpOut.Y',i,0),159))
a.SetProjectModified(i,0);a.CloseProject(i)
