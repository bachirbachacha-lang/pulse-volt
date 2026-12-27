-- lune run build : out/city.json -> the Roblox place, one model for every building, and the scripts on their own
local fs, serde, rb = require("@lune/fs"), require("@lune/serde"), require("@lune/roblox")
local d = serde.decode("json", fs.readFile("out/city.json"))
local map = serde.decode("json", fs.readFile("out/map.json"))
local I, V, CF, C, E = rb.Instance, rb.Vector3, rb.CFrame, rb.Color3, rb.Enum
local OUT = "../"
local problems = {}
local function try(o, k, v)
	local ok, e = pcall(function()
		o[k] = v
	end)
	if not ok then
		problems[k .. ": " .. tostring(e)] = (problems[k .. ": " .. tostring(e)] or 0) + 1
	end
end
local GLOW = { neon_blue = C.fromRGB(130, 200, 255), neon_pink = C.fromRGB(255, 150, 205), neon_amber = C.fromRGB(255, 200, 110), neon_green = C.fromRGB(140, 255, 170), neon_purple = C.fromRGB(190, 150, 255), neon_red = C.fromRGB(255, 120, 100), neon_white = C.fromRGB(255, 244, 226), neon_teal = C.fromRGB(110, 245, 230), water_deep = C.fromRGB(130, 200, 255) }
local WARM = C.fromRGB(255, 226, 186)
local col = {}
for k, s in d.styles do
	col[k] = C.fromHex(s.hex)
end

-- which glass doors open by themselves: the ones of shops and other public buildings
local HOMES = { PalmVilla = true, CourtyardHouse = true, FamilyHouse = true, GardenCottage = true, GardenVilla = true, PineCabin = true, TownHouses = true, BrickHouse = true, BayVilla = true, BayCourtyard = true, BayFamilyHouse = true, BlueBeachHouse = true, YellowBeachHouse = true }
-- things that the players' devices move or draw: all their parts must arrive together
local TOGETHER = { belt = 1, weights = 1, wheel = 1, carousel = 1, train = 1, swing = 1, seesaw = 1, spin = 1, duck = 1, pool = 1, globe = 1, washer = 1, drums = 1, song = 1, note = 1, clock = 1, hottub = 1, bath = 1, arcade = 1, bed = 1, fridge = 1, map = 1,
	trip = 1, escalator = 1, bagbelt = 1, bucket = 1, jet = 1, beam = 1, radar = 1, airstairs = 1, animal = 1, pet = 1, slide = 1, bowl = 1, claw = 1, checkin = 1, chest = 1, fishing = 1, telescope = 1, scanner = 1, paintcar = 1, hair = 1 }
local GROUND = { Roads = 1, Pavements = 1, Squares = 1, Grass = 1, Terraces = 1, Desert = 1, Edge = 1, RoadLines = 1, Beach = 1, Sea = 1, SeaRocks = 1 }
-- the pictures that the players' devices draw
local SCREENS = { tv = 1, pc = 1, gym = 1, board = 1, arcade = 1, canvas = 1, fish = 1, cinema = 1, trips = 1, flights = 1, radar = 1, bowl = 1, laps = 1, match = 1 }
-- vehicles drive away from here, so only the parts that stand still may get a simple picture for far away
local VEHICLES = { ThePier = 1, BayKarts = 1, DreamDrive = 1 }

local root = I.new("Folder")
root.Name = "DreamCity"
local folders, uses, size, vehicles = {}, {}, {}, {}
local function folder(path)
	if folders[path] then
		return folders[path]
	end
	local up, name = path:match("^(.*)/([^/]+)$")
	local m = I.new("Model")
	m.Name = (name or path):gsub("#%d+$", "")
	m.Parent = if up then folder(up) else root
	if not up then
		m:SetAttribute("Building", m.Name)
	end
	folders[path] = m
	return m
end
-- a part that is longer than Roblox allows becomes two parts
local parts = {}
-- the cars that drive by themselves are only shapes to copy, so they are kept with the scripts
local traffic = serde.decode("json", fs.readFile("out/traffic.json"))
for _, p in traffic.parts do
	table.insert(d.parts, p)
end
-- and so are the trees, rocks and crops of the open land
for _, p in (serde.decode("json", fs.readFile("out/wild.json")) :: any).parts do
	table.insert(d.parts, p)
end
for _, p in d.parts do
	-- the cars in the show room stand next to the building, not in it
	p.path = p.path:gsub("^DreamDrive/(%a+)/(Car#?%d*)", "DreamDrive/%1Cars/%2")
	local long = 0
	for i = 1, 3 do
		if p.s[i] > 2000 then
			long = i
		end
	end
	if long == 0 then
		table.insert(parts, p)
	else
		for _, side in { -1, 1 } do
			local q = table.clone(p)
			q.s, q.c = table.clone(p.s), table.clone(p.c)
			q.s[long] = p.s[long] / 2
			for i = 1, 3 do
				q.c[i] = p.c[i] + p.R[i][long] * side * p.s[long] / 4
			end
			table.insert(parts, q)
		end
	end
end

local leaf, count, spawnPart = {}, 0, nil
local tally = {}
local function add(k)
	tally[k] = (tally[k] or 0) + 1
end
for _, p in parts do
	local s = d.styles[p.st]
	local class = if p.spawn then "SpawnLocation" elseif p.seat == "drive" then "VehicleSeat" elseif p.seat then "Seat" elseif p.sh == "Wedge" then "WedgePart" elseif p.sh == "Truss" then "TrussPart" else "Part"
	local x = I.new(class)
	x.Name = p.n
	x.Size = V.new(p.s[1], p.s[2], p.s[3])
	local r = p.R
	x.CFrame = CF.new(p.c[1], p.c[2], p.c[3], r[1][1], r[1][2], r[1][3], r[2][1], r[2][2], r[2][3], r[3][1], r[3][2], r[3][3])
	if class == "Part" then
		x.Shape = if p.sh == "Ball" then E.PartType.Ball elseif p.sh == "Cylinder" then E.PartType.Cylinder else E.PartType.Block
	end
	x.Color = if p.hx then C.fromHex(p.hx) else col[p.st]
	x.Material = (E.Material :: any)[p.mat or s.mat]
	x.Transparency = p.tr or s.tr
	x.Reflectance = s.refl
	x.TopSurface = E.SurfaceType.Smooth
	x.BottomSurface = E.SurfaceType.Smooth
	x.Anchored = not p.weld
	x.Massless = p.weld == 1
	x.CanCollide = p.nc ~= 1
	x.CanTouch = p.seat ~= nil and p.notouch ~= 1 or p.spawn ~= nil
	x.CanQuery = p.noq ~= 1
	-- shadows: everything solid, and loose shapes that are big enough to see it (leaves, car bodies, cushions)
	local sides = { p.s[1], p.s[2], p.s[3] }
	table.sort(sides)
	x.CastShadow = not (s.tr > 0 or s.mat == "Neon" or (p.tr or 0) > 0 or sides[3] < 1.2) and (p.nc ~= 1 or (p.noq ~= 1 and sides[2] >= 1.1))
	if x.CastShadow then
		add("shadows")
	end
	if p.sh == "Oval" then
		-- a round shape that is as wide, high and deep as we like. Only for looks: nobody bumps into it
		local round = I.new("SpecialMesh")
		round.MeshType = E.MeshType.Sphere
		round.Parent = x
		x.CanCollide = false
		add("ovals")
	end
	if p.light then
		local l = I.new("PointLight")
		l.Range = math.min(60, p.light[1])
		l.Brightness = p.light[2]
		l.Color = GLOW[p.st] or WARM
		l.Shadows = false
		l.Parent = x
		add("lights")
	end
	if p.text then
		local lines = select(2, p.text:gsub("\n", "")) + 1
		-- letters can be 100 pixels high at most, so a big sign needs fewer pixels for every stud
		local wide, high = p.s[1], p.s[2]
		local needed = 100 * lines * 1.15 / high
		local g = I.new("SurfaceGui")
		g.Name = "Label"
		g.Face = E.NormalId.Front
		g.SizingMode = E.SurfaceGuiSizingMode.PixelsPerStud
		g.PixelsPerStud = math.clamp(math.floor(needed), 16, if math.max(wide, high) < 2 then 90 else 50)
		g.LightInfluence = 0.3
		g.ClipsDescendants = true
		local t = I.new("TextLabel")
		t.Size = rb.UDim2.fromScale(1, 1)
		t.BackgroundTransparency = 1
		t.Text = p.text
		t.TextColor3 = C.fromHex(p.tc)
		t.TextScaled = true
		t.TextWrapped = true
		t.FontFace = rb.Font.new("rbxasset://fonts/families/GothamSSm.json", E.FontWeight.Bold, E.FontStyle.Normal)
		t.Parent = g
		g.Parent = x
		add("signs")
	end
	if p.door then
		x:SetAttribute("Door", p.door)
		if p.door ~= "lift" then
			x:AddTag("DreamDoor")
			add("doors")
		end
		if p.door == "hinge" and p.st == "glass" and not HOMES[p.b] then
			x:SetAttribute("Auto", true)
		end
	end
	if p.hinge then
		x:SetAttribute("Hinge", p.hinge)
		x:SetAttribute("Swing", p.swing)
	end
	if p.slide then
		x:SetAttribute("Slide", p.slide)
	end
	local at, role = p.lift or p.zone or p.call or p.button, if p.lift then "door" elseif p.zone then "zone" elseif p.call then "call" elseif p.button then "button" else nil
	if at then
		x:AddTag("DreamLift")
		x:SetAttribute("Lift", role)
		x:SetAttribute("Bank", p.bank)
		x:SetAttribute("Shaft", at[1])
		x:SetAttribute("Level", at[2])
		if at[3] then
			x:SetAttribute("GoTo", at[3])
		end
		add("lift parts")
	end
	if p.room then
		x:SetAttribute("Room", p.room)
	end
	if p.light and p.room then
		x:AddTag("DreamLight")
	end
	if p.light then
		x:AddTag("DreamLamp")
	end
	if p.wet then
		x:AddTag("DreamWet")
		add("gets wet")
	end
	if p.tag then
		x:AddTag(p.tag)
		if p.tag == "DreamCar" then
			vehicles[p.path] = true
		end
	end
	if p.n == "HoopZone" then
		x:AddTag("DreamHoop")
		add("hoops")
	end
	if p.ua then
		for k, v in p.ua do
			x:SetAttribute(k, v)
		end
		if SCREENS[p.ua.Kind] then
			x:AddTag("DreamScreen")
			-- the thinnest side is the front of a screen; a drawing table looks up
			if p.ua.Face then
				x:SetAttribute("Face", p.ua.Face)
			elseif p.s[2] < p.s[3] and p.s[2] < p.s[1] then
				x:SetAttribute("Face", "Top")
			elseif p.s[1] < p.s[3] and p.s[1] < p.s[2] then
				x:SetAttribute("Face", "Left")
			else
				x:SetAttribute("Face", "Front")
			end
			add("screens")
		end
	end
	if p.use then
		x:AddTag("DreamUse")
		x:SetAttribute("Use", p.use)
		add("usable")
		if TOGETHER[p.use] then
			uses[p.path] = true
		end
	end
	if p.spawn then
		spawnPart = x
		x.CFrame = CF.new(p.c[1], p.c[2], p.c[3]) * CF.Angles(0, math.pi, 0)
		x.Neutral = true
		x.Duration = 0
		continue
	end
	x.Parent = folder(p.path)
	size[p.path] = (size[p.path] or 0) + 1
	count += 1
	if p.root then
		leaf[p.path] = x
	end
	if p.weld then
		local w = I.new("Weld")
		w.Name = "HandleWeld"
		local a = leaf[p.path]
		w.Part0 = a
		w.Part1 = x
		w.C0 = a.CFrame:ToObjectSpace(x.CFrame)
		w.C1 = CF.new()
		w.Parent = x
	end
end
print("parts", count)
for k, v in tally do
	print("  ", k, v)
end

-- Streaming: the ground is always there, moving things arrive in one piece, buildings are drawn simply from far away
local atomic = 0
for path in uses do
	local top = path
	-- the whole ride, not only the part with the button
	for _, ride in { "BigWheel", "Carousel", "FairTrain", "Playground", "GameTent", "BowlLane#?%d*", "LazyRiver", "CamelRide", "PenguinSwim" } do
		local found = path:match("^(.*/" .. ride .. ")")
		if found then
			top = found
		end
	end
	if (size[path] or 0) < 500 then
		try(folders[top], "ModelStreamingMode", E.ModelStreamingMode.Atomic)
		atomic += 1
	end
end
for path in vehicles do
	try(folders[path], "ModelStreamingMode", E.ModelStreamingMode.Atomic)
	atomic += 1
end
-- every group with a car or a boat in it. Such a group gets no simple picture for far away, because the car may be gone
local moves = {}
for path in vehicles do
	local up = path
	while up do
		moves[up] = true
		up = up:match("^(.*)/[^/]+$")
	end
	local top = path:match("^([^/]+)/")
	if top and top ~= "Streets" and top ~= "DreamBay" then
		VEHICLES[top] = 1
	end
end
for path, m in folders do
	local group = path:match("^Streets/([^/#]+)$") or path:match("^DreamBay/([^/#]+)$")
	local top, part = path:match("^([^/]+)/([^/#]+)$")
	if group and GROUND[group] or path == "BayRides" or path == "WorldRides" or path == "Horizon" then
		-- the ground, the sea and the trains, planes and boats that follow a route
		try(m, "ModelStreamingMode", E.ModelStreamingMode.Persistent)
	elseif top and VEHICLES[top] and not moves[path] and part ~= "KartTrack" then
		try(m, "LevelOfDetail", E.ModelLevelOfDetail.StreamingMesh)
	elseif not path:find("/") and path ~= "Streets" and path ~= "DreamBay" and not VEHICLES[path] or path:match("/BigWheel$") then
		try(m, "LevelOfDetail", E.ModelLevelOfDetail.StreamingMesh)
	end
end
print("arrive together", atomic)

-- Scripts --------------------------------------------------------------------------------------------
local function module(class, name, file)
	local m = I.new(class)
	m.Name = name
	m.Source = fs.readFile(file)
	return m
end
local shared = I.new("Folder")
shared.Name = "DreamCity"
for _, f in fs.readDir("src/shared") do
	module("ModuleScript", f:gsub("%.luau$", ""), "src/shared/" .. f).Parent = shared
end
folders.TrafficCars.Parent = shared
folders.TrafficCars:SetAttribute("Building", nil)
folders.WildThings.Parent = shared
folders.WildThings:SetAttribute("Building", nil)
local remotes = I.new("Folder")
remotes.Name = "Remotes"
for _, name in { "Move", "Toast", "Show", "Fx", "PoolPlay", "Answer", "GetUp", "PoolShot", "Ask", "Car" } do
	local r = I.new("RemoteEvent")
	r.Name = name
	r.Parent = remotes
end
remotes.Parent = shared
local server = module("Script", "DreamCityServer", "src/server/Main.server.luau")
for _, f in fs.readDir("src/server") do
	if f ~= "Main.server.luau" then
		module("ModuleScript", f:gsub("%.luau$", ""), "src/server/" .. f).Parent = server
	end
end
local client = module("LocalScript", "DreamCityClient", "src/client/Main.client.luau")
for _, f in fs.readDir("src/client") do
	if f ~= "Main.client.luau" then
		module("ModuleScript", f:gsub("%.luau$", ""), "src/client/" .. f).Parent = client
	end
end

-- One file for every building, and one with the scripts --------------------------------------------------
if fs.isDir(OUT .. "models") then
	fs.removeDir(OUT .. "models")
end
fs.writeDir(OUT .. "models")
for _, b in map do
	fs.writeFile(OUT .. "models/" .. b.id .. ".rbxm", rb.serializeModel({ folders[b.id] }))
end
local kit = I.new("Folder")
kit.Name = "DreamCity_Scripts"
for _, one in { { shared, "ReplicatedStorage" }, { server, "ServerScriptService" }, { client, "StarterPlayerScripts" } } do
	local f = I.new("Folder")
	f.Name = "Put into " .. one[2]
	one[1]:Clone().Parent = f
	f.Parent = kit
end
fs.writeFile(OUT .. "models/DreamCity_Scripts.rbxm", rb.serializeModel({ kit }))

-- The place ---------------------------------------------------------------------------------------------------
local g = I.new("DataModel")
local ws = g:GetService("Workspace")
for k, v in { StreamingEnabled = true, StreamingMinRadius = 96, StreamingTargetRadius = 320, StreamOutBehavior = E.StreamOutBehavior.Opportunistic, StreamingIntegrityMode = E.StreamingIntegrityMode.PauseOutsideLoadedArea, ModelStreamingBehavior = E.ModelStreamingBehavior.Improved, FallenPartsDestroyHeight = -200, Gravity = 196.2 } do
	try(ws, k, v)
end
root.Parent = ws
spawnPart.Parent = ws
shared.Parent = g:GetService("ReplicatedStorage")
server.Parent = g:GetService("ServerScriptService")
local starter = g:GetService("StarterPlayer")
local playerScripts = I.new("StarterPlayerScripts")
playerScripts.Parent = starter
client.Parent = playerScripts
for k, v in { CameraMaxZoomDistance = 80, CharacterWalkSpeed = 16 } do
	try(starter, k, v)
end
local L = g:GetService("Lighting")
-- the light of the real world: strong sun, soft blue light from the sky, reflections. Sky.luau changes the colours with the hour and the weather
for k, v in { Brightness = 3, ClockTime = 9.6, GeographicLatitude = 28, Ambient = C.fromRGB(66, 63, 60), OutdoorAmbient = C.fromRGB(104, 109, 118), EnvironmentDiffuseScale = 0.9, EnvironmentSpecularScale = 1, ShadowSoftness = 0.12, ExposureCompensation = 0.1, GlobalShadows = true, LightingStyle = E.LightingStyle.Realistic, PrioritizeLightingQuality = true } do
	try(L, k, v)
end
try(g:GetService("MaterialService"), "Use2022MaterialsXml", true)
local ground = ws:FindFirstChildOfClass("Terrain") or I.new("Terrain")
ground.Parent = ws
local clouds = I.new("Clouds")
clouds.Cover, clouds.Density, clouds.Color = 0.52, 0.55, C.fromRGB(255, 255, 255)
clouds.Parent = ground
for k, v in { Decoration = true, GrassLength = 0.35, WaterColor = C.fromRGB(38, 122, 142), WaterTransparency = 0.75, WaterReflectance = 0.7, WaterWaveSize = 0.18, WaterWaveSpeed = 9 } do
	try(ground, k, v)
end
local a = I.new("Atmosphere")
a.Density, a.Offset, a.Color, a.Decay, a.Glare, a.Haze = 0.3, 0.12, C.fromRGB(199, 214, 232), C.fromRGB(106, 126, 158), 0.15, 1.5
a.Parent = L
local bl = I.new("BloomEffect")
bl.Intensity, bl.Size, bl.Threshold = 0.3, 24, 1.7
bl.Parent = L
local cc = I.new("ColorCorrectionEffect")
cc.Contrast, cc.Saturation = 0.08, 0.06
cc.Parent = L
local rays = I.new("SunRaysEffect")
rays.Intensity, rays.Spread = 0.045, 0.7
rays.Parent = L
local sky = I.new("Sky")
sky.SunAngularSize, sky.MoonAngularSize, sky.StarCount = 13, 9, 4000
sky.Parent = L
fs.writeFile(OUT .. "DreamBuilders_TEST_City.rbxl", rb.serializePlace(g))
for k, n in problems do
	print("NOT SET", n, k)
end
print("done")
