param($name="Joined")
. ./helpers.ps1
$code='var pid,ll,bb,ww,gg,ii,jj,kk:integer;pid=getcurrentprojectid;ll=createstringlist;'
for($i=0;$i -lt 4;$i++){
$tag=@('Signal','Fast','Noise','Charts')[$i]
$code+=@"
bb=getobj($($i+1));addstringlist(ll,getobjname(bb)+" "+getpropasstring(bb,"FileName"),0);
kk=getsubmodelid(bb);
addstringlist(ll,getobjclassname(getobj(kk,1)),0);
savestringlisttofile(ll,"ROOT\$name-result.log");
"@
if($i -lt 3){$data=Get-Content ($tag+'graphs.utf') -Raw -Encoding UTF8}else{$data=Read-Sim ../graphs.txt}
$ids=[regex]::Matches($data,'getobj\((\d+)\)')|ForEach-Object {$_.Groups[1].Value}
foreach($j in $(if($i -eq 3){0,7,17}else{1,3,5,9})){
$code+="gg=getgraphicidbyengine(getengineofblock(getobj(kk,$($ids[$j]))));savegraphicscreenshot(gg,2,`"ROOT\$name$tag$j.png`");`n"
}
}
$code+='gotopage("Macro_0");zoomrect(-1030,-520,1030,520);savescreenshot("ROOT\'+$name+'view.png",2);'
Invoke-Sim $name $code 4800 check
Read-Sim "$name-result.log"
