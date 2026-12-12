import xml.etree.ElementTree as E,os
root=E.parse('demo.xprt')
p=root.find('project')
q=p.find('page')
for a in list(q):
 if a.tag in ('object','signal_list','script','name','count'):q.remove(a)
for a in p.findall('layers/layer/parameters/data')[:16]: print(a.findtext('name'),a.findtext('value'))
print([i.tag for i in p][-15:])
root.write('blank.xprt',encoding='utf-8',xml_declaration=True)
names=['Ступенька','Переменные состояния','Передаточная функция общего вида','Временной график','Сумматор','Усилитель','Интегратор','Мультиплексор','Комментарий','Надпись','Передаточная функция']
open('make.txt','w',encoding='cp1251').write(''.join(f'b{i}=createblock(getcurrentprojectid,"{v}");\n' for i,v in enumerate(names))+'savescreenshot("'+os.path.abspath("test.png")+'",2);')

