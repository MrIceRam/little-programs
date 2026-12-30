const fs=require('fs'),z=require('zlib');
const source='../../../SimInTech/Материалы/work/';
const read=f=>new TextDecoder('windows-1251').decode(fs.readFileSync(source+f));
let osc=[10,55,120],A=900*4900*1.59e-6*.36e-6,B=900*1.59e-6+5800*.36e-6,p=[1,-1].map(i=>(-B+i*Math.sqrt(B*B-4*A))/(2*A))
function coef(F){
 let K=2*F,D=A*K*K+B*K+1,[u,v]=p.map(s=>Math.exp(s/F));
 return [[1/D,2/D,1/D,(2*A*K*K-2)/D,-(A*K*K-B*K+1)/D],[0,(u-v)/(F*A*(p[0]-p[1])),0,u+v,-u*v]]
}
let F=560,name="S",f=Number(process.argv[2]),noise=true;
let pre='var pid,ll,bb,ww,gg,ii,jj,wa,wb,wc,wd,we,wf,wg,wh,wi,wj,wk,wl,wm,wn,wo,wp:integer;\npid=getcurrentprojectid;\nll=createstringlist;\n'
let create=pre,wire=pre,check=pre,graphs=pre,k=1;
function prop(key,val,exec=false){return 'setpropasstring(bb,"'+key+'","'+val+'");\n'+(exec?'execpropscript(bb,"'+key+'");\n':'')}
function save(n){return 'saveproject(pid,"'+process.cwd()+'\\'+name+n+'.prt");\n'}
let idxcopy;for(let j of [0]){
const prefix=j?'Impulse19':'Bilinear19',method=j?'ИИХ':'Билинейный метод',dx=-978+j*1000,dy=-472,idx={}
idxcopy=idx;function point(x,y){return '('+(dx+x)+','+(dy+y)+')'}
function block(id,n,x,y,o={}){
 idx[id]=k++;let {w=16,h=16,dir=0,label='',px=0,py=22,props=''}=o
 create+='bb=createblock(pid,"'+n+'");\n'+props
 let u=[1,0,-1,0][dir],v=[0,1,0,-1][dir]
 ;[[x,y],[x+w*u,y+w*v],[x+h*v,y-h*Math.abs(u)],[x+px,y+py]].forEach(([a,b],l)=>create+='setobjpoint(bb,'+(l+1)+','+point(a,b)+');\n')
 if(label)create+='setblocklabel(bb,"'+label+'");\n'
 if(n=='Усилитель'){
  let [lx,ly]=o.valuePos||[x-32,y-34]
  wire+='setobjpoint(getobj('+k+'),1,'+point(lx,ly)+');\n';k++
 }
 check+='bb=getobj('+idx[id]+');addstringlist(ll,"'+id+' "+getobjclassname(bb),0);for(jj=0,getblockportcount(bb)-1) addstringlist(ll,datatostr(getportpoint(getblockportid(bb,jj))),0);\n'
}
function link(a,b,t,pts=[],from=0){
 if(!idx[a]||!idx[b])throw Error(a+b)
 wire+='ww=createwire(pid,0,0,0,getblockportid(getobj('+idx[a]+'),'+from+'),getblockportid(getobj('+idx[b]+'),'+t+'),'+pts.length+');\n'
 pts.forEach(([x,y],l)=>wire+='setobjpoint(ww,'+(l+1)+','+point(x,y)+');\n')
}
function tree(ref,a,b,t,pts=[],from=0){
 let src=a.startsWith('@')?a.slice(1)+','+(from-1)+',0':'0,0,getblockportid(getobj('+idx[a]+'),'+from+')'
 wire+=ref+'=createwire(pid,0,'+src+',getblockportid(getobj('+idx[b]+'),'+t+'),'+pts.length+');\\n'.replace('\\n','\n')
 pts.forEach(([x,y],l)=>wire+='setobjpoint('+ref+','+(l+1)+','+point(x,y)+');\n')
}
function sum(id,x,y,weights,o={}){block(id,'Сумматор',x,y,{h:weights.length*12,props:prop("a","["+weights+"]",true),...o})}
let [b0,b1,b2,g1,g2]=coef(F)[j]
function gain(id,x,y,dir,coef,label,lx,ly,px=0,py=22){block(id,"Усилитель",x,y,{props:prop("a",coef)+prop("formula_visible",0),dir,label,px,py,valuePos:[lx,ly]})}
function delay(id,x,y,dir,dt=false){block(id,dt?'Задержка на шаг интегрирования':'Запаздывание на период квантования',x,y,{dir,label:id.startsWith('w')?'':'1/z',py:-39,props:dt?'':prop("tau","["+1/F+"]")+prop("init_by_inputs",0)})}
function scope(id,x,y,n){block(id,'Временной график',x,y,{w:24,props:prop('InPortCount',n,true)})}
function spec(id,x,y){
 block(id,'Спектральная плотность',x,y,{props:prop("tau",1/F)+prop("size",1024)})
 block(id+'plot','График Y от X',x+100,y,{w:24,props:'setportside(getblockportid(bb,0),0);\n'})
 link(id,id+'plot',0,[],1);link(id,id+'plot',1,[],2)
}
function file(id,x,y){block(id,'В файл',x,y,{props:prop('filename',prefix+'_'+id+'.dat')+prop('step','['+1/F+']')})}
block('s','Синусоида',30,136,{props:prop('a','[3]')+prop('w','['+2*Math.PI*f+']'),label:f+' Гц'})
block('n','Нормальный шум',30,248,{label:'Шум',props:prop("d","0.25")+prop("qt",1/F)})
sum('in',144,192,[1,1])
link('s','in',1,[[96,136],[96,180]]);link('n','in',2,[[96,248],[96,204]])
delay('x1',376,192,0);delay('x2',520,192,0)
gain('b0',304,264,1,b0,'b0',327,249,-34,-6)
gain('b1',448,264,1,b1,'b1',471,249,-34,-6)
gain('b2',592,264,1,b2,'b2',615,249,-34,-6)
sum('out',680,360,[1,1,1,-1,-1],{label:method+'  /  Прямая структура ЦФ',px:-236,py:-258})
delay('y1',528,504,2);delay('y2',352,504,2)
gain('a2',280,448,3,-g2,'a2',302,435,-34,-6)
gain('a1',432,448,3,-g1,'a1',454,435,-34,-6)
scope('input',792,40,1);spec('sx',816,104);file('x',916,40)
spec('sy',816,288);scope('direct',916,392,2);file('y',916,464)
sum('can',424,624,[1,-1,-1],{label:method+'  /  Каноническая структура ЦФ',px:40,py:-88})
delay('w1',344,776,2,false);delay('w2',152,776,2,false)
gain('ca2',88,624,0,-g2,'a2',52,585)
gain('ca1',280,688,0,-g1,'a1',245,650)
gain('cb0',568,776,0,b0,'b0',530,740)
gain('cb1',424,840,0,b1,'b1',385,805)
gain('cb2',232,904,0,b2,'b2',192,871)
sum('cout',664,800,[1,1,1])
spec('sw',816,696);scope('canon',916,824,2);file('w',916,896)
tree('wa','in','x1',0,[[196,192],[256,192],[304,192]])
tree('wb','x1','x2',0,[[448,192]],1)
tree('ww','@wa','b0',1,[],3)
tree('ww','@wb','b1',1,[],1)
link('x2','b2',1,[[592,192]],1)
;[304,448,592].forEach((x,i)=>link('b'+i,'out',i+1,[[x,312+i*24]]))
tree('wc','out','y1',0,[[724,360],[724,504]])
tree('wd','y1','y2',0,[[432,504]],1)
tree('ww','@wd','a1',1,[],1);link('y2','a2',1,[[280,504]],1)
link('a2','out',4,[[280,384]]);link('a1','out',5,[[432,408]])
tree('we','@wa','input',0,[[256,40],[748,40]],2)
tree('wf','@we','direct',1,[[748,104],[748,400]],2)
tree('ww','@wf','sx',0,[],1)
tree('ww','@we','x',0,[[748,8],[868,8],[868,40]],2)
tree('wg','@wc','direct',0,[[772,360],[772,384],[840,384]],1)
tree('ww','@wg','sy',0,[[772,288]],1)
tree('ww','@wg','y',0,[[840,464]],3)
tree('wh','@wa','can',1,[[196,560],[324,560],[324,600],[344,600]],1)
tree('wi','can','w1',0,[[480,624],[480,776]])
tree('wj','w1','w2',0,[[224,776]],1)
tree('wk','w2','ca2',1,[[40,776],[40,624]],1)
tree('ww','@wj','ca1',1,[[224,688]],1)
link('ca2','can',2);link('ca1','can',3,[[370,688],[370,648]])
tree('ww','@wi','cb0',1,[],2)
tree('ww','@wj','cb1',1,[[224,840]],1);tree('ww','@wk','cb2',1,[[40,904]],1)
link('cb0','cout',1);link('cb1','cout',2,[[600,840],[600,800]]);link('cb2','cout',3,[[624,904],[624,824]])
tree('wl','cout','canon',0,[[750,800],[750,816],[840,816]])
tree('ww','@wl','sw',0,[[750,696]],1)
tree('ww','@wh','canon',1,[[344,576],[716,576],[716,832]],4)
tree('ww','@wl','w',0,[[840,896]],3)
block('tf','Дискретная передаточная ф-я обратного аргумента',410,-104,{w:50,h:34,props:prop("a","[[1,"+-g1+","+-g2+"]]")+prop("b","[["+b0+","+b1+","+b2+"]]")+prop("tau","["+1/F+"]"),label:'Дискретная передаточная функция',py:-74})
spec('st',816,-184);scope('standard',916,-96,2);file('r',916,-32)
tree('wm','@we','tf',0,[[256,-104],[300,-104]],1)
tree('wn','tf','standard',0,[[724,-104],[840,-104]],1)
tree('ww','@wm','standard',1,[[300,-48],[780,-48],[780,-88]],2)
tree('ww','@wn','st',0,[[724,-184]],1)
tree('ww','@wn','r',0,[[840,-32]],2)
for(let [n,label] of Object.entries({standard:'W(z)',stplot:'Спектр W(z)',input:'Вход',direct:'Прямая форма',canon:'Каноническая форма',sxplot:'Спектр входа',syplot:'Спектр прямой формы',swplot:'Спектр канонической формы'})){
 let sp=n.endsWith('plot')
 graphs+='gg=getgraphicidbyengine(getengineofblock(getobj('+idx[n]+')));\nsetgraphicheader(gg,"'+label+'   '+f+' Гц'+'");\nsetgraphicxcaption(gg,"'+(sp?'Частота, Гц':'Время, с')+'");\nsetgraphicycaption(gg,0,"'+(sp?'Спектральная плотность':'Напряжение, В')+'");\nsetgraphicname(gg,0,"'+(n=='input'||n=='sxplot'?'Вход':'Выход')+'");\n'
 if(['direct','canon','standard'].includes(n))graphs+='setgraphicname(gg,1,"Вход");\n'
 if(!sp)graphs+='setgraphicxauto(gg,0);setgraphicxscales(gg,0+' + (f==10?0.65:f==55?0.18:0.11) + 'i);\n'
 if(sp)graphs+='setgraphiccolor(gg,0,'+(n=='sxplot'?255:32768)+');setgraphicxauto(gg,0);setgraphicxscales(gg,0+280i);\n'
 if(!sp&&n!='input')graphs+='setgraphiccolor(gg,0,32768);setgraphiccolor(gg,1,255);\n'
 graphs+='savegraphicscreenshot(gg,2,"'+process.cwd()+'\\'+name+j+n+'.png");\n'
}
}
let zoom='zoomrect(-1070,-755,55,526);\n'
create+=save('Blocks')
wire+=zoom+save('')
check+='savestringlisttofile(ll,"'+process.cwd()+'\\'+name+'.log");\n'
for(let [k,x,y,X,Y] of [['all',-1030,-520,1030,520],['dir',-994,-492,0,60],['can',-994,54,0,492],['imp',0,-492,996,492]])check+='zoomrect('+[x,y,X,Y]+');savescreenshot("'+process.cwd()+'\\'+name+k+'.png",2);\n'
let shot=graphs.split('\\n').filter(l=>l.startsWith('gg=')||l.startsWith('savegraphic')).join('\\n')
graphs+=zoom+save('Ready')
let cap=graphs.slice(pre.length).split('zoomrect')[0]
let act=pre+cap.replaceAll('0+280i','0+'+(f==10?45:130)+'i').replaceAll('plot.png','zoom.png').replaceAll('standard.png','standard2.png').replaceAll('direct.png','direct2.png').replaceAll('canon.png','canon2.png')
for(let [k,x,y,X,Y] of [['all',-1030,-750,20,500],['dir',-1000,-488,0,64],['can',-1000,54,0,490],['tf',-1000,-745,0,-410]])act+='zoomrect('+[x,y,X,Y]+');savescreenshot("'+process.cwd()+'\\'+k+'.png",2);\n'
fs.writeFileSync('zoom.utf',act)
fs.writeFileSync('idx.json',JSON.stringify(idxcopy))
for(let [key,data] of Object.entries({create,wire,check,graphs}))fs.writeFileSync(name+key+'.utf',data)

