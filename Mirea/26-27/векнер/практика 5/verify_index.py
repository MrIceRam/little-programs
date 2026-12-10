import re, os

BASE = r'D:\it\little-programs\Mirea\26-27\векнер\практика 5'
pwm = open(os.path.join(BASE, 'pwm.xprt'), 'rb').read().decode('utf-8', 'replace')

objs = []
pos = 0
while True:
    s = pwm.find('<object>', pos)
    if s < 0:
        break
    e = pwm.find('</object>', s) + len('</object>')
    seg = pwm[s:e]
    m = re.search(r'<name>`([^`]*)`</name>', seg)
    c = re.search(r'<class_name>`([^`]*)`</class_name>', seg)
    t = re.search(r'<obj_type>`(\d+)`</obj_type>', seg)
    objs.append({'name': m.group(1) if m else '?', 'cls': c.group(1) if c else '?',
                 'type': int(t.group(1)) if t else -1})
    pos = e

# гипотеза: индекс = порядок среди obj_type=100 (блоки)
prims = {}
bidx = 0
name2idx = {}
for o in objs:
    if o['type'] == 100:
        name2idx[o['name']] = bidx
        bidx += 1
print('ToFile11 block-index:', name2idx.get('ToFile11'))
print('Abs_oper1:', name2idx.get('Abs_oper1'), 'kx:', name2idx.get('kx'))

# проверим связи
pos = 0
for o in objs:
    if o['cls'] == 'Математическая связь':
        pass
# найдём wire 13 (Abs_oper1 -> kx) и его start/end индексы
pos = 0
cnt = 0
while True:
    s = pwm.find('<object>', pos)
    if s < 0:
        break
    e = pwm.find('</object>', s) + len('</object>')
    seg = pwm[s:e]
    m = re.search(r'<class_name>`([^`]*)`</class_name>', seg)
    if m and m.group(1) == 'Математическая связь':
        sm = re.search(r'<start_bl_name>`([^`]*)`</start_bl_name>', seg)
        em = re.search(r'<end_bl_name>`([^`]*)`</end_bl_name>', seg)
        si = re.search(r'<start_bl_index>`(-?\d+)`</start_bl_index>', seg)
        ei = re.search(r'<end_bl_index>`(-?\d+)`</end_bl_index>', seg)
        if sm and em:
            print(f"{sm.group(1)}({si.group(1) if si else '?'}) -> {em.group(1)}({ei.group(1) if ei else '?'})  | ожидалось: {name2idx.get(sm.group(1))} -> {name2idx.get(em.group(1))}")
    pos = e
