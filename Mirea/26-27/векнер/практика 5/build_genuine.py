# -*- coding: utf-8 -*-
"""Сборка из pwm.xprt (host) + родные блоки k6(Константа), Ws5 из ex3.xprt.
Константа=1 с t=0 эквивалентна единичной ступеньке. Ws5 -> свои коэффициенты."""
import re, sys

BASE = r'D:\it\little-programs\Mirea\26-27\векнер\практика 5'
toks = re.compile(r'<(/?)(page|object)>')

def page_objects(txt):
    """Список (start,end) прямых объектов первой страницы + конец страницы."""
    p0 = txt.find('<page>')
    pd_, od, cur, page_end = 1, 0, None, None
    objs = []
    for m in toks.finditer(txt, p0 + 6):
        cl = m.group(1) == '/'
        tg = m.group(2)
        if tg == 'page':
            pd_ += -1 if cl else 1
            if pd_ == 0:
                page_end = m.start()
                break
        else:
            if not cl:
                if pd_ == 1 and od == 0:
                    cur = m.start()
                od += 1
            else:
                od -= 1
                if pd_ == 1 and od == 0:
                    objs.append((cur, m.end()))
    return objs, page_end

def obj_field(txt, span, field):
    m = re.search(r'<%s>`([^`]*)`</%s>' % (field, field), txt[span[0]:span[0]+500])
    return m.group(1) if m else None

ex3 = open(BASE + r'\ex3.xprt', 'rb').read().decode('utf-8', 'replace')
eobjs, _ = page_objects(ex3)
frags = {}
for sp in eobjs:
    nm = obj_field(ex3, sp, 'name')
    if nm in ('k6', 'Ws5'):
        frags[nm] = ex3[sp[0]:sp[1]]
assert set(frags) == {'k6', 'Ws5'}, frags.keys()

# --- настраиваем k6: значение 1; Ws5: b=[[13]], a=[[0.3,2.4,2.1,1.9,1.6,0.3]] ---
k6 = frags['k6']
# параметр константы обычно называется 'y' или 'value' — покажем все data name/value
for m in re.finditer(r'<name>`([^`]+)`</name>\s*<caption>`([^`]*)`</caption>.*?<value>`([^`]*)`</value>', k6, re.S):
    print('k6 prop:', m.group(1), '|', m.group(2), '|', m.group(3)[:60])

ws = frags['Ws5']
for m in re.finditer(r'<name>`([^`]+)`</name>\s*<caption>`([^`]*)`</caption>.*?<value>`([^`]*)`</value>', ws, re.S):
    print('ws prop:', m.group(1), '|', m.group(2), '|', m.group(3)[:80])
