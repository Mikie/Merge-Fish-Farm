# powershell -File sheet_set.ps1 <dir> <out.png> <Name,Name,...>  -> every side of each fish, outline and phone size
param($o,$out,$names); Add-Type -AssemblyName System.Drawing
$f=New-Object Drawing.Font 'Arial',20,([Drawing.FontStyle]::Bold); $k=[Drawing.Brushes]::MidnightBlue; $n=$names.Split(',')
$b=New-Object Drawing.Bitmap 1750,($n.Count*400+10);$g=[Drawing.Graphics]::FromImage($b);$g.Clear([Drawing.ColorTranslator]::FromHtml('#c8e0f5'));$g.InterpolationMode='HighQualityBicubic';$r=0
function Add-Pic($p,$x,$y,$s){$i=[Drawing.Image]::FromFile($p);$g.DrawImage($i,$x,$y,$s,$s);$i.Dispose()}
foreach($x in $n){$c=0;foreach($v in 'threeq','front','side','behind'){Add-Pic "$o\pics\${x}_$v.png" ($c*400) ($r*400+10) 400;$c++}
 $g.DrawString(($x -creplace '(?<=[a-z])(?=[A-Z])',' '),$f,$k,12,($r*400+10))
 Add-Pic "$o\pics\${x}_shape.png" 1610 ($r*400+30) 128;Add-Pic "$o\pics\${x}_threeq.png" 1642 ($r*400+190) 64;Add-Pic "$o\pics\${x}_behind.png" 1642 ($r*400+280) 64;$r++}
$g.Dispose();$b.Save($out)
