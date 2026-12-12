from pathlib import Path
import xml.etree.ElementTree as E
import numpy as np
p=Path('.sim-work')
r=E.parse(p/'practice5.xprt')
q=chr(96)
def quoted(x): return q+str(x)+q
page=r.find('project/page')
x=min(np.roots([.3,-2.5,2.4]))
critical=2.1*x-1.6*x*x
omega=np.linspace(0,4,401)
omega[106]=x**.5
lines=['var jw, dm1, dm2, dm3, dm4: carray;', 'var um1, um2, um3, um4, vm1, vm2, vm3, vm4: array;', 'initialization']
lines.append('  jw = ['+', '.join(f'{t:.15g}i' for t in omega)+'];')
for i,(a2,a5) in enumerate([(1.9,.3),(2.5,.3),(2.5,critical),(2.5,.5)],1):
    lines += [
        f'  dm{i} = (((((jw*0.3 + 1.6)*jw + {a2})*jw + 2.1)*jw + 2.4)*jw + {a5:.15g});',
        f'  um{i} = real(dm{i});',
        f'  vm{i} = imag(dm{i});',
    ]
page.find('script').text='#13#10'.join(map(quoted,lines))
for o in page.findall('object'):
    name=o.findtext('name').strip(q)
    if name.startswith(('Mikh_','Roots_')) and o.find('enginedata') is not None:
        for d in o.findall('visual_props/data'):
            if d.findtext('name') == quoted('LabelText'):
                d.find('value').text=''
    if o.find('enginedata') is not None:
        plot=o.find('enginedata/plot')
        if name.startswith('Mikh_'):
            for axis, lim in [('bottomaxis',(-.75,1.05)),('leftaxis',(-1,1.65))]:
                axis_node=plot.find(axis)
                for tag,n in [('auto',0),('min',lim[0]),('max',lim[1])]:
                    axis_node.find(tag).text=quoted(n)
        if name.startswith('Roots_'):
            for axis, lim in [('bottomaxis',(-4.4,.7)),('leftaxis',(-1.85,1.85))]:
                axis_node=plot.find(axis)
                for tag,n in [('auto',0),('min',lim[0]),('max',lim[1])]:
                    axis_node.find(tag).text=quoted(n)
r.write(p/'main4.xprt',encoding='utf-8',xml_declaration=True)

