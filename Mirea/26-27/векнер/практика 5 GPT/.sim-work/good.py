from pathlib import Path
import xml.etree.ElementTree as E
import numpy as np
p=Path('.sim-work')
r=E.parse(p/'main4.xprt')
q=chr(96)
def quoted(x): return q+str(x)+q
page=r.find('project/page')
x=min(np.roots([.3,-2.5,2.4]))
critical=2.1*x-1.6*x*x
omega=np.linspace(0,4,401)
omega[106]=x**.5
lines=['initialization']
for i,(a2,a5) in enumerate([(1.9,.3),(2.5,.3),(2.5,critical),(2.5,.5)],1):
    jw=1j*omega
    d=np.polyval([.3,1.6,a2,2.1,2.4,a5],jw)
    for name,a in [('um',d.real),('vm',d.imag)]:
        line=', '.join(f'{v:.13g}' if abs(v)>1e-12 else '0' for v in a)
        lines.append(f'{name}{i} = [{line}];')
page.find('script').text='#13#10'.join(map(quoted,lines))
for o in page.findall('object'):
    name=o.findtext('name').strip(q)
    if name.startswith('StepPlot_'):
        plot=o.find('enginedata/plot')
        if name.endswith(('Sign','Original')):
            for tag,val in [('auto',0),('min',0),('max',18 if name.endswith('Sign') else 40)]:
                plot.find('bottomaxis/'+tag).text=quoted(val)
    if name.startswith('StepPlot_') or name.startswith(('Roots_','Mikh_')) and o.find('enginedata') is not None:
        plot=o.find('enginedata/plot')
        # Restore dynamic axes for the model. The report can show a section around the origin.
        if name.startswith('Mikh_'):
            for tag in ['bottomaxis','leftaxis']:
                plot.find(tag+'/auto').text=quoted(1)
r.write(p/'main5.xprt',encoding='utf-8',xml_declaration=True)

