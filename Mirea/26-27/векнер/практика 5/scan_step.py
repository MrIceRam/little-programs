import zlib, os, glob

paths = glob.glob(r'C:\SimInTech64\Demo\**\*.prt', recursive=True)
want_step = []
want_file = []
want_ws = []
for p in paths:
    try:
        d = zlib.decompress(open(p, 'rb').read())
    except Exception:
        continue
    txt = d.decode('utf-16', 'ignore')
    if 'Step_source' in txt or 'Ступенька' in txt:
        want_step.append(p)
    if 'tofile' in txt.lower() or 'В файл' in txt:
        want_file.append(p)
    if 'TWs' in txt:
        want_ws.append(p)

print('--- Ступенька ---')
for p in want_step[:8]:
    print(os.path.relpath(p, r'C:\SimInTech64\Demo'))
print('--- В файл ---')
for p in want_file[:8]:
    print(os.path.relpath(p, r'C:\SimInTech64\Demo'))
print('--- TWs ---')
for p in want_ws[:8]:
    print(os.path.relpath(p, r'C:\SimInTech64\Demo'))
