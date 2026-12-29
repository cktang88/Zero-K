function widget:GetInfo() return {name="Local Strider views",layer=9999999,enabled=true} end
local roster={{"antiheavy",22,60},{"arty",30,92},{"bantha",49,138},{"dante",38,109},{"detriment",76,205},{"funnelweb",24,122},{"scorpion",32,132}}
local rad,cos,sin=math.rad,math.cos,math.sin
local n,a,t=1,1,0
local paused=false
local total=tonumber(VFS.LoadFile('countviews',VFS.RAW)) or 40
function widget:Update(dt)
 if Spring.GetGameFrame()<520 or n>#roster then return end
 if not paused then Spring.SendCommands("pause 1"); paused=true end
 local kind,h,size=unpack(roster[n])
 local unit=Spring.GetTeamUnitsByDefs(0,UnitDefNames["strider"..kind].id)[1]
 if not unit then return end
 if n==1 and a==1 and t==0 then Spring.SendCommands('hideinterface 1') end
 local x,y,z=Spring.GetUnitPosition(unit)
 local phi=rad(({34,148,-28,84})[a] or (34+(a-5)*360/(total-4)))
 local theta=rad(({23,29,54,15})[a] or 22)
 local fov=25
 local r=size/(2*math.tan(rad(fov*.5)))
 Spring.SetCameraState({mode=4,px=x+r*cos(theta)*sin(phi),py=y+h+r*sin(theta),pz=z+r*cos(theta)*cos(phi),rx=-theta,ry=math.pi+phi,rz=0,fov=fov,gravity=0,gndOffset=0,gndLock=false,autoTilt=0,vx=0,vy=0,vz=0,avx=0,avy=0,avz=0},0)
 t=t+1
 if t>=(a==1 and 9 or (a<=5 and 6 or 4)) then
  Spring.SendCommands("screenshot png")
  Spring.Echo("POSE",kind,a,Spring.GetGameFrame(),Spring.GetUnitIsCloaked(unit))
  a=a+1;t=0
  if a>total then a=1;n=n+1 end
 end
end
