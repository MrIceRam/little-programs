import re

pwm = open(r'D:\it\little-programs\Mirea\26-27\векнер\практика 5\pwm.xprt','rb').read().decode('utf-8','replace')
mine = open(r'D:\it\little-programs\Mirea\26-27\векнер\практика 5\scheme_run.xprt',encoding='utf-8').read()

def kv(text):
    hp = text[:text.find('<page>')]
    out = {}
    for m in re.finditer(r'<([a-zA-Z_0-9]+)>`([^`]*)`</\1>', hp):
        out[m.group(1)] = m.group(2)
    return out

kp = kv(pwm)
km = kv(mine)
keys = sorted(set(kp) | set(km))
for k in keys:
    a, b = kp.get(k, '-'), km.get(k, '-')
    if a != b:
        print(f'{k:25s} pwm={a[:60]:60s} mine={b[:60]}')
