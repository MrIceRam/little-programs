Add-Type -AssemblyName System.IO.Compression.FileSystem
$z=[IO.Compression.ZipFile]::OpenRead((Resolve-Path source.docx).Path)
$reader=[IO.StreamReader]::new($z.GetEntry('word/document.xml').Open());[xml]$doc=$reader.ReadToEnd();$reader.Dispose();$z.Dispose()
$ps=$doc.SelectNodes("//*[local-name()='body']/*[local-name()='p']")
for($i=0;$i -lt $ps.Count;$i++){ $s=$ps[$i].InnerText;if($s -match 'файл|откры|папк|проект|prt|dat|\.txt|запуск|ярлык|наход|хран|график|пересчит|располож|каталог|моделир'){ "$i $s" }}
