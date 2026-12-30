param([int]$from=0)
Set-Location $PSScriptRoot
$ErrorActionPreference='Stop'
function Invoke-GraphStep($a,$b,$m){
[IO.File]::WriteAllText("$pwd/Bode19/$b.txt",[IO.File]::ReadAllText("$pwd/Bode19/$b.utf"),[Text.Encoding]::GetEncoding(1251))
& ./run.ps1 Bode19 $a $b $m
}
node makegraphs.js;node buildgraph.js
if($from -eq 0){Invoke-GraphStep Blank create 0}
node buildgraph.js patch
Invoke-GraphStep edited init 0
Invoke-GraphStep init wire 0
Invoke-GraphStep wired conf 1800
Invoke-GraphStep Bode19 render 1800
Copy-Item Bode19/Bode19.prt ../КР19_в_SimInTech/SimInTech/
