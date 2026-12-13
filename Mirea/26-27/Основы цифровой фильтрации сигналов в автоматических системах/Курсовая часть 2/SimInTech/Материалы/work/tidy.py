from pathlib import Path
src=Path('work/cleanreport.py').read_text('utf8')
src=src[:src.index("p('МИНОБР")]+"doc.add_paragraph()\n"+src[src.index("head('1."):]
src=src[:src.index("p('Воспроизведение")]+"""p('Сравнение методов',15,0,True)
p('На частоте 20 Гц разница между выходными амплитудами составляет 0,0012 В. На частоте 400 Гц билинейное преобразование даёт на 0,51 дБ большее подавление. Метод инвариантной импульсной характеристики точнее воспроизводит отсчёты аналогового импульсного отклика, поскольку они непосредственно задают его коэффициенты.',13)
"""+src[src.index("p('Использованные материалы"):]
src=src.replace('Схемы проекта RC19.prt','Моделирование в SimInTech').replace('Приложение А. Каноническая реализация','Приложение А (продолжение)').replace('В каждой половине листа два источника формируют одинаковый тестовый сигнал. Для сопоставления методов при другой частоте необходимо изменить соответствующий генератор в обеих половинах.','Левая часть схемы соответствует билинейному преобразованию, правая — методу инвариантной импульсной характеристики. В обеих моделях верхняя ветвь реализует прямую форму, нижняя — каноническую.').replace("doc.save('RC19.docx')","doc.save('Курсовая работа 2.docx')").replace('По результатам первой части','По результатам расчёта варианта № 19 в первой части').replace('Контрольные значения коэффициентов','Коэффициенты разностных уравнений').replace('Использованные материалы','Список использованных источников').replace('DFEBF4','E9EDF1').replace('z.paragraph_format.page_break_before=True','z.style="Heading 1";z.runs[0].font.color.rgb=RGBColor(0,0,0);z.paragraph_format.space_before=Pt(0);z.paragraph_format.page_break_before=True').replace('fmt.line_spacing=1.22','fmt.line_spacing=1.18')
src=src.replace('def table(rows):',"""def fraction(lhs,num,den):
 z=p('',14,1)
 m=OxmlElement('m:oMath')
 def node(tag,par):
  e=OxmlElement('m:'+tag);par.append(e);return e
 def put(par,t):
  node('t',node('r',par)).text=t
 put(m,lhs+' = ')
 f=node('f',m)
 put(node('num',f),num);put(node('den',f),den)
 put(m,'.');z._p.append(m)
def table(rows):
 caption=['Параметры исходной цепи','Амплитуды и коэффициенты передачи','Коэффициенты цифровых фильтров']
 n=len(doc.tables)
 p(f'Таблица {n+1} — {caption[n]}',12,0,False,4).paragraph_format.keep_with_next=True""")
import re
src=re.sub(r"eq\('(H[₁₂]\(z\)) = (.*?)'\)\neq\('/ \((.*?)\)\.'\)",r"fraction('\1','\2','\3')",src)
Path('work/final_report.py').write_text(src,'utf8')
exec(src)
