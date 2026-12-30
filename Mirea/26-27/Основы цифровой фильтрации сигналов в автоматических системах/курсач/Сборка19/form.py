from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
from lxml import etree as e
import re
out=Path('КР19/Задание_Оськин_КВБО-11-24_19.docx').resolve()
z=ZipFile('Задание на КР_ОЦФ.docx')
d=e.fromstring(z.read('word/document.xml'))
ns=dict(d.nsmap,a='http://schemas.openxmlformats.org/drawingml/2006/main')
w='{'+ns['w']+'}'
b=d.find('.//{*}body')
def ts(i):return b[i].findall('.//{*}t')
def put(i,j,s):
 t=ts(i)[j];t.text=s;t.set('{http://www.w3.org/XML/1998/namespace}space','preserve')
put(14,2,'КВБО-11-24');put(14,5,'Оськин Владислав Андреевич')
put(15,1,'   ');put(15,2,'«Синтез');put(15,3,' цифрового БИХ-фильтра по вариантам»')
put(16,2,' ');put(16,3,' ');put(16,6,'19');put(16,7,', схема № 1')
for t in ts(17):
 t.text={'500 ':'900 ','=2000 Ом,':'= 4900 Ом,','=3,0 мкФ,':'= 1,59 мкФ,','=1,0 мкФ.':'= 0,36 мкФ.'}.get(t.text,t.text)
put(22,1,'Оськин В.А.');put(38,1,'Оськин В.А.')
put(36,0,'«____» _____________ 20__ г.')
put(36,1,'');put(36,2,'')
for i in range(7,24):
 sp=b[i].find('{*}pPr/{*}spacing')
 if sp is None:sp=e.SubElement(b[i].find('{*}pPr'),w+'spacing')
 sp.set(w+'after',str({7:55,8:165,9:60,10:95,11:90,12:80,13:110,14:100,15:100,16:70,17:70,18:130,19:270,20:40,21:255,22:40,23:0}[i]))
 sp.set(w+'before','0')
b[25].find('{*}pPr').insert(1,e.Element(w+'pageBreakBefore'))
for i in [21,23]:
 for t in b[i].findall('.//'+w+'tab'):t.getparent().remove(t)
 jc=b[i].find('{*}pPr/{*}jc')
 if jc is None:
  jc=e.Element(w+'jc')
  b[i].find('{*}pPr').insert(1,jc)
 jc.set(w+'val','right')
put(21,0,'Подпись руководителя       ')
put(21,1,'«____» ___________ 20__ г.')
put(21,2,'')
put(23,1,'Подпись обучающегося         Ф.И.О. исполнителя   ')
for i in [14,15,16,17,22,38]:
 for c in b[i].findall('.//'+w+'color'):
  c.attrib.clear();c.set(w+'val','000000')
 for c in b[i].findall('.//'+w+'highlight'): c.getparent().remove(c)
for i in [18,25,29]:
 for t in ts(i):
  t.text=t.text.replace('определить плюса','определить полюса').replace('характеристики, проведение, построение','характеристики, построение').replace('заключение выводов','формулировка выводов').replace('шум привести','шум. Привести')
for el in d.xpath('//*[@r:embed="rId8"]',namespaces=ns):
 ext=el.xpath('ancestor::a:ext[1]',namespaces=ns)[0];ext.getparent().remove(ext)
for el in d.xpath('//*[@o:gfxdata]',namespaces=ns):
 el.attrib.pop('{'+ns['o']+'}gfxdata')
# The form contains a sample circuit, replace the embedded drawing and crop its white margins in Word.
pic=b[17].find('.//{*}inline')
for a in pic.iter():
 if e.QName(a).localname in ['ext','extent'] and 'cx' in a.attrib:
  a.set('cx','1450000');a.set('cy','956000')
 if e.QName(a).localname=='docPr':a.set('descr','Схема 1. Пассивный RC-фильтр нижних частот.')
fill=pic.find('.//{*}blipFill')
fill.insert(1,e.Element('{'+ns['a']+'}srcRect',l='29600',t='9200',r='6800',b='0'))
rel=e.fromstring(z.read('word/_rels/document.xml.rels'))
for a in list(rel):
 if a.get('Id')=='rId8':rel.remove(a)
 if a.get('Id')=='rId9':a.set('Target','media/scheme1.png')
def dump(o):return e.tostring(o,encoding='UTF-8',xml_declaration=True,standalone=True)
parts={'word/document.xml':dump(d),'word/_rels/document.xml.rels':dump(rel)}
with ZipFile(out,'w',ZIP_DEFLATED) as f:
 for name in z.namelist():
  if name=='word/media/image2.JPG':
   f.writestr('word/media/scheme1.png',Path('курсовая часть 1/img/scheme1_orig.png').read_bytes());continue
  f.writestr(name,parts.get(name,z.read(name)))
exec('p=out\nimport win32com.client as com\napp='+Path('Сборка19/render.py').read_text('utf8').split('app=',1)[1])

