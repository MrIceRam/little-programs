import re

pwm = open(r'D:\it\little-programs\Mirea\26-27\векнер\практика 5\pwm.xprt','rb').read().decode('utf-8','replace')
mine = open(r'D:\it\little-programs\Mirea\26-27\векнер\практика 5\scheme_run.xprt',encoding='utf-8').read()

def tags(text):
    return re.findall(r'<([a-zA-Z_0-9]+)>', text)

hp = pwm[:pwm.find('<page>')]
hm = mine[:mine.find('<page>')]
tp = tags(hp)
tm = tags(hm)
setp, setm = set(tp), set(tm)
print('только в pwm:', sorted(setp - setm))
print('только в mine:', sorted(setm - setp))
print()
print('pwm head len:', len(hp), 'mine head len:', len(hm))
