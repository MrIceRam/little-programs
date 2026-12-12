from PIL import Image,ImageDraw,ImageFont
import math,zipfile,glob,io
S=4
N='#17385A';T='#006E70';R='#A44629'
F={N:'#EAF2FC',T:'#E5F6F2',R:'#FFF1E9'}
def init(h):
 global im,d
 im=Image.new('RGB',(1000*S,h*S),'white');d=ImageDraw.Draw(im)
def pt(x,y):return round(x*S),round(y*S)
def label(x,y,t,c=N,z=28,font='times',halo=0):
 f=ImageFont.truetype('C:/Windows/Fonts/'+font+'.ttf',int(z*S))
 a,b,e,g=d.textbbox((0,0),t,font=f)
 d.text((x*S-(a+e)/2,y*S-(b+g)/2),t,font=f,fill=c,stroke_width=halo*S,stroke_fill='white')
def path(*ps,c=N,head=True,w=2.6,sz=12):
 d.line([pt(*p) for p in ps],c,round(S*w),joint='curve')
 if head:
  x,y=ps[-1];a,b=ps[-2];u=math.atan2(y-b,x-a)
  d.polygon([pt(x,y)]+[pt(x-sz*math.cos(u+v),y-sz*math.sin(u+v)) for v in [-.42,.42]],c)
def curve(p,q,r,s,c):
 path(*[tuple((1-t)**3*a+3*t*(1-t)**2*b+3*t*t*(1-t)*e+t**3*f for a,b,e,f in zip(p,q,r,s)) for t in (j/120 for j in range(121))],c=c)
def node(x,y,t,c=N,r=31,z=31):
 d.ellipse([pt(x-r,y-r),pt(x+r,y+r)],F[c],c,10)
 label(x,y,t,c,z,'timesbd' if r>22 else 'times')
def dot(x,y,c=N):
 d.ellipse([pt(x-4.8,y-4.8),pt(x+4.8,y+4.8)],c)
def box(x,y,t,c=N,w=70,h=42,z=25):
 d.rounded_rectangle([pt(x-w/2,y-h/2),pt(x+w/2,y+h/2)],7*S,F[c],c,9)
 label(x,y,t,c,z,'timesbd' if t[0].isalpha() else 'times')
def save(i):im.save('art%d.png'%i)
init(398)
for a,b,t,c in [(45,238,'1/s',N),(238,475,'1/s',N),(475,710,'1/s',N),(710,954,'2',T)]:
 path((a+30,196),(b-31,196),c=c);label((a+b)/2,169,t,c)
curve((253,169),(375,0),(845,0),(942,167),T);label(598,15,'1/3',T)
curve((500,177),(605,85),(838,85),(928,178),T);label(713,83,'1',T)
curve((697,224),(614,381),(343,381),(251,224),R);label(475,372,'−1/s',R)
curve((452,217),(399,303),(307,303),(263,215),R);label(417,301,'−3/s',R)
curve((210,207),(56,228),(199,389),(232,227),R);label(122,321,'−2/s',R)
for x,t,c in [(45,'u',N),(238,'x₃',N),(475,'x₂',N),(710,'x₁',N),(954,'y',T)]:node(x,196,t,c)
save(1)
init(451)
curve((70,192),(167,89),(270,109),(469,109),N)
curve((531,109),(737,109),(845,89),(930,192),T)
curve((70,232),(144,316),(200,305),(289,305),N)
curve((711,305),(800,305),(866,318),(930,232),T)
for x,y,t,c in [(245,86,'1/s',N),(755,86,'k₁',T),(198,335,'1/s',N),(802,335,'k₃',T)]:label(x,y,t,c)
curve((333,277),(402,132),(775,174),(923,211),T);label(580,154,'k₂',T)
curve((347,289),(440,231),(562,231),(653,289),N);label(500,222,'β/s')
curve((653,321),(562,383),(440,383),(347,321),R);label(500,394,'−β/s',R)
curve((476,89),(370,5),(630,5),(524,89),R);label(594,44,'r/s',R,26,halo=3)
for x,k in [(320,-1),(680,1)]:
 curve((x+29*k,317),(x+141*k,356),(x+12*k,450),(x+5*k,336),R);label(x+45*k,427,'α/s',R)
for x,y,t,c in [(47,212,'u',N),(500,109,'z₁',N),(320,305,'z₂',N),(680,305,'z₃',N),(953,212,'y',T)]:node(x,y,t,c)
save(2)
init(202)
label(23,54,'u',N,33,'timesi');path((48,54),(127,54));node(155,54,'Σ',N,28,30)
path((183,54),(284,54));box(357,54,'F(s)',N,146,64,32);path((430,54),(551,54));box(624,54,'F(s)',N,146,64,32)
path((697,54),(944,54),c=T);label(969,54,'y',T,33,'timesi')
path((830,54),(830,150),(564,150),c=R);dot(830,54,T);box(491,150,'G(s)',R,146,64,32)
path((418,150),(155,150),(155,82),c=R);label(127,106,'−',R,34,'timesbd');label(109,28,'+',N,28)
save(5)
init(338)
label(13,169,'u',N,28,'timesi');path((30,169),(55,169),sz=10);node(75,169,'Σ',N,20,24)
xs=[206+134*j for j in range(6)]
path((xs[0]-15,30),(75,30),(75,149),c=R)
for j,x in enumerate(xs):
 b=x-62
 path((95 if not j else x-134,169),(b-29,169),sz=10)
 box(b,169,'1/s',N,58,46,26)
 path((b+29,169),(x,169),head=False)
 path((x,169),(x,94+20),c=R,sz=10);box(x,94,'−'+str([13,73,235,476,565,275][j]),R,74,40)
 path((x,74),(x,45 if j<5 else 30),c=R,head=j<5,sz=10)
 if j: path((x-(15 if j<5 else 0),30),(x-134+15,30),c=R)
 if j<5:node(x,30,'+',R,15,23)
 if j:
  path((x,169),(x,224),c=T,sz=10);box(x,244,str([0,9,105,463,920,700][j]),T,68,40)
  path((x,264),(x,293 if j>1 else 308),c=T,head=j>1,sz=10)
  if j>1:
   path((x-134+(15 if j>2 else 0),308),(x-15,308),c=T);node(x,308,'+',T,15,23)
 dot(x,169);label(b,214,'x'+'₆₅₄₃₂₁'[j],N,25)
path((891,308),(939,308),(939,169),(963,169),c=T);label(982,169,'y',T,28,'timesi')
save(6)
init(338)
label(15,169,'u',N,28,'timesi');path((33,169),(46,169),(46,29),(667,29),head=False)
path((938,169),(938,309),(111,309),c=R,head=False)
for j in range(6):
 x=111+139*j
 if j: path((x-33,169),(x-18,169),sz=10)
 node(x,169,'Σ',N,18,22)
 path((x+18,169),(x+46,169),sz=10);box(x+76,169,'1/s',N,60,46,25)
 label(x+87,210,'z'+'₁₂₃₄₅₆'[j],N,25)
 if j<5:
  if j<4:dot(x,29)
  path((x,29),(x,67));box(x,88,str([700,920,463,105,9][j]),N,68,42)
  path((x,109),(x,151))
 if j:dot(x,309,R)
 path((x,309),(x,271),c=R);box(x,250,'−'+str([275,565,476,235,73,13][j]),R,74,42)
 path((x,229),(x,187),c=R)
path((912,169),(967,169),c=T,sz=10);label(984,169,'y',T,28,'timesi')
dot(938,169,T);save(7)

