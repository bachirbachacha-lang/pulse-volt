--!strict
-- DREAM CITY: day and night, street lamps, traffic lights, clocks and the dance floor.
local CollectionService = game:GetService("CollectionService")
local Lighting = game:GetService("Lighting")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local SoundService = game:GetService("SoundService")
local city = ReplicatedStorage:WaitForChild("DreamCity")
local Clock = require(city.Clock)
local Config = require(city.Config)
local Sounds = require(city.Sounds)

local Night = {}

-- every part with a tag, kept up to date while the city streams in and out
local function follow(tag: string, came: ((part: BasePart) -> ())?): { [BasePart]: boolean }
	local list: { [BasePart]: boolean } = {}
	local function add(part: Instance)
		if part:IsA("BasePart") then
			list[part] = true
			if came then
				came(part)
			end
		end
	end
	for _, part in CollectionService:GetTagged(tag) do
		add(part)
	end
	CollectionService:GetInstanceAddedSignal(tag):Connect(add)
	CollectionService:GetInstanceRemovedSignal(tag):Connect(function(part)
		list[part :: BasePart] = nil
	end)
	return list
end

-- Lamps that go on in the evening ---------------------------------------------------------------
local OFF = Color3.fromRGB(214, 208, 196)
local colours: { [BasePart]: Color3 } = {}
local dark = false
local function glow(part: BasePart)
	colours[part] = colours[part] or part.Color
	part.Material = if dark then Enum.Material.Neon else Enum.Material.SmoothPlastic
	part.Color = if dark then colours[part] else OFF
	for _, light in part:GetChildren() do
		if light:IsA("Light") then
			light.Enabled = dark
		end
	end
end

-- Traffic lights -------------------------------------------------------------------------------------
local function signal(part: BasePart, t: number)
	local colour = part.Name:gsub("Signal", ""):lower()
	local on = Clock.signal(part:GetAttribute("Phase") or 0, t) == colour
	if (part:GetAttribute("Lit") == true) ~= on or part:GetAttribute("Lit") == nil then
		part:SetAttribute("Lit", on)
		colours[part] = colours[part] or part.Color
		part.Material = if on then Enum.Material.Neon else Enum.Material.SmoothPlastic
		part.Color = if on then colours[part] else colours[part]:Lerp(Color3.new(0.05, 0.05, 0.05), 0.75)
	end
end

-- Clocks with moving hands ------------------------------------------------------------------------------
type Dial = { base: CFrame, hour: BasePart, minute: BasePart }
local dials: { [BasePart]: Dial } = {}
local function hand(parent: Instance, long: number, wide: number, thick: number): BasePart
	local part = Instance.new("Part")
	part.Name = "ClockHand"
	part.Anchored, part.CanCollide, part.CanQuery, part.CanTouch, part.CastShadow = true, false, false, false, false
	part.Size = Vector3.new(wide, long, thick)
	part.Color = Color3.fromRGB(34, 36, 44)
	part.Material = Enum.Material.SmoothPlastic
	part.Parent = parent
	return part
end
local function dial(face: BasePart)
	if face:GetAttribute("Use") ~= "clock" or dials[face] then
		return
	end
	local rim, best = nil :: BasePart?, 2
	if face.Parent then
		for _, other in face.Parent:GetChildren() do
			if other.Name == "ClockRim" and other:IsA("BasePart") and (other.Position - face.Position).Magnitude < best then
				rim, best = other, (other.Position - face.Position).Magnitude
			end
		end
	end
	if not rim then
		return
	end
	-- the front is the side where the face sticks out of the rim
	local front = (face.Position - rim.Position).Unit
	local size = face:GetAttribute("Size") or 2
	local at = face.Position + front * (face.Size.X / 2)
	dials[face] = {
		base = CFrame.lookAt(at, at + front),
		hour = hand(face, size * 0.25, size * 0.05, 0.04),
		minute = hand(face, size * 0.38, size * 0.035, 0.04),
	}
end
local function setHands(hour: number)
	for _, one in dials do
		-- seen from the front, the hands go to the right
		local h, m = hour / 12 % 1 * 2 * math.pi, hour % 1 * 2 * math.pi
		one.hour.CFrame = one.base * CFrame.new(0, 0, -0.03) * CFrame.Angles(0, 0, h) * CFrame.new(0, one.hour.Size.Y * 0.4, 0)
		one.minute.CFrame = one.base * CFrame.new(0, 0, -0.07) * CFrame.Angles(0, 0, m) * CFrame.new(0, one.minute.Size.Y * 0.4, 0)
	end
end

-- Dance floor and mirror ball -------------------------------------------------------------------------------
local BEAT = { Color3.fromHex("#ff5fa2"), Color3.fromHex("#8f6bff"), Color3.fromHex("#4fc3ff"), Color3.fromHex("#ffc24d"), Color3.fromHex("#6dff8f") }
local beams: { [BasePart]: { SpotLight } } = {}
local ballHomes: { [BasePart]: CFrame } = {}
local function mirror(ball: BasePart, t: number)
	local home = ballHomes[ball] or ball.CFrame
	ballHomes[ball] = home
	local on = ball:GetAttribute("Disco") == true
	local lights = beams[ball]
	if on and not lights then
		local made: { SpotLight } = {}
		for i, face in { Enum.NormalId.Front, Enum.NormalId.Back, Enum.NormalId.Left, Enum.NormalId.Right, Enum.NormalId.Bottom } do
			local light = Instance.new("SpotLight")
			light.Face, light.Color, light.Range, light.Angle, light.Brightness = face, BEAT[i], 46, 48, 6
			light.Parent = ball
			made[i] = light
		end
		beams[ball] = made
		lights = made
	end
	if lights then
		for _, light in lights do
			light.Enabled = on
		end
	end
	if on then
		ball.CFrame = home * CFrame.Angles(0.35, t * 0.9, 0)
	end
end

-- Soft sounds of the city --------------------------------------------------------------------------------------
local function air(name: string): Sound
	local info = Sounds[name]
	local sound = Instance.new("Sound")
	sound.Name = "DreamCity_" .. name
	sound.SoundId, sound.Volume, sound.Looped = info.id, 0, true
	sound.Parent = SoundService
	sound:Play()
	return sound
end

function Night.start()
	local lamps = follow("DreamNight", glow)
	local signals = follow("DreamSignal")
	local tiles = follow("DreamPulse")
	local balls = follow("DreamDisco")
	follow("DreamUse", function(part)
		-- the rim of a clock can arrive a moment later than its face
		if part:GetAttribute("Use") == "clock" then
			task.delay(1, dial, part)
		end
	end)
	CollectionService:GetInstanceRemovedSignal("DreamUse"):Connect(function(part)
		dials[part :: BasePart] = nil
	end)

	local traffic, birds = air("city"), air("birds")
	task.spawn(function()
		while true do
			local hour = Clock.hour()
			local night = Clock.isNight(hour)
			if night ~= dark then
				dark = night
				for part in lamps do
					glow(part)
				end
			end
			setHands(hour)
			local t = Clock.now()
			for part in signals do
				signal(part, t)
			end
			-- indoors the city is quieter
			local camera = workspace.CurrentCamera
			local covered = false
			if camera then
				covered = workspace:Raycast(camera.CFrame.Position, Vector3.new(0, 60, 0)) ~= nil
			end
			local loud = if covered then 0.3 else 1
			traffic.Volume = Sounds.city.volume * loud
			birds.Volume = if night then 0 else Sounds.birds.volume * loud
			task.wait(0.5)
		end
	end)
	RunService.Heartbeat:Connect(function()
		if Config.DayNight then
			Lighting.ClockTime = Clock.hour()
		end
		local t = Clock.now()
		local beat = math.floor(t * 2)
		for tile in tiles do
			local p = tile.Position
			tile.Color = BEAT[(math.floor(math.abs(p.X * 0.7 + p.Z * 0.45)) + beat) % #BEAT + 1]
		end
		for ball in balls do
			mirror(ball, t)
		end
	end)
end

return Night
