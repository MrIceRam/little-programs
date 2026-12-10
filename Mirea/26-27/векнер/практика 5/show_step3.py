import re
data = open(r'D:\it\little-programs\Mirea\26-27\векнер\практика 5\vdp.xprt','rb').read().decode('utf-8','replace')
i = data.find('Ступенька')
if i < 0:
    i = data.find('Step_source')
seg = data[max(0,i-500):i+3000]
j = seg.find('custom_props')
if j >= 0:
    k = seg.find('</custom_props>')
    print(seg[j:k+15])
else:
    print('no custom_props found; context:')
    print(seg[:2000])
