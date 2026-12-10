import zlib, os

p = r'C:\SimInTech64\Demo\Автоматика и математика\Элементы ТАУ\Аппроксимация ступеньки рядом Паде\Аппроксимация ступеньки рядом Паде.prt'
d = zlib.decompress(open(p, 'rb').read())
txt = d.decode('utf-16', 'ignore')
idx = txt.find('Паде')
print(txt[idx-500:idx+3000])
