import zlib, re, os, sys

paths = [
 r'C:\SimInTech64\Demo\Автоматика и математика\Элементы ТАУ\Аппроксимация ступеньки рядом Паде\Аппроксимация ступеньки рядом Паде.prt',
 r'C:\SimInTech64\Demo\Автоматика и математика\Элементы ТАУ\Оценивание частотных параметров\Оценивание частотных параметров объекта управления.prt',
 r'C:\SimInTech64\Demo\Автоматика и математика\Элементы ТАУ\Расчет частотных характеристик по переходной характеристике\Расчет частотных характеристик по переходной характеристике.prt',
]
for p in paths:
    print('====', os.path.basename(p))
    d = zlib.decompress(open(p,'rb').read())
    txt = d.decode('utf-16','ignore')
    for m in sorted(set(re.findall(r'[A-Za-z0-9_]+\.(?:csl|dll|xcsl)@[A-Za-z0-9_@.\-]+', txt))):
        print('  ', m)
