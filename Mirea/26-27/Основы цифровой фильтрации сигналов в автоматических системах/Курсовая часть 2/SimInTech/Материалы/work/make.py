from pathlib import Path
root=Path.cwd()
a=['var pid,bb,ll,ii:integer;','pid=getcurrentprojectid;','ll=createstringlist;']
def log(expr):
 a.extend([f'addstringlist(ll,datatostr({expr}),0);',f'savestringlisttofile(ll,"{root}\\work\\info.txt");'])
log('setprop(pid,"hmax",0.0002)')
log('getprop(pid,"hmax")')
for i,n in enumerate(['Синусоида','Сумматор','Усилитель','Задержка на шаг интегрирования','Временной график','В файл']):
 a.append(f'bb=createblock(pid,"{n}");')
 log('bb')
 a.append(f'if bb>0 then begin  ')
 if i==1:log('setpropasstring(bb,"a","[1,1,1]")')
 if i==4:log('setprop(bb,"InPortCount",2)')
 a.append('initobject(bb);')
 log('getobjpoint(bb,3)')
 log('getobjpoint(bb,4)')
 log('getobjpoint(bb,1)')
 log('getobjpoint(bb,2)')
 log('getblockportcount(bb)')
 a.append('for (ii=0,getblockportcount(bb)-1) begin')
 log('getportpoint(getblockportid(bb,ii))')
 a.append('end;end;')
a.append(f'saveproject(pid,"{root}\\work\\check.prt");')
Path('work/build.txt').write_text('\n'.join(a),encoding='cp1251')


