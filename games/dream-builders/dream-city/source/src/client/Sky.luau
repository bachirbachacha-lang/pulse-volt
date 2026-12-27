--!strict
-- DREAM CITY: the sky. The colours of the light for every hour, clouds, rain, thunder, fog and sand.
-- The server only says which weather it is (module Weather). Everything here is drawn by each device for itself.
local CollectionService = game:GetService("CollectionService")
local Debris = game:GetService("Debris")
local GuiService = game:GetService("GuiService")
local Lighting = game:GetService("Lighting")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local SoundService = game:GetService("SoundService")
local Workspace = game:GetService("Workspace")
local city = ReplicatedStorage:WaitForChild("DreamCity")
local Clock = require(city.Clock)
local Config = require(city.Config)
local Particles = require(city.Particles)
local Quality = require(script.Parent.Quality)
local Sounds = require(city.Sounds)

local Sky = {}

-- One look: every number and colour the sky is made of ------------------------------------------------
type Look = {
	day: number, -- how much daylight there is: 1 at noon, 0 at night
	bright: number, -- the sun or the moon
	inside: Color3, -- light in places without sun or lamps
	outside: Color3, -- light from the sky
	exposure: number,
	air: Color3, -- colour of the air far away
	far: Color3, -- the same, away from the sun
	thick: number, -- how much air there is between you and far away things
	haze: number,
	glare: number,
	cloud: Color3,
	cover: number, -- how much of the sky the clouds hide
	fluffy: number,
	tint: Color3,
	colourful: number,
	contrast: number,
	rays: number,
	glow: number,
	wind: Vector3,
}
local rgb = Color3.fromRGB
local function look(base: Look?, change: { [string]: any }): Look
	local made: { [string]: any } = if base then table.clone(base :: any) else {}
	for name, value in change do
		made[name] = value
	end
	return made :: any
end

local NOON = look(nil, {
	day = 1,
	bright = 3,
	inside = rgb(66, 63, 60),
	outside = rgb(104, 109, 118),
	exposure = 0.1,
	air = rgb(199, 214, 232),
	far = rgb(106, 126, 158),
	thick = 0.3,
	haze = 1.5,
	glare = 0.15,
	cloud = rgb(255, 255, 255),
	cover = 0.52,
	fluffy = 0.55,
	tint = rgb(255, 253, 249),
	colourful = 0.06,
	contrast = 0.08,
	rays = 0.045,
	glow = 0.3,
	wind = Vector3.new(5, 0, 2),
})
local NIGHT = look(NOON, { day = 0, bright = 1.5, inside = rgb(48, 47, 54), outside = rgb(48, 57, 84), exposure = 0.32, air = rgb(52, 64, 98), far = rgb(18, 24, 44), haze = 1.1, glare = 0, cloud = rgb(58, 66, 92), tint = rgb(236, 241, 255), colourful = 0.02, contrast = 0.1, rays = 0, glow = 0.5, wind = Vector3.new(2, 0, 1) })
local DAWN = look(NOON, { day = 0.45, bright = 2, inside = rgb(62, 56, 58), outside = rgb(104, 92, 104), exposure = 0.18, air = rgb(244, 206, 182), far = rgb(140, 112, 134), thick = 0.36, haze = 2.3, glare = 0.55, cloud = rgb(255, 214, 200), tint = rgb(255, 246, 240), rays = 0.1, glow = 0.42 })
local DUSK = look(NOON, { day = 0.4, bright = 2.1, inside = rgb(64, 54, 52), outside = rgb(110, 90, 96), exposure = 0.16, air = rgb(250, 186, 140), far = rgb(150, 92, 92), thick = 0.36, haze = 2.4, glare = 0.7, cloud = rgb(255, 190, 158), tint = rgb(255, 242, 230), colourful = 0.1, rays = 0.13, glow = 0.45 })
local HOURS: { { hour: number, look: Look } } = {
	{ hour = 0, look = NIGHT },
	{ hour = 5.2, look = NIGHT },
	{ hour = 6.3, look = DAWN },
	{ hour = 7.8, look = look(NOON, { exposure = 0.14, air = rgb(214, 218, 226), haze = 1.9, glare = 0.3, tint = rgb(255, 250, 243) }) },
	{ hour = 10, look = NOON },
	{ hour = 15, look = NOON },
	{ hour = 16.8, look = look(NOON, { bright = 2.8, air = rgb(222, 214, 208), haze = 1.9, glare = 0.4, tint = rgb(255, 249, 240) }) },
	{ hour = 17.9, look = DUSK },
	{ hour = 19.2, look = NIGHT },
	{ hour = 24, look = NIGHT },
}

local function mix(a: Look, b: Look, t: number): Look
	local made: { [string]: any } = {}
	for name: string, value: any in a :: any do
		local other = (b :: any)[name]
		made[name] = if type(value) == "number" then value + (other - value) * t else value:Lerp(other, t)
	end
	return made :: any
end

function Sky.at(hour: number): Look
	for i = 2, #HOURS do
		if hour <= HOURS[i].hour then
			local from, to = HOURS[i - 1], HOURS[i]
			return mix(from.look, to.look, (hour - from.hour) / (to.hour - from.hour))
		end
	end
	return NIGHT
end

-- What each kind of weather does to the look of the hour. sun: how much sunlight is left.
type Kind = { sun: number, air: Color3, far: Color3, thick: number, haze: number, cloud: Color3, cover: number, fluffy: number, colourful: number, tint: Color3, wind: Vector3, outside: Color3, rain: number, sand: number, mist: number }
local WHITE = rgb(255, 255, 255)
local KINDS: { [string]: Kind } = {
	cloudy = { sun = 0.66, air = rgb(188, 198, 210), far = rgb(126, 138, 156), thick = 0.33, haze = 2.1, cloud = rgb(222, 226, 232), cover = 0.8, fluffy = 0.72, colourful = 0, tint = rgb(250, 252, 255), wind = Vector3.new(11, 0, 4), outside = rgb(108, 113, 122), rain = 0, sand = 0, mist = 0 },
	rain = { sun = 0.32, air = rgb(160, 170, 182), far = rgb(104, 114, 128), thick = 0.42, haze = 3, cloud = rgb(150, 157, 168), cover = 0.94, fluffy = 0.85, colourful = -0.1, tint = rgb(243, 248, 255), wind = Vector3.new(15, 0, 6), outside = rgb(98, 105, 116), rain = 0.7, sand = 0, mist = 0.3 },
	storm = { sun = 0.16, air = rgb(116, 125, 140), far = rgb(70, 78, 92), thick = 0.46, haze = 3.6, cloud = rgb(96, 102, 116), cover = 1, fluffy = 1, colourful = -0.14, tint = rgb(236, 243, 255), wind = Vector3.new(28, 0, 12), outside = rgb(80, 87, 100), rain = 1.15, sand = 0, mist = 0.4 },
	fog = { sun = 0.5, air = rgb(214, 219, 224), far = rgb(172, 180, 190), thick = 0.56, haze = 5, cloud = rgb(222, 225, 229), cover = 0.7, fluffy = 0.6, colourful = -0.12, tint = rgb(250, 251, 253), wind = Vector3.new(1.5, 0, 1), outside = rgb(118, 122, 128), rain = 0, sand = 0, mist = 1 },
	sand = { sun = 0.6, air = rgb(222, 182, 128), far = rgb(166, 120, 76), thick = 0.53, haze = 6, cloud = rgb(226, 196, 156), cover = 0.5, fluffy = 0.6, colourful = -0.04, tint = rgb(255, 236, 208), wind = Vector3.new(38, 0, 12), outside = rgb(142, 118, 92), rain = 0, sand = 1, mist = 0 },
}
local ROLLS_IN = 28 -- seconds until new weather is completely there
local weights: { [string]: number } = {}
for kind in KINDS do
	weights[kind] = 0
end

local function weathered(now: Look): Look
	local made = table.clone(now :: any) :: Look
	local light = 0.14 + 0.86 * now.day
	local function dim(colour: Color3): Color3
		return Color3.new(colour.R * light, colour.G * light, colour.B * light)
	end
	for kind, w in weights do
		if w > 0.001 then
			local k = KINDS[kind]
			made.bright *= 1 + (k.sun - 1) * w
			made.rays *= 1 - w
			made.glare *= 1 - 0.8 * w
			made.air = made.air:Lerp(dim(k.air), w)
			made.far = made.far:Lerp(dim(k.far), w)
			made.cloud = made.cloud:Lerp(dim(k.cloud), w)
			made.outside = made.outside:Lerp(Color3.new(k.outside.R * (0.5 + 0.5 * now.day), k.outside.G * (0.5 + 0.5 * now.day), k.outside.B * (0.55 + 0.45 * now.day)), w)
			made.tint = made.tint:Lerp(k.tint, w)
			made.thick += (k.thick - made.thick) * w
			made.haze += (k.haze - made.haze) * w
			made.cover += (k.cover - made.cover) * w
			made.fluffy += (k.fluffy - made.fluffy) * w
			made.colourful += (k.colourful - made.colourful) * w
			made.wind = made.wind:Lerp(k.wind, w)
		end
	end
	return made
end

-- The things the sky is drawn with ------------------------------------------------------------------------
local function thing(class: string, parent: Instance): any
	local found: any = parent:FindFirstChildOfClass(class)
	if not found then
		found = Instance.new(class :: any) :: any
		found.Parent = parent
	end
	return found
end

local before: { [any]: { [string]: any } } = {}
-- changes a setting only when you could see the difference, so nothing is redrawn for nothing
local function set(object: any, name: string, value: any)
	local list = before[object] or {}
	before[object] = list
	local old = list[name]
	if old ~= nil then
		if type(value) == "number" and math.abs(value - old) < 0.002 then
			return
		elseif typeof(value) == "Color3" and math.abs(value.R - old.R) + math.abs(value.G - old.G) + math.abs(value.B - old.B) < 0.006 then
			return
		elseif typeof(value) == "Vector3" and (value - old).Magnitude < 0.2 then
			return
		end
	end
	list[name] = value
	object[name] = value
end

-- Rain, sand and mist in small squares around the camera. A square under a roof stays dry -----------------------
type Square = { i: number, j: number, part: Part, emitters: { [string]: ParticleEmitter }, open: boolean }
type Field = { step: number, reach: number, high: number, squares: { Square }, next: number, folder: Instance }
local rays = RaycastParams.new()
rays.FilterType = Enum.RaycastFilterType.Exclude
rays.RespectCanCollide = true
local TOP = 420 -- higher than every roof
local FALL = 78 -- how fast the rain falls, in studs a second

local function field(folder: Instance, step: number, reach: number, high: number, kinds: { string }): Field
	local made: Field = { step = step, reach = reach, high = high, squares = {}, next = 1, folder = folder }
	for i = -reach, reach do
		for j = -reach, reach do
			local part = Instance.new("Part")
			part.Name = "Weather"
			part.Anchored, part.CanCollide, part.CanTouch, part.CanQuery, part.CastShadow = true, false, false, false, false
			part.Transparency = 1
			part.Size = Vector3.new(step, 0.4, step)
			local emitters: { [string]: ParticleEmitter } = {}
			for _, kind in kinds do
				local emitter = Particles.new(kind)
				emitter.Enabled = false
				emitter.Shape = Enum.ParticleEmitterShape.Box
				emitter.ShapeStyle = Enum.ParticleEmitterShapeStyle.Volume
				emitter.Parent = part
				emitters[kind] = emitter
			end
			part.Parent = folder
			table.insert(made.squares, { i = i, j = j, part = part, emitters = emitters, open = false })
		end
	end
	return made
end

-- the height of the ground in a square, or nothing when there is a roof over it
local SPOTS = { Vector2.new(-0.36, -0.3), Vector2.new(0.38, -0.12), Vector2.new(-0.05, 0.38) }
local function ground(x: number, z: number, step: number, below: number): number?
	local lowest = nil :: number?
	for _, spot in SPOTS do
		local hit = Workspace:Raycast(Vector3.new(x + spot.X * step, TOP, z + spot.Y * step), Vector3.new(0, -TOP - 40, 0), rays)
		if hit then
			local size = hit.Instance:IsA("BasePart") and hit.Instance.Size or Vector3.one * 9
			local thin = math.min(size.X, size.Z) < 2 and math.max(size.X, size.Z) < 8 -- a lamp post is not a roof
			if not thin then
				if hit.Position.Y > below then
					return nil
				end
				lowest = math.min(lowest or math.huge, hit.Position.Y)
			end
		end
	end
	return lowest
end

local function place(one: Field, square: Square, eye: Vector3, wind: Vector3)
	local m = 2 * one.reach + 1
	local function cell(i: number, at: number): number
		local middle = math.floor(at / one.step)
		return middle + (i - middle + one.reach) % m - one.reach
	end
	local x, z = (cell(square.i, eye.X) + 0.5) * one.step, (cell(square.j, eye.Z) + 0.5) * one.step
	local start = eye.Y + math.max(one.high, 0)
	local floor = ground(x, z, one.step, eye.Y + 7)
	square.open = floor ~= nil
	if floor then
		if one.high > 0 then
			square.part.CFrame = CFrame.new(x, start, z)
			local life = math.clamp((start - floor) / FALL, 0.05, 0.85)
			square.emitters.rain.Lifetime = NumberRange.new(life * 0.94, life)
		else
			local along = Vector3.new(wind.X, 0, wind.Z)
			local spot = Vector3.new(x, math.max(floor, eye.Y - 40) + 3.5, z)
			square.part.CFrame = CFrame.lookAt(spot, spot + (if along.Magnitude > 0.1 then along else Vector3.zAxis))
		end
	end
end

local function pour(one: Field, kind: string, rate: number)
	for _, square in one.squares do
		local emitter = square.emitters[kind]
		local on = square.open and rate > 0.05
		if emitter.Enabled ~= on then
			emitter.Enabled = on
		end
		if on and math.abs(emitter.Rate - rate) > 0.2 then
			emitter.Rate = rate
		end
	end
end

-- Thunder ---------------------------------------------------------------------------------------------------
local flash = 0
local function streak(folder: Instance, from: Vector3, to: Vector3, wide: number, crooked: number, twig: boolean)
	local at, steps = from, if twig then 5 else 11
	for i = 1, steps do
		local goal = from:Lerp(to, i / steps)
		if i < steps then
			goal += Vector3.new(math.random() - 0.5, (math.random() - 0.5) * 0.4, math.random() - 0.5) * crooked
		end
		local part = Instance.new("Part")
		part.Name = "Lightning"
		part.Anchored, part.CanCollide, part.CanTouch, part.CanQuery, part.CastShadow = true, false, false, false, false
		part.Material, part.Color = Enum.Material.Neon, rgb(222, 232, 255)
		part.Size = Vector3.new(wide, wide, (goal - at).Magnitude + wide)
		part.CFrame = CFrame.lookAt((at + goal) / 2, goal)
		part.Parent = folder
		Debris:AddItem(part, 0.16 + 0.1 * math.random())
		if not twig and (i == 4 or i == 7) then
			streak(folder, goal, goal + Vector3.new((math.random() - 0.5) * 160, -70 - 60 * math.random(), (math.random() - 0.5) * 160), wide * 0.5, crooked * 0.6, true)
		end
		at = goal
	end
end
local function lightning(folder: Instance, eye: Vector3, loud: () -> number)
	local a, far = math.random() * 2 * math.pi, 420 + 420 * math.random()
	local under = eye + Vector3.new(math.cos(a) * far, 0, math.sin(a) * far)
	streak(folder, Vector3.new(under.X + 60 * (math.random() - 0.5), 460, under.Z), Vector3.new(under.X, 0, under.Z), 2.4, 46, false)
	flash = if GuiService.ReducedMotionEnabled then 0 else 1
	-- the light is here at once, the sound takes its time
	task.delay(far / 420, function()
		local info = Sounds.thunder
		local sound = Instance.new("Sound")
		sound.SoundId, sound.PlaybackSpeed = info.id, info.speed * (0.8 + 0.5 * math.random())
		sound.Volume = info.volume * loud() * (1.15 - far / 1200)
		local soft = Instance.new("EqualizerSoundEffect")
		soft.HighGain, soft.MidGain, soft.LowGain = -34, -9, 6
		soft.Parent = sound
		sound.Parent = SoundService
		sound:Play()
		Debris:AddItem(sound, 14)
	end)
end

-- A sandstorm announces itself: a high wall of dust that comes closer ---------------------------------------------------
local function wall(folder: Instance, eye: Vector3, wind: Vector3)
	local along = Vector3.new(wind.X, 0, wind.Z).Unit
	local side = Vector3.new(-along.Z, 0, along.X)
	local parts: { Part } = {}
	for i = -4, 4 do
		local part = Instance.new("Part")
		part.Name = "DustWall"
		part.Anchored, part.CanCollide, part.CanTouch, part.CanQuery, part.CastShadow = true, false, false, false, false
		part.Transparency, part.Size = 1, Vector3.new(80, 60, 20)
		local emitter = Particles.new("wall")
		emitter.Shape, emitter.ShapeStyle = Enum.ParticleEmitterShape.Box, Enum.ParticleEmitterShapeStyle.Volume
		emitter.Rate = 2.4
		emitter.Parent = part
		part.CFrame = CFrame.new(eye - along * 760 + side * (i * 95))
		part.Parent = folder
		parts[i + 5] = part
	end
	task.spawn(function()
		local began = os.clock()
		while os.clock() - began < 24 do
			local t = (os.clock() - began) / 24
			for i, part in parts do
				part.CFrame = CFrame.new(Vector3.new(eye.X, 26, eye.Z) - along * (760 - 560 * t) + side * ((i - 5) * 95))
			end
			task.wait()
		end
		for _, part in parts do
			local emitter = part:FindFirstChildOfClass("ParticleEmitter")
			if emitter then
				emitter.Enabled = false
			end
			Debris:AddItem(part, 7)
		end
	end)
end

-- After the rain, when the sun comes back ----------------------------------------------------------------------------------
local BOW = { "#ff5a4d", "#ff9d3c", "#ffe14d", "#6fd66a", "#4aa8ff", "#8b6bff" }
local function rainbow(folder: Instance, eye: Vector3)
	-- a rainbow always stands on the other side of the sun
	local sun = Lighting:GetSunDirection()
	local away = Vector3.new(-sun.X, 0, -sun.Z)
	away = if away.Magnitude > 0.05 then away.Unit else Vector3.zAxis
	local side = Vector3.new(-away.Z, 0, away.X)
	local middle = Vector3.new(eye.X, -60, eye.Z) + away * 900
	local parts: { Part } = {}
	for k, colour in BOW do
		local r = 430 - 11 * k
		for i = 0, 25 do
			local a = math.pi * (i + 0.5) / 26
			local part = Instance.new("Part")
			part.Name = "Rainbow"
			part.Anchored, part.CanCollide, part.CanTouch, part.CanQuery, part.CastShadow = true, false, false, false, false
			part.Material, part.Color, part.Transparency = Enum.Material.Neon, Color3.fromHex(colour), 1
			part.Size = Vector3.new(math.pi * r / 26 + 1.5, 11, 0.4)
			local out = side * math.cos(a) + Vector3.yAxis * math.sin(a)
			part.CFrame = CFrame.fromMatrix(middle + out * r, out:Cross(away), out)
			part.Parent = folder
			table.insert(parts, part)
		end
	end
	task.spawn(function()
		for step = 0, 70 do
			local seen = 1 - 0.16 * math.sin(math.pi * step / 70)
			for _, part in parts do
				part.Transparency = seen
			end
			task.wait(1)
		end
		for _, part in parts do
			part:Destroy()
		end
	end)
end

-- Wet streets: darker and shinier while it rains, slowly dry again --------------------------------------------------------------
type Dry = { colour: Color3, shine: number }
local function streets(): (wet: number) -> ()
	local dry: { [BasePart]: Dry } = {}
	local puddles: { [BasePart]: boolean } = {}
	local shown = 0
	local function soak(part: BasePart, wet: number)
		local was = dry[part]
		if was then
			part.Color = was.colour:Lerp(Color3.new(was.colour.R * 0.55, was.colour.G * 0.56, was.colour.B * 0.6), wet)
			part.Reflectance = was.shine + 0.2 * wet
		end
	end
	local function fill(part: BasePart, wet: number)
		part.Transparency = 1 - 0.62 * math.clamp((wet - 0.35) / 0.65, 0, 1)
	end
	local function follow(tag: string, came: (part: BasePart) -> (), went: (part: BasePart) -> ())
		for _, part in CollectionService:GetTagged(tag) do
			came(part :: BasePart)
		end
		CollectionService:GetInstanceAddedSignal(tag):Connect(came :: any)
		CollectionService:GetInstanceRemovedSignal(tag):Connect(went :: any)
	end
	follow("DreamWet", function(part)
		dry[part] = dry[part] or { colour = part.Color, shine = part.Reflectance }
		if shown > 0 then
			soak(part, shown)
		end
	end, function(part)
		dry[part] = nil
	end)
	follow("DreamPuddle", function(part)
		puddles[part] = true
		fill(part, shown)
	end, function(part)
		puddles[part] = nil
	end)
	return function(wet: number)
		if math.abs(wet - shown) > 0.04 or (wet == 0 and shown ~= 0) or (wet == 1 and shown ~= 1) then
			shown = wet
			for part in dry do
				soak(part, wet)
			end
			for part in puddles do
				fill(part, wet)
			end
		end
	end
end

-- The weather you hear -------------------------------------------------------------------------------------------------------------
local function loop(name: string): Sound
	local info = Sounds[name]
	local sound = Instance.new("Sound")
	sound.Name = "DreamCity_" .. name
	sound.SoundId, sound.PlaybackSpeed, sound.Volume, sound.Looped = info.id, info.speed, 0, true
	sound.Parent = SoundService
	return sound
end
local function hear(sound: Sound, volume: number)
	sound.Volume = volume
	if volume > 0.004 and not sound.IsPlaying then
		sound:Play()
	elseif volume <= 0.004 and sound.IsPlaying then
		sound:Stop()
	end
end

function Sky.start()
	if not Config.SkyLook then
		return
	end
	local air, bloom, colours, sunrays = thing("Atmosphere", Lighting), thing("BloomEffect", Lighting), thing("ColorCorrectionEffect", Lighting), thing("SunRaysEffect", Lighting)
	local clouds = thing("Clouds", Workspace.Terrain)
	local folder = Instance.new("Folder")
	folder.Name = "DreamWeather"
	folder.Parent = Workspace

	local rain: Field, low: Field
	local function build()
		folder:ClearAllChildren()
		if Quality.full() then
			rain, low = field(folder, 10, 3, 26, { "rain" }), field(folder, 28, 1, 0, { "sand", "grain", "haar" })
		else
			rain, low = field(folder, 13, 1, 20, { "rain" }), field(folder, 30, 1, 0, { "sand", "grain", "haar" })
		end
	end
	build()
	Quality.changed(build)

	local drips: { ParticleEmitter } = {}
	for i = 1, 8 do
		local spot = Instance.new("Attachment")
		spot.Name = "Drip"
		local emitter = Particles.new("drip")
		emitter.EmissionDirection = Enum.NormalId.Top
		emitter.Parent = spot
		spot.Parent = Workspace.Terrain
		drips[i] = emitter
	end

	local rainSound, gale = loop("rain"), loop("gale")
	local wetStreets = streets()
	local wet, inside, covered = 0, 0, false
	local kindNow = city:GetAttribute("Weather") or "clear"
	if weights[kindNow] then
		weights[kindNow] = 1 -- somebody who joins in the rain sees rain at once
	end
	city:GetAttributeChangedSignal("Weather"):Connect(function()
		local old = kindNow
		kindNow = city:GetAttribute("Weather") or "clear"
		local camera = Workspace.CurrentCamera
		if camera and Quality.full() then
			local eye = camera.CFrame.Position
			if kindNow == "sand" then
				wall(folder, eye, KINDS.sand.wind)
			elseif (old == "rain" or old == "storm") and (kindNow == "clear" or kindNow == "cloudy") and Sky.at(Clock.hour()).day > 0.6 then
				task.delay(12, rainbow, folder, eye)
			end
		end
	end)

	local seen: Look
	local function loud(): number
		return if covered then 0.35 else 1
	end
	-- slow work, five times a second: light, clouds, sounds, streets
	task.spawn(function()
		local last, nextBolt = os.clock(), 6
		while true do
			local now = os.clock()
			local dt = math.min(now - last, 1)
			last = now
			for kind, w in weights do
				local goal = if kind == kindNow then 1 else 0
				weights[kind] = w + math.clamp(goal - w, -dt / ROLLS_IN, dt / ROLLS_IN)
			end
			local camera = Workspace.CurrentCamera
			if camera then
				local mine = Players.LocalPlayer and Players.LocalPlayer.Character
				rays.FilterDescendantsInstances = if mine then { folder, mine } else { folder }
				covered = Workspace:Raycast(camera.CFrame.Position, Vector3.new(0, 70, 0), rays) ~= nil
			end
			inside += ((if covered then 1 else 0) - inside) * math.min(1, dt * 1.6)

			seen = weathered(Sky.at(if Config.DayNight then Clock.hour() else Lighting.ClockTime))
			set(Lighting, "Brightness", seen.bright)
			set(Lighting, "Ambient", seen.inside)
			set(air, "Density", seen.thick)
			set(air, "Offset", 0.12 * (1 - math.clamp((seen.thick - 0.34) / 0.15, 0, 1)))
			set(air, "Color", seen.air)
			set(air, "Decay", seen.far)
			set(air, "Haze", seen.haze)
			set(air, "Glare", seen.glare)
			set(clouds, "Cover", seen.cover)
			set(clouds, "Density", seen.fluffy)
			set(clouds, "Color", seen.cloud)
			set(colours, "TintColor", seen.tint)
			set(colours, "Saturation", seen.colourful)
			set(colours, "Contrast", seen.contrast)
			set(sunrays, "Intensity", seen.rays)
			set(bloom, "Intensity", seen.glow)
			local gust = 1 + 0.25 * math.sin(now * 0.7) + 0.15 * math.sin(now * 1.9)
			set(Workspace, "GlobalWind", seen.wind * gust)

			local falling = weights.rain * KINDS.rain.rain + weights.storm * KINDS.storm.rain
			local goalWet = if falling > 0.25 then 1 else 0
			wet += math.clamp(goalWet - wet, -dt / 100, dt * falling / 24)
			wetStreets(math.clamp(wet, 0, 1))
			hear(rainSound, Sounds.rain.volume * math.min(falling, 1) * loud())
			hear(gale, Sounds.gale.volume * (0.7 * weights.sand + 0.4 * weights.storm) * loud())

			nextBolt -= dt
			if nextBolt <= 0 then
				nextBolt = 9 + 13 * math.random()
				if Config.Lightning and weights.storm > 0.7 and camera then
					lightning(folder, camera.CFrame.Position, loud)
				end
			end
			task.wait(0.2)
		end
	end)

	-- quick work, every frame: the flash, and a few squares of the weather at a time
	RunService.Heartbeat:Connect(function(dt: number)
		if not seen then
			return
		end
		flash = math.max(0, flash - dt * 2.6)
		local lit = flash * (0.6 + 0.4 * math.sin(flash * 16))
		set(Lighting, "ExposureCompensation", seen.exposure + 0.2 * inside * seen.day + 0.55 * lit)
		set(Lighting, "OutdoorAmbient", seen.outside:Lerp(WHITE, 0.5 * lit))
		local camera = Workspace.CurrentCamera
		if not camera then
			return
		end
		local eye = camera.CFrame.Position
		local full = Quality.full()
		local falling = weights.rain * KINDS.rain.rain + weights.storm * KINDS.storm.rain
		local sandy, misty = weights.sand, math.max(weights.fog, 0.35 * weights.storm, 0.25 * weights.rain)
		if falling > 0.02 then
			for _ = 1, 3 do
				place(rain, rain.squares[rain.next], eye, seen.wind)
				rain.next = rain.next % #rain.squares + 1
			end
		end
		if sandy > 0.02 or misty > 0.02 then
			place(low, low.squares[low.next], eye, seen.wind)
			low.next = low.next % #low.squares + 1
		end
		pour(rain, "rain", falling * (if full then 19 else 15))
		pour(low, "sand", sandy * (if full then 5 else 2.5))
		pour(low, "grain", sandy * (if full then 26 else 9))
		pour(low, "haar", misty * (if full then 1.3 else 0.6))
		-- drops that jump up from the ground
		if full and falling > 0.2 then
			for _ = 1, 2 do
				local a, r = math.random() * 2 * math.pi, 4 + 34 * math.sqrt(math.random())
				local hit = Workspace:Raycast(eye + Vector3.new(math.cos(a) * r, 24, math.sin(a) * r), Vector3.new(0, -80, 0), rays)
				if hit and hit.Normal.Y > 0.7 then
					local up = Workspace:Raycast(hit.Position + Vector3.new(0, 0.5, 0), Vector3.new(0, 60, 0), rays)
					if not up then
						local drip = drips[math.random(#drips)];
						(drip.Parent :: Attachment).WorldPosition = hit.Position + Vector3.new(0, 0.1, 0)
						drip:Emit(3)
					end
				end
			end
		end
	end)
end

return Sky
