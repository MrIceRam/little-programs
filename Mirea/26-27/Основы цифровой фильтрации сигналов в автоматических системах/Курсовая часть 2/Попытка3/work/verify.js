const fs=require('fs'),z=require('zlib');
const source='../../SimInTech/Материалы/work/';
const read=f=>new TextDecoder('windows-1251').decode(fs.readFileSync(source+f));
let a=read('all0.txt').split('saveproject')[0].replace('pid,ll','pid,bb,ll'),w=read('all1.txt').split('zoomrect')[0];
let osc=[10,55,120],A=900*4900*1.59e-6*.36e-6,B=900*1.59e-6+5800*.36e-6,p=[1,-1].map(i=>(-B+i*Math.sqrt(B*B-4*A))/(2*A))
function coef(F){
 let K=2*F,D=A*K*K+B*K+1,[u,v]=p.map(s=>Math.exp(s/F));
 return [[1/D,2/D,1/D,(2*A*K*K-2)/D,-(A*K*K-B*K+1)/D],[0,(u-v)/(F*A*(p[0]-p[1])),0,u+v,-u*v]]
}
for(let [dir,F] of [['Noise19',280],['Step19',560]])for(let [i,[a,b,c,u,v]] of coef(F).entries()){
let [x,y,z]=Array.from('xyw',s=>fs.readFileSync(dir+'/'+(i?'Impulse':'Bilinear')+'19_'+s+'.dat','utf8').trim().split(/\r?\n/).map(x=>Number(x.split(/\s+/)[1])))
let s=[],err=0,e=0;for(let j=0;j<x.length;j++){s[j]=a*x[j]+b*(x[j-1]||0)+c*(x[j-2]||0)+u*(s[j-1]||0)+v*(s[j-2]||0);err=Math.max(err,Math.abs(y[j]-s[j]));e=Math.max(e,Math.abs(y[j]-z[j]))}
let std=x=>Math.sqrt(x.reduce((a,b)=>a+b*b,0)/x.length-(x.reduce((a,b)=>a+b,0)/x.length)**2);
console.log(dir,i,x.length,err,e,std(x),std(y))
}
console.log(A*560**2,B*560,1/A/(p[0]-p[1]),2*Math.PI*55.8539308317043)
