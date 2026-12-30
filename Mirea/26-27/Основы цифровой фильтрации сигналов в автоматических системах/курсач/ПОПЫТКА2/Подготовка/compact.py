from pathlib import Path
import docx,pymupdf as fitz,re,zipfile
base=Path('КР19_аналитически');src=base/'Оськин_19_SimInTech.docx';out=Path('КР19_30_страниц')
d=docx.Document(src);P=d.paragraphs
def val(i):return ''.join(P[i]._p.xpath('.//w:t/text()|.//m:t/text()'))
from docx.shared import Cm,Pt
from docx.oxml import OxmlElement as O
from docx.oxml.ns import qn
from docx.enum.text import WD_ALIGN_PARAGRAPH as J
from copy import deepcopy
from docx.enum.table import WD_TABLE_ALIGNMENT as TA,WD_CELL_VERTICAL_ALIGNMENT as VA
from docx.text.paragraph import Paragraph
out.mkdir(exist_ok=True)
file=out/'Оськин_19_краткая.docx'
old=d._element.body[-1]
P[54]._p.get_or_add_pPr().append(deepcopy(old))
s=d.sections[-1];s.top_margin=Cm(1.55);s.bottom_margin=Cm(1.65);s.left_margin=Cm(2.1);s.right_margin=Cm(1.3);s.footer_distance=Cm(.8)
def rem(p):
 if p.getparent() is not None:p.getparent().remove(p)
def resize(i,w):
 for sh in P[i]._p.xpath('.//wp:inline'):
  el=sh.xpath('wp:extent')[0];ratio=int(el.get('cy'))/int(el.get('cx'))
  for node in [el]+sh.xpath('.//a:xfrm/a:ext'):
   node.set('cx',str(int(Cm(w))));node.set('cy',str(int(Cm(w)*ratio)))
def font(p,sz):
 for r in p.runs:r.font.size=Pt(sz)
def fmt(p,before=0,after=1,line=1.0):
 f=p.paragraph_format;f.space_before=Pt(before);f.space_after=Pt(after);f.line_spacing=line
 f.page_break_before=False;f.keep_with_next=False;f.keep_together=False;f.widow_control=False
def text(i,t):
 p=P[i];p.runs[0].text=t
 for r in p.runs[1:]:r.text=''
def move(i,before):
 P[before]._p.addprevious(P[i]._p)
def heading(p,new=False,sz=12):
 fmt(p,4,3,1.04);font(p,sz);p.paragraph_format.page_break_before=new
 for r in p.runs:r.bold=True
def mathsize(p,sz):
 for r in p._p.xpath('.//m:r|.//m:ctrlPr'):
  pr=r.find(qn('w:rPr'))
  if pr is None:
   pr=O('w:rPr');r.insert(1 if r.find(qn('m:rPr')) is not None else 0,pr)
  e=pr.find(qn('w:sz'))
  if e is None:e=O('w:sz');pr.append(e)
  e.set(qn('w:val'),str(round(sz*2)))
def tiny(p):
 fmt(p,1,1);p.alignment=J.CENTER;p.paragraph_format.first_line_indent=Cm(0);font(p,2)
for t in d.tables[1:]:
 t.alignment=TA.CENTER
 for row in t.rows:
  row.height=None
  for c in row.cells:
   for p in c.paragraphs:
    fmt(p,1,1);font(p,10.5)
starts=[55,67,101,130,171,205,238,272,308,340,381,420,432,444,480,494,532,525,563,584,602,625,650,664,677]
for i in range(55,len(P)):
 p=P[i];new=p.paragraph_format.page_break_before
 if p._p.xpath('.//w:drawing'):tiny(p)
 elif p._p.xpath('.//m:oMath'):
  fmt(p,1,1);mathsize(p,11.5)
 elif p.style.name.startswith('Заголовок'):
  heading(p,False,14 if 'первого' in p.style.name else 12.5)
 elif p.text.startswith('Рисунок'):
  fmt(p,1,2);font(p,10);p.alignment=J.CENTER
 elif p.text.startswith('Таблица'):
  fmt(p,3,2);font(p,11)
 elif new or i in [281,522,678]:
  heading(p)
 else:
  fmt(p,0,2,1.065);font(p,12 if i<671 else 11)
 if i in starts and i!=55:p.paragraph_format.page_break_before=True
def grid(anchor,cols):
 t=d.add_table(rows=1,cols=cols);t.autofit=False;t.alignment=TA.CENTER
 anchor.addprevious(t._tbl)
 for c in range(cols):
  t.columns[c].width=Cm(17.5/cols);t.cell(0,c).width=Cm(17.5/cols)
  t.cell(0,c).vertical_alignment=VA.TOP
 m=O('w:tblCellMar');t._tbl.tblPr.append(m)
 for k in ['top','left','bottom','right']:
  x=O('w:'+k);x.set(qn('w:w'),'36' if k in ['left','right'] else '0');x.set(qn('w:type'),'dxa');m.append(x)
 return t
def pair(i,j,w,at=None):
 t=grid(P[i if at==None else at]._p,2)
 for k,num in enumerate([i,j]):
  resize(num,w[k] if isinstance(w,list) else w)
  cell=t.cell(0,k);rem(cell.paragraphs[0]._p)
  for n in [num,num+1]:cell._tc.append(P[n]._p)
  font(P[num+1],9.5)
 return t
pair(72,75,[5.8,7.65],at=77)
resize(111,6.7)
pair(155,166,6.35,at=168)
resize(201,6.75)
for i,j,h in [(421,423,425),(427,429,431),(433,435,437),(439,441,443),(469,471,473),(475,477,479)]:
 t=pair(i,j,6.3)
 if i>=469:
  before=432 if i==469 else 444
  move(i-1,before);P[before]._p.addprevious(t._tbl);move(h,before)
text(467,'На графиках импульсных характеристик непрерывная линия показывает весовую функцию прототипа. Высота каждого вертикального отрезка равна h[n]/Tд.')
resize(445,7.3)
resize(483,8.35)
pair(489,492,8.25,at=494)
pair(496,500,8.35,at=502)
resize(505,7.7)
resize(523,10.4)
resize(537,12.4);resize(552,12.4)
for i in [*range(532,541),*range(548,556)]:
 if i!=533:move(i,525)
move(533,563)
# Страницы графиков
def addline(at,s,sz=11,bold=False,new=False,center=False):
 p=P[at].insert_paragraph_before(s,style=P[56].style);fmt(p,3,3,1.05)
 p.paragraph_format.first_line_indent=Cm(0 if bold or center else 1)
 p.alignment=J.CENTER if center else J.LEFT if bold else J.JUSTIFY
 p.paragraph_format.page_break_before=new
 for r in p.runs:r.font.size=Pt(sz);r.bold=bold
 return p
def row(at,ids,w,caption):
 p=P[at].insert_paragraph_before('',style=P[56].style)
 count=0
 for i in ids:
  resize(i,w)
  for rr in list(P[i]._p.xpath('./w:r[w:drawing]')):
   if count:p.add_run('   ').font.size=Pt(5)
   p._p.append(rr);count+=1
 tiny(p)
 for r in p.runs:
  if r.text:r.font.size=Pt(5)
 cap=addline(at,'Рисунок 2.0 – '+caption,10,False,False,True)
 cap.style=P[527].style;fmt(cap,1,4,1.0)
 return cap
for f,ids in [(10,[525,541,556]),(55,[563,570,577]),(120,[584,590,596])]:
 for k,(i,lab) in enumerate(zip(ids,['блок передаточной функции','прямая форма','каноническая форма'])):
  if k==0:
   text(i,'Фильтрация синусоиды с шумом при '+str(f)+' Гц')
   addline(i+1,'Слева показаны входной и выходной сигналы во времени, в центре — спектр входа, справа — спектр выхода. Частотная шкала охватывает диапазон от 0 до 280 Гц.',11.5)
  else:rem(P[i]._p)
  row(i+1,[i+1,i+5 if f!=120 else i+3],5.54,str(f)+' Гц, '+lab+'. Сигналы и спектры входа и выхода')
  if f==120:move(i+5,i+1)
 if f==55:addline(584,'Гармоника 55 Гц находится вблизи частоты среза. Во всех трёх реализациях её амплитуда снижается примерно до 70 % от входной. Максимум спектра остаётся на частоте генератора, а высокочастотные составляющие шума ослабляются.',12)
addline(602,'Спектры вблизи частоты входной синусоиды',13,True,True)
addline(602,'В каждом ряду слева направо показаны блок W(z), прямая и каноническая формы. Увеличение масштаба не меняет шаг по частоте, равный 0,546875 Гц.',11.5)
for f,ids,top in [(10,[528,544,559],45),(55,[566,573,580],130)]:
 for col,side in [(0,'входа'),(1,'выхода')]:
  if col==0:
   for i in ids:
    pp=P[i].insert_paragraph_before('',style=P[56].style)
    resize(i,5.25)
    pp._p.append(P[i]._p.xpath('./w:r[w:drawing]')[1])
    P.append(pp)
  row(602,ids if col==0 else [len(P)-3,len(P)-2,len(P)-1],5.25,'Спектры '+side+' при '+str(f)+' Гц в диапазоне от 0 до '+str(top)+' Гц')
for i in [525,541,556,563,570,577,584,590,596]:
 for n in range(i+1,i+(5 if i>=584 else 7)):rem(P[n]._p)
resize(615,6.9)
pair(626,638,7.4,at=628)
text(625,'Опыты 2 и 3. Частоты 55 и 120 Гц')
text(637,'Расчёт для 120 Гц')

# Приложение
tab=grid(P[678]._p,2)
for k,ids in enumerate([[678,679,680,681,687,688,689],[682,683,684,685,686,690]]):
 cell=tab.cell(0,k);rem(cell.paragraphs[0]._p)
 for i in ids:
  p=P[i];cell._tc.append(p._p)
  p.paragraph_format.first_line_indent=Cm(0)
  if i in (680,684,686,689):
   fmt(p,1,2,Pt(9.6));font(p,8.5)
  elif i in (678,682,687):heading(p,False,10.5)
  else:fmt(p,1,3,1.0);font(p,10);p.alignment=J.LEFT
p=d.add_paragraph();fmt(p,0,0,Pt(1))
# Подписи
num=0
for pe in d._element.body.xpath('.//w:p'):
 p=Paragraph(pe,d._body)
 if re.match(r'^Рисунок 2[.]\d+',p.text):
  num+=1
  p.runs[0].text=re.sub(r'^Рисунок 2[.]\d+[а-я]?',f'Рисунок 2.{num}',p.text)
  for r in p.runs[1:]:r.text=''
print('figures',num,'pictures',len(d.inline_shapes),'math',len(d._element.xpath('.//m:oMath')))

def drop(*ids):
 for i in ids:rem(P[i]._p)
def join(i,j):
 a,b=[P[n]._p.xpath('.//m:oMath')[0] for n in (i,j)]
 r=O('m:r');t=O('m:t');t.set(qn('xml:space'),'preserve');t.text='       ';r.append(t);a.append(r)
 for el in list(b):a.append(el)
 drop(j)
def small(a,b,tx=11.5,ma=11):
 for p in P[a:b+1]:
  if p._p.xpath('.//m:oMath'):
   mathsize(p,ma);f=p.paragraph_format;f.space_before=Pt(0);f.space_after=Pt(.5)
  elif p.style.name==P[56].style.name and p.text and not p._p.xpath('.//w:drawing') and not p.runs[0].bold:
   f=p.paragraph_format;f.line_spacing=1.;f.space_after=Pt(1);font(p,tx)
for a,b in [(70,71),(81,82),(84,85),(91,92),(104,105),(120,121),(135,136),(153,154),(210,211),(222,223),(228,229),(240,241),(250,251),(262,263),(265,266),(345,346),(350,351),(355,356),(383,384),(385,386),(387,388),(403,404),(508,509),(517,518)]:
 join(a,b)
small(67,419)
small(480,524)
small(602,624,12)
text(116,'Подставим s = jω, где ω = 2πf, и умножим дробь на сопряжённое выражение в числителе и знаменателе.')
text(119,'Обозначим квадрат модуля знаменателя через D(ω). Тогда')
text(125,'Фаза зависит от знака действительной части. Границу между квадрантами найдём из условия 1 − Aω² = 0.')
text(128,'При f = 0 имеем M = 1 и φ = 0°. При больших ω модуль убывает как 1/(Aω²), фаза стремится к −180°.')
text(129,'Ниже 100,17 Гц запаздывание по фазе меньше 90°, выше — больше 90°.')
text(113,'Полюса вещественны и отрицательны. Свободное движение затухает без колебаний. Конечных нулей нет. Постоянные времени равны')
drop(110)
resize(111,5.75)
text(131,'Реакцию на единичный импульс при нулевых начальных условиях найдём обратным преобразованием Лапласа.')
text(133,'Приведём дроби к общему знаменателю и приравняем коэффициенты.')
text(141,'При t = 0 имеем w(0) = 0. В точке максимума производная равна нулю.')
text(145,'После максимума отклик убывает. Площадь под кривой равна W(0) = 1.')
text(148,'Положим X = 1 − Aω² и Y = Bω. При 55 Гц подстановка даёт')
text(158,'Поэтому частота среза немного выше 55 Гц.')
text(160,'При 120 Гц X < 0, поэтому фазу отсчитываем от −180°.')
text(168,'При 10 Гц получаем ω = 62,832 рад/с, X ≈ 0,99003 и Y ≈ 0,22111. Отсюда M ≈ 0,98578 и φ ≈ −12,59°.')
P[168].paragraph_format.page_break_before=True
drop(159,170)
for i in [155,166]:resize(i,5.6)
# импульсный график и числа рядом
def side(at,left,right,w1,w2):
 t=grid(P[at]._p,2)
 for k,nums,w in [(0,left,w1),(1,right,w2)]:
  c=t.cell(0,k);t.columns[k].width=Cm(w);c.width=Cm(w);rem(c.paragraphs[0]._p)
  c.vertical_alignment=VA.CENTER
  for i in nums:c._tc.append(P[i]._p)
text(194,'Подставим в w(t) время в секундах.')
text(203,'За 10 мс отклик снижается до 5,7 % максимума.')
drop(197)
resize(201,6.0);font(P[202],9.5)
side(194,[194,195,196,198,199,200,203,204],[201,202],11,6.5)
small(194,204,11,10)
text(208,'При M(0) = 1 частоту среза найдём из условия M²(ωср) = 1/2.')
text(212,'Обозначим x = ω² и L = B² − 2A. Получим уравнение A²x² + Lx − 1 = 0.')
text(219,'Так как x = ω² ≥ 0, берём первый корень.')
text(227,'Выберем частоту дискретизации в пять раз выше частоты среза и округлим до 280 Гц.')
text(230,'Уменьшим период вдвое и втрое. Частота Найквиста в каждом режиме равна Fд/2.')
text(235,'При q = z⁻¹ нормированная передаточная функция имеет вид')
text(237,'Коэффициенты округляем до восьми знаков только при записи результата.')
drop(225)
text(253,'Отклик ИИХ начинается с задержкой на один отсчёт. При q = 1 усиление равно 0,68395. Дополнительная нормировка изменила бы амплитуду отклика.')
drop(279,288)
text(305,'При x[0] = 1, x[n] = 0 для n > 0 и нулевых начальных условиях имеем y[0] = 0. Тогда')
text(357,'При Fд = 280 Гц выполняется 2Fд < |s₂|. Поэтому z₂ < 0 и соответствующая составляющая отклика меняет знак при каждом шаге.')
text(359,'У всех фильтров |zₖ| < 1. При уменьшении шага полюса билинейного фильтра приближаются к точке z = 1 изнутри единичной окружности.')
text(364,'Разделим обе части дроби на q. При θ = ωTд получим')
text(373,'Уровень среза равен 0,68395/√2 ≈ 0,48363. Учитывая множители (1 − uq)(1 − vq) в знаменателе и обозначив c = cos θ, получим')
drop(341)
text(382,'Для каждого режима подставим Eₖ = exp(−jωTдₖ) в соответствующую передаточную функцию.')
text(389,'Из билинейной замены следует связь между цифровой частотой f и частотой прототипа.')
text(391,'Вблизи нуля тангенс близок к аргументу. Вблизи частоты Найквиста он быстро растёт, что смещает частоту среза. Обратная замена даёт')
drop(392)
text(398,'При Fд = 560 Гц и f = 55 Гц вычислим модуль и фазу по формулам раздела 2.3.')
text(410,'Проверим результат при 55 Гц по коэффициентам фильтра. Разделим числитель и знаменатель H₂ на q = exp(−jθ), где θ = 2πf/Fд. Учтём b₀ = b₂ и b₁ = 2b₀.')
text(419,'При амплитуде входа 3 В получаем 3 · 0,700456 ≈ 2,10137 В. Это на 0,03777 В меньше, чем у аналоговой цепи.')
small(340,419,11,10.5)
for i in [421,423,427,429,433,435,439,441,469,471,475,477]:resize(i,5.97)
resize(445,6.5);small(448,467,11.5,11)
resize(483,7.3)
text(482,'Сумма синусоиды и нормального шума одновременно поступает на блок передаточной функции, в прямую и в каноническую структуры. Во всех трёх ветвях используется билинейный фильтр при Fд = 560 Гц.')
text(485,'Период квантования Tд₂ = 1/560 с. Постоянный шаг интегрирования h = Tд₂/2 обеспечивает два шага на каждый период [5].')
text(488,'Амплитуда синусоиды равна 3 В, начальная фаза — 0°. Для 55 Гц имеем ω = 2π · 55 ≈ 345,575 рад/с.')
text(491,'Шум с нулевым средним и среднеквадратическим отклонением 0,25 В обновляется раз за период квантования.')
text(495,'Задержка хранит один отсчёт. Начальные значения нулевые. Инициализация по входам отключена.')
text(498,'Коэффициенты блока W(z) задаём по возрастанию степеней q со знаками знаменателя.')
text(504,'На входе и на трёх выходах используем одинаковые блоки спектральной плотности.')
text(507,'При N = 1024 отсчётах и Fд = 560 Гц получим')
text(510,'За 5 с укладываются две полные серии. Верхняя граница спектра равна 280 Гц.')
text(514,'К синусоиде амплитудой 3 В на частотах 10, 55 и 120 Гц добавим шум ξ[n].')
text(516,'Ожидаемая амплитуда гармоники на выходе равна 3|H|.')
text(520,'Красная линия показывает вход, зелёная — выход. Масштаб спектров выбирается автоматически.')
drop(502,512,521)
for i in range(522,525):move(i,532)
P[522].paragraph_format.page_break_before=True
P[532].paragraph_format.page_break_before=False
resize(523,10);resize(537,11.35);resize(552,11.35)
small(532,555,11.5,11)
text(539,'Сверху хранятся два прошлых входа, снизу — два выхода. Сумматор вычитает последние два слагаемых, поэтому при a₁ < 0 коэффициент при y[n−1] положителен.')
text(554,'Две ячейки памяти используются и в обратной связи, и в выходной сумме. Прямой форме нужны четыре ячейки.')
drop(540)
resize(615,6.5)


text(69,'Для варианта 19 выбрана схема 1 [1]. Номиналы элементов равны')
text(148,'При f = 55 Гц подставим X = 1 − Aω² и Y = Bω в выражения для модуля и фазы.')
text(131,'Применим обратное преобразование Лапласа к разложению на простые дроби.')
text(158,'Уровень 1/√2 достигается немного выше 55 Гц.')
text(160,'Для f = 120 Гц учтём отрицательный знак X.')
text(145,'После максимума отклик убывает. Его интеграл равен W(0) = 1.')
text(102,'Приравняем знаменатель W(s) к нулю.')
text(357,'При 280 Гц имеем 2Fд < |s₂|, поэтому z₂ < 0 и соответствующая составляющая меняет знак.')
text(359,'У всех фильтров |zₖ| < 1. При уменьшении шага полюса билинейного фильтра стремятся к z = 1.')
text(362,'Положим q = exp(−jωTд). При Fд = 280 Гц имеем')
text(373,'Уровню среза 0,68395/√2 ≈ 0,48363 при c = cos θ соответствует уравнение')
for i in [340,360,361]:P[i].paragraph_format.space_after=Pt(1)
for i in [*range(650,664),*range(665,670),*range(671,677)]:
 p=P[i];f=p.paragraph_format;f.space_after=Pt(4);f.space_before=Pt(2);f.line_spacing=1.16
 if not p._p.xpath('.//m:oMath') and not p.text.startswith('Таблица'):font(p,12 if i>=664 else 13)
for tb in [tb for tb in d.tables if len(tb.rows)==4 and len(tb.columns)==5][-2:]:
 for c in tb.rows:
  for cell in c.cells:
   for p in cell.paragraphs:font(p,11);fmt(p,3,3)
for i in [65,66,56,57,58,59,60,62,63,64]:P[i].paragraph_format.line_spacing=1.16
for i in [678,682,687]:font(P[i],10)


P[171].paragraph_format.page_break_before=False
for i in [425,431,473]:font(P[i],11.5);P[i].paragraph_format.line_spacing=1.0


P[303]._p.xpath('.//m:t')[0].text='y[n] = 0,50382942x[n-1] + 0,27023844y[n-1] - 0,00688245y[n-2].'
drop(304)
for i in [422,424,428,430,434,436,440,442]:
 text(i,P[i].text.replace('прототипа и цифрового фильтра при','двух фильтров при'))
for i in [472,476,478]:
 text(i,P[i].text.replace('Билинейная модель и прототип при','ИПФ билинейного фильтра,'))
text(73,'Рисунок 2.1 – Исходная схема RC-цепи')
text(617,'На период приходится 56 отсчётов. При m = 14 проходит четверть периода, поэтому C = y[14]. В моменты 4,000 и 4,025 с получаем')
text(624,'При 10 Гц амплитуда на выходе почти равна входной.')
text(638+1,'Рисунок 2.44 – Выход и вход при 120 Гц без шума')
text(627,'Рисунок 2.43 – Вход и выход при 55 Гц без шума')
text(639,'Рисунок 2.44 – Вход и выход при 120 Гц без шума')
text(520,'На осциллограммах вход показан красным, выход — зелёным. Масштаб спектров выбирается автоматически.')

# tweaks
d.save(file)
