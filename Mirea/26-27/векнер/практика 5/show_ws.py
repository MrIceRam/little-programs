import re
data = open(r'D:\it\little-programs\Mirea\26-27\векнер\практика 5\test_out.xprt','rb').read().decode('utf-8','replace')
i = data.find('Ws_3')
seg = data[i:i+15000]
for m in re.finditer(r'<data>(.{0,400}?)</data>', seg, re.S):
    d = m.group(1)
    nm = re.search(r'<name>(.{0,60})', d)
    cap = re.search(r'<caption>(.{0,80})', d)
    val = re.search(r'<value>(.{0,140})', d)
    n = nm.group(1) if nm else ''
    c = cap.group(1) if cap else ''
    v = val.group(1) if val else ''
    print(n.strip('`'), '|', c.strip('`'), '|', v.strip('`'))
