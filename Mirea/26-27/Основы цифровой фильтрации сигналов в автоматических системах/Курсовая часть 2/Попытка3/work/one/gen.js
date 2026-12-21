const fs=require('fs');
let t=fs.readFileSync('../redo/unit.js','utf8')
.replace("base(name+'Base',F,5)","base(name+'Base',560,5)")
.replace("dt=true){block","dt=true){dt=F===560;block")
.replace("sum('in',144","sum('raw',144").replaceAll("','in',","','raw',")
.replace("block('in','Нормальный шум'","block('raw','Нормальный шум'")
.replace("delay('x1',",`if(F==280){block('in','Экстраполятор',204,192,{w:13,h:14,props:prop("tau",'['+1/F+']')});link('raw','in',0,[],0)}
else idx.in=idx.raw
delay('x1',`)
.replace("[[196,192],[196,560]","[[236,192],[236,560]")
.replace("function file(id,x,y){","function file(id,x,y){if(!name.startsWith('Probe'))return;")
.replace("let src=a.startsWith", "if(!idx[b])return;let src=a.startsWith")
.replace("if(!noise){","if(!noise){")
.replace("graphs+='savegraphicscreenshot","if(false)graphs+='savegraphicscreenshot")
.replace("let zoom=","fs.writeFileSync(name+'.info',JSON.stringify(check));let zoom=")
fs.writeFileSync('make.js',t)
