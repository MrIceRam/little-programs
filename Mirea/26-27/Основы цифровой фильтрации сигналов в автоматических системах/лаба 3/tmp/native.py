import comtypes.client as c, pathlib,time
P=pathlib.Path
m=c.GetModule('C:/SimInTech64/source/exe/mmain.tlb')
a=c.CreateObject('mmain.MVTU_Server',interface=m.IMVTU_Server)
a.SetSilentMode(1)
a.WaitForAllLoading()
print('ready')
import xml.etree.ElementTree as E
def read(n):return E.parse('tmp/'+n+'.xprt').getroot().find('project')
import numpy as np
for j,expr in [(1,'firpm(66,[0,0.05,0.15,1],[1,1,0,0],[1,287.7])'),(4,'firpm(70,[0,0.075,0.15,0.25,0.325,1],[0,0,1,1,0,0],[28.77,1,28.77])')]:
 r=E.parse(next(P('tmp').glob(f'check{j}_*.xprt')))
 o=next(b for b in r.iter('object') if b.findtext('name')=='`FIR`')
 v=o.find('custom_props')[2];v.find('textvalue').text='`'+expr+'`';v.find('value').text='`[0]`'
 path=P('tmp',f'nat{j}.xprt').resolve();r.write(str(path),encoding='utf-8',xml_declaration=True)
 i=a.OpenProject(str(path));a.ProjectRun(i);time.sleep(1.4);print(a.GetProjectTime(i))
 h=np.fromstring(a.ReadAsString(a.FindProjectData('FIR.PulseRespArray',i,0)),sep=' ')
 print(len(h),h[:4])
 if len(h)>5:
  np.save('tmp/nat'+str(j),h)
  f=np.linspace(0,500*j**.5,100001);H=20*np.log10(abs(np.fft.rfft(h,200000)))
  print(np.ptp(H[f<=25] if j==1 else H[(f>=150)&(f<=250)]),max(H[f>=75] if j==1 else H[(f<=75)|(f>=325)]))
 a.CloseProject(i)

