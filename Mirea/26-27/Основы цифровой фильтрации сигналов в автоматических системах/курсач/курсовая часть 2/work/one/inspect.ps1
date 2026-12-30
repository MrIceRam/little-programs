param($tag='KR2')
. ./helpers.ps1
$code='var pid,ll,bb,ww,gg,ii,jj,kk:integer;pid=getcurrentprojectid;ll=createstringlist;'
foreach($n in 209,210){$code+='bb=getobj('+ $n+');addstringlist(ll,getobjname(bb)+" "+getpropasstring(bb,"FileName"),0);'}
$code+='savestringlisttofile(ll,"ROOT\'+$tag+'verify.log");'
foreach($i in 0,1,2){
 $data=if($i -eq 2){Read-Sim ../graphs.txt}elseif($i -eq 1){Get-Content Twicegraphs.utf -Raw -Encoding UTF8}else{Get-Content Entrygraphs.utf -Raw -Encoding UTF8}
 $ids=[regex]::Matches($data,'getobj\((\d+)\)')|ForEach-Object {$_.Groups[1].Value}
 $pre=if($i -eq 0){''}else{"getsubmodelid(getobj($($i+208))),"}
 foreach($j in 0..($ids.Count-1)){
 $code+="gg=getgraphicidbyengine(getengineofblock(getobj($pre$($ids[$j]))));savegraphicscreenshot(gg,2,`"ROOT\$tag-$i-$j.png`");`n"
 }
}
Invoke-Sim $tag $code 4500 inspect
Read-Sim ($tag+'verify.log')
Get-ChildItem "$tag-*.png"|Measure-Object -Property Length -Minimum -Maximum
