import re
data = open(r'D:\it\little-programs\Mirea\26-27\векнер\практика 5\test_scheme2.xprt','rb').read().decode('utf-8','replace')
# найти объект со class_name Ступенька
for m in re.finditer(r'<object>', data):
    seg = data[m.start():m.start()+3000]
    if 'Ступенька' in seg:
        print(seg[:3000])
        print('='*80)
        break
