param($f=10,$start=0)
$ErrorActionPreference="Stop"
Set-Location "$PSScriptRoot/$f"
node ../gen.js $f
if($LASTEXITCODE){throw "gen"}
foreach($u in Get-ChildItem *.utf){[IO.File]::WriteAllText("$pwd/$($u.BaseName).txt",[IO.File]::ReadAllText($u.FullName),[Text.Encoding]::GetEncoding(1251))}
if($start -le 0){& ../run.ps1 . base Screate 0}
if($start -le 1){& ../run.ps1 . SBlocks Swire 0}
if($start -le 2){& ../run.ps1 . S Sgraphs 2500}
& ../run.ps1 . SReady zoom 2400
Get-Content idx.json;Get-ChildItem *.dat |ForEach-Object {$_.Name;Get-Content $_ -TotalCount 3}
