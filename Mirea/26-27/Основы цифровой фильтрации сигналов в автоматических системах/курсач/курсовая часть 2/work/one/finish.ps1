param($tag='KR2')
. ./helpers.ps1
$code='var pid,ll,bb,ww,gg,ii,jj,kk:integer;pid=getcurrentprojectid;ll=createstringlist;'
for($i=0;$i -lt 2;$i++){
$x=-530+1060*$i;$y=545
$f=@('TwiceReady','plots')[$i]
$lab=@('Опыт при 560 Гц  (двойной щелчок)','18 графиков отчёта  (двойной щелчок)')[$i]
$code+=@"
bb=createblock(pid,"Субмодель");
addstringlist(ll,datatostr(reloadsubmodel(bb,"ROOT\$f.prt")),0);
setpropasstring(bb,"FileName","");
initsubmodelports(bb);reinitsubmodel(bb);
setobjpoint(bb,1,($x,$y));
setobjpoint(bb,2,($($x+165),$y));
setobjpoint(bb,3,($x,$($y-38)));
setobjpoint(bb,4,($($x+0),$($y-9)));
setblocklabel(bb,"$lab");
addstringlist(ll,getobjname(bb),0);
addstringlist(ll,datatostr(getobjcount),0);
"@
}
$code+=@"
savestringlisttofile(ll,"ROOT\$tag.log");
zoomrect(-1090,-496,1090,640);
saveproject(pid,"ROOT\$tag.prt");
savescreenshot("ROOT\$tag.png",2);
"@
Invoke-Sim EntryReady $code 0 menu
Read-Sim "$tag.log"




