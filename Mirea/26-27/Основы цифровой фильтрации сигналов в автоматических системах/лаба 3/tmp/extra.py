import comtypes.client as c, pathlib,time
P=pathlib.Path
m=c.GetModule('C:/SimInTech64/source/exe/mmain.tlb')
a=c.CreateObject('mmain.MVTU_Server',interface=m.IMVTU_Server)
a.SetSilentMode(1)
a.WaitForAllLoading()
print('ready')
i=a.OpenProject(str(next(P('C:/SimInTech64/Demo/Цифровая обработка сигналов').rglob('Режекция*.prt'))))
a.SaveProjectXML(i,str(P('tmp/ex.xprt').resolve()))
a.CloseProject(i)
