import re
data = open(r'D:\it\little-programs\Mirea\26-27\векнер\практика 5\test_scheme.xprt','rb').read().decode('utf-8','replace')
i = data.find('Ws_3')
seg = data[i:i+40000]
j = seg.find('<ports>')
print(seg[j:j+2500])
