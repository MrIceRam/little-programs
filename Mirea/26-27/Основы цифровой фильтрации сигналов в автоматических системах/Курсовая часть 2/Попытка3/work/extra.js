const fs=require('fs'),z=require('zlib');
const source='../../SimInTech/Материалы/work/';
const read=f=>new TextDecoder('windows-1251').decode(fs.readFileSync(source+f));
let a=read('all0.txt').split('saveproject')[0].replace('pid,ll','pid,bb,ll'),w=read('all1.txt').split('zoomrect')[0];
let osc=[10,55,120],A=900*4900*1.59e-6*.36e-6,B=900*1.59e-6+5800*.36e-6,p=[1,-1].map(i=>(-B+i*Math.sqrt(B*B-4*A))/(2*A))
function coef(F){
 let K=2*F,D=A*K*K+B*K+1,[u,v]=p.map(s=>Math.exp(s/F));
 return [[1/D,2/D,1/D,(2*A*K*K-2)/D,-(A*K*K-B*K+1)/D],[0,(u-v)/(F*A*(p[0]-p[1])),0,u+v,-u*v]]
}
function base(n,F,time){
 let b=z.inflateSync(fs.readFileSync(source+'base.prt'));
 if(b.readDoubleLE(811)!=.001||b.readDoubleLE(2068)!=10)throw Error('format');
 for(let i of [811,930,1057])b.writeDoubleLE(1/F,i);
 b.writeDoubleLE(time,2068);fs.writeFileSync(n+'.prt',z.deflateSync(b,{level:1}))
}
base('double',560,5);
let gains=coef(560).flatMap(x=>[...x,...x]);
a=a.replace(/("a",")[^"]+/g,(_,s)=>s+gains.shift()).replaceAll('[0.0002]','['+1/560+']').replaceAll('125.66370614359172',String(20*Math.PI)).replaceAll('2513.2741228718346',String(240*Math.PI))
a=a.replace(/setobjpoint\(bb0,(\d),\((-?\d+),/g,(_,p,x)=>'setobjpoint(bb0,'+p+',('+(Number(x)-40)+',')
for(let j of [0,1]){
 let dx=j*1024;
 function block(n,x,y,extra=''){a+='bb=createblock(pid,"'+n+'");\n'+extra+'\n';[[0,0],[16,0],[0,-16],[0,20]].forEach(([u,v],k)=>a+='setobjpoint(bb,'+(k+1)+',('+(x+dx+u)+','+(y+v)+'));\n')}
 block('Синусоида',-984,-400,'setpropasstring(bb,"w","['+110*Math.PI+']");');block('Сумматор',-924,-368)
}
let j=-1;
w=w.replace(/ww=createwire\(pid,0,0,0,getblockportid\(bb0,0\),getblockportid\(bb2,1\),2\);[^\n]*\n[^\n]*\n[^\n]*\n/g,()=>{
 ++j;let dx=j*1024;
 function wire(b,k,l,x,y,v){return 'ww=createwire(pid,0,0,0,getblockportid('+b+',0),getblockportid('+k+','+l+'),2);\nsetobjpoint(ww,1,('+(x+dx)+','+y+'));\nsetobjpoint(ww,2,('+(x+dx)+','+v+'));\n'}
 let h='getobj('+(88+j*2)+')';
 return wire('getobj('+(87+j*2)+')',h,1,-954,-400,-376)+wire('bb0',h,2,-954,-328,-360)+wire(h,'bb2',1,-888,-368,-296)
})
if(j!==1||gains.length)throw Error('wiring')
function save(n){return 'saveproject(pid,"'+process.cwd()+'\\'+n+'.prt");'}
fs.writeFileSync('DA.utf',a+save('stepStage'))
fs.writeFileSync('DW.utf',w+'zoomrect(-1060,-490,1060,490);\n'+save('Step19'))
console.log(p,coef(280),coef(560))

for(let j of [0,1]){
 let g=coef(280).flatMap(x=>[...x,...x]);
 let src=new TextDecoder('windows-1251').decode(fs.readFileSync('../../_check/build/n'+j+'.txt')).split('saveproject')[0].replace(/("a",")[^"]+/g,(_,s)=>s+g.shift()).replaceAll('[0.0002]','['+1/280+']')
 fs.writeFileSync('N'+j+'.utf',src+save(j?'Noise19':'nStage'))
}

