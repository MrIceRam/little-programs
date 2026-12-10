import re
data = open(r'D:\it\little-programs\Mirea\26-27\векнер\практика 5\test_scheme2.xprt','rb').read().decode('utf-8','replace')
i = data.find('Step_source_1')
seg = data[i:i+20000]
j = seg.find('custom_props')
if j >= 0:
    print(seg[j:j+1200])
else:
    print('NO custom_props for step block; segment after object start:')
    print(seg[-2000:])
