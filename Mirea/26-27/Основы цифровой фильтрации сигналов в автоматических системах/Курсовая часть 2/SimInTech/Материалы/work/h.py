import os,re,sys,json
if not os.path.exists('work/h.json'):
 json.dump({f[:-5]:os.path.join(d,f) for d,_,fs in os.walk('D:/Programs/SimInTech/SimInTech64/webhelp') for f in fs if f.endswith('.html')},open('work/h.json','w'))
for k,f in json.load(open('work/h.json')).items():
 if re.fullmatch(sys.argv[1],k):
  t=re.sub(r'\s+',' ',re.sub('<[^>]*>',' ',open(f,encoding='utf8').read()))
  print(k,t[-int(sys.argv[2]):] if int(sys.argv[2]) else '')
