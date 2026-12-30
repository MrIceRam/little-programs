param($tag,$freq)
. ./helpers.ps1
node buttons.js $tag $freq
foreach($p in @(@('Base','create'),@('Blocks','wire'))){Invoke-Sim ($tag+$p[0]) (Get-Content ($tag+$p[1]+'.utf') -Raw -Encoding UTF8) 0 ($tag+$p[1])}
Invoke-Sim $tag (Get-Content ($tag+'graphs.utf') -Raw -Encoding UTF8) 1500 ($tag+'graphs')
Get-Item ($tag+'Ready.prt')|Select-Object Name,Length



