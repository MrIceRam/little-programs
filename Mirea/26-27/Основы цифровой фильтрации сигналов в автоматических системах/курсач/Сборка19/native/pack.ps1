$ErrorActionPreference="Stop"
$enc=[Text.Encoding]::GetEncoding(1251)
$d='Сборка19/test19'
$root='КР19_SimInTech/SimInTech'
$s=Get-Content 'Сборка19/native/recalc.utf' -Raw
$s=$s.Replace('var mm:array2;', "var mm:array2;\var ktv:array=141#0;\var dtv:array=141#0;".Replace('\',"\n").Replace('\n',"`n"))
$s=[regex]::Replace($s,'(?m)^savetab\(\[ffb,(sx(\w+)),(\w+),(phix\w+),(phiy\w+),(.+?)\],', {
param($m)
$g=$m.Groups
"for(jj=1,141) begin`nktv[jj]=$($g[3])[jj]/($($g[1])[jj]+1e-30);dtv[jj]=$($g[5])[jj]-$($g[4])[jj];`nend;`nsavetab([ffb,$($g[1]),$($g[3]),$($g[4]),$($g[5]),$($g[6]),ktv,dtv],"
})
[IO.File]::WriteAllText("$pwd/$d/Compare19/recalc.txt",$s,$enc)
$pl=[IO.File]::ReadAllText("$pwd/курсовая часть 2/Проекты/Recalc19.txt",$enc)
$pl=$pl.Replace('loadtab("Noise19\','loadtab(extractfilepath(getprojectfilename(pid))+"..\Noise19\').Replace('loadtab("','loadtab(extractfilepath(getprojectfilename(pid))+"..\Main19\')
$pl=$pl -replace '(savetab\(\[.*?\],)"','$1extractfilepath(getprojectfilename(pid))+"'
[IO.File]::WriteAllText("$pwd/$d/Plots19/recalc.txt",$pl,$enc)
& ./Сборка19/run.ps1 "$d/Compare19" Compare19 recalc 0
& ./Сборка19/run.ps1 "$d/Plots19" Plots19 recalc 0
Get-ChildItem "$d/Plots19" -Name
Get-Content "$d/Compare19/resb280.dat" -TotalCount 1
New-Item -ItemType Directory -Force "$root/Compare19" | Out-Null
Copy-Item "$d/Compare19/Compare19.prt","$d/Compare19/recalc.txt" "$root/Compare19/"
Copy-Item "$d/Plots19/recalc.txt" "$root/Plots19/"

