-- Photo stage used for the store art. Runs only inside a playtest: a ModuleScript "StageLib" in ReplicatedStorage, required from the client. Nothing here ships with the game.

local S={} local RS=game.ReplicatedStorage local L=game.Lighting
function S.clear() local f=workspace:FindFirstChild("Stage") if f then f:Destroy() end f=Instance.new("Folder") f.Name="Stage" f.Parent=workspace S.f=f return f end
function S.hud()
 local P=game.Players.LocalPlayer for _,g in P.PlayerGui:GetChildren() do if g:IsA("ScreenGui") then g.Enabled=false end end
 pcall(function() game.StarterGui:SetCoreGuiEnabled(Enum.CoreGuiType.All,false) end)
 for _,x in workspace:GetDescendants() do if x:IsA("BillboardGui") or x:IsA("ProximityPrompt") then x.Enabled=false end end
 if P.Character then for _,x in P.Character:GetDescendants() do if x:IsA("BasePart") or x:IsA("Decal") then x.LocalTransparencyModifier=1 x.Transparency=1 end end end
 L.DepthOfField.Enabled=false L.SunRays.Enabled=false
end
function S.cam(p,a,fov,roll) local c=workspace.CurrentCamera c.CameraType=Enum.CameraType.Scriptable c.FieldOfView=fov c.CFrame=CFrame.lookAt(p,a)*CFrame.Angles(0,0,math.rad(roll or 0)) end
-- one tile of a sharper picture: turn the camera to look at tile (i,j) of n x n and narrow the view
function S.fish(name,pos,scale,yaw,pitch,roll)
 local m=RS.Fish[name]:Clone() m:ScaleTo(m:GetScale()*scale) for _,x in m:GetDescendants() do if x:IsA("BasePart") then x.Anchored=true x.CastShadow=true if x.Material==Enum.Material.Neon then x.Material=Enum.Material.SmoothPlastic x.Color=x.Color:Lerp(Color3.new(1,1,1),.12) end end end
 m:PivotTo(CFrame.new(pos)*CFrame.Angles(0,math.rad(yaw or 0),0)*CFrame.Angles(math.rad(pitch or 0),0,math.rad(roll or 0))) m.Parent=S.f return m end
function S.line(m,col,fill) local h=Instance.new("Highlight") h.FillTransparency=1 h.OutlineColor=col or Color3.fromRGB(20,16,34) h.OutlineTransparency=0 h.DepthMode=Enum.HighlightDepthMode.Occluded h.Adornee=m h.Parent=m return h end
-- R6 pose: angles in degrees. arms {forward, outward, twist}
function S.bacon(pos,scale,yaw,p)
 p=p or {} local m=RS.StoreBacon:Clone() local H=m:FindFirstChildOfClass("Humanoid")
 local hair=m:FindFirstChildOfClass("Accessory") local hh=hair and hair.Handle local rel=hh and m.Head.CFrame:ToObjectSpace(hh.CFrame)
 if hh then local a=hh:FindFirstChildOfClass("Attachment") local b=a and m.Head:FindFirstChild(a.Name) if b then rel=b.CFrame*a.CFrame:Inverse() end end
 for _,x in m:GetDescendants() do if x:IsA("JointInstance") or x:IsA("WeldConstraint") then x:Destroy() elseif x:IsA("BasePart") then x.Anchored=true x.CanCollide=false end end
 local r=math.rad local T=CFrame.new(0,3,0)*CFrame.new(0,-1,0)*CFrame.Angles(r(p.lean or 0),0,r(p.tilt or 0))*CFrame.new(0,1,0) local cf={}
 cf.Torso=T local hd=p.head or {0,0,0} cf.Head=T*CFrame.new(0,1,0)*CFrame.Angles(0,r(hd[1]),0)*CFrame.Angles(r(hd[2]),0,r(hd[3] or 0))*CFrame.new(0,.5,0)
 local function arm(s,a) return T*CFrame.new(s*1,.5,0)*CFrame.Angles(0,0,r(s*a[2]))*CFrame.Angles(r(a[1]),r(a[3] or 0),0)*CFrame.new(s*.5,-.5,0) end
 cf["Right Arm"]=arm(1,p.R or {0,0}) cf["Left Arm"]=arm(-1,p.L or {0,0})
 local function leg(s,a) return T*CFrame.new(s*.5,-1,0)*CFrame.Angles(0,0,r(s*(a[2] or 0)))*CFrame.Angles(r(a[1]),0,0)*CFrame.new(0,-1,0) end
 cf["Right Leg"]=leg(1,p.RL or {0,0}) cf["Left Leg"]=leg(-1,p.LL or {0,0})
 for k,v in cf do m[k].CFrame=v end if hh then hh.CFrame=cf.Head*rel end m.HumanoidRootPart.CFrame=T
 if p.face then m.Head.face.Texture=p.face end
 if H then H.RequiresNeck=false H.EvaluateStateMachine=false H.PlatformStand=true H.DisplayDistanceType=Enum.HumanoidDisplayDistanceType.None end
 m.PrimaryPart=m.HumanoidRootPart m.WorldPivot=CFrame.new() m.PrimaryPart=nil m.WorldPivot=CFrame.new()
 m:ScaleTo(scale) m:PivotTo(CFrame.new(pos)*CFrame.Angles(0,r(yaw or 0),0)) m.Parent=S.f return m end

local S={} local RS=game.ReplicatedStorage local L=game.Lighting
function S.clear() local f=workspace:FindFirstChild("Stage") if f then f:Destroy() end f=Instance.new("Folder") f.Name="Stage" f.Parent=workspace S.f=f return f end
function S.hud()
 local P=game.Players.LocalPlayer for _,g in P.PlayerGui:GetChildren() do if g:IsA("ScreenGui") then g.Enabled=false end end
 pcall(function() game.StarterGui:SetCoreGuiEnabled(Enum.CoreGuiType.All,false) end)
 for _,x in workspace:GetDescendants() do if x:IsA("BillboardGui") or x:IsA("ProximityPrompt") then x.Enabled=false end end
 if P.Character then for _,x in P.Character:GetDescendants() do if x:IsA("BasePart") or x:IsA("Decal") then x.LocalTransparencyModifier=1 x.Transparency=1 end end end
 L.DepthOfField.Enabled=false L.SunRays.Enabled=false
end
function S.cam(p,a,fov,roll) local c=workspace.CurrentCamera c.CameraType=Enum.CameraType.Scriptable c.FieldOfView=fov c.CFrame=CFrame.lookAt(p,a)*CFrame.Angles(0,0,math.rad(roll or 0)) end
-- one tile of a sharper picture: turn the camera to look at tile (i,j) of n x n and narrow the view
function S.fish(name,pos,scale,yaw,pitch,roll)
 local m=RS.Fish[name]:Clone() m:ScaleTo(m:GetScale()*scale) for _,x in m:GetDescendants() do if x:IsA("BasePart") then x.Anchored=true x.CastShadow=true if x.Material==Enum.Material.Neon then x.Material=Enum.Material.SmoothPlastic x.Color=x.Color:Lerp(Color3.new(1,1,1),.12) end end end
 m:PivotTo(CFrame.new(pos)*CFrame.Angles(0,math.rad(yaw or 0),0)*CFrame.Angles(math.rad(pitch or 0),0,math.rad(roll or 0))) m.Parent=S.f return m end
function S.line(m,col,fill) local h=Instance.new("Highlight") h.FillTransparency=1 h.OutlineColor=col or Color3.fromRGB(20,16,34) h.OutlineTransparency=0 h.DepthMode=Enum.HighlightDepthMode.Occluded h.Adornee=m h.Parent=m return h end
-- R6 pose: angles in degrees. arms {forward, outward, twist}
function S.bacon(pos,scale,yaw,p)
 p=p or {} local m=RS.StoreBacon:Clone() local H=m:FindFirstChildOfClass("Humanoid")
 local hair=m:FindFirstChildOfClass("Accessory") local hh=hair and hair.Handle local rel=hh and m.Head.CFrame:ToObjectSpace(hh.CFrame)
 if hh then local a=hh:FindFirstChildOfClass("Attachment") local b=a and m.Head:FindFirstChild(a.Name) if b then rel=b.CFrame*a.CFrame:Inverse() end end
 for _,x in m:GetDescendants() do if x:IsA("JointInstance") or x:IsA("WeldConstraint") then x:Destroy() elseif x:IsA("BasePart") then x.Anchored=true x.CanCollide=false end end
 local r=math.rad local T=CFrame.new(0,3,0)*CFrame.new(0,-1,0)*CFrame.Angles(r(p.lean or 0),0,r(p.tilt or 0))*CFrame.new(0,1,0) local cf={}
 cf.Torso=T local hd=p.head or {0,0,0} cf.Head=T*CFrame.new(0,1,0)*CFrame.Angles(0,r(hd[1]),0)*CFrame.Angles(r(hd[2]),0,r(hd[3] or 0))*CFrame.new(0,.5,0)
 local function arm(s,a) return T*CFrame.new(s*1,.5,0)*CFrame.Angles(0,0,r(s*a[2]))*CFrame.Angles(r(a[1]),r(a[3] or 0),0)*CFrame.new(s*.5,-.5,0) end
 cf["Right Arm"]=arm(1,p.R or {0,0}) cf["Left Arm"]=arm(-1,p.L or {0,0})
 local function leg(s,a) return T*CFrame.new(s*.5,-1,0)*CFrame.Angles(0,0,r(s*(a[2] or 0)))*CFrame.Angles(r(a[1]),0,0)*CFrame.new(0,-1,0) end
 cf["Right Leg"]=leg(1,p.RL or {0,0}) cf["Left Leg"]=leg(-1,p.LL or {0,0})
 for k,v in cf do m[k].CFrame=v end if hh then hh.CFrame=cf.Head*rel end m.HumanoidRootPart.CFrame=T
 if p.face then m.Head.face.Texture=p.face end
 if H then H.RequiresNeck=false H.EvaluateStateMachine=false H.PlatformStand=true H.DisplayDistanceType=Enum.HumanoidDisplayDistanceType.None end
 m.PrimaryPart=m.HumanoidRootPart m.WorldPivot=CFrame.new() m.PrimaryPart=nil m.WorldPivot=CFrame.new()
 m:ScaleTo(scale) m:PivotTo(CFrame.new(pos)*CFrame.Angles(0,r(yaw or 0),0)) m.Parent=S.f return m end

local Y=2000 S.Y=Y local hex=Color3.fromHex
function S.P(x,y,z,sx,sy,sz,col,mat) local p=Instance.new("Part") p.Anchored=true p.CanCollide=false p.Size=Vector3.new(sx,sy,sz) p.CFrame=CFrame.new(x,Y+y,z) p.Color=hex(col) p.Material=mat or Enum.Material.Plastic if not mat then p.MaterialVariant="FarmStuds" end p.TopSurface=0 p.BottomSurface=0 p.Parent=S.f return p end
function S.water(x,z,sx,sz,y) local p=S.P(x,(y or 1.2)-1,z,sx,2,sz,"54c4ff",Enum.Material.SmoothPlastic) local t=workspace.Plots:FindFirstChild("WaterTex",true) if t then local q=t:Clone() q.Parent=p end return p end
function S.pond(x,z,sx,sz) S.water(x,z,sx,sz) for _,r in {{x,z-sz/2-1,sx+4,2},{x,z+sz/2+1,sx+4,2},{x-sx/2-1,z,2,sz},{x+sx/2+1,z,2,sz}} do S.P(r[1],1,r[2],r[3],2,r[4],"929ab0") S.P(r[1],2.15,r[2],r[3]+.2,.3,r[4]+.2,"b0b8cc") end end
function S.ground(col) for i=-2,2 do for j=0,2 do S.P(i*400,-1,j*400,400,2,400,col or "4fd12f") end end end
function S.hills(z,cols,seed) local R=Random.new(seed or 5) cols=cols or {"45bb2c","56cc38","3aa826"} for i=-6,6 do local h=R:NextNumber(9,19) for k=0,2 do S.P(i*26+R:NextNumber(-4,4),h*(.5+.32*k),z+k*10,30,h*(1+.64*k),20,cols[(i+k)%3+1]) end end end
function S.prop(name,x,z,sc,yaw) for _,m in workspace.Plots.Plot1.Decor:GetChildren() do if m.Name==name then local c=m:Clone() for _,q in c:GetDescendants() do if q.Name:lower():find("snow") then q:Destroy() end end c:ScaleTo(c:GetScale()*sc) local b,sz=c:GetBoundingBox() c:PivotTo(CFrame.new(x,Y+sz.Y/2,z)*CFrame.Angles(0,math.rad(yaw or 0),0)*b:ToObjectSpace(c:GetPivot())) c.Parent=S.f return c end end end
function S.light(ct,lat,br,amb) for _,x in workspace:GetDescendants() do if x:IsA("ParticleEmitter") and not x:IsDescendantOf(S.f) then x.Enabled=false x:Clear() end end L.ClockTime=ct or 13 L.GeographicLatitude=lat or 30 L.Brightness=br or 3 local a=amb or Color3.fromRGB(140,140,150) L.Ambient=a L.OutdoorAmbient=a L.Atmosphere.Density=0 L.ShadowSoftness=.15 L.Bloom.Enabled=false end
function S.shoot(p,a,fov,i,n,roll) p=p+Vector3.new(0,Y,0) a=a+Vector3.new(0,Y,0) local R=game:GetService("RunService") pcall(function() R:UnbindFromRenderStep("StoreCam") end) R:BindToRenderStep("StoreCam",9999,function() S.cam(p,a,fov,roll) end) end

local Y=2000 S.Y=Y local hex=Color3.fromHex
function S.P(x,y,z,sx,sy,sz,col,mat) local p=Instance.new("Part") p.Anchored=true p.CanCollide=false p.Size=Vector3.new(sx,sy,sz) p.CFrame=CFrame.new(x,Y+y,z) p.Color=hex(col) p.Material=mat or Enum.Material.Plastic if not mat then p.MaterialVariant="FarmStuds" end p.TopSurface=0 p.BottomSurface=0 p.Parent=S.f return p end
function S.water(x,z,sx,sz,y) local p=S.P(x,(y or 1.2)-1,z,sx,2,sz,"54c4ff",Enum.Material.SmoothPlastic) local t=workspace.Plots:FindFirstChild("WaterTex",true) if t then local q=t:Clone() q.Parent=p end return p end
function S.pond(x,z,sx,sz) S.water(x,z,sx,sz) for _,r in {{x,z-sz/2-1,sx+4,2},{x,z+sz/2+1,sx+4,2},{x-sx/2-1,z,2,sz},{x+sx/2+1,z,2,sz}} do S.P(r[1],1,r[2],r[3],2,r[4],"929ab0") S.P(r[1],2.15,r[2],r[3]+.2,.3,r[4]+.2,"b0b8cc") end end
function S.ground(col) for i=-2,2 do for j=0,2 do S.P(i*400,-1,j*400,400,2,400,col or "4fd12f") end end end
function S.hills(z,cols,seed) local R=Random.new(seed or 5) cols=cols or {"45bb2c","56cc38","3aa826"} for i=-6,6 do local h=R:NextNumber(9,19) for k=0,2 do S.P(i*26+R:NextNumber(-4,4),h*(.5+.32*k),z+k*10,30,h*(1+.64*k),20,cols[(i+k)%3+1]) end end end
function S.prop(name,x,z,sc,yaw) for _,m in workspace.Plots.Plot1.Decor:GetChildren() do if m.Name==name then local c=m:Clone() for _,q in c:GetDescendants() do if q.Name:lower():find("snow") then q:Destroy() end end c:ScaleTo(c:GetScale()*sc) local b,sz=c:GetBoundingBox() c:PivotTo(CFrame.new(x,Y+sz.Y/2,z)*CFrame.Angles(0,math.rad(yaw or 0),0)*b:ToObjectSpace(c:GetPivot())) c.Parent=S.f return c end end end
function S.light(ct,lat,br,amb) for _,x in workspace:GetDescendants() do if x:IsA("ParticleEmitter") and not x:IsDescendantOf(S.f) then x.Enabled=false x:Clear() end end L.ClockTime=ct or 13 L.GeographicLatitude=lat or 30 L.Brightness=br or 3 local a=amb or Color3.fromRGB(140,140,150) L.Ambient=a L.OutdoorAmbient=a L.Atmosphere.Density=0 L.ShadowSoftness=.15 L.Bloom.Enabled=false end
function S.shoot(p,a,fov,i,n,roll) p=p+Vector3.new(0,Y,0) a=a+Vector3.new(0,Y,0) local R=game:GetService("RunService") pcall(function() R:UnbindFromRenderStep("StoreCam") end) R:BindToRenderStep("StoreCam",9999,function() S.cam(p,a,fov,roll) end) end

local V=Vector3.new
function S.F(n,x,y,z,sc,yaw,pitch,roll) local m=S.fish(n,V(x,Y+y,z),sc,yaw,pitch,roll) S.line(m) return m end
function S.B(x,y,z,sc,yaw,p) local m=S.bacon(V(x,Y+y,z),sc,yaw,p) S.line(m) return m end
function S.drops(x,y,z,rx,rz,n,h,sz,seed) local R=Random.new(seed or 3) for k=1,n do local a=2*math.pi*k/n+R:NextNumber(-.15,.15) local d=R:NextNumber(.95,1.35) local p=S.P(x+math.cos(a)*rx*d,y+R:NextNumber()^1.4*h,z+math.sin(a)*rz*d,1,1,1,R:NextNumber()<.6 and "62d2ff" or "d8f6ff",Enum.Material.SmoothPlastic) p.Shape=Enum.PartType.Ball local q=sz*R:NextNumber(.35,1) p.Size=V(q,q,q) p.Reflectance=.08 end end
function S.foam(x,y,z,rx,rz,n,sz) for k=1,n do local a=2*math.pi*k/n local p=S.P(x+math.cos(a)*rx,y,z+math.sin(a)*rz,1,1,1,"ffffff",Enum.Material.SmoothPlastic) p.Shape=Enum.PartType.Ball local q=sz*(.75+.5*((k*7)%5)/4) p.Size=V(q,q,q) end end
function S.base(nohill) S.clear() S.hud() S.ground() if not nohill then S.hills(85) end for _,x in workspace:GetDescendants() do if x:IsA("ParticleEmitter") then x:Destroy() end end for _,x in L:GetChildren() do if x:IsA("Sky") then x.StarCount=0 end end S.light(10.5,-35,2.6) L.ExposureCompensation=-.05 end
local CHEER={L={165,20},R={165,20},LL={12,4},RL={-12,4}}
local C={} S.C=C
function C.giant() S.base() S.pond(-9,14,36,24) S.prop("Tree",25,42,1.4) S.prop("Tree",-44,48,1.6,90)
 S.F("CosmicMegalodon",-9,5.6,13,3.6,16,12) S.foam(-9,1.2,13,9.5,9.5,30,2.2) S.drops(-9,2,13,12,9,34,8,1.5) S.B(9.2,0,-3,1.85,8,CHEER) return V(2,6,-23),V(-1.4,8.4,6),43 end
function C.icon1() S.base() S.water(0,0,400,120,1.2) S.F("CosmicMegalodon",-1.6,3.6,8,2.7,14,8) S.foam(-1.6,1.3,8,7.4,7.4,28,1.7) S.B(5.0,-2.6,-4.4,1.5,8,CHEER) return V(1,6.2,-19),V(.4,6.2,6),42 end
function C.icon2() S.base() S.B(0,-1.2,0,1.6,10,{L={178,8},R={178,8},LL={14,5},RL={-14,5},head={0,6}}) S.F("GoldenGoldfish",0,9.4,0,2.0,24,4) return V(1.5,4.5,-20),V(0,7.0,0),40 end
function C.icon3() S.base() S.F("BurgerBass",-2.6,3.4,3,2.5,16,0) S.B(4.6,-1.4,-2.5,1.55,14,{R={95,-12},L={20,14},LL={8,4},RL={-8,4},head={-14,0}}) return V(1,5.4,-19),V(.4,5.2,3),40 end
function C.chain() S.base() S.prop("Tree",34,52,1.5) S.F("Guppy",15.4,1.7,-2,1.25,14) S.F("BurgerBass",9.0,2.2,0,1.6,14) S.F("DragonFish",.6,2.9,3,2.0,14) S.F("CosmicMegalodon",-12.6,4.4,6,3.1,16) return V(0,8,-29),V(0,6.1,4),38 end
function C.merge() S.base() S.F("DragonFish",12.8,2.4,0,1.7,-16) S.F("DragonFish",5.6,2.4,-1,1.7,-10) S.F("DragonFish",9.6,9.0,3,1.7,-16) local m=S.F("AlienAngler",-9.6,4.2,3,2.8,14) for _,x in m:GetDescendants() do if x:IsA("BasePart") then x.Material=Enum.Material.SmoothPlastic x.Color=Color3.new(0,0,0) if x:IsA("MeshPart") then x.TextureID="" end end if x:IsA("SurfaceAppearance") then x:Destroy() end end return V(0,8,-29),V(0,6.4,4),38 end
local MIX=string.split("BurgerBass VikingPike RoboRay UnicornTuna GoldenGoldfish PiratePerch LavaSnapper WizardWrasse DragonFish CowboyCod GalaxyGuppy TopHatTrout CrystalCarp KingKoi DJDolphin AlienAngler PartyPuffer RocketTuna NinjaNemo DiscoDory KingKrakenfish ToasterFish GhostGrouper BowBetta IceCreamEel CoolCarp ChefSalmon BurgerBass AstroAngelfish DragonFish UnicornTuna VikingPike GalaxyGuppy LavaSnapper GoldenGoldfish PiratePerch WizardWrasse AlienAngler CowboyCod CrystalCarp RoboRay PartyPuffer TopHatTrout DJDolphin RocketTuna ToasterFish DiscoDory KingKoi"," ")
function S.farm() local R=Random.new(4) local n=0 for _,c in {{13.5,10},{-13.5,10},{13.5,33},{-13.5,33}} do S.pond(c[1],c[2],21,16) for _,gy in {-4.8,0,4.8} do for _,gx in {7.6,2.6,-2.6,-7.6} do n+=1 S.F(MIX[n],c[1]+gx+R:NextNumber(-.4,.4)+(gy==0 and -1 or 0),2.1,c[2]+gy,1.12,R:NextNumber(-36,36)) end end end S.prop("Tree",32,52,1.6) S.prop("Tree",-34,54,1.6,90) end
function C.farm() S.base() S.farm() S.B(0,0,-8,1.85,4,CHEER) return V(0,17,-31),V(0,4.6,6),40 end
function C.day1() S.base() S.pond(0,12,17,13) S.F("Guppy",0,2.2,10,1.7,12) S.B(6.4,0,-4,1.6,-8,{L={10,8},R={10,8},head={-16,-6}}) return V(0,12,-27),V(.6,4.4,5),38 end
function C.day100() S.base() S.farm() return V(-13,17,-24),V(-12,2.4,12),40 end
function S.go(k,tx,ty,n) if C[k] and S.last~=k then S.view={C[k]()} S.last=k end end

local V=Vector3.new
function S.F(n,x,y,z,sc,yaw,pitch,roll) local m=S.fish(n,V(x,Y+y,z),sc,yaw,pitch,roll) S.line(m) return m end
function S.B(x,y,z,sc,yaw,p) local m=S.bacon(V(x,Y+y,z),sc,yaw,p) S.line(m) return m end
function S.drops(x,y,z,rx,rz,n,h,sz,seed) local R=Random.new(seed or 3) for k=1,n do local a=2*math.pi*k/n+R:NextNumber(-.15,.15) local d=R:NextNumber(.95,1.35) local p=S.P(x+math.cos(a)*rx*d,y+R:NextNumber()^1.4*h,z+math.sin(a)*rz*d,1,1,1,R:NextNumber()<.6 and "62d2ff" or "d8f6ff",Enum.Material.SmoothPlastic) p.Shape=Enum.PartType.Ball local q=sz*R:NextNumber(.35,1) p.Size=V(q,q,q) p.Reflectance=.08 end end
function S.foam(x,y,z,rx,rz,n,sz) for k=1,n do local a=2*math.pi*k/n local p=S.P(x+math.cos(a)*rx,y,z+math.sin(a)*rz,1,1,1,"ffffff",Enum.Material.SmoothPlastic) p.Shape=Enum.PartType.Ball local q=sz*(.75+.5*((k*7)%5)/4) p.Size=V(q,q,q) end end
function S.base(nohill) S.clear() S.hud() S.ground() if not nohill then S.hills(85) end for _,x in workspace:GetDescendants() do if x:IsA("ParticleEmitter") then x:Destroy() end end for _,x in L:GetChildren() do if x:IsA("Sky") then x.StarCount=0 end end S.light(10.5,-35,2.6) L.ExposureCompensation=-.05 end
local CHEER={L={165,20},R={165,20},LL={12,4},RL={-12,4}}
local C={} S.C=C
function C.giant() S.base() S.pond(-9,14,36,24) S.prop("Tree",25,42,1.4) S.prop("Tree",-44,48,1.6,90)
 S.F("CosmicMegalodon",-9,5.6,13,3.6,16,12) S.foam(-9,1.2,13,9.5,9.5,30,2.2) S.drops(-9,2,13,12,9,34,8,1.5) S.B(9.2,0,-3,1.85,8,CHEER) return V(2,6,-23),V(-1.4,8.4,6),43 end
function C.icon1() S.base() S.water(0,0,400,120,1.2) S.F("CosmicMegalodon",-1.6,3.6,8,2.7,14,8) S.foam(-1.6,1.3,8,7.4,7.4,28,1.7) S.B(5.0,-2.6,-4.4,1.5,8,CHEER) return V(1,6.2,-19),V(.4,6.2,6),42 end
function C.icon2() S.base() S.B(0,-1.2,0,1.6,10,{L={178,8},R={178,8},LL={14,5},RL={-14,5},head={0,6}}) S.F("GoldenGoldfish",0,9.4,0,2.0,24,4) return V(1.5,4.5,-20),V(0,7.0,0),40 end
function C.icon3() S.base() S.F("BurgerBass",-2.6,3.4,3,2.5,16,0) S.B(4.6,-1.4,-2.5,1.55,14,{R={95,-12},L={20,14},LL={8,4},RL={-8,4},head={-14,0}}) return V(1,5.4,-19),V(.4,5.2,3),40 end
function C.chain() S.base() S.prop("Tree",34,52,1.5) S.F("Guppy",15.4,1.7,-2,1.25,14) S.F("BurgerBass",9.0,2.2,0,1.6,14) S.F("DragonFish",.6,2.9,3,2.0,14) S.F("CosmicMegalodon",-12.6,4.4,6,3.1,16) return V(0,8,-29),V(0,6.1,4),38 end
function C.merge() S.base() S.F("DragonFish",12.8,2.4,0,1.7,-16) S.F("DragonFish",5.6,2.4,-1,1.7,-10) S.F("DragonFish",9.6,9.0,3,1.7,-16) local m=S.F("AlienAngler",-9.6,4.2,3,2.8,14) for _,x in m:GetDescendants() do if x:IsA("BasePart") then x.Material=Enum.Material.SmoothPlastic x.Color=Color3.new(0,0,0) if x:IsA("MeshPart") then x.TextureID="" end end if x:IsA("SurfaceAppearance") then x:Destroy() end end return V(0,8,-29),V(0,6.4,4),38 end
local MIX=string.split("BurgerBass VikingPike RoboRay UnicornTuna GoldenGoldfish PiratePerch LavaSnapper WizardWrasse DragonFish CowboyCod GalaxyGuppy TopHatTrout CrystalCarp KingKoi DJDolphin AlienAngler PartyPuffer RocketTuna NinjaNemo DiscoDory KingKrakenfish ToasterFish GhostGrouper BowBetta IceCreamEel CoolCarp ChefSalmon BurgerBass AstroAngelfish DragonFish UnicornTuna VikingPike GalaxyGuppy LavaSnapper GoldenGoldfish PiratePerch WizardWrasse AlienAngler CowboyCod CrystalCarp RoboRay PartyPuffer TopHatTrout DJDolphin RocketTuna ToasterFish DiscoDory KingKoi"," ")
function S.farm() local R=Random.new(4) local n=0 for _,c in {{13.5,10},{-13.5,10},{13.5,33},{-13.5,33}} do S.pond(c[1],c[2],21,16) for _,gy in {-4.8,0,4.8} do for _,gx in {7.6,2.6,-2.6,-7.6} do n+=1 S.F(MIX[n],c[1]+gx+R:NextNumber(-.4,.4)+(gy==0 and -1 or 0),2.1,c[2]+gy,1.12,R:NextNumber(-36,36)) end end end S.prop("Tree",32,52,1.6) S.prop("Tree",-34,54,1.6,90) end
function C.farm() S.base() S.farm() S.B(0,0,-8,1.85,4,CHEER) return V(0,17,-31),V(0,4.6,6),40 end
function C.day1() S.base() S.pond(0,12,17,13) S.F("Guppy",0,2.2,10,1.7,12) S.B(6.4,0,-4,1.6,-8,{L={10,8},R={10,8},head={-16,-6}}) return V(0,12,-27),V(.6,4.4,5),38 end
function C.day100() S.base() S.farm() return V(-13,17,-24),V(-12,2.4,12),40 end
function S.go(k,tx,ty,n) if C[k] and S.last~=k then S.view={C[k]()} S.last=k end end

local UP={L={168,16},R={168,16},LL={14,5},RL={-14,5},head={-22,4}}
function C.giant() S.base() S.pond(-9,14,38,24) S.prop("Tree",27,46,1.5) S.prop("Tree",-46,52,1.5,90)
 S.F("CosmicMegalodon",-8.6,4.9,13,3.5,20,11) S.foam(-8.6,1.2,13,9,9,34,1.7) S.B(8.6,0,-4,1.9,-14,{L={160,24},R={160,24},LL={14,5},RL={-14,5},head={-16,2}}) return V(2,5,-24),V(-1.0,8.2,6),43 end
function C.icon1() S.base() S.water(0,0,400,120,1.2) S.F("CosmicMegalodon",-1.5,3.5,8,2.9,16,8) S.foam(-1.5,1.3,8,7.7,7.7,32,1.5) S.B(4.0,-3.4,-5.4,1.55,-14,{L={160,16},R={160,16},head={-16,2}}) return V(.6,6.4,-19),V(-.1,6.0,6),44 end
function C.icon2() S.base() S.B(0,-3.2,0,1.75,-10,{L={172,26},R={172,26},LL={14,5},RL={-14,5},head={-14,-4}}) S.F("GoldenGoldfish",0,9.8,.6,2.15,24,4) return V(1.2,5,-20),V(-.1,7.0,0),42 end
function C.icon3() S.base() S.F("BurgerBass",-2.4,3.6,3,2.7,18,0) S.B(4.3,-2.6,-3.6,1.6,-22,{R={96,-20},L={150,24},head={-14,2}}) return V(1,5.6,-19),V(.2,5.4,3),42 end
function C.chain() S.base() S.prop("Tree",36,56,1.5) S.F("Guppy",15.6,1.5,-2,1.2,14) S.F("BurgerBass",9.6,2.0,0,1.5,14) S.F("DragonFish",1.8,2.7,3,1.9,14) S.F("CosmicMegalodon",-10.6,3.8,5,2.55,14) return V(0,7.6,-31),V(0,6.0,4),38 end
function C.merge() S.base() S.F("DragonFish",13.6,2.2,0,1.55,-16) S.F("DragonFish",6.6,2.2,-1,1.55,-10) S.F("DragonFish",10.2,8.6,3,1.55,-16) local m=S.F("AlienAngler",-10.0,3.8,3,2.35,14) local h=m:FindFirstChildOfClass("Highlight") h.FillTransparency=0 h.FillColor=Color3.fromRGB(8,8,16) h.OutlineColor=Color3.new(1,1,1) return V(0,8,-31),V(0,6.4,4),38 end
function C.farm() S.base() S.farm() S.B(0,0,-9,1.6,-14,{L={165,20},R={165,20},LL={12,4},RL={-12,4},head={-14,8}}) return V(0,15.5,-28),V(0,4.6,6),37 end
function C.day1() S.base() S.pond(-2,12,17,13) S.F("Guppy",-2,2.2,10,1.9,12) S.B(6.6,0,-3,1.8,-22,{L={6,8},R={6,8},head={-10,-8}}) return V(0,11,-27),V(.6,4.8,5),38 end

local UP={L={168,16},R={168,16},LL={14,5},RL={-14,5},head={-22,4}}
function C.giant() S.base() S.pond(-9,14,38,24) S.prop("Tree",27,46,1.5) S.prop("Tree",-46,52,1.5,90)
 S.F("CosmicMegalodon",-8.6,4.9,13,3.5,20,11) S.foam(-8.6,1.2,13,9,9,34,1.7) S.B(8.6,0,-4,1.9,-14,{L={160,24},R={160,24},LL={14,5},RL={-14,5},head={-16,2}}) return V(2,5,-24),V(-1.0,8.2,6),43 end
function C.icon1() S.base() S.water(0,0,400,120,1.2) S.F("CosmicMegalodon",-1.5,3.5,8,2.9,16,8) S.foam(-1.5,1.3,8,7.7,7.7,32,1.5) S.B(4.0,-3.4,-5.4,1.55,-14,{L={160,16},R={160,16},head={-16,2}}) return V(.6,6.4,-19),V(-.1,6.0,6),44 end
function C.icon2() S.base() S.B(0,-3.2,0,1.75,-10,{L={172,26},R={172,26},LL={14,5},RL={-14,5},head={-14,-4}}) S.F("GoldenGoldfish",0,9.8,.6,2.15,24,4) return V(1.2,5,-20),V(-.1,7.0,0),42 end
function C.icon3() S.base() S.F("BurgerBass",-2.4,3.6,3,2.7,18,0) S.B(4.3,-2.6,-3.6,1.6,-22,{R={96,-20},L={150,24},head={-14,2}}) return V(1,5.6,-19),V(.2,5.4,3),42 end
function C.chain() S.base() S.prop("Tree",36,56,1.5) S.F("Guppy",15.6,1.5,-2,1.2,14) S.F("BurgerBass",9.6,2.0,0,1.5,14) S.F("DragonFish",1.8,2.7,3,1.9,14) S.F("CosmicMegalodon",-10.6,3.8,5,2.55,14) return V(0,7.6,-31),V(0,6.0,4),38 end
function C.merge() S.base() S.F("DragonFish",13.6,2.2,0,1.55,-16) S.F("DragonFish",6.6,2.2,-1,1.55,-10) S.F("DragonFish",10.2,8.6,3,1.55,-16) local m=S.F("AlienAngler",-10.0,3.8,3,2.35,14) local h=m:FindFirstChildOfClass("Highlight") h.FillTransparency=0 h.FillColor=Color3.fromRGB(8,8,16) h.OutlineColor=Color3.new(1,1,1) return V(0,8,-31),V(0,6.4,4),38 end
function C.farm() S.base() S.farm() S.B(0,0,-9,1.6,-14,{L={165,20},R={165,20},LL={12,4},RL={-12,4},head={-14,8}}) return V(0,15.5,-28),V(0,4.6,6),37 end
function C.day1() S.base() S.pond(-2,12,17,13) S.F("Guppy",-2,2.2,10,1.9,12) S.B(6.6,0,-3,1.8,-22,{L={6,8},R={6,8},head={-10,-8}}) return V(0,11,-27),V(.6,4.8,5),38 end

local function U(o,sp) return {L={172,sp or 34},R={172,sp or 34},LL={16,6},RL={-16,6},head={o or 14,4}} end
function C.giant() S.base() S.pond(-9,14,38,24) S.prop("Tree",27,46,1.5) S.prop("Tree",-46,52,1.5,90)
 S.F("CosmicMegalodon",-8.4,4.9,13,3.6,-26,10) S.foam(-8.4,1.2,13,9.4,9.4,34,1.7) S.B(8.8,0,-3,1.9,20,U()) return V(2,5,-24),V(-.8,8.2,6),43 end
function C.icon1() S.base() S.water(0,0,400,120,1.2) S.F("CosmicMegalodon",-1.7,3.6,8,2.85,-24,8) S.foam(-1.7,1.3,8,7.7,7.7,32,1.5) S.B(3.9,-3.9,-5.2,1.6,20,U(14,30)) return V(.6,6.4,-19),V(-.1,6.0,6),44 end
function C.icon2() S.base() S.B(.2,-3.4,0,1.75,24,{L={176,12},R={176,12},LL={14,5},RL={-14,5},head={14,-4}}) S.F("GoldenGoldfish",0,9.7,.4,2.1,-24,3) return V(1.2,5,-20),V(-.1,7.0,0),42 end
function C.icon3() S.base() S.F("BurgerBass",-2.2,3.6,3,2.7,-20,0) S.B(4.2,-3.0,-3.8,1.65,20,U(14,30)) return V(1,5.6,-19),V(.2,5.4,3),42 end
function S.farm() local R=Random.new(4) local n=0 for _,c in {{12,8},{-12,8},{12,28},{-12,28}} do S.pond(c[1],c[2],20,16) for _,gy in {5,0,-5} do for _,gx in {7.4,2.5,-2.5,-7.4} do n+=1 S.F(MIX[(n*7)%#MIX+1],c[1]+gx+R:NextNumber(-.3,.3)+(gy==0 and -1 or 0),3.1+(gy==-5 and .2 or 0),c[2]+gy,1.12,R:NextNumber(-30,30)) end end end S.prop("Tree",33,50,1.6) S.prop("Tree",-35,52,1.6,90) end
function C.farm() S.base() S.farm() S.B(0,0,-8,1.6,20,U(12,30)) return V(0,14.5,-26),V(0,5.2,6),35 end
function C.day1() S.base() S.pond(-3,9,15,12) S.F("Guppy",-3,3.0,7,2.2,-18) S.B(6.4,0,-1,1.8,24,{L={6,8},R={6,8},head={14,-6}}) return V(0,9.5,-25),V(1.5,5.0,5),36 end
function C.day100() S.base() S.farm() S.B(1.5,0,-7,1.8,18,U(12,30)) return V(-4,14,-25),V(-5,5.4,6),36 end
-- 2x2 tiles of a 16:9 view: yaw/pitch offsets are repeated in stitch.ps1
function S.tile(k,i,j) if workspace:GetAttribute("Shot")~=k or not workspace:FindFirstChild("Stage") then S.view={C[k]()} workspace:SetAttribute("Shot",k) workspace:SetAttribute("P",S.view[1]) workspace:SetAttribute("A",S.view[2]) workspace:SetAttribute("Fv",S.view[3]) task.wait(2.5) end
 local p,a,f=workspace:GetAttribute("P")+V(0,Y,0),workspace:GetAttribute("A")+V(0,Y,0),workspace:GetAttribute("Fv") local t=math.tan(math.rad(f/2)) local yw=math.atan((i==0 and -1 or 1)*t*16/9*.5) local pt=math.atan((j==0 and 1 or -1)*t*.5)*math.cos(yw)
 local cf=CFrame.lookAt(p,a)*CFrame.Angles(0,-yw,0)*CFrame.Angles(pt,0,0) local fv=2*math.deg(math.atan(t*.62)) local R=game:GetService("RunService") pcall(function() R:UnbindFromRenderStep("StoreCam") end)
 R:BindToRenderStep("StoreCam",9999,function() local c=workspace.CurrentCamera c.CameraType=Enum.CameraType.Scriptable c.FieldOfView=fv c.CFrame=cf end) task.wait(.6) return f end

local function U(o,sp) return {L={172,sp or 34},R={172,sp or 34},LL={16,6},RL={-16,6},head={o or 14,4}} end
function C.giant() S.base() S.pond(-9,14,38,24) S.prop("Tree",27,46,1.5) S.prop("Tree",-46,52,1.5,90)
 S.F("CosmicMegalodon",-8.4,4.9,13,3.6,-26,10) S.foam(-8.4,1.2,13,9.4,9.4,34,1.7) S.B(8.8,0,-3,1.9,20,U()) return V(2,5,-24),V(-.8,8.2,6),43 end
function C.icon1() S.base() S.water(0,0,400,120,1.2) S.F("CosmicMegalodon",-1.7,3.6,8,2.85,-24,8) S.foam(-1.7,1.3,8,7.7,7.7,32,1.5) S.B(3.9,-3.9,-5.2,1.6,20,U(14,30)) return V(.6,6.4,-19),V(-.1,6.0,6),44 end
function C.icon2() S.base() S.B(.2,-3.4,0,1.75,24,{L={176,12},R={176,12},LL={14,5},RL={-14,5},head={14,-4}}) S.F("GoldenGoldfish",0,9.7,.4,2.1,-24,3) return V(1.2,5,-20),V(-.1,7.0,0),42 end
function C.icon3() S.base() S.F("BurgerBass",-2.2,3.6,3,2.7,-20,0) S.B(4.2,-3.0,-3.8,1.65,20,U(14,30)) return V(1,5.6,-19),V(.2,5.4,3),42 end
function S.farm() local R=Random.new(4) local n=0 for _,c in {{12,8},{-12,8},{12,28},{-12,28}} do S.pond(c[1],c[2],20,16) for _,gy in {5,0,-5} do for _,gx in {7.4,2.5,-2.5,-7.4} do n+=1 S.F(MIX[(n*7)%#MIX+1],c[1]+gx+R:NextNumber(-.3,.3)+(gy==0 and -1 or 0),3.1+(gy==-5 and .2 or 0),c[2]+gy,1.12,R:NextNumber(-30,30)) end end end S.prop("Tree",33,50,1.6) S.prop("Tree",-35,52,1.6,90) end
function C.farm() S.base() S.farm() S.B(0,0,-8,1.6,20,U(12,30)) return V(0,14.5,-26),V(0,5.2,6),35 end
function C.day1() S.base() S.pond(-3,9,15,12) S.F("Guppy",-3,3.0,7,2.2,-18) S.B(6.4,0,-1,1.8,24,{L={6,8},R={6,8},head={14,-6}}) return V(0,9.5,-25),V(1.5,5.0,5),36 end
function C.day100() S.base() S.farm() S.B(1.5,0,-7,1.8,18,U(12,30)) return V(-4,14,-25),V(-5,5.4,6),36 end
-- 2x2 tiles of a 16:9 view: yaw/pitch offsets are repeated in stitch.ps1
function S.tile(k,i,j) if workspace:GetAttribute("Shot")~=k or not workspace:FindFirstChild("Stage") then S.view={C[k]()} workspace:SetAttribute("Shot",k) workspace:SetAttribute("P",S.view[1]) workspace:SetAttribute("A",S.view[2]) workspace:SetAttribute("Fv",S.view[3]) task.wait(2.5) end
 local p,a,f=workspace:GetAttribute("P")+V(0,Y,0),workspace:GetAttribute("A")+V(0,Y,0),workspace:GetAttribute("Fv") local t=math.tan(math.rad(f/2)) local yw=math.atan((i==0 and -1 or 1)*t*16/9*.5) local pt=math.atan((j==0 and 1 or -1)*t*.5)*math.cos(yw)
 local cf=CFrame.lookAt(p,a)*CFrame.Angles(0,-yw,0)*CFrame.Angles(pt,0,0) local fv=2*math.deg(math.atan(t*.62)) local R=game:GetService("RunService") pcall(function() R:UnbindFromRenderStep("StoreCam") end)
 R:BindToRenderStep("StoreCam",9999,function() local c=workspace.CurrentCamera c.CameraType=Enum.CameraType.Scriptable c.FieldOfView=fv c.CFrame=cf end) task.wait(.6) return f end

local function W(o) return {L={158,52},R={158,52},LL={16,8},RL={-16,8},head={o or 14,4}} end
function C.giant() S.base() S.pond(-9,14,40,26) S.prop("Tree",27,46,1.5) S.prop("Tree",-50,54,1.5,90)
 S.F("CosmicMegalodon",-7.6,5.4,13,4.2,-24,9) S.foam(-7.6,1.2,13,10.6,10.6,38,1.7) S.B(9.6,0,-3.5,1.95,20,W()) return V(2,5.4,-25),V(-.6,8.8,6),44 end
function C.icon1() S.base() S.water(0,0,400,120,1.2) S.F("CosmicMegalodon",-1.9,3.5,8,2.95,-24,8) S.foam(-1.9,1.3,8,7.9,7.9,32,1.5) S.B(4.3,-3.6,-5,1.6,20,W()) return V(.6,6.8,-20),V(0,6.6,6),45 end
function C.merge() S.base() S.F("GhostGrouper",14.2,2.8,0,1.6,-16) S.F("GhostGrouper",5.4,2.8,-1,1.6,-10) S.F("GhostGrouper",10.0,9.6,3,1.6,-16) local m=S.F("DragonFish",-10.4,3.4,3,2.7,14) local h=m:FindFirstChildOfClass("Highlight") h.FillTransparency=0 h.FillColor=Color3.fromRGB(8,8,16) h.OutlineColor=Color3.new(1,1,1) return V(0,8,-31),V(0,6.9,4),39 end
function C.day100() S.base() S.farm() S.B(1.5,0,-7,1.8,18,W(12)) return V(-4,14,-25),V(-5,5.4,6),36 end

local function W(o) return {L={158,52},R={158,52},LL={16,8},RL={-16,8},head={o or 14,4}} end
function C.giant() S.base() S.pond(-9,14,40,26) S.prop("Tree",27,46,1.5) S.prop("Tree",-50,54,1.5,90)
 S.F("CosmicMegalodon",-7.6,5.4,13,4.2,-24,9) S.foam(-7.6,1.2,13,10.6,10.6,38,1.7) S.B(9.6,0,-3.5,1.95,20,W()) return V(2,5.4,-25),V(-.6,8.8,6),44 end
function C.icon1() S.base() S.water(0,0,400,120,1.2) S.F("CosmicMegalodon",-1.9,3.5,8,2.95,-24,8) S.foam(-1.9,1.3,8,7.9,7.9,32,1.5) S.B(4.3,-3.6,-5,1.6,20,W()) return V(.6,6.8,-20),V(0,6.6,6),45 end
function C.merge() S.base() S.F("GhostGrouper",14.2,2.8,0,1.6,-16) S.F("GhostGrouper",5.4,2.8,-1,1.6,-10) S.F("GhostGrouper",10.0,9.6,3,1.6,-16) local m=S.F("DragonFish",-10.4,3.4,3,2.7,14) local h=m:FindFirstChildOfClass("Highlight") h.FillTransparency=0 h.FillColor=Color3.fromRGB(8,8,16) h.OutlineColor=Color3.new(1,1,1) return V(0,8,-31),V(0,6.9,4),39 end
function C.day100() S.base() S.farm() S.B(1.5,0,-7,1.8,18,W(12)) return V(-4,14,-25),V(-5,5.4,6),36 end

local function N(o,sp) return {L={174,-(sp or 24)},R={174,-(sp or 24)},LL={16,8},RL={-16,8},head={o or 14,4}} end
function C.giant() S.base() S.pond(-9,14,40,26) S.prop("Tree",27,46,1.5) S.prop("Tree",-50,54,1.5,90)
 S.F("CosmicMegalodon",-7.8,5.2,13,4.0,-24,9) S.foam(-7.8,1.2,13,10.2,10.2,38,1.7) S.B(9.6,0,-3.5,1.8,20,N()) return V(2,5.4,-25),V(-.6,8.9,6),44 end
function C.icon1() S.base() S.water(0,0,400,120,1.2) S.F("CosmicMegalodon",-1.9,3.5,8,2.95,-24,8) S.foam(-1.9,1.3,8,7.9,7.9,32,1.5) S.B(4.5,-4.1,-5,1.6,20,N()) return V(.6,6.8,-20),V(.1,6.9,6),45 end
function C.icon2() S.base() S.B(.2,-3.6,0,1.75,24,N(14,4)) S.F("GoldenGoldfish",0,11.0,.4,2.1,-24,3) return V(1.2,5,-21),V(-.1,7.5,0),44 end
function C.farm() S.base() S.farm() S.B(0,0,-8,1.6,20,N(12)) return V(0,14.5,-26),V(0,5.4,6),36 end
function C.day100() S.base() S.farm() S.B(1.5,0,-7,1.7,18,N(12)) return V(-4,14,-25),V(-5,5.6,6),37 end

local function N(o,sp) return {L={174,-(sp or 24)},R={174,-(sp or 24)},LL={16,8},RL={-16,8},head={o or 14,4}} end
function C.giant() S.base() S.pond(-9,14,40,26) S.prop("Tree",27,46,1.5) S.prop("Tree",-50,54,1.5,90)
 S.F("CosmicMegalodon",-7.8,5.2,13,4.0,-24,9) S.foam(-7.8,1.2,13,10.2,10.2,38,1.7) S.B(9.6,0,-3.5,1.8,20,N()) return V(2,5.4,-25),V(-.6,8.9,6),44 end
function C.icon1() S.base() S.water(0,0,400,120,1.2) S.F("CosmicMegalodon",-1.9,3.5,8,2.95,-24,8) S.foam(-1.9,1.3,8,7.9,7.9,32,1.5) S.B(4.5,-4.1,-5,1.6,20,N()) return V(.6,6.8,-20),V(.1,6.9,6),45 end
function C.icon2() S.base() S.B(.2,-3.6,0,1.75,24,N(14,4)) S.F("GoldenGoldfish",0,11.0,.4,2.1,-24,3) return V(1.2,5,-21),V(-.1,7.5,0),44 end
function C.farm() S.base() S.farm() S.B(0,0,-8,1.6,20,N(12)) return V(0,14.5,-26),V(0,5.4,6),36 end
function C.day100() S.base() S.farm() S.B(1.5,0,-7,1.7,18,N(12)) return V(-4,14,-25),V(-5,5.6,6),37 end

local function N(o,sp) return {L={174,-(sp or 24)},R={174,-(sp or 24)},LL={16,8},RL={-16,8},head={o or 14,4}} end
function C.chain() S.base() S.prop("Tree",36,58,1.5) S.F("Guppy",14.6,1.5,-2,1.25,14) S.F("BurgerBass",8.4,2.1,0,1.55,14) S.F("DragonFish",.4,2.8,3,1.95,14) S.F("CosmicMegalodon",-11.6,4.1,5,2.75,14) return V(0,7.6,-31),V(0,5.4,4),39 end
function C.merge() S.base() S.F("GhostGrouper",13.4,2.7,0,1.5,-16) S.F("GhostGrouper",5.4,2.7,-1,1.5,-10) S.F("GhostGrouper",9.6,9.0,3,1.5,-16) local m=S.F("DragonFish",-10.4,3.4,3,2.6,14) local h=m:FindFirstChildOfClass("Highlight") h.FillTransparency=0 h.FillColor=Color3.fromRGB(8,8,16) h.OutlineColor=Color3.new(1,1,1) return V(0,8,-31),V(.4,7.1,4),40 end
function C.icon1() S.base() S.water(0,0,400,120,1.2) S.F("CosmicMegalodon",-1.3,4.3,8,2.95,-24,8) S.foam(-1.3,1.3,8,7.9,7.9,32,1.5) S.B(3.6,-3.2,-6.5,1.35,20,N(14,18)) return V(.6,6.8,-20),V(.3,6.9,6),46 end
function C.day100() S.base() S.farm() S.B(-3.2,0,-7.5,1.45,18,N(12)) return V(-9,14,-25),V(-10.5,5.8,6),37 end
function C.day1() S.base() S.pond(-3,9,15,12) S.F("Guppy",-3,3.3,7,2.2,-18) S.B(6.0,0,-1,1.7,24,{L={6,8},R={6,8},head={14,-6}}) return V(0,9.5,-25),V(1.5,5.6,5),38 end

local function N(o,sp) return {L={174,-(sp or 24)},R={174,-(sp or 24)},LL={16,8},RL={-16,8},head={o or 14,4}} end
function C.chain() S.base() S.prop("Tree",36,58,1.5) S.F("Guppy",14.6,1.5,-2,1.25,14) S.F("BurgerBass",8.4,2.1,0,1.55,14) S.F("DragonFish",.4,2.8,3,1.95,14) S.F("CosmicMegalodon",-11.6,4.1,5,2.75,14) return V(0,7.6,-31),V(0,5.4,4),39 end
function C.merge() S.base() S.F("GhostGrouper",13.4,2.7,0,1.5,-16) S.F("GhostGrouper",5.4,2.7,-1,1.5,-10) S.F("GhostGrouper",9.6,9.0,3,1.5,-16) local m=S.F("DragonFish",-10.4,3.4,3,2.6,14) local h=m:FindFirstChildOfClass("Highlight") h.FillTransparency=0 h.FillColor=Color3.fromRGB(8,8,16) h.OutlineColor=Color3.new(1,1,1) return V(0,8,-31),V(.4,7.1,4),40 end
function C.icon1() S.base() S.water(0,0,400,120,1.2) S.F("CosmicMegalodon",-1.3,4.3,8,2.95,-24,8) S.foam(-1.3,1.3,8,7.9,7.9,32,1.5) S.B(3.6,-3.2,-6.5,1.35,20,N(14,18)) return V(.6,6.8,-20),V(.3,6.9,6),46 end
function C.day100() S.base() S.farm() S.B(-3.2,0,-7.5,1.45,18,N(12)) return V(-9,14,-25),V(-10.5,5.8,6),37 end
function C.day1() S.base() S.pond(-3,9,15,12) S.F("Guppy",-3,3.3,7,2.2,-18) S.B(6.0,0,-1,1.7,24,{L={6,8},R={6,8},head={14,-6}}) return V(0,9.5,-25),V(1.5,5.6,5),38 end
return S
