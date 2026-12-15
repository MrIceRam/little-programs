import comtypes.client as c, pathlib,time
P=pathlib.Path
m=c.GetModule('C:/SimInTech64/source/exe/mmain.tlb')
a=c.CreateObject('mmain.MVTU_Server',interface=m.IMVTU_Server)
a.SetSilentMode(1)
a.WaitForAllLoading()
print('ready')
import zlib
for f in P('C:/SimInTech64/Demo/Автоматика и математика').rglob('*.prt'):
 try:d=zlib.decompress(f.read_bytes())
 except:continue
 if len(d)<250000 and 'Усилитель'.encode('utf-16le') in d:
  print(f)
  i=a.OpenProject(str(f));a.SaveProjectXML(i,str(P('tmp/gain.xprt').resolve()));a.CloseProject(i);break
