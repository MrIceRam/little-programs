const fs=require('fs'),path=require('path')
const root=path.resolve('../../КР19_SimInTech/SimInTech')
let s=fs.readFileSync('calc.utf','utf8')
for(let a of ['pp1','pp2'])s=s.replace('['+a+'-24,'+a+'+24,'+a+','+a+'-24,'+a+'+24]', '['+[-24,0,24,0,-24,0,24].map(n=>a+(n<0?'':'+')+n).join(',')+']')
s=s.replace('[-0.045,0.045,0,0.045,-0.045]','[-0.06,0,0.06,0,0.06,0,-0.06]').replace('var lev:array=701#0;for(jj=1,701) lev[jj]=1/sqrt(2);','cx0=bb0*bb0-2*aa;fcana=sqrt((sqrt(cx0*cx0+4*aa*aa)-cx0)/(2*aa*aa))/(2*pi);\nfxcut=[0,fcana,fcana];lev=[1/sqrt(2),1/sqrt(2),0];').replace('getobj(19),"a",datatostr(fa)','getobj(19),"a",datatostr(fxcut)')
let extra='// Стандартное отклонение по всему интервалу, включая конечный отсчет\nvar vnoise:array=1401#0;\n'
for(let m of ['Bilinear','Impulse']){
 for(let k of ['x','y']){
 extra+='mm=loadtab("'+path.join(root,'Noise19',m+'19_'+k+'.dat')+'");\nfor(jj=1,1401) vnoise[jj]=mm[2,jj];\navn=sum(vnoise)/1401;\nfor(jj=1,1401) vnoise[jj]=(vnoise[jj]-avn)*(vnoise[jj]-avn);\nsig'+k+'=sqrt(sum(vnoise)/1401);\n'
 }
 extra+='noise'+m+'=[sigx,sigy,sigy/sigx];\n'
}
extra+='savetab([noiseBilinear,noiseImpulse],"std.dat");\n'
s=s.replace('setpropformula(getobj(1),',extra+'setpropformula(getobj(1),')
fs.writeFileSync('full.utf',s)
const portable=s.replaceAll('loadtab("'+root+'\\','loadtab(extractfilepath(getprojectfilename(pid))+"..\\').replace(/saveproject.*;/,'saveproject(pid,extractfilepath(getprojectfilename(pid))+"Updated.prt");').replace(/savetab\((\[[^\n]*?\]),"/g,'savetab($1,extractfilepath(getprojectfilename(pid))+"')
fs.writeFileSync('recalc.utf',portable)

