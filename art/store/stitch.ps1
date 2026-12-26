# stitch.ps1 -tiles "a,b,c,d" (tl,tr,bl,br captures) -fov 44 -out x.png    one capture + -fov 0 = plain centre crop
param($tiles,$fov,$out,$w=1920,$h=1080)
Add-Type -AssemblyName System.Drawing
Add-Type -ReferencedAssemblies System.Drawing -TypeDefinition @'
using System; using System.Drawing; using System.Drawing.Imaging; using System.Runtime.InteropServices; using System.Threading.Tasks;
public static class St {
 static byte[] Load(string p,out int w,out int h){ using(var b0=new Bitmap(p)) using(var b=b0.Clone(new Rectangle(0,0,b0.Width,b0.Height),PixelFormat.Format24bppRgb)){ w=b.Width;h=b.Height; var d=b.LockBits(new Rectangle(0,0,w,h),ImageLockMode.ReadOnly,PixelFormat.Format24bppRgb); var a=new byte[w*h*3]; for(int y=0;y<h;y++) Marshal.Copy(d.Scan0+y*d.Stride,a,y*w*3,w*3); b.UnlockBits(d); return a; } }
 public static void Run(string[] t,double fov,string o,int W,int H){
  var im=new byte[4][]; int w=0,h=0; for(int i=0;i<4;i++) im[i]=Load(t[i],out w,out h);
  double T=Math.Tan(fov/2*Math.PI/180), tf=T*.62, asp=(double)w/h; var res=new byte[W*H*3]; int SS=2;
  var cy=new double[4];var sy=new double[4];var cp=new double[4];var sp=new double[4];
  for(int k=0;k<4;k++){ double yw=Math.Atan((k%2==0?-1:1)*T*16/9*.5), pt=Math.Atan((k<2?1:-1)*T*.5)*Math.Cos(yw); cy[k]=Math.Cos(-yw);sy[k]=Math.Sin(-yw);cp[k]=Math.Cos(pt);sp[k]=Math.Sin(pt); }
  Parallel.For(0,H,Y=>{ for(int X=0;X<W;X++){ double r=0,g=0,b=0,ws=0;
   for(int s=0;s<SS*SS;s++){ double u=(X+(s%SS+.5)/SS)/W, v=(Y+(s/SS+.5)/SS)/H, x=(2*u-1)*T*16/9, y=(1-2*v)*T, z=-1;
    for(int k=0;k<4;k++){ double fx=k%2==0?.5-u:u-.5, fy=k<2?.5-v:v-.5; double a=Math.Min(1,Math.Max(0,fx/.012+.5))*Math.Min(1,Math.Max(0,fy/.012+.5)); if(a<=0) continue;
     // undo yaw, then pitch
     double x1=cy[k]*x-sy[k]*z, z1=sy[k]*x+cy[k]*z, y2=cp[k]*y+sp[k]*z1, z2=-sp[k]*y+cp[k]*z1;
     double px=(x1/-z2/(tf*asp)+1)/2*w-.5, py=(1-y2/-z2/tf)/2*h-.5; if(px<0||py<0||px>w-1.001||py>h-1.001){ px=Math.Min(Math.Max(px,0),w-1.001);py=Math.Min(Math.Max(py,0),h-1.001);a*=.001; }
     int ix=(int)px,iy=(int)py; double dx=px-ix,dy=py-iy; int q=(iy*w+ix)*3; var A=im[k]; double c00=(1-dx)*(1-dy),c10=dx*(1-dy),c01=(1-dx)*dy,c11=dx*dy;
     b+=a*(A[q]*c00+A[q+3]*c10+A[q+w*3]*c01+A[q+w*3+3]*c11); g+=a*(A[q+1]*c00+A[q+4]*c10+A[q+w*3+1]*c01+A[q+w*3+4]*c11); r+=a*(A[q+2]*c00+A[q+5]*c10+A[q+w*3+2]*c01+A[q+w*3+5]*c11); ws+=a; } }
   int o2=(Y*W+X)*3; res[o2]=(byte)Math.Min(255,b/ws+.5);res[o2+1]=(byte)Math.Min(255,g/ws+.5);res[o2+2]=(byte)Math.Min(255,r/ws+.5);} });
  using(var B=new Bitmap(W,H,PixelFormat.Format24bppRgb)){ var d=B.LockBits(new Rectangle(0,0,W,H),ImageLockMode.WriteOnly,PixelFormat.Format24bppRgb); for(int y=0;y<H;y++) Marshal.Copy(res,y*W*3,d.Scan0+y*d.Stride,W*3); B.UnlockBits(d); B.Save(o,ImageFormat.Png);} } }
'@
$t=$tiles.Split(',')
if($t.Count -eq 4){[St]::Run($t,$fov,$out,$w,$h)}else{$i=[Drawing.Image]::FromFile($t[0]);$b=New-Object Drawing.Bitmap $w,$h;$g=[Drawing.Graphics]::FromImage($b);$g.InterpolationMode='HighQualityBicubic';$g.PixelOffsetMode='HighQuality';$sw=$i.Height*$w/$h;$g.DrawImage($i,(New-Object Drawing.Rectangle 0,0,$w,$h),[single](($i.Width-$sw)/2),0,[single]$sw,[single]$i.Height,'Pixel');$b.Save($out);$g.Dispose()}
