from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
import random,math
random.seed(17)
fm.registerFont(TTFont('Hand','C:/Windows/Fonts/segoepr.ttf'))
fm.registerFont(TTFont('Bold','C:/Windows/Fonts/segoeprb.ttf'))
name='ПР 4 — Решение на листке.pdf'
c=canvas.Canvas(name,pagesize=(595,841.33));c.setTitle('ПР 4. Формы Фробениуса и Жордана. Переходная характеристика');c.scale(.595,.595)
ink='#1B3478'
def line(x,y,X,Y,w=1.6,color=ink):
 c.setLineWidth(w);c.setStrokeColor(color);c.line(x,1414-y,X,1414-Y)
for x in range(0,1001,29):line(x,0,x,1414,.6,'#D6E4EF')
for y in range(0,1415,29):line(0,y,1000,y,.6,'#D6E4EF')
line(49,0,49,1414,1,'#F1C7CE')
def t(x,y,s,z=24,mid=False,b=False):
 f='Bold' if b else 'Hand';c.setFont(f,z);c.setFillColor(ink)
 if mid:x-=fm.stringWidth(s,f,z)/2
 for ch in s:
  if ch in '₁₂₃':
   x=t(x,y+5,str('₁₂₃'.index(ch)+1),z*.7);continue
  c.saveState();c.translate(x,1414-y+random.uniform(-.45,.45));c.rotate(random.uniform(-1.6,1.6));c.drawString(0,0,ch);c.restoreState();x+=fm.stringWidth(ch,f,z)
 if x>991:print(s,x)
 return x
def fr(x,y,a,d,z=22,w=0):
 w=max(w,max(fm.stringWidth(s,'Hand',z) for s in (a,d))+14)
 t(x+w/2,y-7,a,z,True);line(x,y,x+w,y-.6);t(x+w/2,y+z+3,d,z,True)
 return x+w
def mat(x,y,rows,ws,z=23,g=36):
 h=len(rows)*g/2;X=x+sum(ws)
 for a,v in [(x,1),(X,-1)]:
  line(a+v*9,y-h,a,y-h);line(a,y-h,a,y+h);line(a,y+h,a+v*9,y+h)
 for i,row in enumerate(rows):
  for j,u in enumerate(row.split()):t(x+sum(ws[:j])+ws[j]/2,y-h+g*(i+.5)+z*.35,u,z,True)
def title(y,s):
 X=t(70,y,s,26,b=True);line(70,y+6,X,y+5,1.25)
t(70,68,'W(s) =',27);fr(174,58,'6','2s³ + 11s² + 13s + 4',24);t(472,68,'=',27);fr(514,58,'3','s³ + 5,5s² + 6,5s + 2',24);t(858,66,'ПР 4',25,b=True)
title(139,'1. Форма Фробениуса')
t(72,182,"y''' + 5,5y'' + 6,5y' + 2y = 3u.         x₁ = y/3,   x₂ = x₁′,   x₃ = x₂′.",23)
t(72,222,'x₁′ = x₂,    x₂′ = x₃,    x₃′ = −2x₁ − 6,5x₂ − 5,5x₃ + u,    y = 3x₁.',23)
t(72,315,'A =');mat(136,306,['0 1 0','0 0 1','−2 −6,5 −5,5'],[70,87,87])
t(416,315,'B =');mat(477,306,['0','0','1'],[50])
t(566,315,'C =');mat(624,306,['3 0 0'],[52]*3);t(840,315,'D = 0')
title(411,'2. Жорданова форма')
t(72,456,'P(s) = s³ + 5,5s² + 6,5s + 2 = (s + 0,5)(s + 1)(s + 4).',24)
t(72,497,'s₁ = −0,5,             s₂ = −1,             s₃ = −4.',24)
t(72,563,'W(s) =');fr(178,553,'k₁','s + 0,5');t(298,563,'+');fr(336,553,'k₂','s + 1');t(434,563,'+');fr(475,553,'k₃','s + 4')
t(72,643,'k₁ =');fr(134,634,'3','0,5 · 3,5',21);t(249,643,'= 12/7,');t(366,643,'k₂ =');fr(430,634,'3','−0,5 · 3',21);t(538,643,'= −2,');t(656,643,'k₃ =');fr(721,634,'3','3,5 · 3',21);t(820,643,'= 2/7.')
t(72,747,'J =');mat(128,738,['−0,5 0 0','0 −1 0','0 0 −4'],[83,62,62])
t(366,747,'Bж =');mat(449,738,['1','1','1'],[47]);t(520,747,'Cж =');mat(600,738,['12/7 −2 2/7'],[81,61,73]);t(845,747,'D = 0')
title(850,'3. Переходная характеристика')
t(72,913,'U(s) = 1/s,     H(s) =');fr(353,903,'W(s)','s');t(444,913,'=');fr(486,903,'3/2','s');t(556,913,'−');fr(590,903,'24/7','s + 0,5');t(704,913,'+');fr(739,903,'2','s + 1');t(825,913,'−');fr(860,903,'1/14','s + 4')
def power(x,y,exp):
 return t(x,y-14,exp,17)
x=t(72,989,'h(t) = 1,5 − (24/7)e',26,b=True);x=power(x,989,'−0,5t');x=t(x,989,' + 2e',26,b=True);x=power(x,989,'−t');x=t(x,989,' − (1/14)e',26,b=True);x=power(x,989,'−4t');t(x+20,989,',    t ≥ 0.',25)
t(72,1035,'h(0) = 0,      h(∞) = W(0) = 6/4 = 1,5.',23)
X=lambda v:145+63*v
Y=lambda v:1342-154*v
line(145,1342,952,1342,2);line(145,1342,145,1060,2)
for v in [-1,1]:
 line(952,1342,937,1342+6*v,2);line(145,1060,145+6*v,1075,2)
t(74,1078,'h(t)',21);t(940,1383,'t, с',20)
for v in [0.5,1,1.5]:
 line(139,Y(v),151,Y(v));t(99,Y(v)+7,str(v).replace('.',',') if v!=1 else '1',20,True)
for v in range(0,13,2):
 line(X(v),1342,X(v),1350);t(X(v),1375,str(v),20,True)
c.setDash([9,7]);line(145,Y(1.5),922,Y(1.5),1.6);c.setDash([])
def h(v):return 1.5-24/7*math.exp(-v/2)+2*math.exp(-v)-math.exp(-4*v)/14
q=c.beginPath();q.moveTo(145,72)
for j in range(1,601):
 v=j/50;q.lineTo(X(v),1414-Y(h(v)))
c.setLineWidth(3.2);c.drawPath(q)
for v in [1,2,4,6,8]:
 c.setFillColor(ink);c.circle(X(v),1414-Y(h(v)),3.6,fill=1,stroke=0)
c.save()
import pypdfium2 as pdf
p=pdf.PdfDocument(name);p[0].render(1.4).to_pil().save('work/preview4.png');p[0].render(3).to_pil().save('ПР 4 — Решение на листке.png')
