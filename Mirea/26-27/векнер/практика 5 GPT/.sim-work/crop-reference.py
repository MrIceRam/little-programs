from PIL import Image,ImageOps
from pathlib import Path
w=Path('.sim-work')
raw=Image.open(w/'reference-scheme-raw.png').convert('RGB')
top=raw.crop((34,208,802,517))
mikh=raw.crop((61,524,1132,1032))
mikh.save(w/'reference-mikh-scheme.png')
graph=Image.open(w/'reference-TimePlot-live.png').convert('RGB').crop((23,135,1566,846))
g=graph.resize((768,354),Image.Resampling.LANCZOS)
p=Image.new('RGB',(768*2+10,386),'white')
p.paste(top,(0,(386-top.height)//2))
p.paste(g,(778,16))
p.save(w/'reference-step-pair.png')

