const fs=require('fs'),z=require('zlib');
const source='../../SimInTech/Материалы/work/';
const read=f=>new TextDecoder('windows-1251').decode(fs.readFileSync(source+f));
let a=read('all0.txt').split('saveproject')[0].replace('pid,ll','pid,bb,ll'),w=read('all1.txt').split('zoomrect')[0];
let osc=[10,55,120],A=900*4900*1.59e-6*.36e-6,B=900*1.59e-6+5800*.36e-6,p=[1,-1].map(i=>(-B+i*Math.sqrt(B*B-4*A))/(2*A))
function coef(F){
 let K=2*F,D=A*K*K+B*K+1,[u,v]=p.map(s=>Math.exp(s/F));
 return [[1/D,2/D,1/D,(2*A*K*K-2)/D,-(A*K*K-B*K+1)/D],[0,(u-v)/(F*A*(p[0]-p[1])),0,u+v,-u*v]]
}
const F=280;
console.log(A,B,A*(2*F)**2+B*(2*F)+1,2-2*A*(2*F)**2,A*(2*F)**2-B*(2*F)+1,p);
for(let f of [280,560]){
for(let [i,[a,b,c,u,v]] of coef(f).entries()){
function h(n){let w=2*Math.PI*n/f;return Math.hypot((a+c)*Math.cos(w)+b,(a-c)*Math.sin(w))/Math.hypot((1-v)*Math.cos(w)-u,(1+v)*Math.sin(w))}
let lo=0,hi=f/2;for(let n=0;n<65;n++){let m=(lo+hi)/2;if(h(m)>h(0)/Math.SQRT2)lo=m;else hi=m}
console.log(f,i,coef(f)[i],p.map(s=>i?Math.exp(s/f):(2*f+s)/(2*f-s)),h(0),lo,h(140),osc.map(h));
if(f!=280)continue;
let [x,y,z]=Array.from('xyw',s=>fs.readFileSync((i?'Impulse':'Bilinear')+'19_'+s+'.dat','utf8').trim().split(/\r?\n/).map(x=>Number(x.split(/\s+/)[1])))
let s=[],err=0,e=0,ex=0;for(let j=0;j<x.length;j++){s[j]=a*x[j]+b*(x[j-1]||0)+c*(x[j-2]||0)+u*(s[j-1]||0)+v*(s[j-2]||0);err=Math.max(err,Math.abs(y[j]-s[j]));e=Math.max(e,Math.abs(y[j]-z[j]));ex=Math.max(ex,Math.abs(x[j]-osc.reduce((acc,h)=>acc+Math.sin(2*Math.PI*h*j/f),0)))}
console.log(x.length,err,e,ex)
for(let n of osc){let l=0,m=0;for(let j=1120;j<1400;j++){l+=y[j]*Math.sin(2*Math.PI*n*j/f);m+=y[j]*Math.cos(2*Math.PI*n*j/f)}console.log(n,Math.hypot(l,m)/140,20*Math.log10(h(n)),Math.atan2(m,l)*180/Math.PI)}
}}
