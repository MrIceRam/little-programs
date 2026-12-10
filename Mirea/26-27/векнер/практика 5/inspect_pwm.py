import re, os
BASE = r'D:\it\little-programs\Mirea\26-27\векнер\практика 5'
pwm = open(os.path.join(BASE, 'pwm.xprt'), 'rb').read().decode('utf-8', 'replace')

# порты ToFile11
i = pwm.find('ToFile11')
j = pwm.find('</object>', i)
seg = pwm[i:j]
p = seg.find('<ports>')
print('ToFile11 ports:')
print(seg[p:p+900])
print()

# индексы объектов на странице: порядок <object>
names = []
pos = 0
while True:
    s = pwm.find('<object>', pos)
    if s < 0:
        break
    e = pwm.find('</object>', s)
    seg = pwm[s:e]
    m = re.search(r'<name>`([^`]*)`</name>', seg)
    c = re.search(r'<class_name>`([^`]*)`</class_name>', seg)
    names.append((m.group(1) if m else '?', c.group(1) if c else '?'))
    pos = e + 9
for idx, (n, c) in enumerate(names):
    print(idx, n, c)
