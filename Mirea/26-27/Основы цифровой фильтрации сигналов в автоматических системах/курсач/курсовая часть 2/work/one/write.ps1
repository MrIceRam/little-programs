$ErrorActionPreference='Stop'
. ./doc.ps1 |Out-Null
function Edit-Para($n,$from,$to){
 $r=$ps[$n].SelectSingleNode(".//*[local-name()='t']")
 if(!$r.InnerText.Contains($from)){throw "missed $n"}
 $r.InnerText=$r.InnerText.Replace($from,$to)
}
Edit-Para 76 'Каждый блок Δt выполняет задержку 1/z на один такт.' 'При частоте 280 Гц задержка 1/z равна двум шагам Δt по 1/560 с.'
Edit-Para 93 'В проекте Main19.prt три' 'Три'
Edit-Para 146 'В проекте Step19.prt уменьшим' 'Уменьшим'
Edit-Para 152 'В Noise19.prt использованы' 'Для моделирования белого шума использованы'
Edit-Para 159 'Общий вид Main19.prt' 'Схемы фильтров'
Edit-Para 161 'Общий вид Noise19.prt' 'Схемы фильтров'
Edit-Para 162 'В каждом проекте слева' 'На обеих схемах слева'
Edit-Para 163 ' Эти спектры приведены в Plots19.prt.' ''
if($doc.InnerText -match 'файл|папк|\.prt|Main19|Noise19|Step19|Plots19|\.dat'){throw 'references'}
Copy-Item source.docx clean.docx
$z=[IO.Compression.ZipFile]::Open((Resolve-Path clean.docx).Path,'Update')
try{
foreach($n in $pics.Keys){
 $entry=$z.GetEntry("word/media/image$n.png");$o=$entry.Open();$o.SetLength(0)
 $im=[IO.File]::ReadAllBytes((Resolve-Path $pics[$n][0]));$o.Write($im,0,$im.Length);$o.Dispose()
 $crop=$ps[$pics[$n][1]].SelectSingleNode(".//*[local-name()='srcRect']")
 $w=[int]($im[18]*256+$im[19]);$h=[int]($im[22]*256+$im[23]);$bounds=$pics[$n]
 $crop.SetAttribute('l', [string][math]::Round(100000*$bounds[2]/$w));$crop.SetAttribute('t',[string][math]::Round(100000*$bounds[3]/$h))
 $crop.SetAttribute('r',[string][math]::Round(100000*(1-$bounds[4]/$w)));$crop.SetAttribute('b',[string][math]::Round(100000*(1-$bounds[5]/$h)))
}
$o=$z.GetEntry('word/document.xml').Open();$o.SetLength(0);$doc.Save($o);$o.Dispose()
}finally{$z.Dispose()}
$app=New-Object -ComObject Word.Application
$app.Visible=$false;$app.DisplayAlerts=0
try{$d=$app.Documents.Open("$pwd\clean.docx",$false,$true);$d.ExportAsFixedFormat("$pwd\clean.pdf",17);$d.Close(0)}finally{$app.Quit()}
pdftoppm -scale-to 370 -png clean.pdf pg
