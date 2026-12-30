const fs=require('fs');
let t=fs.readFileSync('double.js','utf8'), f=fs.readFileSync('../redo/final.js','utf8');
t=t.slice(0,t.indexOf("tree('wh','in'"))+f.slice(f.indexOf("tree('wa','in'"),f.indexOf('for(let [n,label]')).replace("[196,192]","[232,192]").replace("[196,560]","[232,560]").replace("[304,192]])","[304,192]],F==280?1:0)")+t.slice(t.indexOf('for(let [n,label]'))
t=t.replace('a.slice(1)+\',\'+from','a.slice(1)+\',\'+(from-1)').replace("if(true)graphs+=","if(false)graphs+=").replace('[[772,360],[772,384],[840,384]]','[[772,360],[772,384]]').replace('[[750,800],[750,816],[840,816]]','[[750,800],[750,816]]')
t=t.replace('let zoom=', 'let zoom=').replaceAll('w:13,h:14','w:14,h:14').replace('method+\'. \'+label','method+\'. \'+label')
fs.writeFileSync('fine.js',t)
