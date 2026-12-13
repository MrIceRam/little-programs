from pathlib import Path
import re
r=Path.cwd()
for phase in (0,1):
 lines=[]
 for j in (0,1):
  a=Path(f'work/b{j}{phase}.txt').read_text('cp1251').splitlines()
  if not j:lines+=a[:3]
  for l in a[3:]:
   if 'setpropasstring' not in l and l.startswith(('save','addstringlist')):continue
   if 'setpropasstring' in l:l=l.split('ll,datatostr(')[1].split('),0);')[0]+';'
   if l.startswith('setobjpoint'):l=re.sub(r',\((-?\d+),(-?\d+)\)',lambda m:f',({int(m[1])+j*1024-544},{int(m[2])})',l)
   if j:l=re.sub(r'getobj\((\d+)\)',lambda m:f'getobj({int(m[1])+43})',l)
   lines.append(l)
 if phase:lines.append('zoomrect(-1030,-480,1030,480);')
 out=r/('MIREA19.prt' if phase else 'work/all.prt')
 lines.append(f'saveproject(pid,"{out}");')
 Path(f'work/all{phase}.txt').write_text('\n'.join(lines),'cp1251')


