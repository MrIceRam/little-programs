from pathlib import Path
import xml.etree.ElementTree as E
p=Path('.sim-work')
r=E.parse(p/'main5.xprt')
q=chr(96)
def quoted(x): return q+str(x)+q
page=r.find('project/page')
valid=page.find('script').text+'#13#10'+quoted('end;')
outs=['finalization']
for o in page.findall('object'):
    plot=o.find('enginedata/plot')
    if plot is None:
        continue
    name=o.findtext('name').strip(q)
    if name.startswith('Mikh_'):
        for axis in ['bottomaxis','leftaxis']:
            plot.find(axis+'/auto').text=quoted(0)
    out=(p/(name+'.png')).resolve().as_posix()
    outs += [f'  eg = getengineofblock({name});', '  gg = getgraphicidbyengine(eg);',f'  res = savegraphicscreenshot(gg,2,"{out}");']
outs.append('end;')
page.find('script').text=valid+'#13#10'+'#13#10'.join(map(quoted,outs))
r.write(p/'plots6.xprt',encoding='utf-8',xml_declaration=True)
page.find('script').text=valid
for obj in page.findall('object/enginedata/plot'):
    if 'Годограф' in obj.findtext('title',''):
        for axis in ['bottomaxis','leftaxis']:
            obj.find(axis+'/auto').text=quoted(1)
r.write(p/'safe6.xprt',encoding='utf-8',xml_declaration=True)

