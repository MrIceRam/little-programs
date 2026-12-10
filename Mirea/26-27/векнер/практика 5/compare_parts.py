import re

def section(path, tag, ctx=1500):
    data = open(path, encoding='utf-8').read()
    i = data.find(f'<{tag}>')
    if i < 0:
        return None
    return data[i:i+ctx]

print('=== step.xml (from CreateBlock) custom_props ===')
s = section(r'D:\it\little-programs\Mirea\26-27\векнер\практика 5\parts\step.xml', 'custom_props')
print(s[:600] if s else 'ABSENT')
print()
print('=== tofile.xml (pwm) custom_props ===')
s = section(r'D:\it\little-programs\Mirea\26-27\векнер\практика 5\parts\tofile.xml', 'custom_props')
print(s[:2500] if s else 'ABSENT')
print()
print('=== const.xml (pwm) custom_props ===')
s = section(r'D:\it\little-programs\Mirea\26-27\векнер\практика 5\parts\const.xml', 'custom_props')
print(s[:1200] if s else 'ABSENT')
print()
print('=== ws.xml (test) custom_props ===')
s = section(r'D:\it\little-programs\Mirea\26-27\векнер\практика 5\parts\ws.xml', 'custom_props')
print(s[:1200] if s else 'ABSENT')
