-- lune run build : tower.json -> Roblox place and model
local fs, serde, rb = require("@lune/fs"), require("@lune/serde"), require("@lune/roblox")
local d = serde.decode("json", fs.readFile("tower.json"))
local I, V, CF, C, E = rb.Instance, rb.Vector3, rb.CFrame, rb.Color3, rb.Enum
local col = {}
for k, s in d.styles do col[k] = C.fromHex(s.hex) end
local tower = I.new("Model"); tower.Name = "DreamTower"
local folders = {}
local function folder(path)
	if path == "" then return tower end
	if folders[path] then return folders[path] end
	local up, name = path:match("^(.*)/([^/]+)$")
	local m = I.new("Model"); m.Name = (name or path):gsub("#%d+$", ""); m.Parent = folder(up or ""); folders[path] = m
	return m
end
local leaf, count, spawnPart = {}, 0, nil
local seen = {}
for i, p in d.parts do
	-- each piece of furniture is its own model even when two share a path
	local s = d.styles[p.st]
	local x = I.new(if p.spawn then "SpawnLocation" elseif p.seat then "Seat" else "Part")
	x.Name = p.n; x.Size = V.new(p.s[1], p.s[2], p.s[3])
	local r = p.R
	x.CFrame = CF.new(p.c[1], p.c[2], p.c[3], r[1][1], r[1][2], r[1][3], r[2][1], r[2][2], r[2][3], r[3][1], r[3][2], r[3][3])
	x.Shape = if p.sh == "Block" then E.PartType.Block elseif p.sh == "Ball" then E.PartType.Ball else E.PartType.Cylinder
	x.Color = col[p.st]; x.Material = (E.Material :: any)[s.mat]; x.Transparency = p.tr or s.tr; x.Reflectance = s.refl
	x.TopSurface = E.SurfaceType.Smooth; x.BottomSurface = E.SurfaceType.Smooth
	x.Anchored = not p.weld; x.Massless = p.weld == 1; x.CanCollide = p.nc ~= 1; x.CanTouch = p.seat ~= nil or p.spawn ~= nil; x.CanQuery = p.noq ~= 1
	x.CastShadow = not (p.nc == 1 or s.tr > 0 or math.max(p.s[1], p.s[2], p.s[3]) < 1.2 or p.tr == 1)
	if p.light then
		local l = I.new("PointLight"); l.Range = math.min(60, p.light[1]); l.Brightness = p.light[2]; l.Color = if p.st == "neon_blue" then C.fromRGB(130, 200, 255) else C.fromRGB(255, 226, 186); l.Shadows = false; l.Parent = x
	end
	if p.text then
		local g = I.new("SurfaceGui"); g.Name = "Label"; g.Face = E.NormalId.Front; g.SizingMode = E.SurfaceGuiSizingMode.PixelsPerStud; g.PixelsPerStud = 50; g.LightInfluence = 0.3
		local t = I.new("TextLabel"); t.Size = rb.UDim2.fromScale(1, 1); t.BackgroundTransparency = 1; t.Text = p.text; t.TextColor3 = C.fromHex(p.tc); t.TextScaled = true; t.FontFace = rb.Font.new("rbxasset://fonts/families/GothamSSm.json", E.FontWeight.Bold, E.FontStyle.Normal); t.Parent = g; g.Parent = x
	end
	if p.door then x:SetAttribute("Door", p.door) end
	if p.hinge then x:SetAttribute("Hinge", p.hinge); x:SetAttribute("Swing", p.swing) end
	if p.slide then x:SetAttribute("Slide", p.slide) end
	local at, role = p.lift or p.zone or p.call or p.button, if p.zone then "zone" elseif p.call then "call" elseif p.button then "button" else nil
	if at then x:SetAttribute("Shaft", at[1]); x:SetAttribute("Level", at[2]); if role then x:SetAttribute("Lift", role) end; if at[3] then x:SetAttribute("GoTo", at[3]) end end
	if p.spawn then spawnPart = x; x.CFrame = CF.new(p.c[1], p.c[2], p.c[3]) * CF.Angles(0, math.pi, 0); x.Neutral = true; x.Duration = 0; continue end
	x.Parent = folder(p.path); count += 1
	if p.root then leaf[p.path] = x end
	if p.weld then
		local w = I.new("Weld"); w.Name = "HandleWeld"; local a = leaf[p.path]; w.Part0 = a; w.Part1 = x; w.C0 = a.CFrame:ToObjectSpace(x.CFrame); w.C1 = CF.new(); w.Parent = x
	end
end
local sc = I.new("Script"); sc.Name = "TowerServer"; sc.Source = fs.readFile("TowerServer.lua"); sc.Parent = tower
local out = "../"
fs.writeFile(out .. "DreamTower.rbxm", rb.serializeModel({ tower }))
local g = I.new("DataModel"); local ws = g:GetService("Workspace"); local function try(o, k, v) local ok, e = pcall(function() o[k] = v end); if not ok then print("not set", k, e) end end
try(ws, "StreamingEnabled", true); try(ws, "StreamingMinRadius", 160); try(ws, "StreamingTargetRadius", 600); try(ws, "FallenPartsDestroyHeight", -200)
tower.Parent = ws; spawnPart.Parent = ws
local L = g:GetService("Lighting")
for k, v in { Brightness = 2.6, ClockTime = 9.6, GeographicLatitude = 30, Ambient = C.fromRGB(92, 88, 84), OutdoorAmbient = C.fromRGB(138, 140, 146), EnvironmentDiffuseScale = 0.8, EnvironmentSpecularScale = 1, ShadowSoftness = 0.15, ExposureCompensation = 0.05, GlobalShadows = true } do try(L, k, v) end
local a = I.new("Atmosphere"); a.Density = 0.28; a.Offset = 0.2; a.Color = C.fromRGB(205, 220, 236); a.Decay = C.fromRGB(120, 140, 168); a.Glare = 0.1; a.Haze = 1.2; a.Parent = L
local bl = I.new("BloomEffect"); bl.Intensity = 0.35; bl.Size = 20; bl.Threshold = 1.6; bl.Parent = L
local cc = I.new("ColorCorrectionEffect"); cc.Contrast = 0.06; cc.Saturation = 0.05; cc.Parent = L
I.new("Sky").Parent = L
fs.writeFile(out .. "DreamBuilders_TEST_Penthouse.rbxl", rb.serializePlace(g))
print("parts", count)
