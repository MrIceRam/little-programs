from pathlib import Path
import xml.etree.ElementTree as E
p=Path('.sim-work')
r=E.parse(p/'safe6.xprt')
q=chr(96)
def quoted(x): return q+str(x)+q
names=['um1','vm1','um2','vm2','um3','vm3','um4','vm4']
a2list=[1.9,2.5,2.5,2.5]
a5list=[.3,.3,.36387575545067286,.5]
lines=['var idx: integer;', 'var f, f2, f4, u, v: double;', 'var dz: tcomplex;']+[f'var {n}: array;' for n in names]+['initialization']
lines += [f'{n} = linspace(0,0,401);' for n in names]
lines += ['for (idx=1,401) begin','f = (idx-1)*0.01;', 'if (idx=107) then f = 1.0521755437595461;', 'f2 = f*f;', 'f4 = f2*f2;']
for i,(a2,a5) in enumerate(zip(a2list,a5list),1):
    lines += [f'u = 1.6*f4 - 2.1*f2 + {a5:.16g};',
              f'v = 0.3*f4*f - {a2}*f2*f + 2.4*f;',
              'dz = complex(u,v);',
              f'um{i}[idx] = real(dz);',
              f'vm{i}[idx] = imag(dz);']
lines += ['end;','end;']
r.find('project/page/script').text='#13#10'.join(map(quoted,lines))
r.write(p/'main7.xprt',encoding='utf-8',xml_declaration=True)

