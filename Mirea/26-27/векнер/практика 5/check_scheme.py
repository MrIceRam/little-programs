import re
data = open(r'D:\it\little-programs\Mirea\26-27\векнер\практика 5\test_scheme.xprt','rb').read().decode('utf-8','replace')
# проверим что коэффициенты записаны
for tag in ['<name>`a`', '<name>`b`']:
    i = data.find(tag)
    if i >= 0:
        seg = data[i:i+300]
        v = re.search(r'<value>`?([^<]{0,80})', seg)
        print(tag, '->', v.group(1) if v else '?')
# проверим линии связи
for m in re.finditer(r'<object>\s*<name>`(Line[^`]*)`', data):
    seg = data[m.start():m.start()+2500]
    sn = re.search(r'<start_bl_index>`?([^<]{0,20})', seg)
    en = re.search(r'<end_bl_index>`?([^<]{0,20})', seg)
    print(m.group(1), 'start:', sn.group(1) if sn else '-', 'end:', en.group(1) if en else '-')
