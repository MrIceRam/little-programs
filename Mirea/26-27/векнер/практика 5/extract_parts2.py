# -*- coding: utf-8 -*-
"""Правильное извлечение объектов из xprt с учётом вложенности page/object."""
import re, sys

BASE = r'D:\it\little-programs\Mirea\26-27\векнер\практика 5'
toks = re.compile(r'<(/?)(page|object)>')

def extract(path, want_name):
    txt = open(path, 'rb').read().decode('utf-8', 'replace')
    pos = 0
    while True:
        s = txt.find('<object>', pos)
        if s < 0:
            return None
        # имя объекта — в первых 400 символах
        m = re.search(r'<name>`([^`]*)`</name>', txt[s:s+400])
        nm = m.group(1) if m else None
        # найти конец объекта с учётом вложенности
        page_d = 0
        obj_d = 1
        e = None
        for mm in toks.finditer(txt, s + len('<object>')):
            closing = mm.group(1) == '/'
            tag = mm.group(2)
            if tag == 'page':
                page_d += -1 if closing else 1
            else:
                if closing:
                    obj_d -= 1
                    if obj_d == 0 and page_d == 0:
                        e = mm.end()
                        break
                else:
                    obj_d += 1
        if nm == want_name and e:
            return txt[s:e]
        pos = (e or s + 8)

for src, nm, out in [
    ('test_scheme2.xprt', 'Step_source_1', r'parts\step.xml'),
    ('test_scheme2.xprt', 'Ws_3',          r'parts\ws.xml'),
    ('pwm.xprt',          'MBTYWire',      r'parts\wire.xml'),
]:
    frag = extract(BASE + '\\' + src, nm)
    assert frag, (src, nm)
    # баланс
    for tag in ['object', 'page', 'ports']:
        o = len(re.findall(r'<' + tag + r'>', frag))
        c = len(re.findall(r'</' + tag + r'>', frag))
        assert o == c, (nm, tag, o, c)
    open(BASE + '\\' + out, 'w', encoding='utf-8', newline='').write(frag)
    print(out, 'OK len', len(frag))
