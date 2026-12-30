const fs=require('fs'),path=require('path')
const root=path.resolve('../../КР19_SimInTech/SimInTech')
let s=fs.readFileSync('create.utf','utf8').split('bb=createblock')[0]+
'// Параметры аналогового прототипа\n'+fs.readFileSync('../..'+'/курсовая часть 2/Проекты/Recalc19.txt','latin1').split('aa=900')[1].split('ff=')[0].replace(/^/,'aa=900')+
'xp1=[pp1-24,pp1+24,pp1,pp1-24,pp1+24];xp2=[pp2-24,pp2+24,pp2,pp2-24,pp2+24];yp=[-0.045,0.045,0,0.045,-0.045];\n'+
'tm=linspace(0,22,441);ha=(exp(pp1*tm/1000)-exp(pp2*tm/1000))/(aa*(pp1-pp2));\n'
const vec=(v,n)=>'var '+v+':array='+n+'#0;\n'
for(let [f,m,p,n,max] of [['fa','am','ap',701,350],['ff','hm','hp',561,139.99]]){
 s+=f+'=linspace(0,'+max+','+n+');\n'+vec(m,n)+vec(p,n)+'for(jj=1,'+n+') begin\nfr=2*pi*'+f+'[jj];ar0=1-aa*fr*fr;ai0=bb0*fr;\n'+m+'[jj]=1/sqrt(ar0*ar0+ai0*ai0);'+p+'[jj]=-atan2(ai0,ar0)*180/pi;\nend;\n'
}
s+='var lev:array=701#0;for(jj=1,701) lev[jj]=1/sqrt(2);savetab([xp1,xp2,yp],"marks.dat");\nsavetab([fa,am,ap],"analog.dat");\nvar mm:array2;\nffb=linspace(0,140,141);\n'
const tf='nr0=(c0+c2)*cos(th0)+c1;ni0=(c0-c2)*sin(th0);\ndr0=(1+d2)*cos(th0)+d1;di0=(1-d2)*sin(th0);\nmag0=sqrt((nr0*nr0+ni0*ni0)/(dr0*dr0+di0*di0));\npha0=atan2(ni0*dr0-nr0*di0,nr0*dr0+ni0*di0)*180/pi;\n'
for(let [q,name,co] of [
 ['b','Bilinear','rk=2/dt;dd=aa*rk*rk+bb0*rk+1;c0=1/dd;c1=2/dd;c2=c0;d1=(2-2*aa*rk*rk)/dd;d2=(aa*rk*rk-bb0*rk+1)/dd;'],
 ['i','Impulse','rr1=exp(pp1*dt);rr2=exp(pp2*dt);c0=0;c1=dt*(rr1-rr2)/(aa*(pp1-pp2));c2=0;d1=-rr1-rr2;d2=rr1*rr2;'],
 ['e','Euler','rk=1/dt;dd=aa*rk*rk+bb0*rk+1;c0=1/dd;c1=0;c2=0;d1=(-2*aa*rk*rk-bb0*rk)/dd;d2=aa*rk*rk/dd;']
]){
for(let F of q=='e'?[280,560]:[280,560,1120]){
 const dir=q=='e'?'Euler'+F:({280:'Main19',560:'Step19',1120:'Fast19'})[F],v=q+F,m=q+'m'+F,p=q+'p'+F,n=1+Math.floor(22*F/1000),x='st'+F,y=q+'s'+F
 s+='// '+name+' '+F+' Гц\ndt=1/'+F+';\n'+co+'\n'+vec(m,561)+vec(p,561)+'for(jj=1,561) begin\nth0=2*pi*ff[jj]*dt;\n'+tf+m+'[jj]=mag0;'+p+'[jj]=pha0;\nend;\n'
 s+='lo0=0;hi0=0.5/dt;dc0=(c0+c1+c2)/(1+d1+d2);\nfor(jj=1,45) begin\nfc0=(lo0+hi0)/2;th0=2*pi*fc0*dt;\n'+tf+'pick0=(1+sign(mag0-dc0/sqrt(2)))/2;lo0=pick0*fc0+(1-pick0)*lo0;hi0=(1-pick0)*fc0+pick0*hi0;\nend;\n'
 s+='zr0=(-d1+sqrt(d1*d1-4*d2))/2;zr1=-d1-zr0;\ncc'+v+'=[c0,c1,c2,d1,d2,zr0,zr1,dc0,fc0];\n'
 if(q=='b')s+=vec(x,3*n)
 s+=vec(y,3*n)+'aold=0;aold2=0;taps=[c0,c1,c2,0];\nfor(jj=1,'+n+') begin\nuimp=taps[min(jj,4)];\nresp0=uimp/dt-d1*aold-d2*aold2;aold2=aold;aold=resp0;\n'+y+'[3*jj-1]=resp0;\n'
 if(q=='b')s+=[-2,-1,0].map(k=>x+'[3*jj'+(k||'')+']=(jj-1)*1000*dt;').join('')+'\n'
 s+='end;\n'
 if(q=='b')s+=vec('vals'+F,F)+'tt'+F+'=linspace(0,'+(F-1)+','+F+');\n'
 for(let key of ['x','y']){
 let z='vals'+F,t='tt'+F,sp=key=='y'&&q=='b'?'sp'+F:'s'+key+v,ph='phi'+key+v
 s+='mm=loadtab("'+path.join(root,dir,name+'19_'+key+'.dat')+'");\nfor(jj=1,'+F+') '+z+'[jj]=mm[2,jj+'+4*F+'];\n'+vec(sp,141)+vec(ph,141)+'for(kk=0,140) begin\nre0=sum('+z+'*cos(2*pi*kk*'+t+'/'+F+'))/'+F/2+';\nim0=-sum('+z+'*sin(2*pi*kk*'+t+'/'+F+'))/'+F/2+';\n'+sp+'[kk+1]=sqrt(re0*re0+im0*im0);'+ph+'[kk+1]=atan2(re0,-im0)*180/pi;\nend;\n'+sp+'[1]='+sp+'[1]/2;\n'
 if(key=='y')s+=vec('mt'+v,141)+vec('pt'+v,141)+'for(jj=1,141) begin\nth0=2*pi*(jj-1)*dt;\n'+tf+'mt'+v+'[jj]=mag0;pt'+v+'[jj]=pha0;\nend;\nsavetab([ffb,sx'+v+','+sp+',phix'+v+','+ph+',mt'+v+',pt'+v+'],"res'+v+'.dat");\n'
 }
}}
s+='savetab([ccb280,ccb560,ccb1120,cci280,cci560,cci1120,cce280,cce560],"coeff.dat");\n'
s+=fs.readFileSync('bind.utf','utf8')
fs.writeFileSync('calc.utf',s)



