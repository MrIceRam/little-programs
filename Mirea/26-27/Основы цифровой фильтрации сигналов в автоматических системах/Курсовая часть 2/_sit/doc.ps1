$ErrorActionPreference='Stop';$here=(Get-Location).Path;$dir="$here\SimInTech 19";$src="$here\Защита 19\Курсовая работа 2.docx";$work="$here\_sit\doc";if(!(Test-Path $work)){[IO.Compression.ZipFile]::ExtractToDirectory($src,$work)};$word="$work\word";[xml]$xml=Get-Content "$word\document.xml" -Raw;[xml]$rels=Get-Content "$word\_rels\document.xml.rels" -Raw;$body=$xml.document.body;$ps=@($body.ChildNodes | Where-Object LocalName -eq p);
Add-Type -AssemblyName System.Drawing
$w='http://schemas.openxmlformats.org/wordprocessingml/2006/main'
$script:id=100
$prototype=$ps[75].CloneNode($true)
$imgfiles=@{}
function Set-ReportText($pos,$value){
 $nodes=$ps[$pos].SelectNodes(".//*[local-name()='t']")
 foreach($x in $nodes){$x.InnerText=''}
 $nodes[0].InnerText=$value
}
function Add-Figures($pos,$list,$width,$box=$null){
 foreach($row in $list.Split('|')){
 $new=$prototype.CloneNode($true)
 $new.RemoveAttribute('paraId','http://schemas.microsoft.com/office/word/2010/wordml')
 [void]$new.RemoveChild($new.r)
 foreach($name in $row.Split(',')){
 $script:id++;$num=$script:id
 $r=$prototype.r.CloneNode($true)
 $path="$here\_sit\$name.png"
 $pic=[Drawing.Image]::FromFile($path)
 $iw=$pic.Width;$ih=$pic.Height;$pic.Dispose()
 $cx=[int]($width*360000)
 $cy=[int]($cx*$ih/$iw)
 $blip=$r.SelectSingleNode(".//*[local-name()='blip']")
 if($box){
 $crop=$xml.CreateElement('a','srcRect',$blip.NamespaceURI)
 $xy=@(($box[0]/$iw),($box[1]/$ih),(1-$box[2]/$iw),(1-$box[3]/$ih))
 for($i=0;$i -lt 4;$i++){$crop.SetAttribute(@('l','t','r','b')[$i],([int]($xy[$i]*100000)).ToString())}
 [void]$blip.ParentNode.InsertAfter($crop,$blip)
 $cy=[int]($cx*($box[3]-$box[1])/($box[2]-$box[0]))
 }
 foreach($size in $r.SelectNodes(".//*[local-name()='extent' or local-name()='ext']")){$size.cx="$cx";$size.cy="$cy"}
 $dp=$r.SelectSingleNode(".//*[local-name()='docPr']");$dp.id="$num";$dp.name="SimInTech $num"
 $r.SelectSingleNode(".//*[local-name()='cNvPr']").name="$name.png"
 $blip.embed="rId$num"
 $rel=$rels.SelectSingleNode("//*[local-name()='Relationship' and @Id='rId10']").CloneNode($true)
 $rel.Id="rId$num";$rel.Target="media/$name.png";[void]$rels.DocumentElement.AppendChild($rel);$imgfiles[$name]=$path
 [void]$new.AppendChild($r)
 }
 [void]$body.InsertBefore($new,$ps[$pos])
 }
}
function Start-ReportPage($pos){
 $br=$xml.CreateElement('w','pageBreakBefore',$w);[void]$ps[$pos].pPr.PrependChild($br)
}
Set-ReportText 76 'Рисунок 1. АЧХ и ФЧХ прототипа и цифровых фильтров до 500 Гц'
Set-ReportText 79 'В точке 2500 Гц фаза билинейного фильтра не определена. На рисунке 1 приведён участок до 500 Гц, охватывающий все три тестовые частоты. В этом диапазоне кривые почти совпадают. Численные различия приведены в таблице 3.'
Set-ReportText 95 'Временные графики показывают первые 100 мс. Спектр рассчитан в SimInTech по отсчётам 500–999. За 0,1 с укладываются 2 и 40 периодов. Шаг ДПФ равен 10 Гц. Для ненулевых частот до 500 Гц амплитуда равна 2|X[k]|/500. Отрезки соединяют соседние отсчёты спектра.'
Set-ReportText 96 'Амплитуды выхода составили 0,9460 и 0,0554 В. Результаты прямой и канонической форм совпадают в масштабе рисунка.'
Set-ReportText 106 'Рисунок 6. Отклик прототипа и приведённые импульсные характеристики цифровых фильтров при T = 0,2 мс'
Set-ReportText 113 'Рисунок 7. Влияние шага на АЧХ и ФЧХ в диапазоне 0–500 Гц'
Set-ReportText 110 'При T = 0,5 мс в Step.prt частота дискретизации равна 2000 Гц, частота Найквиста — 1000 Гц. Пересчитаем коэффициенты по формулам разделов 2 и 3.'
Set-ReportText 116 'Нули сохраняются. При увеличении шага билинейное преобразование сильнее растягивает шкалу частот. При ИИХ спектральные копии сближаются, и наложение усиливается.'
Set-ReportText 117 '10. Проверка на гармониках'
Set-ReportText 122 'Рисунок 9. Сигналы на входе и выходе и спектральная плотность мощности'
Set-ReportText 101 'На 20 Гц получено 0,9448 В, на 400 Гц — 0,0587 В. Остаточная высокочастотная пульсация немного больше, чем при билинейном преобразовании.'
Set-ReportText 128 'Для обеих структур в основном опыте максимальное расхождение выходов не превысило 10⁻¹⁴ В. Каноническая форма требует две ячейки памяти вместо четырёх.'
Set-ReportText 94 'Рисунок 4. Временные диаграммы и односторонние спектры'
Set-ReportText 100 'Рисунок 5. Временные диаграммы и односторонние спектры'
Add-Figures 75 'plot0,plot1' 8.05
Add-Figures 83 'whole' 14.8 @(34,90,745,451)
Add-Figures 88 'whole' 14.3 @(130,452,745,764)
Add-Figures 93 't00,t01|t02,plot7' 7.25
Add-Figures 99 't10,t11|t12,plot8' 7.6
Add-Figures 105 'plot2' 12.5
Add-Figures 112 'plot3,plot4|plot5,plot6' 6.45
Add-Figures 121 'plot9' 10.6
function Add-LineBefore($pos,$template,$value){
 $line=$ps[$template].CloneNode($true);$line.RemoveAttribute('paraId','http://schemas.microsoft.com/office/word/2010/wordml')
 $nodes=$line.SelectNodes(".//*[local-name()='t']");foreach($x in $nodes){$x.InnerText=''};$nodes[0].InnerText=$value
 [void]$body.InsertBefore($line,$ps[$pos])
}
Add-LineBefore 121 106 'Рисунок 8. Спектры выходов двух фильтров в опыте Freq.prt'
Add-LineBefore 121 117 '10.1. Фильтрация белого шума'
Add-Figures 121 'n00,n01|n10,n11|plot10,plot11' 6.36
Add-Figures 134 'whole' 16 @(28,85,1500,770)
Add-Figures 138 'whole' 15.6 @(790,90,1500,451)
Add-Figures 141 'whole' 15.6 @(890,452,1500,764)
Add-LineBefore 146 117 'Приложение Б. Анализ в SimInTech'
Add-LineBefore 146 104 'В проекте White.prt генератор нормального шума подключён к обеим структурам каждого фильтра. Временные графики показывают вход и два выхода.'
Add-Figures 146 'whitepic' 15.4 @(60,95,1015,560)
Add-LineBefore 146 106 'Рисунок Б.1. Схемы с источниками нормального шума'
Add-Figures 146 'layout' 12.1 @(120,42,860,638)
Add-LineBefore 146 106 'Рисунок Б.2. Проект Charts.prt с блоками «График Y от X»'
Add-LineBefore 146 104 'В первой строке показаны АЧХ, ФЧХ и импульсный отклик. Далее идут сравнение шагов и спектры. Макрос Recalc.txt рассчитывает массивы в SimInTech по формулам фильтров и записям сигналов.'
[void]$body.RemoveChild($ps[146])
foreach($i in 75,83,88,93,99,105,112,121,134,138,141){[void]$body.RemoveChild($ps[$i])}
foreach($rel in @($rels.Relationships.Relationship | Where-Object Target -match '^media/image([3-9]|1[0-3])\.png$')){[void]$rels.DocumentElement.RemoveChild($rel)}
$output="$dir\Курсовая 19 — SimInTech.docx"
$stream=[IO.File]::Open($output,'Create')
$zip=[IO.Compression.ZipArchive]::new($stream,'Create')
function Write-XmlEntry($name,$x){$s=$zip.CreateEntry($name).Open();$x.Save($s);$s.Dispose()}
try{
 foreach($file in Get-ChildItem $work -Recurse -File -Force){
 $name=$file.FullName.Substring($work.Length+1).Replace('\','/')
 if($name -in 'word/document.xml','word/_rels/document.xml.rels' -or $name -match '^word/media/image([3-9]|1[0-3])\.png$'){continue}
 [void][IO.Compression.ZipFileExtensions]::CreateEntryFromFile($zip,$file.FullName,$name)
 }
 Write-XmlEntry 'word/document.xml' $xml;Write-XmlEntry 'word/_rels/document.xml.rels' $rels
 foreach($k in $imgfiles.Keys){[void][IO.Compression.ZipFileExtensions]::CreateEntryFromFile($zip,$imgfiles[$k],"word/media/$k.png")}
}finally{$zip.Dispose();$stream.Dispose()}

