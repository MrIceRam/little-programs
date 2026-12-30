Add-Type -AssemblyName System.Drawing
Add-Type @"
using System;
using System.Runtime.InteropServices;
using System.Text;
public class SitApp {
 public delegate bool W(IntPtr h,int l);
 [DllImport("user32.dll")] public static extern bool EnumWindows(W a,int l);
 [DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr h,out int p);
 [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr h,out System.Drawing.Rectangle r);
 [DllImport("user32.dll")] public static extern bool PrintWindow(IntPtr h,IntPtr hdc,int f);
 [DllImport("user32.dll")] public static extern int GetWindowText(IntPtr h,StringBuilder t,int n);
 [DllImport("user32.dll")] public static extern bool IsWindowVisible(IntPtr h);
}
"@ -ReferencedAssemblies 'System.Drawing.Primitives'
$x=Start-Process 'C:\SimInTech64\bin\mmain.exe' -WindowStyle Hidden -WorkingDirectory $pwd -ArgumentList '/silentmode /nodialogs /reopen All.prt /runall /sleep 11000 /exit' -PassThru
Start-Sleep -Seconds 9
[SitApp]::EnumWindows({param($h,$l)
[int]$pr=0;[void][SitApp]::GetWindowThreadProcessId($h,[ref]$pr)
if($pr -eq $x.Id){
$r=[Drawing.Rectangle]::new(0,0,0,0);[void][SitApp]::GetWindowRect($h,[ref]$r);$w=$r.Width-$r.X;$v=$r.Height-$r.Y
if($w -gt 220 -and $v -gt 100 -and $w -lt 4000 -and $v -lt 3000){
$t=[Text.StringBuilder]::new(500);[void][SitApp]::GetWindowText($h,$t,500)
if([SitApp]::IsWindowVisible($h) -or $t.ToString() -match 'Сообщ|ошиб|проект|SimInTech|All'){
Write-Host $h $t $w $v
$b=[Drawing.Bitmap]::new($w,$v);$g=[Drawing.Graphics]::FromImage($b);$dc=$g.GetHdc();[void][SitApp]::PrintWindow($h,$dc,2);$g.ReleaseHdc($dc);$b.Save("$pwd\sit$h.png");$g.Dispose();$b.Dispose()
}
}
}
return $true},0)
$x.WaitForExit(17000)

