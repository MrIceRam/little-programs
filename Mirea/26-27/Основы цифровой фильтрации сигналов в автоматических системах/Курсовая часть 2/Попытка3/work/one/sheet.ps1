param($pattern='pg*.png',$out='contact.png',$cols=4,$sw=262,$sh=370)
Add-Type -AssemblyName System.Drawing
$files=@(Get-ChildItem -Filter $pattern -File|Sort-Object Name)
$b=[Drawing.Bitmap]::new([int]($sw*$cols),[int]($sh*[math]::Ceiling($files.Count/$cols)))
$g=[Drawing.Graphics]::FromImage($b)
$g.Clear([Drawing.Color]::LightGray)
for($k=0;$k -lt $files.Count;$k++){
$im=[Drawing.Image]::FromFile($files[$k].FullName)
$g.DrawImage($im,[int]($k%$cols*$sw),[int]([math]::Floor($k/$cols)*$sh),($sw-2),($sh-2));$im.Dispose()}
$b.Save("$pwd\$out");$g.Dispose();$b.Dispose()
