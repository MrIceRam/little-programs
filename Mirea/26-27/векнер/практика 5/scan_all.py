import zlib, re, os, glob

root = r'C:\SimInTech64\Demo'
hits = []
for p in glob.glob(os.path.join(root, '**', '*.prt'), recursive=True):
    try:
        d = zlib.decompress(open(p, 'rb').read())
    except Exception:
        continue
    txt = d.decode('utf-16', 'ignore')
    if 'передаточн' in txt.lower() or 'Передаточная' in txt:
        libs = sorted(set(re.findall(r'[A-Za-z0-9_]+\.(?:csl|dll|xcsl)@[A-Za-z0-9_@.\-]+', txt)))
        hits.append((p, libs))

for p, libs in hits[:25]:
    print(os.path.relpath(p, root))
    print('   ', libs)
