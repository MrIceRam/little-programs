param($tag='Joined',$a='SignalReady',$b='FastReady',$c='NoiseReady')
. ./helpers.ps1
$items=@($a,$b,$c,'plots')
$t=@('Синусоиды    /    280 Гц','Синусоиды    /    560 Гц','Белый шум    /    280 Гц','Графики отчёта    /    18 шт.')
$code='var pid,ll,bb,ww,gg,ii,jj,kk:integer;pid=getcurrentprojectid;ll=createstringlist;'
for($i=0;$i -lt 4;$i++){
$x= -144+288*($i%2);$y=-84+156*[Math]::Floor($i/2)
$code+=@"
bb=createblock(pid,"Субмодель");
setobjpoint(bb,1,($x,$y));
setobjpoint(bb,2,($($x+64),$y));
setobjpoint(bb,3,($x,$($y-36)));
setobjpoint(bb,4,($($x-86),$($y+48)));
addstringlist(ll,datatostr(reloadsubmodel(bb,"ROOT\$($items[$i]).prt")),0);
setpropasstring(bb,"FileName","");
setblocklabel(bb,"$($t[$i])");
addstringlist(ll,getobjname(bb),0);
"@
}
$code+=@"
savestringlisttofile(ll,"ROOT\$tag.log");
zoomrect(-392,-200,392,200);
saveproject(pid,"ROOT\$tag.prt");
savescreenshot("ROOT\$tag.png",2);
"@
Invoke-Sim root $code 0 merge
Read-Sim "$tag.log";Get-Item "$tag.prt" |Select-Object Name,Length
