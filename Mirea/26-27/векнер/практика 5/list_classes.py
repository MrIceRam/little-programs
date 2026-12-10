import re
for path in [r'D:\it\little-programs\Mirea\26-27\векнер\практика 5\vdp.xprt',
             r'D:\it\little-programs\Mirea\26-27\векнер\практика 5\pwm.xprt',
             r'D:\it\little-programs\Mirea\26-27\векнер\практика 5\ex3.xprt']:
    data = open(path,'rb').read().decode('utf-8','replace')
    names = sorted(set(re.findall(r'<class_name>`([^`]*)`</class_name>', data)))
    print(path.split('\\')[-1], '->')
    for n in names:
        print('   ', n)
    print()
