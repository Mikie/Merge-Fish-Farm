# Adds the few words and arrows (Fredoka One, the game's own font) and writes the finished set.
param($shots,$out,$font)
Add-Type -AssemblyName System.Drawing; $D=[Drawing.Drawing2D.SmoothingMode]
$pf=New-Object Drawing.Text.PrivateFontCollection; $pf.AddFontFile($font); $fam=$pf.Families[0]
function C($h){[Drawing.ColorTranslator]::FromHtml($h)}
function Open($n,$w=1920,$h=1080){$i=[Drawing.Image]::FromFile($n);$b=New-Object Drawing.Bitmap $w,$h;$g=[Drawing.Graphics]::FromImage($b);$g.InterpolationMode='HighQualityBicubic';$g.PixelOffsetMode='HighQuality';$g.SmoothingMode='AntiAlias';@($i,$b,$g)}
function Full($n){$q=Open $n;$q[2].DrawImage($q[0],0,0,1920,1080);$q[0].Dispose();$q}
function Txt($g,$s,$x,$y,$sz,$col='#ffffff',$rot=0,$line=0.2){
 $p=New-Object Drawing.Drawing2D.GraphicsPath; $p.AddString($s,$fam,0,[single]$sz,(New-Object Drawing.PointF 0,0),[Drawing.StringFormat]::GenericTypographic); $r=$p.GetBounds()
 $m=New-Object Drawing.Drawing2D.Matrix; $m.Translate($x,$y); $m.Rotate($rot); $m.Translate(-($r.X+$r.Width/2),-($r.Y+$r.Height/2)); 
 if($col -eq 'rainbow'){$br=New-Object Drawing.Drawing2D.LinearGradientBrush $r,(C '#ff0000'),(C '#ff0000'),0.0;$cb=New-Object Drawing.Drawing2D.ColorBlend;$cb.Colors=@((C '#ff3b3b'),(C '#ff9d1e'),(C '#ffe81e'),(C '#3dff4a'),(C '#2fd8ff'),(C '#4a7dff'),(C '#d14bff'));$cb.Positions=[single[]](0,.17,.33,.5,.67,.83,1);$br.InterpolationColors=$cb}else{$br=New-Object Drawing.SolidBrush (C $col)}
 $old=$g.Transform; $g.Transform=$m
 $pen=New-Object Drawing.Pen (C '#0b0b14'),([single]($sz*$line)); $pen.LineJoin='Round'
 $g.TranslateTransform(0,$sz*.045,'Append'); $g.DrawPath($pen,$p); $g.Transform=$m; $g.DrawPath($pen,$p); $g.FillPath($br,$p); $g.Transform=$old }
function Arrow($g,$x1,$y1,$x2,$y2,$bend,$w,$col='#ff2d2d'){ # curved arrow with outline
 $mx=($x1+$x2)/2;$my=($y1+$y2)/2;$dx=$x2-$x1;$dy=$y2-$y1;$L=[math]::Sqrt($dx*$dx+$dy*$dy);$cx=$mx+$dy/$L*$bend;$cy=$my-$dx/$L*$bend
 $n=24;$a=@();$b=@(); $te=1-($w*1.15/$L)
 for($i=0;$i -le $n;$i++){$t=$te*$i/$n;$u=1-$t;$px=$u*$u*$x1+2*$u*$t*$cx+$t*$t*$x2;$py=$u*$u*$y1+2*$u*$t*$cy+$t*$t*$y2;$tx=2*$u*($cx-$x1)+2*$t*($x2-$cx);$ty=2*$u*($cy-$y1)+2*$t*($y2-$cy);$l=[math]::Sqrt($tx*$tx+$ty*$ty);$nx=-$ty/$l;$ny=$tx/$l;$hw=$w*(.22+.13*$i/$n)
  $a+=New-Object Drawing.PointF ($px+$nx*$hw),($py+$ny*$hw);$b=,(New-Object Drawing.PointF ($px-$nx*$hw),($py-$ny*$hw))+$b;$ex=$px;$ey=$py;$fx=$nx;$fy=$ny}
 $pts=$a+(New-Object Drawing.PointF ($ex+$fx*$w*.8),($ey+$fy*$w*.8))+(New-Object Drawing.PointF $x2,$y2)+(New-Object Drawing.PointF ($ex-$fx*$w*.8),($ey-$fy*$w*.8))+$b
 $pen=New-Object Drawing.Pen (C '#0b0b14'),([single]($w*.3));$pen.LineJoin='Round';$g.DrawPolygon($pen,[Drawing.PointF[]]$pts);$g.FillPolygon((New-Object Drawing.SolidBrush (C $col)),[Drawing.PointF[]]$pts)}
function Save($q,$n){$q[2].Dispose();$q[1].Save("$out\$n.png");$q[1].Dispose()}
function Half($g,$n,$sx,$sw,$poly){$i=[Drawing.Image]::FromFile($n);$p=New-Object Drawing.Drawing2D.GraphicsPath;$p.AddPolygon([Drawing.PointF[]]$poly);$g.SetClip($p);$k=1080/$i.Height;$g.DrawImage($i,(New-Object Drawing.Rectangle $sw,0,([int]($i.Width*$k)),1080),[single]$sx,0,[single]$i.Width,[single]$i.Height,'Pixel');$g.ResetClip();$i.Dispose()}
. "$PSScriptRoot\set.ps1"
