from pathlib import Path
src=Path('.sim-work/build.py').read_text(encoding='utf-8-sig')
exec(src[:src.index('xcrit=')])
exec(src[src.index('def add_label'):src.index('def array')])
def pick(file, cls):
    return next(o for o in objects(load(file)) if o.findtext('class_name')==quoted(cls))
gain=pick('layout-gain','Усилитель')
sumb=pick('layout-sum','Сумматор')
pila=pick('layout-ramp','Пила')
mul=pick('tf','Перемножитель')
freq=pick('layout-ao','Построение частотных характеристик')
phase=pick('layout-phase','Фазовый портрет')
for k,v in {'x':18,'y':-4,'width':1000,'height':660,'scalex':0.77,'scaley':0.77,'grid':1}.items():
    put(page,k,v)
for k,v in {'left':25,'top':105,'right':1025,'bottom':765}.items():
    put(project,k,v)
for k,v in {'endtime':150,'hmin':0.01,'hmax':0.01,'synstep':0.01,'comp_names':'practice5_reference'}.items():
    prop(project.find('layers/layer'),'parameters',k,v)
page.find('script').text=''
def port(obj,i,x,y,side,rx,ry):
    p=obj.findall('ports/port')[i]
    for k,v in {'x_glob':x,'y_glob':y,'side':side,'x':rx,'y':ry}.items():
        put(p,k,v)
    return p
def resize(obj,x,y,width,height):
    value=points([(x,y),(x+width/2,y),(x,y-height/2),(x,y+height/2)])
    put(obj,'points/value',value);prop(obj,'visual_props','Points',value)
    for k,v in [('Width',width),('Height',height)]:
        put(obj,k.lower(),v);prop(obj,'visual_props',k,v)
def pos(obj,i):
    p=obj.findall('ports/port')[i]
    return num(p,'x_glob'),num(p,'y_glob')
def elbow(a,ai,b,bi,x):
    sy=pos(a,ai)[1];dy=pos(b,bi)[1]
    connect(a,ai,b,bi,() if sy==dy else ((x,sy),(x,dy)))

# Reference page 3: source, transfer function, time plot, frequency response.
u=add(step,'Step',31,75)
prop(u,'custom_props','t','[0]')
w=add(tf,'TransferFunction',240,75)
resize(w,240,75,268,36)
port(w,0,106,75,0,-0.5,0)
port(w,1,374,75,2,0.5,0)
prop(w,'custom_props','b','[[13]]')
prop(w,'custom_props','a','[[0.3, 2.4, 2.1, 2.5, 1.6, 0.3]]')
g=add(scope,'TimePlot',458,75)
ga=add(freq,'FrequencyAnalysis',430,124)
prop(ga,'visual_props','LabelText','')
connect(u,0,w,0)
connect(w,1,g,0)
elbow(u,0,ga,0,76)
elbow(w,1,ga,1,389)
p=prep_plot(g,'График','Время t, с','Значение y(t)')
for series in p.findall('series/series'):
    put(series,'color',255)
    put(series,'title','График')
    put(series,'titlenotdefault',1)
put(p,'legend',1)
for k,v in [('auto',0),('min',0),('max',150)]:
    put(p,'bottomaxis/'+k,v)
# Reference page 11: explicit powers, weighted sums, scalar X and Y.
ramp=add(pila,'Omega',44,357)
prop(ramp,'custom_props','y','[5.333333333333333]')
prop(ramp,'custom_props','t','200')
prop(ramp,'custom_props','dy','[0]')
prop(ramp,'custom_props','dt','[0]')
def multiply(name,x,y):
    n=add(mul,name,x,y)
    resize(n,x,y,40,40)
    port(n,0,x+20,y,2,0.5,0)
    port(n,1,x-20,y-10,0,-0.5,-0.25)
    port(n,2,x-20,y+10,0,-0.5,0.25)
    return n
p2=multiply('Omega2',166,310)
p4=multiply('Omega4',326,310)
p3=multiply('Omega3',216,467)
p5=multiply('Omega5',395,478)
for name,x,y,txt in [('ReLabel',207,253,'Действительная часть'),('ImLabel',318,425,'Мнимая часть'),('Power2',146,270,'ω²'),('Power4',310,270,'ω⁴'),('Power3',197,496,'ω³'),('Power5',377,508,'ω⁵')]:
    add_label(name,x,y,txt)
def amplifier(name,x,y,value):
    a=add(gain,name,x,y)
    resize(a,x,y,32,24)
    prop(a,'custom_props','a',value)
    label=add_label(name+'Coefficient',x-11,y-28,value)
    put(lookup(label,'visual_props','Font'),'value/color',16711680)
    return a
u4=amplifier('Gain16',427,310,'1.6')
u2=amplifier('GainMinus21',427,350,'-2.1')
u0=add(const,'A5',427,390)
prop(u0,'custom_props','a','[0.3]');prop(u0,'custom_props','txt','k')
label=add_label('ConstantCoefficient',416,362,'0.3')
put(lookup(label,'visual_props','Font'),'value/color',16711680)
v5=amplifier('Gain03',486,465,'0.3')
v3=amplifier('GainMinus25',486,505,'-2.5')
v1=amplifier('Gain24',486,545,'2.4')
def sum3(name,x,y):
    b=add(sumb,name,x,y)
    resize(b,x,y,42,58)
    prop(b,'custom_props','a','[1,1,1]')
    put(lookup(b,'visual_props','ShowPortNamesMode'),'value/index',0)
    ports=b.find('ports');ports.append(deepcopy(ports.findall('port')[2]))
    put(ports.findall('port')[3],'name','PORT3')
    port(b,0,x+21,y,2,0.5,0)
    for i,delta in enumerate([-20,0,20],1):
        port(b,i,x-21,y+delta,0,-0.5,delta/58)
    return b
sr=sum3('RealSum',525,350)
si=sum3('ImagSum',586,505)
xyplot=add(phase,'PhasePlot',666,382)
resize(xyplot,666,382,60,44)
port(xyplot,0,636,382,0,-0.5,0)
port(xyplot,1,666,404,3,0,0.5)
pg=prep_plot(xyplot,'Фазовый портрет','Значение X(t)','Значение Y(t)')
for series in pg.findall('series/series'):
    put(series,'color',255)
    put(series,'title','График')
    put(series,'titlenotdefault',1)
put(pg,'legend',1)
for axis,lo,hi in [('bottomaxis',-1,5.5),('leftaxis',-6,7)]:
    for k,v in [('auto',0),('min',lo),('max',hi)]:
        put(pg,axis+'/'+k,v)
elbow(ramp,0,p2,1,94);elbow(ramp,0,p2,2,94)
elbow(p2,0,p4,1,251);elbow(p2,0,p4,2,251)
elbow(p2,0,u2,1,209);connect(p4,0,u4,1)
elbow(p2,0,p3,1,197);elbow(ramp,0,p3,2,94)
connect(p2,0,p5,1,((197,310),(197,409),(347,409),(347,468)))
elbow(p3,0,p5,2,303)
elbow(p5,0,v5,1,447);elbow(p3,0,v3,1,303)
elbow(ramp,0,v1,1,94)
for a,i in [(u4,1),(u2,2),(u0,3)]:
    elbow(a,0,sr,i,476)
for a,i in [(v5,1),(v3,2),(v1,3)]:
    elbow(a,0,si,i,538)
elbow(sr,0,xyplot,0,572)
connect(si,0,xyplot,1,((666,505),))
at=list(page).index(page.find('connect_list'))
for n in nodes:
    page.insert(at,n)
    at+=1
base.write(work/'oskin-reference.xprt',encoding='utf-8',xml_declaration=True)
lines=['finalization']
for name in ['TimePlot','PhasePlot']:
    file=(work/f'reference-{name}.png').resolve().as_posix()
    lines += [f'  eg = getengineofblock({name});','  gg = getgraphicidbyengine(eg);',f'  res = savegraphicscreenshot(gg,2,"{file}");']
lines+=['end;']
page.find('script').text='#13#10'.join(map(quoted,lines))
base.write(work/'oskin-reference-proof.xprt',encoding='utf-8',xml_declaration=True)

