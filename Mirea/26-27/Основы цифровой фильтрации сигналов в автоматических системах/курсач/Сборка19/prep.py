from pathlib import Path
import math,struct,zlib,re,shutil
src=Path("курсовая часть 2/Проекты")
work=Path("Сборка19").resolve()
out=Path('КР19/SimInTech').resolve()
rd=Path('курсовая часть 2/work/redo')
A=900*4900*1.59e-6*.36e-6
B=900*1.59e-6+5800*.36e-6
p1,p2=[(-B+i*math.sqrt(B*B-4*A))/(2*A) for i in [1,-1]]
def coeff(F,j):
 k=2*F
 D=A*k*k+B*k+1
 u,v=math.exp(p1/F),math.exp(p2/F)
 e=A*F*F+B*F+1
 return [(1/D,2/D,1/D,(2-2*A*k*k)/D,(A*k*k-B*k+1)/D),(0,(u-v)/(F*A*(p1-p2)),0,-u-v,u*v),(1/e,0,0,(-2*A*F*F-B*F)/e,A*F*F/e)][j]
def makemodel(tag,F,euler=False):
 w=work/tag;w.mkdir(exist_ok=True)
 s=rd/'Step'
 b=bytearray(zlib.decompress((s/'StepBase.prt').read_bytes()))
 for i in (811,930,1057):
  assert struct.unpack_from('d',b,i)[0]==1/560
  struct.pack_into('d',b,i,1/F)
 (w/'base.prt').write_bytes(zlib.compress(b,1))
 data=[]
 for j in [0,2 if euler else 1]:
  b0,b1,b2,a1,a2=coeff(F,j)
  data.extend([b0,b1,b2,a2,a1,a2,a1,b0,b1,b2])
 for k,n in [('create','blocks'),('wire','model'),('graphs',tag)]:
  t=(s/f'Step{k}.utf').read_text('utf8')
  t=t.split('saveproject(pid,')[0]
  t=t.replace('0.0017857142857142857',str(1/F))
  if k=='create':
   seq=iter(data)
   t,N=re.subn('setpropasstring\\(bb,"a","[0-9.-]+"\\);',lambda m:'setpropasstring(bb,"a","'+str(next(seq))+'");',t)
   assert N==20
  t=re.sub('^savegraphicscreenshot.*\n','',t,flags=re.M)
  if euler:t=t.replace('ИИХ','Эйлер').replace('Impulse19','Euler19')
  t+=f'saveproject(pid,"{w}\\{n}.prt");\n'
  assert 'D:\\it' not in t
  (w/(k+'.txt')).write_text(t,'cp1251')
if __name__=='__main__':
 for tag,F in [('Fast19',1120),('Euler280',280),('Euler560',560)]:makemodel(tag,F,'Euler' in tag)
 for tag,sub in [('Main19',''),('Step19','Step19'),('Noise19','Noise19'),('Plots19','')]:
  (out/tag).mkdir(exist_ok=True)
  shutil.copyfile(src/sub/(tag+'.prt'),out/tag/(tag+'.prt'))
 for n in ('Main','Step','Noise'):
  w=out/(n+'19')
  g=(rd/n/(n+'graphs.utf')).read_text('utf8')
  text='var gg:integer;\n'
  for i,name in re.findall(r'getobj\((\d+)\).*?savegraphicscreenshot\(gg,2,".*?\\(\w+\.png)"',g,re.S):
   text+=f'gg=getgraphicidbyengine(getengineofblock(getobj({i})));savegraphicscreenshot(gg,2,"{work}\\{name}");\n'
  for tag,rect in [('D','-1024,-510,36,86'),('C','-1024,44,36,518'),('I','0,-510,1024,510'),('all','-1024,-510,1024,510')]:
   text+=f'zoomrect({rect});savescreenshot("{work}\\{n}{tag}.png",2);\n'
  (w/'export.txt').write_text(text,'cp1251')

