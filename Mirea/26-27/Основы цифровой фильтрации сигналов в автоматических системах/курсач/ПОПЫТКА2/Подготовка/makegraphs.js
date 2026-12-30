let fs=require('fs')
let s=fs.readFileSync('rc.js','utf8')
let b=String.raw
s=s.slice(0,s.indexOf('const models'))+fs.readFileSync('grid.utf','utf8').trim()+'\n'+s.slice(s.indexOf('for(let [n,model]'))
s=s.replace('zoomrect(-980,-490,-300,490)','zoomrect(-1530,-625,1540,620)').replace('[10376722,2047669,4938780,10371696]', '[10376722,2047669,4938780,10371696,48226]')
fs.writeFileSync('buildgraph.js',s)

