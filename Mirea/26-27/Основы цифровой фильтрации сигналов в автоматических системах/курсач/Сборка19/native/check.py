from pathlib import Path
import zipfile, re, pymupdf as fitz
root=Path("КР19_SimInTech")
note=Path("КР19/Как показать на защите.txt").read_text('utf-8-sig').split('ДОПОЛНИТЕЛЬНАЯ ПРОВЕРКА НА КОМПЬЮТЕРЕ')[0]
note=note.replace('Страницы 15–17 отчёта.','Схемы показаны на страницах 15–17, настройки блоков и знаки сумматоров — на страницах 26–28.').replace('ГДЕ ГРАФИКИ ИЗ ОТЧЁТА',r'''ГДЕ ГРАФИКИ ИЗ ОТЧЁТА

Compare19\Compare19.prt — сравнение характеристик на страницах 7–8, 13–14, 20 и 24–25. Запусти расчёт и открывай графики двойным щелчком по прямоугольнику со значком кривой. В каждом ряду четыре графика слева направо.
1. Полюса, импульсный отклик, АЧХ и ФЧХ аналоговой цепи.
2. ИИХ — АЧХ, ФЧХ, импульсные отклики при 280 и 560 Гц.
3. Билинейный метод — тот же порядок.
4. Обратная разность Эйлера — тот же порядок.
5. Импульсные отклики ИИХ и билинейного фильтра при 1120 Гц, затем выходные спектры билинейного фильтра при 560 и 1120 Гц.

На графиках АЧХ и ФЧХ синяя кривая соответствует аналоговой цепи. Для ИИХ и билинейного метода красная кривая соответствует 280 Гц, зелёная — 560 Гц, фиолетовая — 1120 Гц. На импульсных диаграммах красные линии показывают h[n]/T.''')
note+=r'''КАК ОБНОВИТЬ СОХРАНЁННЫЕ ДИАГРАММЫ

Для обычной защиты достаточно открыть нужную схему и запустить расчёт. Main19, Step19, Fast19, Noise19 и две схемы Эйлера показывают результаты сразу. Compare19 и Plots19 содержат сохранённые массивы. Изменения в других схемах автоматически в них не переносятся.

В обеих папках с диаграммами есть recalc.txt — исходный текст макроса на языке SimInTech в кодировке Windows-1251. Для пересчёта по новым записям работай в копии комплекта. Сохрани структуру папок, имена записей, исходные шаги и время моделирования 5 с. После повторного запуска нужных моделей закрой их. Для установленной на этом компьютере версии SimInTech открой PowerShell в папке Compare19 и выполни строку

& "D:\Programs\SimInTech\SimInTech64\bin\mmain.exe" /desctopisparent /reopen Compare19.prt /projmacros recalc.txt /exit

Открой созданную копию Updated.prt и запусти расчёт. Теоретические кривые соответствуют исходным номиналам варианта 19. Спектры построены по отсчётам с 4 до 5 с без конечной точки. Макрос дополнительно сохраняет численные таблицы. В coeff.dat столбцы соответствуют билинейному методу при 280, 560 и 1120 Гц, ИИХ при тех же частотах и методу Эйлера при 280 и 560 Гц. Строки идут в порядке b₀, b₁, b₂, a₁, a₂, два полюса, передача при нулевой частоте и частота среза.
В таблицах res*.dat столбцы идут в порядке частоты, амплитуд входа и выхода, фаз входа и выхода в градусах, расчётного модуля и фазы, отношения амплитуд и разности фаз. Сравнивай последние два столбца только на частотах ненулевых входных гармоник. Для исходного опыта это 10, 55 и 120 Гц.

Для Plots19 открой PowerShell в папке Plots19 и выполни другую строку

& "D:\Programs\SimInTech\SimInTech64\bin\mmain.exe" /desctopisparent /reopen Plots19.prt /projmacros recalc.txt /exit

Открой Updated19.prt и запусти расчёт. Этот макрос использует записи Main19 и Noise19. АЧХ и ФЧХ рассчитаны по формулам для исходных номиналов.
'''
(root/'Как показать на защите.txt').write_text(note,encoding='utf-8-sig')
doc=next(root.glob('Оськин*.docx'))
with zipfile.ZipFile(doc) as z:
 assert not z.testzip()
 xml=z.read('word/document.xml').decode('utf8')
 assert xml.count('<m:oMath>')==40
 assert not re.search('файл|папк|запусти|python|питон|\\.prt|\\.py\\b|\\.docx|\\.dat\\b|проект[ае]|Main19|Step19|Fast19|Noise19|[А-Яа-я]:\\\\',xml,re.I)
 assert all('TargetMode="External"' not in z.read(n).decode('utf8') for n in z.namelist() if n.endswith('rels'))
p=fitz.open(doc.with_suffix('.pdf'))
assert len(p)==28
assert [l['page']+1 for l in p[3].get_links()]==[5,6,6,7,8,9,9,10,11,12,13,13,14,15,15,16,17,18,19,20,21,22,23,24,26]
for page in p:
 assert 'Ошибка!' not in page.get_text()
 assert not any(b[2]>581 for b in page.get_text('blocks'))
print('pages',len(p),'figures',sum(len(a.get_images()) for a in p))
print('test',sum(f.stat().st_mtime>(root/'SimInTech'/f.parent.name/f.name).stat().st_mtime for f in Path("Сборка19/Перепроверка19").glob("*/*.dat")))
for f in root.glob('SimInTech/*/recalc.txt'):
 assert 'D:\\' not in f.read_text('cp1251')
dest=Path("КР19_SimInTech_Оськин.zip")
with zipfile.ZipFile(dest,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=7) as z:
 for f in sorted(root.rglob('*')):
  if f.is_file() and not f.name.startswith('~') and f.suffix in ['.docx','.pdf','.prt','.dat','.txt']:
   z.write(f,f.as_posix())
with zipfile.ZipFile(dest) as z:
 assert z.testzip()==None
 assert len([n for n in z.namelist() if n.endswith('.prt')])==8
 assert len([n for n in z.namelist() if n.endswith('.dat')])==36
 print(len(z.namelist()),dest.stat().st_size)

