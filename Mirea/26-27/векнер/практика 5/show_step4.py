import re

def find_object_xml(path, class_name):
    data = open(path, 'rb').read().decode('utf-8', 'replace')
    # разбить на объекты верхнего уровня
    objs = re.split(r'\n  <object>\n', data)
    for seg in objs:
        m = re.search(r'<class_name>`([^`]*)`</class_name>', seg[:3000])
        if m and class_name.lower() in m.group(1).lower():
            j = seg.find('<custom_props>')
            if j >= 0:
                k = seg.find('</custom_props>')
                return seg[j:k]
            return 'NO custom_props'
    return None

print('=== Ступенька (vdp) ===')
print(find_object_xml(r'D:\it\little-programs\Mirea\26-27\векнер\практика 5\vdp.xprt', 'Ступенька')[:2500])
print()
print('=== В файл (pwm) ===')
r = find_object_xml(r'D:\it\little-programs\Mirea\26-27\векнер\практика 5\pwm.xprt', 'В файл')
print(r[:2500] if r else 'not found')
