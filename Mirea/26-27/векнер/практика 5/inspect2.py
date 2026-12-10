import re, os
BASE = r'D:\it\little-programs\Mirea\26-27\векнер\практика 5'
pwm = open(os.path.join(BASE, 'pwm.xprt'), 'rb').read().decode('utf-8', 'replace')

# полный список объектов с индексами
pos = 0
idx = 0
tofile_idx = None
tofile_wire = None
while True:
    s = pwm.find('<object>', pos)
    if s < 0:
        break
    e = pwm.find('</object>', s) + len('</object>')
    seg = pwm[s:e]
    m = re.search(r'<name>`([^`]*)`</name>', seg)
    c = re.search(r'<class_name>`([^`]*)`</class_name>', seg)
    n = m.group(1) if m else '?'
    cl = c.group(1) if c else '?'
    if n == 'ToFile11':
        tofile_idx = idx
        print('ToFile11 at index', idx)
    if cl == 'Математическая связь':
        em = re.search(r'<end_bl_name>`([^`]*)`</end_bl_name>', seg)
        sm = re.search(r'<start_bl_name>`([^`]*)`</start_bl_name>', seg)
        print(f'wire[{idx}]: {sm.group(1) if sm else "?"} -> {em.group(1) if em else "?"}')
        if em and em.group(1) == 'ToFile11':
            tofile_wire = idx
            print('  ^^ this wire feeds ToFile11')
    idx += 1
    pos = e
print('total objects:', idx)
