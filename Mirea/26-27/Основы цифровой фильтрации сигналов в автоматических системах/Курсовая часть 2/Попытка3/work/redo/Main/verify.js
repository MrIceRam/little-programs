const fs=require("fs");
for(let f of fs.readdirSync('.').filter(n=>n.endsWith('.dat')&&/^(Impulse|Bilinear)/.test(n))){
let read=n=>fs.readFileSync(n,'utf8').trim().split(/\r?\n/).map(x=>Number(x.split(/\s+/)[1]));
let v=read(f),b=read(process.argv[2]+'/'+f),w=read(f.replace('_y','_w'));console.log(f,v.length,Math.max(...v.map((x,i)=>Math.abs(x-b[i]))),Math.max(...v.map((x,i)=>Math.abs(x-w[i]))))
}
