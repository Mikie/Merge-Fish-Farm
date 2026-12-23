# powershell -File sheet.ps1 <out_dir>  -> one review sheet per fish
param($o); Add-Type -AssemblyName System.Drawing
foreach($n in 'Guppy','CosmicMegalodon'){
 $b=New-Object Drawing.Bitmap 2100,1400; $g=[Drawing.Graphics]::FromImage($b); $g.Clear([Drawing.ColorTranslator]::FromHtml('#c8e0f5')); $g.InterpolationMode='HighQualityBicubic'
 $f=New-Object Drawing.Font 'Arial',20,([Drawing.FontStyle]::Bold); $k=[Drawing.Brushes]::MidnightBlue; $i=0
 foreach($v in @(('threeq','3/4 view'),('front','Front'),('side','Side'),('rear','Rear'),('game','From above, like in play'))){
  $x=($i%3)*700;$y=[math]::Floor($i/3)*700;$p=[Drawing.Image]::FromFile("$o\pics\${n}_$($v[0]).png");$g.DrawImage($p,$x,$y,700,700);$g.DrawString($v[1],$f,$k,$x+16,$y+12);$p.Dispose();$i++}
 $p=[Drawing.Image]::FromFile("$o\pics\${n}_old.png");$g.DrawImage($p,1400,740,470,470);$g.DrawString("Today's fish",$f,$k,1416,712);$p.Dispose()
 $g.DrawString("Phone size",$f,$k,1890,712);$j=0
 foreach($v in 'threeq','side','front'){$p=[Drawing.Image]::FromFile("$o\pics\${n}_$v.png");$g.DrawImage($p,1930,770+$j*90,64,64);$p.Dispose();$j++}
 $g.Dispose();$b.Save("$o\${n}_sheet.png");$b.Dispose()}
