import zlib, re, os, glob

paths = glob.glob(r'C:\SimInTech64\Demo\Автоматика и математика\**\*.prt', recursive=True)
seen = {}
for p in paths:
    try:
        d = zlib.decompress(open(p, 'rb').read())
    except Exception:
        continue
    txt = d.decode('utf-16', 'ignore')
    # паттерн: $(Root)\mbtylib.dll@block  <lib> <\n> <Tclass> <caption>
    for m in re.finditer(r'\$\(Root\)\\mbtylib\.dll@block\s*([A-Za-z0-9_]+\.(?:dll|csl))\s*\n?\s*(T[A-Za-z0-9_]+)\s*([А-Яа-яA-Za-z0-9_ .()\-]+)', txt):
        lib, cls, cap = m.group(1), m.group(2), m.group(3).strip()
        key = (lib, cls)
        if key not in seen:
            seen[key] = (cap, os.path.basename(p))

for (lib, cls), (cap, fname) in sorted(seen.items(), key=lambda x: (x[0][0], x[0][1])):
    print(f'{lib:20s} {cls:25s} {cap:45s} [{fname}]')
