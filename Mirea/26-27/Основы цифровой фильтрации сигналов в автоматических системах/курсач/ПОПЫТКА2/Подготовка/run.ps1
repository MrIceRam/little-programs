param($dir,$proj,$mac="",$ms=2400)
$ErrorActionPreference="Stop"
$env:TEMP=(Resolve-Path "$PSScriptRoot/tmp").Path
$env:TMP=$env:TEMP
$cwd=(Resolve-Path -LiteralPath $dir).Path
$arg="/silentmode /nodialogs /desctopisparent /reopen $proj.prt /width 2120 /height 1340 "
if($ms){$arg+="/runall /sleep $ms "}
if($mac){$arg+="/projmacros $mac.txt "}
$p=Start-Process -FilePath 'D:\Programs\SimInTech\SimInTech64\bin\mmain.exe' -WorkingDirectory $cwd -WindowStyle Hidden -ArgumentList "$arg /exit" -PassThru
if(!$p.WaitForExit(36000)){throw "Timeout $($p.Id)"}
Write-Output "$proj exit $($p.ExitCode)"
