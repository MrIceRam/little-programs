from pathlib import Path
import zipfile,io,sys,pymupdf as fitz
from lxml import etree as et
import numpy as np
root=Path('КР19')
doc=next(root.glob('*.docx'))
z=zipfile.ZipFile(doc)
assert z.testzip()==None
s=et.fromstring(z.read('word/document.xml'))
assert len(s.findall('.//{*}oMath'))==40
pdf=fitz.open(doc.with_suffix('.pdf'))
assert len(pdf)==26
for l in pdf[3].get_links():
 assert l.get('page',-1)>0,l
print('links', [l['page']+1 for l in pdf[3].get_links()])
print('images',sum(len(p.get_images()) for p in pdf))
for p in pdf:
 assert 'Ошибка!' not in p.get_text()
 assert not any(b[2]>581 for b in p.get_text('blocks'))
dest=Path("КР19_Оськин_отчёт_и_SimInTech.zip")
with zipfile.ZipFile(dest,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=7) as z:
 for file in sorted(root.rglob('*')):
  if file.is_file() and not file.name.startswith('~') and file.suffix.lower() in ['.docx','.pdf','.py','.prt','.dat','.txt','.csv','.png'] and 'mpl' not in file.parts:
   z.write(file,file.as_posix())
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 assert len([n for n in z.namelist() if n.endswith('.prt')])==7
 print(len(z.namelist()),dest.stat().st_size)
 for n in z.namelist():
  if n.endswith('Main19.prt') or n.endswith('Fast19.prt'):
   z.extract(n,'Сборка19/Перенос')

