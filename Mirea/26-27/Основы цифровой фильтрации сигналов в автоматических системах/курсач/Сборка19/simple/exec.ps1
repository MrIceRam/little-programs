param($proj,$macro,[int]$ms=0)
$ErrorActionPreference='Stop'
$src=Join-Path $PSScriptRoot "$macro.utf"
[IO.File]::WriteAllText("$PSScriptRoot\$macro.txt",[IO.File]::ReadAllText($src),[Text.Encoding]::GetEncoding(1251))
& "$PSScriptRoot/../run.ps1" $PSScriptRoot $proj $macro $ms
