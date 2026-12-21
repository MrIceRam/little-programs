function Help-Sim($name) {foreach($f in Get-Content paths.txt|Where-Object {([IO.Path]::GetFileNameWithoutExtension($_)) -match $name}){$s=((Get-Content $f -Raw -Encoding UTF8) -replace '(?s).*?<main[^>]*>','' -replace '<[^>]+>',' ' -replace '\s+',' ');$s.Substring(0,[Math]::Min(2500,$s.Length))}}
$enc=[Text.Encoding]::GetEncoding(1251)
function Invoke-Sim([string]$proj,[string]$code,[int]$waitms=0,[string]$key='go'){
 $cmd="/silentmode /nodialogs /desctopisparent /reopen $proj.prt /width 2120 /height 1340 "
 if($waitms){$cmd+="/runall /sleep $waitms "}
 if($code){[IO.File]::WriteAllText("$pwd\$key.txt",$code.Replace('ROOT',"$pwd"),$enc);$cmd+="/projmacros $key.txt "}
 $x=Start-Process 'C:\SimInTech64\bin\mmain.exe' -WindowStyle Hidden -WorkingDirectory $pwd -ArgumentList "$cmd /exit" -PassThru
 if(!$x.WaitForExit(22000)){throw "Timeout $($x.Id)"}
 "Done $proj $($x.ExitCode)"
}
function Read-Sim($file){$enc.GetString([IO.File]::ReadAllBytes((Resolve-Path $file)))}

