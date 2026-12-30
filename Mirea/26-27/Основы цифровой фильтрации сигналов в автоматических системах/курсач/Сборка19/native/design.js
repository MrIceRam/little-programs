const fs=require("fs"),root=process.cwd();
const defs=[
["poles","Полюса прототипа","Re p, 1/с","Im p, 1/с",["Полюс 1","Полюс 2"],["xp1","yp","xp2","yp"]],
["time","Отклик RC-цепи","Время, мс","Отклик, 1/с",["Прототип"],["tm","ha"]],
["mag","АЧХ RC-цепи","Частота, Гц","Коэффициент передачи",["Прототип","Уровень среза"],["fa","am","fa","lev"]],
["phase","ФЧХ RC-цепи","Частота, Гц","Фаза, град",["Прототип"],["fa","ap"]]
]
for(const [q,m] of [['i','ИИХ'],['b','Билинейный'],['e','Эйлер']]){
 const r=q=='e'?[280,560]:[280,560,1120],n=['Прототип',...r.map(x=>x+' Гц')];
 for(const [a,name,unit] of [['m','АЧХ','Модуль H'],['p','ФЧХ','Фаза, град']]){
  defs.push([q+a,m+' — '+name,'Частота, Гц',unit,n,['ff','h'+a,...r.flatMap(x=>['ff',q+a+x])]])
 }
 for(const x of r.slice(0,2))defs.push([q+x,m+' — '+x+' Гц','Время, мс','Отклик, 1/с',['Прототип','h[n] / T'],['tm','ha','st'+x,q+'s'+x]])
}
for(const [q,m] of [['i','ИИХ'],['b','Билинейный']])defs.push([q+'1120',m+' — 1120 Гц','Время, мс','Отклик, 1/с',['Прототип','h[n] / T'],['tm','ha','st1120',q+'s1120']])
for(const x of [560,1120])defs.push(['bl'+x,'Билинейный — '+x+' Гц','Частота, Гц','Амплитуда, В',['Выход'],['ffb','sp'+x]])
const head='var pid,ll,bb,ww,gg,ii,jj,kk:integer;\npid=getcurrentprojectid;\nll=createstringlist;\n'
const save=n=>'saveproject(pid,"'+root+'\\'+n+'.prt");\n'
let create=head,wire=head,render=head,conf=head,bind='',idx=1,probe=head;
function pt(i,x,y){return 'setobjpoint(bb,'+i+',('+x+','+y+'));\n'}
for(let [z,[id,title,lx,ly,labels,values]] of defs.entries()){
 let x=-882+452*(z%4),y=-592+298*Math.floor(z/4),N=values.length,k=idx,g=idx+2*N;
 for(let j=0;j<N;j++){
  const h=y+32*((j%2==0?j/2:labels.length+(j-1)/2)-(N-1)/2)
  create+='bb=createblock(pid,"Константа");\nsetpropformula(bb,"a","[0,1]");setpropasstring(bb,"formula_visible","0");\n'+pt(1,x+96,h)+pt(2,x+120,h)+pt(3,x+96,h-16)+pt(4,x+96,h+16)
  bind+='setpropformula(getobj('+idx+'),"a",datatostr('+values[j]+'));\n'
  wire+='setobjpoint(getobj('+(idx+1)+'),1,('+x+','+(h-18)+'));\n'
  idx+=2;
 }
 create+='bb=createblock(pid,"График Y от X");\nsetpropasstring(bb,"count","'+labels.length+'");execpropscript(bb,"count");\n'
 for(let i=0;i<labels.length;i++)create+='setportside(getblockportid(bb,'+i+'),0);\n'
 create+=pt(1,x+238,y)+pt(2,x+270,y)+pt(3,x+238,y-16*(N-1))+pt(4,x+220,y+16*(N-1)+23)
 probe+='bb=getobj('+g+');addstringlist(ll,getobjclassname(bb),0);for(jj=0,getblockportcount(bb)-1) addstringlist(ll,datatostr(getportpoint(getblockportid(bb,jj))),0);\n'
 for(let j=0;j<N;j++){
  let a=j%2==0?j/2:labels.length+(j-1)/2
  let src=k+2*j
  wire+='ww=createwire(pid,0,0,0,getblockportid(getobj('+src+'),0),getblockportid(getobj('+g+'),'+a+'),0);\n'
 }
 let gg='gg=getgraphicidbyengine(getengineofblock(getobj('+g+')));\n'
 conf+='setblocklabel(getobj('+g+'),"'+title+'");\n'+gg+'setgraphicheader(gg,"'+title+'");\nsetgraphicxcaption(gg,"'+lx+'");setgraphicycaption(gg,0,"'+ly+'");\n'
 if(id=='poles')conf+='setgraphicxauto(gg,0);setgraphicxscales(gg,-1100+115i);setgraphicyauto(gg,0,0);setgraphicyscales(gg,0,-1+1i);\n'
 if(/^[ibe][0-9]/.test(id))conf+='setgraphicxauto(gg,0);setgraphicxscales(gg,-1+22i);setgraphicyauto(gg,0,0);setgraphicyscales(gg,0,-5+230i);\n'
 if(id.startsWith('bl'))conf+='setgraphicyauto(gg,0,0);setgraphicyscales(gg,0,0+1.05i);\n'
 labels.forEach((v,j)=>{conf+='setgraphicname(gg,'+j+',"'+v+'");setgraphiccolor(gg,'+j+','+[10376722,2047669,4938780,10371696][j]+');setgraphiclinewidth(gg,'+j+','+(j==0&&labels.length>2?3:2)+');\n'})
 render+=gg+'savegraphicscreenshot(gg,2,"'+root+'\\'+id+'.png");\n'
 idx++;
}
const zoom='zoomrect(-1080,-778,1080,778);\n';
for(let [n,v] of Object.entries({create:create+save('Blocks'),wire:wire+zoom+save('Wired'),probe:probe+'savestringlisttofile(ll,"'+root+'\\ports.log");\n',conf:conf+zoom+save('Compare19'),render:render+zoom+'savescreenshot("'+root+'\\sheet.png",2);\n',bind:bind+save('Curves')}))fs.writeFileSync(n+'.utf',v.replaceAll('—','-'))



