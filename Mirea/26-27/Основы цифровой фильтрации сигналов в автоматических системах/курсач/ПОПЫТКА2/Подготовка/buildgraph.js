const fs=require('fs'),path=require('path'),z=require('zlib'),replace=require('./script')
const root=process.cwd(), head='var pid,ll,bb,ww,gg,ii,jj,kk:integer;\npid=getcurrentprojectid;ll=createstringlist;\n'
const get=n=>fs.readFileSync(n+'.utf','utf8').trim()
const models=['Bode19']
const blocks=[[]]
const graph=(id,name,labels,type)=>({id,name,labels,type})
const iih='u=exp(p1/fs); v=exp(p2/fs);\nnum=[0,(u-v)/(fs*s),0];\nden=[1,-u-v,u*v];'
const bil='k=2*fs; d=a*k*k+b*k+1;\nnum=[1/d,2/d,1/d];\nden=[1,(2-2*a*k*k)/d,(a*k*k-b*k+1)/d];'
for(let j=0;j<4;j++){
 let fs=[280,280,560,840][j],nm=j?'Билинейный':'ИИХ',tag=nm+' '+fs+' Гц'
 let labels=['Прототип',nm]
 blocks[0].push({x:-1400+j*595,y:0,label:tag,param:String(fs),code:get('single').replace('COEFF',j?bil:iih),
 charts:[graph('a'+j,'АЧХ. '+tag,labels,'mag'),graph('p'+j,'ФЧХ. '+tag,labels,'phase'),graph('h'+j,'ИПФ. '+tag,['Прототип','h[n] / T'],'pulse')]})
}
blocks[0].push({x:980,y:0,label:'Сравнение',param:'280',code:get('allmag').replace('tan(w/(2*rate))','sin(w/(2*rate))/cos(w/(2*rate))'),charts:[graph('combo','Сравнение АЧХ',['RC','ИИХ','280','560','840'],'mag')]})
for(let [n,model] of models.entries()){
 let dir=path.join(root,model);fs.mkdirSync(dir,{recursive:true})
 let save=v=>'saveproject(pid,"'+dir+'\\'+v+'.prt");\n'
 let create=head,init=head,wire=head,render=head,conf=head,probe=head,idx=1,arr=[]
 const point=(k,x,y)=>'setobjpoint(bb,'+k+',('+Math.round(x)+','+Math.round(y)+'));\n'
 function place(x,y,w,h){return point(1,x,y)+point(2,x+w/2,y)+point(3,x,y-h/2)+point(4,x,y+h/2+21)}
 for(let b of blocks[n]){
  let {x,y,param,label,code,charts}=b
  let ports=charts.reduce((s,g)=>s+g.labels.length*2,0),dy=[60,54,46][n],height=ports*dy
  let ax=x+(n==2?100:156)
  if(param){
   create+='bb=createblock(pid,"Константа");setpropformula(bb,"a","'+param+'");setpropasstring(bb,"formula_visible","0");\n'+place(x,y,54,44)
   wire+='setobjpoint(getobj('+(idx+1)+'),1,('+(x-50)+','+(y-55)+'));\n'
   idx+=2
  }
  let pl=idx
  create+='bb=createblock(pid,"Язык программирования");\n'+place(ax,y,104,height)
  init+='bb=getobj('+pl+');reinitlangblock(bb);\n'
  probe+='bb=getobj('+pl+');addstringlist(ll,datatostr('+pl+')+" "+getobjclassname(bb)+" "+datatostr(getblockportcount(bb)),0);\n'
  arr.push(code)
  if(param)wire+='ww=createwire(pid,0,0,0,getblockportid(getobj('+(pl-2)+'),0),getblockportid(getobj('+pl+'),0),0);\n'
  wire+='setblocklabel(getobj('+pl+'),"'+label+'");\n'
  idx+=1
  let pt=0
  for(let {id,name,labels,type} of charts){
   let g=idx,count=labels.length,px=x+(n==2?401:395),py=y-height/2+dy*(pt+count)
   create+='bb=createblock(pid,"График Y от X");setpropasstring(bb,"count","'+count+'");execpropscript(bb,"count");\n'
   for(let h=0;h<count;h++)create+='setportside(getblockportid(bb,'+h+'),0);\n'
   create+=place(px,py,90,(2*count-1)*dy)
   probe+='bb=getobj('+g+');addstringlist(ll,datatostr('+g+')+" "+getobjclassname(bb)+" "+datatostr(getblockportcount(bb)),0);\n'
   for(let i=0;i<2*count;i++)wire+='ww=createwire(pid,0,0,0,getblockportid(getobj('+pl+'),'+((param?1:0)+pt+i)+'),getblockportid(getobj('+g+'),'+i+'),0);\n'
   wire+='setblocklabel(getobj('+g+'),"'+name+'");\n'
   let gg='gg=getgraphicidbyengine(getengineofblock(getobj('+g+')));\n'
   let unit={time:'Отклик, 1/с',pulse:'Отклик, 1/с',mag:'Модуль H',phase:'Фаза, град',amp:'Амплитуда, В',poles:'Im p, 1/с'}[type],lx=type=='poles'?'Re p, 1/с':['time','pulse'].includes(type)?'Время, мс':'Частота, Гц'
   conf+=gg+'setgraphicheader(gg,"'+name+'");setgraphicxcaption(gg,"'+lx+'");setgraphicycaption(gg,0,"'+unit+'");\n'
   if(type=='poles')conf+='setgraphicxauto(gg,0);setgraphicxscales(gg,-1100+115i);setgraphicyauto(gg,0,0);setgraphicyscales(gg,0,-1+1i);\n'
   if(type=='pulse')conf+='setgraphicxauto(gg,0);setgraphicxscales(gg,-1+22i);setgraphicyauto(gg,0,0);setgraphicyscales(gg,0,-5+230i);\n'
   if(type=='amp')conf+='setgraphicyauto(gg,0,0);setgraphicyscales(gg,0,0+1.05i);\n'
   labels.forEach((v,j)=>{conf+='setgraphicname(gg,'+j+',"'+v+'");setgraphiccolor(gg,'+j+','+[10376722,2047669,4938780,10371696,48226][j]+');setgraphiclinewidth(gg,'+j+','+(j==0&&labels.length>1?3:2)+');\n'})
   render+=gg+'savegraphicscreenshot(gg,2,"'+dir+'\\'+id+'.png");\n'
   pt+=2*count;idx++
  }
 }
 let zoom='zoomrect(-1530,-625,1540,620);\n'
 let out=(name,s)=>fs.writeFileSync(dir+'/'+name+'.utf',s)
 out('create',create+save('blocks'));out('init',init+save('init'));out('probe',probe+'savestringlisttofile(ll,"'+dir+'\\ids.log");')
 out('wire',wire+zoom+save('wired'));out('conf',conf+zoom+save(model));out('render',render+zoom+'savescreenshot("'+dir+'\\all.png",2);\n')
 fs.writeFileSync(dir+'/sources.json',JSON.stringify(arr))
 fs.copyFileSync('Blank.prt',dir+'/Blank.prt')
 if(process.argv[2]=='patch'&&fs.existsSync(dir+'/blocks.prt'))replace(dir+'/blocks',dir+'/edited',arr)
}

