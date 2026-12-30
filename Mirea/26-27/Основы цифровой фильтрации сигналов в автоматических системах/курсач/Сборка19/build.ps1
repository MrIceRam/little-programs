$ErrorActionPreference="Stop"
$root="КР19/SimInTech"
foreach($tag in "Fast19","Euler280","Euler560"){
 $d="Сборка19/$tag"
 foreach($pair in @(@("base","create",0),@("blocks","wire",0),@("model","graphs",4200))){
  if(!(Test-Path "$d/$($pair[0]).prt")){throw $tag}
  & "$PSScriptRoot/run.ps1" $d $pair[0] $pair[1] $pair[2]
 }
 New-Item -ItemType Directory -Force -Path "$root/$tag" | Out-Null
 Copy-Item "$d/$tag.prt" "$root/$tag/"
 & "$PSScriptRoot/run.ps1" "$root/$tag" $tag "" 5200
}
foreach($tag in "Main19","Step19","Noise19"){
 & "$PSScriptRoot/run.ps1" "$root/$tag" $tag export 4400
}
