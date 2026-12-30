from pathlib import Path
import shutil
W=Path('Подготовка')
t=Path('../курсовая часть 2/work/redo/final.js').read_text('utf-8-sig')
t=t[:t.index('function base')]+"""let F=560,name="S",f=Number(process.argv[2]),noise=true;
"""+t[t.index('let pre='):]
t=t.replace('for(let j of [0,1])','for(let j of [0])').replace('prop("size",256)','prop("size",1024)')
t=t[:t.index('if(!noise)')]+"""block('s','Синусоида',30,136,{props:prop('a','[3]')+prop('w','['+2*Math.PI*f+']'),label:f+' Гц'})
block('n','Нормальный шум',30,248,{label:'Шум',props:prop("d","0.25")+prop("qt",1/F)})
sum('in',144,192,[1,1])
link('s','in',1,[[96,136],[96,180]]);link('n','in',2,[[96,248],[96,204]])
"""+t[t.index("delay('x1'"):]
t=t.replace('dt=true','dt=false').replace('2,true);delay','2,false);delay').replace('2,true)\\n','2,false)\\n').replace('2,true);\n','2,false);\n').replace('2,true)\n','2,false)\n')
t=t.replace('prop("tau","["+1/F+"]")','prop("tau","["+1/F+"]")+prop("init_by_inputs",0)')
t=t.replace("for(let [n,label]", """block('tf','Дискретная передаточная ф-я обратного аргумента',410,-104,{w:50,h:34,props:prop("a","[[1,"+-g1+","+-g2+"]]")+prop("b","[["+b0+","+b1+","+b2+"]]")+prop("tau","["+1/F+"]"),label:'Дискретная передаточная функция',py:-74})
spec('st',816,-184);scope('standard',916,-96,2);file('r',916,-32)
tree('wm','@we','tf',0,[[256,-104],[300,-104]],1)
tree('wn','tf','standard',0,[[724,-104],[840,-104]],1)
tree('ww','@wm','standard',1,[[300,-48],[780,-48],[780,-88]],2)
tree('ww','@wn','st',0,[[724,-184]],1)
tree('ww','@wn','r',0,[[840,-32]],2)
for(let [n,label]""")
t=t.replace("{input:'Вход'","{standard:'W(z)',stplot:'Спектр W(z)',input:'Вход'").replace("['direct','canon']","['direct','canon','standard']")
t=t.replace("method+'. '+label","label+'   '+f+' Гц'").replace('0+0.2i','0+'+"' + (f==10?0.65:f==55?0.18:0.11) + '"+'i')
t=t.replace(" graphs+='savegraphicscreenshot",r""" if(sp)graphs+='setgraphiccolor(gg,0,'+(n=='sxplot'?255:32768)+');setgraphicxauto(gg,0);setgraphicxscales(gg,0+280i);\n'
 if(!sp&&n!='input')graphs+='setgraphiccolor(gg,0,32768);setgraphiccolor(gg,1,255);\n'
 graphs+='savegraphicscreenshot""")
t=t.replace('let zoom=','let zoom=').replace('zoomrect(-1024,-510,1024,510)','zoomrect(-1070,-755,55,526)')
t=t.replace("graphs+=zoom+save('Ready')",r"""let shot=graphs.split('\\n').filter(l=>l.startsWith('gg=')||l.startsWith('savegraphic')).join('\\n')
graphs+=zoom+save('Ready')
let cap=graphs.slice(pre.length).split('zoomrect')[0]
let act=pre+cap.replaceAll('0+280i','0+'+(f==10?45:130)+'i').replaceAll('plot.png','zoom.png').replaceAll('standard.png','standard2.png').replaceAll('direct.png','direct2.png').replaceAll('canon.png','canon2.png')
for(let [k,x,y,X,Y] of [['all',-1030,-750,20,500],['dir',-1000,-488,0,64],['can',-1000,54,0,490],['tf',-1000,-745,0,-410]])act+='zoomrect('+[x,y,X,Y]+');savescreenshot("'+process.cwd()+'\\'+k+'.png",2);\n'
fs.writeFileSync('zoom.utf',act)
fs.writeFileSync('idx.json',JSON.stringify(idxcopy))""").replace("for(let j of [0])","let idxcopy;for(let j of [0])").replace("function point(x,y)","idxcopy=idx;function point(x,y)")
(W/'gen.js').write_text(t,'utf8')
for f in [10,55,120]:
 p=W/str(f);p.mkdir(exist_ok=True)
 shutil.copyfile(W/'base.prt',p/'base.prt')

