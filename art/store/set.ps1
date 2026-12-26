# Words and arrows over the final images (coordinates are 1920x1080). Numbers are the game's real earnings.
$q=Full "$shots\Giant.jpg"; Save $q 'Thumbnail_01_Giant'
$q=Full "$shots\Chain.jpg"; $g=$q[2]
Arrow $g 170 575 335 420 42 62 '#ffffff'; Arrow $g 985 265 1150 130 46 74 '#ffffff'
Txt $g '$1/s' 245 965 118; Txt $g '$1Qa/s' 715 965 126; Txt $g '$288Qa/s' 1440 965 168 'rainbow'; Save $q 'Thumbnail_02_Evolve'
$q=Full "$shots\Merge.jpg"; $g=$q[2]; Txt $g 'MERGE 3!' 430 115 158 '#ffffff'; Arrow $g 735 330 905 385 50 84 '#ff2d2d'; Txt $g '?' 1400 690 360 '#ffe02e'; Save $q 'Thumbnail_03_Merge'
$q=Full "$shots\Kraken.jpg"; Save $q 'Thumbnail_04_Kraken'
$q=Full "$shots\Days.jpg"; $g=$q[2]; Txt $g 'DAY 1' 790 125 150; Txt $g 'DAY 100' 1590 975 150 '#ffe02e'; Save $q 'Thumbnail_05_Day100'
$q=Full "$shots\Xmas.jpg"; Save $q 'Thumbnail_06_Christmas'
$q=Full "$shots\Chest.jpg"; Save $q 'Thumbnail_07_Treasure'
$q=Full "$shots\Dragon.jpg"; Save $q 'Thumbnail_08_Dragon'
$q=Full "$shots\Burger.jpg"; Save $q 'Thumbnail_09_Burger'
$q=Full "$shots\Alien.jpg"; Save $q 'Thumbnail_10_Alien'
