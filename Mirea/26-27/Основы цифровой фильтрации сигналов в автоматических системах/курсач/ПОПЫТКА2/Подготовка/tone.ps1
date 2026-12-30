$ErrorActionPreference='Stop'
$root=Join-Path $pwd 'КР19_в_SimInTech'
New-Item -ItemType Directory -Force $root|Out-Null
if(!(Test-Path "$root/SimInTech")){Copy-Item 'SimInTech' -Destination $root -Recurse}
foreach($f in 10,55,120){
 $t=Join-Path $pwd "Подготовка/T$f"
 New-Item -ItemType Directory -Force $t |Out-Null
 Copy-Item "SimInTech/F$f/F$f.prt" "$t/source.prt"
 $hi=@{10='4.23';55='4.065';120='4.035'}[$f]
 $m=@"
var pid,gg:integer;
pid=getcurrentprojectid;
setpropasstring(getobj(2),"d","0");
gg=getgraphicidbyengine(getengineofblock(getobj(25)));
setgraphicheader(gg,"Без шума. $f Гц");
setgraphicxauto(gg,0);setgraphicxscales(gg,4+$($hi)i);
saveproject(pid,"$t\Tone$f.prt");
"@
 $shot=@"
var gg:integer;
gg=getgraphicidbyengine(getengineofblock(getobj(25)));
savegraphicscreenshot(gg,2,"$t\tone.png");
"@
 [IO.File]::WriteAllText("$t/set.txt",$m,[Text.Encoding]::GetEncoding(1251))
 [IO.File]::WriteAllText("$t/snap.txt",$shot,[Text.Encoding]::GetEncoding(1251))
 & ./Подготовка/run.ps1 $t source set 0
 & ./Подготовка/run.ps1 $t "Tone$f" snap 2100
 $p=New-Item -ItemType Directory -Force "$root/SimInTech/Tone$f"
 Copy-Item "$t/Tone$f.prt","$t/*.dat" $p.FullName
 Get-Content "$t/Bilinear19_y.dat"|Select-Object -Index 2240,2241,2254,2268
}
