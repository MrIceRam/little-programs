import comtypes.client as c, pathlib,time
P=pathlib.Path
m=c.GetModule('C:/SimInTech64/source/exe/mmain.tlb')
a=c.CreateObject('mmain.MVTU_Server',interface=m.IMVTU_Server)
a.SetSilentMode(1)
a.WaitForAllLoading()
print('ready')
import xml.etree.ElementTree as E,numpy as np
for j,expr in [(1,'firpm(66,[0,0.05,0.15,1],[1,1,0,0],[1,287.7])'),(4,'firpm(70,[0,0.075,0.15,0.25,0.325,1],[0,0,1,1,0,0],[28.77,1,28.77])')]:
 p=next(P('tmp/new').glob(str(j)+'_*.xprt'));r=E.parse(p)
 o=next(b for b in r.iter('object') if b.findtext('name')=='`FIR`')
 v=o.find('custom_props')[2];v.find('textvalue').text='`'+expr+'`'
 for b in r.iter('object'):
  t=b.find('enginedata/plot')
  if t is None:continue
  t.find('visible').text='`1`'
  y=135 if b.findtext('name')=='`Response`' else 493
  for k,val in dict(top=y,left=565,right=1375,bottom=y+353).items():t.find(k).text='`'+str(val)+'`'
 z=P('tmp/design'+str(j)+'.xprt').resolve();r.write(str(z),encoding='utf-8',xml_declaration=True)
 out=P('tmp/ready',('7_Расчёт_ФНЧ' if j==1 else '8_Расчёт_ПФ')+'.prt').resolve()
 i=a.OpenProject(str(z));a.SaveProjectBinary(i,str(out));a.CloseProject(i)
 i=a.OpenProject(str(out));a.ProjectRun(i);time.sleep(2)
 print(j,a.GetProjectTime(i));h=np.fromstring(a.ReadAsString(a.FindProjectData('FIR.PulseRespArray',i,0)),sep=' ')
 print(max(abs(h-np.load('tmp/nat'+str(j)+'.npy'))));a.SaveProjectXML(i,str(P('tmp/dsg'+str(j)+'.xprt').resolve()));a.CloseProject(i)

