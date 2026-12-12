from PIL import Image,ImageDraw,ImageFont
import math
S=3
def init(h):
 global im,d
 im=Image.new('RGB',(1000*S,h*S),'white');d=ImageDraw.Draw(im)
def text(x,y,t,z=26):
 d.text((x*S,y*S),t,font=ImageFont.truetype('C:/Windows/Fonts/times.ttf',z*S),anchor='mm',fill='black')
def line(*p,arrow=True):
 d.line([(x*S,y*S) for x,y in p],fill='black',width=2*S)
 if arrow:
  (a,b),(x,y)=p[-2:];t=math.atan2(y-b,x-a)
  d.polygon([(x*S,y*S)]+[((x-13*math.cos(t+i))*S,(y-13*math.sin(t+i))*S) for i in [-.39,.39]],'black')
def node(x,y,t,r=24):
 d.ellipse(((x-r)*S,(y-r)*S,(x+r)*S,(y+r)*S),'white','black',2*S);text(x,y,t)
def box(x,y,t,w=74):
 d.rectangle(((x-w/2)*S,(y-21)*S,(x+w/2)*S,(y+21)*S),'white','black',2*S);text(x,y,t)
def arc(x,y,X,Y,h,t,off=0):
 p=[]
 for i in range(101):
  u=i/100;p.append((x+(X-x)*u,y+(Y-y)*u+4*u*(1-u)*h))
 line(*p);text((x+X)/2+off,(y+Y)/2+h+(-20 if h<0 else 20),t)
def save(f):im.save(f+'.png')
init(398)
for x,X,t in [(50,255,'1/s'),(255,510,'1/s'),(510,760,'1/s'),(760,950,'2')]:
 line((x+24,194),(X-24,194));text((x+X)/2,172,t)
arc(268,174,939,173,-125,'1/3')
arc(521,173,928,182,-67,'1')
arc(750,216,265,216,130,'−1/s')
arc(497,215,277,204,62,'−3/s')
line((234,206),(177,206),(177,295),(251,295),(251,218));text(213,317,'−2/s')
for x,t in zip([50,255,510,760,950],['u','x₃','x₂','x₁','y']):node(x,194,t)
save('frog')
init(451)
node(48,196,'u');node(952,196,'y')
for x,y,t in [(500,92,'z₁'),(326,284,'z₂'),(680,284,'z₃')]:node(x,y,t)
for x,y,X,Y,t in [(71,190,476,96,'1/s'),(524,96,929,190,'k₁'),(71,203,303,278,'1/s'),(704,278,929,203,'k₃')]:
 line((x,y),(X,Y));text((x+X)/2,(y+Y)/2-23,t)
arc(344,268,933,211,-70,'k₂')
arc(348,275,658,275,-40,'β/s')
arc(670,306,336,306,49,'−β/s')
for x,y,t,h in [(500,92,'r/s',-58),(326,284,'α/s',88),(680,284,'α/s',88)]:
 sign=1 if h>0 else -1
 line((x-19,y+sign*16),(x-42,y+sign*16),(x-42,y+h),(x+42,y+h),(x+42,y+sign*16),(x+19,y+sign*16));text(x,y+h+sign*20,t)
save('jordan')
init(202)
text(24,52,'u');line((42,52),(145,52));node(167,52,'Σ',22);line((189,52),(313,52));box(380,52,'F(s)',134);line((447,52),(573,52));box(640,52,'F(s)',134);line((707,52),(953,52));text(974,52,'y')
line((844,52),(844,150),(577,150));box(510,150,'G(s)',134);line((443,150),(167,150),(167,74));text(143,91,'−');d.ellipse((840*S,48*S,848*S,56*S),'black')
save('ffg')
for obs in [0,1]:
 init(338)
 text(18,165,'u')
 if obs:
  line((36,165),(54,165),(54,45),(661,45),arrow=False)
  line((117,286),(874,286),arrow=False)
 else:
  line((36,165),(89,165));node(110,165,'Σ',21)
  line((110,66),(110,144));line((110,66),(901,66),arrow=False)
  line((357,270),(942,270),(942,186));node(942,165,'Σ',21)
 for j in range(6):
  x=176+j*136
  if obs:
   node(x-59,165,'Σ',18)
   if j:line((x-108,165),(x-77,165))
   line((x-41,165),(x-28,165))
   for y,sg,v in [(45,1,[700,920,463,105,9,0][j]),(286,-1,[-275,-565,-476,-235,-73,-13][j])]:
    if not v:continue
    line((x-59,y),(x-59,165-sg*18));box(x-59,(y+165)//2,str(v).replace('-','−'),68)
  else:
   line((131 if j==0 else x-108,165),(x-28,165))
   line((x+45,165),(x+45,66));box(x+45,110,'−'+str([13,73,235,476,565,275][j]),68)
   if j:line((x+45,165),(x+45,270));box(x+45,238,str([0,9,105,463,920,700][j]),68)
  box(x,165,'1/s',56);text(x+32 if obs else x+16,189 if obs else 201,'z₁₂₃₄₅₆'[0]+'₁₂₃₄₅₆'[j] if obs else 'x'+'₆₅₄₃₂₁'[j],22)
 if obs:
  line((884,165),(963,165));line((919,165),(919,286),(854,286),arrow=False);text(980,165,'y')
 else:
  line((884,165),(901,165),arrow=False) if False else None
  line((884,165),(901,165),arrow=False) if False else line((884,165),(901,165),arrow=False)
  line((963,165),(972,165));text(980,165,'y')
 save('obs' if obs else 'ctrl')

