$q=Full "$shots\giant.png"; Save $q '01_Giant'
$q=Full "$shots\chain.png"; $g=$q[2]
Arrow $g 175 640 330 520 45 62 "#ffffff"; Arrow $g 520 440 690 370 45 66 "#ffffff"; Arrow $g 1010 330 1190 255 45 72 "#ffffff"; Txt $g "`$1/s" 175 905 100; Txt $g "`$17B/s" 520 905 104; Txt $g "`$1Qa/s" 890 905 104; Txt $g "`$288Qa/s" 1530 950 150 "rainbow"; Save $q "02_Chain"
$q=Full "$shots\merge.png"; $g=$q[2]; Arrow $g 800 470 1090 470 70 96 '#ff2d2d'; Txt $g "?" 1500 690 380 '#ffffff'; Txt $g 'MERGE 3!' 560 120 165 '#ffffff'; Save $q '03_Merge'
$q=Full "$shots\farm.png"; Txt $q[2] '$119Qa/s' 960 150 210 'rainbow'; Save $q '04_Farm'
$q=Open "$shots\day1.jpg"; $g=$q[2]; $q[0].Dispose(); $P={param($x,$y) New-Object Drawing.PointF $x,$y}
Half $g "$shots\day1.jpg" 0 -480 @((& $P 0 0),(& $P 1010 0),(& $P 910 1080),(& $P 0 1080)); Half $g "$shots\day100.jpg" 0 790 @((& $P 1010 0),(& $P 1920 0),(& $P 1920 1080),(& $P 910 1080))
$g.DrawLine((New-Object Drawing.Pen (C '#0b0b14'),34),1010,-10,910,1090); $g.DrawLine((New-Object Drawing.Pen (C '#ffffff'),16),1010,-10,910,1090)
Txt $g 'DAY 1' 450 120 170; Txt $g 'DAY 100' 1440 120 170 '#ffe02e'; Save $q '05_Day1_Day100'
$i=[Drawing.Image]::FromFile("$shots\icon1.jpg");$b=New-Object Drawing.Bitmap 1024,1024;$g=[Drawing.Graphics]::FromImage($b);$g.InterpolationMode='HighQualityBicubic';$g.PixelOffsetMode='HighQuality';$g.DrawImage($i,(New-Object Drawing.Rectangle 0,0,1024,1024),300,0,764,764,'Pixel');$g.Dispose();$b.Save("$out\Icon_A.png")
