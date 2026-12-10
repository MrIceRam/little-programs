import zlib, re

p = r'C:\SimInTech64\Demo\Автоматика и математика\Синтез САУ\SimInTech\Пример3.prt'
d = zlib.decompress(open(p, 'rb').read())
txt = d.decode('utf-16', 'ignore')
# найдём упоминания передаточной функции и окрестность
for m in re.finditer('Передаточн', txt):
    s = max(0, m.start()-800)
    print(txt[s:m.end()+1500])
    print('='*100)
