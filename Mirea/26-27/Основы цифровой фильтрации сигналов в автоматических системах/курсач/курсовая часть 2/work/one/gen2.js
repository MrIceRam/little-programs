const fs=require('fs')
let s=fs.readFileSync('make.js','utf8').replace(/function delay\(id.*\n/,`function delay(id,x,y,dir,dt=true){
 let sign=dir==0?1:-1
 if(F==280){block(id+'h','Задержка на шаг интегрирования',x-24*sign,y,{dir,w:14,h:14,label:'1/z',px:24*sign-10,py:-39});block(id,'Задержка на шаг интегрирования',x+24*sign,y,{dir,w:14,h:14});link(id+'h',id,0,[],1)}
 else block(id,'Задержка на шаг интегрирования',x,y,{dir,label:'1/z',py:-39})
}
`).replace("if(!idx[b])return;","if(!idx[b])return;if(idx[b+'h'])b+='h';")
fs.writeFileSync('double.js',s)
