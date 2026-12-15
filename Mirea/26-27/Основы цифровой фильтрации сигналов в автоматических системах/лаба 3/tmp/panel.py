import comtypes.client as c, pathlib,time
P=pathlib.Path
m=c.GetModule('C:/SimInTech64/source/exe/mmain.tlb')
a=c.CreateObject('mmain.MVTU_Server',interface=m.IMVTU_Server)
a.SetSilentMode(0)
a.WaitForAllLoading()
print('ready')
import xml.etree.ElementTree as E
a.SetMainFormVisible(1)
i=None
for _ in range(3000):
 if P('tmp/endPanel').exists():break
 g=P('tmp/panelnum')
 if g.exists():
  arg=g.read_text(encoding="utf-8-sig").strip();g.unlink()
  if i:a.CloseProject(i);i=None
  if arg=='0':continue
  p=next(P('tmp/new').glob(arg[0]+'_*.xprt'));r=E.parse(p)
  for o in r.iter('object'):
   k=o.findtext('name').strip('`')
   if k in (['PlotH','Response'] if arg[0] in '14' else ['Compare','PlotIn' if 'i' in arg else 'PlotOut']):
    t=o.find('enginedata/plot');t.find('visible').text='`1`'
  z=P('tmp/vis'+arg+'.xprt').resolve();r.write(str(z),encoding='utf-8',xml_declaration=True)
  i=a.OpenProject(str(z));a.FormShow(i);a.ProjectRun(i)
  for __ in range(100):
   if a.GetProjectTime(i)>=(1 if arg[0] in '14' else 2)-1e-8:break
   time.sleep(.1)
  print(z.name,a.GetProjectTime(i))
 time.sleep(.3)
if i:a.CloseProject(i)

