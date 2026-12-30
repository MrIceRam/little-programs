param($proj,$name,$script,[int]$ms=0)
$dir="$PSScriptRoot\$proj"
[IO.File]::WriteAllText("$dir\$script.txt",[IO.File]::ReadAllText("$dir\$script.utf"),[Text.Encoding]::GetEncoding(1251))
& "$PSScriptRoot\..\run.ps1" $dir $name $script $ms
