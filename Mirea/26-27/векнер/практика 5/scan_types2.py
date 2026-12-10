import zlib, re, os, glob

paths = glob.glob(r'C:\SimInTech64\Demo\**\*.prt', recursive=True)
seen = {}
for p in paths:
    try:
        d = zlib.decompress(open(p, 'rb').read())
    except Exception:
        continue
    txt = d.decode('utf-16', 'ignore')
    for m in re.finditer(r'([A-Za-z0-9_]+\.(?:dll|csl))\r\n([A-Za-z][\w]*)\s*耀?([^耀\x00\r\n]{3,60})', txt):
        lib, cls, cap = m.groups()
        key = (lib, cls)
        if key not in seen and '耀' not in cap:
            seen[key] = (cap.strip(), os.path.basename(p))

for (lib, cls), (cap, fname) in sorted(seen.items(), key=lambda x: (x[0][0], x[0][1])):
    print(f'{lib:22s} {cls:28s} {cap}')
