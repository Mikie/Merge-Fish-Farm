# powershell -File sheet_mix.ps1 <mix_dir> <style_A_dir> <style_B_dir>  -> Compare.png (all styles) and Views.png (every side of the mix)
param($o,$a,$bd); Add-Type -AssemblyName System.Drawing
$f=New-Object Drawing.Font 'Arial',22,([Drawing.FontStyle]::Bold); $k=[Drawing.Brushes]::MidnightBlue
function New-Sheet($w,$h){$script:b=New-Object Drawing.Bitmap $w,$h;$script:g=[Drawing.Graphics]::FromImage($b);$g.Clear([Drawing.ColorTranslator]::FromHtml('#c8e0f5'));$g.InterpolationMode='HighQualityBicubic'}
function Add-Pic($p,$x,$y,$s){$i=[Drawing.Image]::FromFile($p);$g.DrawImage($i,$x,$y,$s,$s);$i.Dispose()}
$all=@(('Guppy','Guppy'),('RoboRay','Robo Ray'),('IceCreamEel','Ice Cream Eel'),('CosmicMegalodon','Megalodon'))
New-Sheet 1800 1260; $c=0
foreach($t in @(($a,'First style'),($bd,'Block style'),($o,'MIX'))){$r=0
 foreach($n in 'Guppy','CosmicMegalodon'){Add-Pic "$($t[0])\pics\${n}_threeq.png" ($c*600+10) ($r*610+45) 580;$r++}
 $g.DrawString($t[1],$f,$k,$c*600+16,10);$c++}
$g.Dispose();$b.Save("$o\Compare.png");$b.Dispose()
New-Sheet 1950 1850; $r=0
foreach($n in $all){$c=0
 foreach($v in @(('threeq','3/4 view'),('front','front'),('side','side'),('behind','from behind'))){Add-Pic "$o\pics\$($n[0])_$($v[0]).png" ($c*450) ($r*460+10) 450;$g.DrawString("$($n[1]), $($v[1])",$f,$k,$c*450+14,$r*460+8);$c++}
 Add-Pic "$o\pics\$($n[0])_shape.png" 1810 ($r*460+60) 128; Add-Pic "$o\pics\$($n[0])_threeq.png" 1842 ($r*460+220) 64; Add-Pic "$o\pics\$($n[0])_behind.png" 1842 ($r*460+310) 64;$r++}
$g.Dispose();$b.Save("$o\Views.png");$b.Dispose()
