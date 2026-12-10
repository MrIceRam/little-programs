import re
data = open(r'D:\it\little-programs\Mirea\26-27\векнер\практика 5\test_out.xprt','rb').read().decode('utf-8','replace')
i = data.find('Ws_3')
seg = data[i:i+40000]
j = seg.find('custom_props')
print(seg[j:j+3000] if j >= 0 else 'no custom_props in segment')
