# Words and arrows over Astra's final images (coordinates are 1920x1080). Numbers are the game's real earnings.
$q=Full "$shots\Giant_v1.png"; Save $q '01-Giant'
$q=Full "$shots\Chain_v2.png"; $g=$q[2]
Arrow $g 185 600 400 480 50 60 '#ffffff'; Arrow $g 500 470 640 340 45 64 '#ffffff'; Arrow $g 1000 330 1205 190 55 72 '#ffffff'
Txt $g '$1/s' 165 890 96; Txt $g '$17B/s' 475 890 108; Txt $g '$1Qa/s' 905 890 124; Txt $g '$288Qa/s' 1545 900 138 'rainbow'; Save $q '02-Chain'
$q=Full "$shots\Merge_v1.png"; $g=$q[2]; Arrow $g 715 590 1000 590 65 96 '#ff2d2d'; Txt $g '?' 1535 720 360 '#ffffff' 0 0.001; Txt $g 'MERGE 3!' 500 180 175 '#ffffff'; Save $q '03-Merge'
$q=Full "$shots\Farm_v2.png"; Txt $q[2] '$119Qa/s' 960 160 215 'rainbow'; Save $q '04-Farm'
$q=Full "$shots\Days_v1.png"; $g=$q[2]; Txt $g 'DAY 1' 455 140 175; Txt $g 'DAY 100' 1440 140 175 '#ffe02e'; Save $q '05-Days'
Copy-Item "$shots\Icon_v3.png" "$out\Icon.png"
