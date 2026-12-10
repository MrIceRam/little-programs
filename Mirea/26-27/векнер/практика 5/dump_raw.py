import zlib, re

p = r'C:\SimInTech64\Demo\Автоматика и математика\Синтез САУ\SimInTech\Пример3.prt'
d = zlib.decompress(open(p, 'rb').read())
txt = d.decode('utf-16', 'ignore')
for m in re.finditer('TWs', txt):
    s = max(0, m.start()-120)
    seg = txt[s:m.end()+120]
    print(repr(seg))
    print('-'*80)
