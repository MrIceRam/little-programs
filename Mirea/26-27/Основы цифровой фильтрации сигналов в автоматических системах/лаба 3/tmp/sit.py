import comtypes.client as c, pathlib,time
P=pathlib.Path
m=c.GetModule('C:/SimInTech64/source/exe/mmain.tlb')
a=c.CreateObject('mmain.MVTU_Server',interface=m.IMVTU_Server)
a.SetSilentMode(1)
a.WaitForAllLoading()
print('ready')
for name,f in [('base',next(P().glob('*.prt'))),('fft',next(P('C:/SimInTech64/Demo').rglob('Быстрое преобразование Фурье.prt'))),('fir',next(P('C:/SimInTech64/Demo').rglob('Частотные характеристики КИХ*.prt')))]:
 i=a.OpenProject(str(f.resolve()))
 print(i)
 a.SaveProjectXML(i,str(P('tmp',name+'.xprt').resolve()))
 a.CloseProject(i)
