function gadget:GetInfo() return {name="Local Strider test",layer=100000,enabled=true} end
if not gadgetHandler:IsSyncedCode() then return end
function gadget:GameFrame(f)
 if f~=6 then return end
 local used={}
 for _,type in ipairs({"antiheavy","arty","bantha","dante","detriment","funnelweb","scorpion"}) do
  local best,x,z=1e9
  for i=768,Game.mapSizeX-768,80 do
   for j=768,Game.mapSizeZ-768,80 do
    local y=Spring.GetGroundHeight(i,j)
    local ok=y>4
    for _,p in ipairs(used) do if (i-p[1])^2+(j-p[2])^2<770^2 then ok=false end end
    if ok then
     local cost=0
     for dx=-144,144,36 do for dz=-144,144,36 do
      cost=cost+math.abs(Spring.GetGroundHeight(i+dx,j+dz)-y)
     end end
     if cost<best and #Spring.GetFeaturesInCylinder(i,j,115)==0 then best,x,z=cost,i,j end
    end
   end
  end
  used[#used+1]={x,z}
  local u=Spring.CreateUnit("strider"..type,x,Spring.GetGroundHeight(x,z),z,0,0)
  Spring.Echo("CAST",type,u,x,z)
 end
end
