from pathlib import Path
from copy import deepcopy
import re
import xml.etree.ElementTree as E
import numpy as np

work=Path('.sim-work')
def load(name):
    return E.parse(work/(name+'.xprt'))
def objects(tree):
    return tree.findall('project/page/object')
base=load('mikh')
script=load('script')
xy=load('xy')
page=base.find('project/page')
project=base.find('project')
q=chr(96)
def quoted(value):
    return q+str(value)+q
def put(node,path,value):
    child=node.find(path)
    if child is None:
        child=E.SubElement(node,path)
    child.text=quoted(value)
def lookup(node,group,name):
    return next(d for d in node.findall(group+'/data') if d.findtext('name')==quoted(name))
def prop(node,group,name,value):
    d=lookup(node,group,name)
    put(d,'value',value)
    if d.find('textvalue') is not None and d.findtext('textvalue'):
        put(d,'textvalue',value)
def coords(text):
    return [(float(x),float(y)) for x,y in re.findall(r'\(([-\d.]+)\s*,\s*([-\d.]+)\)',text)]
def points(values):
    return '['+','.join(f'({x:g} , {y:g})' for x,y in values)+']'
def num(node,tag):
    return float(node.findtext(tag).strip(q))
for old in list(page.findall('object')):
    page.remove(old)
for key,val in {'x':30,'y':-2,'width':1060,'height':660,'scalex':0.73,'scaley':0.73,'grid':0}.items():
    put(page,key,val)
for key,val in {'left':30,'top':105,'right':1090,'bottom':765,'isrealtime':0}.items():
    put(project,key,val)
for key,val in {'hmin':0.005,'hmax':0.005,'synstep':0.005,'endtime':70,'comp_names':'practice5'}.items():
    prop(project.find('layers/layer'),'parameters',key,val)
step=next(o for o in objects(script) if o.findtext('class_name')==quoted('Ступенька'))
const,tf,wire= [objects(load('mikh'))[i] for i in [0,2,3]]
vec=objects(xy)[1]
scope=objects(script)[0]
graph=objects(xy)[0]
label_src=objects(xy)[15]
nodes=[]
def add(obj,name,x,y,label=None):
    n=deepcopy(obj)
    put(n,'name',name)
    prop(n,'visual_props','Name',name)
    for k in ('uid','indexstr'):
        if n.find(k) is not None: put(n,k,len(nodes)+1)
    old=coords(n.findtext('points/value'))
    dx,dy=x-old[0][0],y-old[0][1]
    value=points([(a+dx,b+dy) for a,b in old])
    put(n,'points/value',value)
    prop(n,'visual_props','Points',value)
    for p in n.findall('ports/port'):
        put(p,'x_glob',f'{num(p,"x_glob")+dx:g}')
        put(p,'y_glob',f'{num(p,"y_glob")+dy:g}')
    if label:
        prop(n,'visual_props','LabelText',label)
    nodes.append(n)
    return n

def connect(a,ai,b,bi,bends=()):
    n=deepcopy(wire)
    name='Wire'+str(len(nodes))
    put(n,'name',name)
    prop(n,'visual_props','Name',name)
    path=[]
    for prefix,obj,i in [('start',a,ai),('end',b,bi)]:
        put(n,prefix+'_bl_index',nodes.index(obj))
        put(n,prefix+'_bl_name',obj.findtext('name').strip(q))
        put(n,prefix+'_port_index',i)
        port=obj.findall('ports/port')[i]
        x,y=(num(port,'x_glob'),num(port,'y_glob'))
        put(n,prefix+'_x',f'{x:g}')
        put(n,prefix+'_y',f'{y:g}')
        path.append((x,y))
    put(n,'point_count',len(bends))
    put(n,'points/value',points(bends))
    prop(n,'visual_props','Points',points(bends))
    put(n,'base_points/value',points([path[0],*bends,path[1]]))
    nodes.append(n)

def prep_plot(block,title,xlabel,ylabel):
    name=block.findtext('name').strip(q)
    put(block,'enginedata/name',title)
    for p in block.findall('enginedata/paramlist/param'):
        put(p,'blockpath',name)
    plot=block.find('enginedata/plot')
    settings={'title':title,'left':60,'top':95,'right':865,'bottom':530,'visible':0,'legend':0,'axisequ':0,'fdivideaxises':0,
              'bottomaxis/title':xlabel,'leftaxis/title':ylabel,'decimate':0}
    for path,value in settings.items():
        put(plot,path,value)
    for series in plot.findall('series/series'):
        put(series,'width',2)
        put(series,'color',10837008)
        put(series,'axisindex',0)
    return plot
xcrit=min(np.roots([.3,-2.5,2.4]))
wcrit=np.sqrt(xcrit)
crit=2.1*xcrit-1.6*xcrit*xcrit
cases=[
    ('Original','Исходный полином, a₂ = 1,9',1.9,2.4,.3),
    ('Stable','Устойчивость, a₅ = 0,3',2.5,2.4,.3),
    ('Critical','Граница, a₅ = 0,36387575545',2.5,2.4,crit),
    ('Unstable','Неустойчивость, a₅ = 0,5',2.5,2.4,.5),
    ('Sign','Смена знака, a₄ = −2,4',2.5,-2.4,.3),
]
def add_label(name,x,y,text):
    n=add(label_src,name,x,y)
    for d in n.findall('visual_props/data'):
        if d.findtext('name') in (quoted('Text'),quoted('Caption')):
            put(d,'value',text)
    if n.find('text') is not None:
        put(n,'text',text)
    return n
def array(seq):
    return '['+', '.join(f'{v:.15g}' for v in seq)+']'
lines=['var k: integer;', 'var z: tcomplex;', 'var omega: array;', 'var um1, um2, um3, um4, vm1, vm2, vm3, vm4: array;', 'initialization',*[f'  {v}{i} = linspace(0,0,401);' for v in ('um','vm') for i in range(1,5)],'  omega = linspace(0,4,401);',f'  omega[107] = {wcrit:.17g};','  for (k=1,401) begin','    z = complex(0,omega[k]);']
for i,(_,_,a2,a4,a5) in enumerate(cases[:4],1):
    lines.extend([f'    um{i}[k] = real(((((0.3*z + 1.6)*z + {a2})*z + 2.1)*z + ({a4}))*z + {a5:.17g});', f'    vm{i}[k] = imag(((((0.3*z + 1.6)*z + {a2})*z + 2.1)*z + ({a4}))*z + {a5:.17g});'])
lines.append('  end;')
page.find('script').text='#13#10'.join(quoted(line) for line in lines)

def xy_plot(name,title,x,y,xval,yval,is_roots=False):
    plotblock=add(graph,name,x+125,y+12,'Корни' if is_roots else 'Михайлов')
    plot=prep_plot(plotblock,title,'Re(p)' if is_roots else 'Re D(jw)','Im(p)' if is_roots else 'Im D(jw)')
    series=plot.findall('series/series')
    if is_roots:
        put(series[0],'linevisible',0)
        put(series[0],'pointer',1)
        put(series[0],'pointstyle',3)
    put(series[1],'pointer',1)
    put(series[1],'color',128)
    put(series[1],'pointstyle',3)
    for j,value in enumerate((xval,'[0]',yval,'[0]')):
        port=plotblock.findall('ports/port')[j]
        end_x,end_y=(num(port,'x_glob'),num(port,'y_glob'))
        if j<2:
            source=add(vec,name+'_X'+str(j),end_x-16,end_y+25)
            bends=((end_x,end_y+25),)
        else:
            source=add(vec,name+'_Y'+str(j),x+6,end_y)
            bends=()
        prop(source,'custom_props','a',value)
        prop(source,'custom_props','txt',['Re','0','Im','0'][j])
        connect(source,0,plotblock,j,bends)
for i,(key,title,a2,a4,a5) in enumerate(cases):
    y=72+112*i
    add_label('Caption_'+key,12,y-38,title)
    u=add(step,'Step_'+key,30,y)
    prop(u,'custom_props','t','[0]')
    w=add(tf,'W_'+key,135,y)
    prop(w,'custom_props','b','[[13]]')
    prop(w,'custom_props','a','[['+', '.join(f'{a:.17g}' for a in [a5,a4,2.1,a2,1.6,.3])+']]')
    g=add(scope,'StepPlot_'+key,250,y,'Переходный процесс')
    p=prep_plot(g,'Переходный процесс. '+title,'Время, с','y(t)')
    connect(u,0,w,0)
    connect(w,1,g,0)
    roots=sorted(np.roots([.3,1.6,a2,2.1,a4,a5]),key=lambda v:(v.real,v.imag))
    xy_plot('Roots_'+key,'Корни. '+title,365,y,array([0 if abs(z.real)<1e-12 else z.real for z in roots]),array([z.imag for z in roots]),True)
    if i<4:
        xy_plot('Mikh_'+key,'Годограф Михайлова. '+title,610,y,'um'+str(i+1),'vm'+str(i+1))
idx=list(page).index(page.find('connect_list'))
for n in nodes:
    page.insert(idx,n)
    idx+=1
# Store the working diagram in the same XML dialect used by SimInTech exports.
base.write(work/'practice5.xprt',encoding='utf-8',xml_declaration=True)

for p in base.findall('project/page/object/enginedata/plot'):
    put(p,'visible',1)
base.write(work/'proof3.xprt',encoding='utf-8',xml_declaration=True)

