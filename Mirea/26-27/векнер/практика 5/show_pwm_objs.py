import re

data = open(r'D:\it\little-programs\Mirea\26-27\векнер\практика 5\pwm.xprt','rb').read().decode('utf-8','replace')
objs = data.split('<object>')

def show(class_name, maxlen=7000):
    for seg in objs:
        m = re.search(r'<class_name>`([^`]*)`</class_name>', seg[:3000])
        if m and m.group(1) == class_name:
            print('##########', class_name, '##########')
            print('<object>' + seg[:maxlen])
            return
    print('NOT FOUND:', class_name)

show('В файл')
show('Математическая связь', 2500)
show('Часы', 3500)
