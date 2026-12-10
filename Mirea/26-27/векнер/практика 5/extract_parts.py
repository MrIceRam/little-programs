import re, os

def get_objects(path):
    data = open(path, 'rb').read().decode('utf-8', 'replace')
    objs = []
    pos = 0
    while True:
        i = data.find('<object>', pos)
        if i < 0:
            break
        j = data.find('</object>', i)
        seg = data[i:j + len('</object>')]
        pos = j + len('</object>')
        m = re.search(r'<class_name>`([^`]*)`</class_name>', seg)
        n = re.search(r'<name>`([^`]*)`</name>', seg)
        objs.append((n.group(1) if m or n else '?', m.group(1) if m else '?', seg))
    return data, objs

out = r'D:\it\little-programs\Mirea\26-27\векнер\практика 5\parts'
os.makedirs(out, exist_ok=True)

data_pwm, objs_pwm = get_objects(r'D:\it\little-programs\Mirea\26-27\векнер\практика 5\pwm.xprt')
data_t, objs_t = get_objects(r'D:\it\little-programs\Mirea\26-27\векнер\практика 5\test_scheme2.xprt')

want = [
    (objs_pwm, 'Константа', 'const.xml'),
    (objs_pwm, 'В файл', 'tofile.xml'),
    (objs_pwm, 'Временной график', 'graphic.xml'),
    (objs_pwm, 'Математическая связь', 'wire.xml'),
    (objs_t, 'Передаточная функция общего вида', 'ws.xml'),
    (objs_t, 'Ступенька', 'step.xml'),
]
for objs, cls, fname in want:
    found = [s for n, c, s in objs if c == cls]
    if found:
        with open(os.path.join(out, fname), 'w', encoding='utf-8') as f:
            f.write(found[0])
        print(fname, '<-', cls, len(found[0]), 'bytes')
    else:
        print(fname, 'NOT FOUND', cls)

# печать списка всех имён/классов pwm для справки
print('--- pwm objects ---')
for n, c, s in objs_pwm:
    print(f'{c:35s} {n}')
