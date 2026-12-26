--!strict
-- DREAM CITY: puts pictures on every screen. Only the closest screens in front of you are drawn, so phones stay fast.
local CollectionService = game:GetService("CollectionService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local city = ReplicatedStorage:WaitForChild("DreamCity")
local Clock = require(city.Clock)
local Apps = require(script.Parent.Apps)
local Boards = require(script.Parent.Boards)
local Channels = require(script.Parent.Channels)
local Films = require(script.Parent.Films)
local Paint = require(script.Parent.Paint)

local Screens = {}

local MOVING = 6 -- how many moving pictures at the same time
local STILL = 14 -- paintings and other pictures that do not move

type Screen = { part: BasePart, kind: string, reach: number, gui: SurfaceGui?, look: string, update: ((t: number) -> ())?, banner: TextLabel?, changed: number, clock: TextLabel? }
local screens: { [BasePart]: Screen } = {}
local playing: { Screen } = {}
local folder: Folder

-- every kind of screen there is. Animals and water jets have a kind too, but nothing to draw.
local KINDS = { tv = true, pc = true, gym = true, board = true, arcade = true, canvas = true, fish = true, cinema = true, trips = true, flights = true, radar = true, bowl = true, laps = true, match = true }
local SHAPE = { tv = 16 / 9, pc = 1.5, gym = 2.2, board = 2, arcade = 1, cinema = 2.19 }

local function faceOf(part: BasePart): Enum.NormalId
	return (Enum.NormalId :: any)[part:GetAttribute("Face") or "Front"]
end

-- how wide and how high the front of a screen is
local function measure(part: BasePart): (number, number)
	local face = part:GetAttribute("Face")
	if face == "Top" or face == "Bottom" then
		return part.Size.X, part.Size.Z
	elseif face == "Left" or face == "Right" then
		return part.Size.Z, part.Size.Y
	end
	return part.Size.X, part.Size.Y
end

local function inFront(part: BasePart, eye: Vector3): boolean
	local face = faceOf(part)
	local normal = part.CFrame:VectorToWorldSpace(Vector3.FromNormalId(face))
	return (eye - part.Position):Dot(normal) > 0
end

local function lookOf(screen: Screen): string
	local part = screen.part
	return screen.kind .. "/" .. tostring(part:GetAttribute("Channel")) .. "/" .. tostring(part:GetAttribute("Off") == true)
end

local function clear(screen: Screen)
	if screen.gui then
		screen.gui:Destroy()
	end
	screen.gui, screen.update, screen.banner, screen.clock = nil, nil, nil, nil
end

local function draw(screen: Screen)
	local part = screen.part
	local before = screen.look
	clear(screen)
	screen.look = lookOf(screen)
	if part:GetAttribute("Off") then
		return
	end
	local wide, high = measure(part)
	local pixels = if screen.kind == "cinema" or screen.kind == "match" then 1000 elseif screen.kind == "flights" or screen.kind == "trips" then 760 elseif screen.kind == "tv" or screen.kind == "board" then 560 else 420
	local gui = Instance.new("SurfaceGui")
	gui.Name = part.Name
	gui.Adornee = part
	gui.Face = faceOf(part)
	gui.SizingMode = Enum.SurfaceGuiSizingMode.FixedSize
	gui.CanvasSize = Vector2.new(pixels, math.max(50, math.floor(pixels * high / wide)))
	gui.LightInfluence = if screen.kind == "canvas" then 1 else 0.05
	gui.ClipsDescendants = true
	gui.ResetOnSpawn = false
	screen.gui = gui
	local pad = Paint.pad(gui, SHAPE[screen.kind] or wide / high, "#000000")
	local board = Boards[screen.kind]
	if board then
		screen.update = board(pad, part)
	elseif screen.kind == "tv" then
		local channel = Channels.list[part:GetAttribute("Channel") or 1] or Channels.list[1]
		screen.update = channel.make(pad)
		-- the name of the programme, for a moment, when somebody has changed the channel
		if before ~= "" and before ~= screen.look then
			screen.banner = Paint.text(pad, pad.w * 0.5, 14, pad.w * 0.46, 9, (part:GetAttribute("Channel") or 1) .. "  " .. channel.name, "#ffffff", { BackgroundTransparency = 0.3, BackgroundColor3 = Color3.new(0, 0, 0), ZIndex = 20 })
			screen.changed = os.clock()
		end
	elseif screen.kind == "pc" then
		screen.update = Apps.pc[part:GetAttribute("Channel") or 1](pad)
		for _, label in pad.frame:GetChildren() do
			if label:GetAttribute("Clock") and label:IsA("TextLabel") then
				screen.clock = label
			end
		end
	elseif screen.kind == "gym" then
		screen.update = Apps.gym(pad, part)
	elseif screen.kind == "board" then
		screen.update = Apps.board(pad, part)
	elseif screen.kind == "arcade" then
		screen.update = Apps.arcade(pad, part)
	elseif screen.kind == "canvas" then
		screen.update = Apps.canvas(pad, part)
	elseif screen.kind == "fish" then
		local swim = Channels.ocean(pad, true)
		screen.update = function(t)
			swim(t, part:GetAttribute("Fed"))
		end
	elseif screen.kind == "cinema" then
		local which = part:GetAttribute("Film") or (math.floor(math.abs(part.Position.X + part.Position.Y)) % #Films.names + 1)
		local play = Films.play(pad, which)
		screen.update = function(t)
			play(math.max(0, t - (part:GetAttribute("Since") or city:GetAttribute("Began") or t)))
		end
	end
	gui.Parent = folder
end

-- paintings and boards tell the time themselves, everything else counts from the moment the server started
local ABSOLUTE = { gym = true, canvas = true, fish = true, cinema = true, trips = true, flights = true, radar = true, bowl = true, laps = true, match = true }
local function refresh(screen: Screen)
	local update = screen.update
	if update then
		update(if ABSOLUTE[screen.kind] then Clock.now() else Clock.elapsed())
	end
	if screen.banner and os.clock() - screen.changed > 3 then
		screen.banner:Destroy()
		screen.banner = nil
	end
	if screen.clock then
		local hour = Clock.hour()
		screen.clock.Text = string.format("%02d:%02d", math.floor(hour), math.floor(hour % 1 * 60))
	end
end

-- chooses which screens are worth drawing right now
local function choose()
	local camera = workspace.CurrentCamera
	if not camera then
		return
	end
	local eye = camera.CFrame.Position
	local near: { { screen: Screen, distance: number } } = {}
	for _, screen in screens do
		local distance = (screen.part.Position - eye).Magnitude
		if distance < screen.reach and inFront(screen.part, eye) then
			table.insert(near, { screen = screen, distance = distance / screen.reach })
		end
	end
	table.sort(near, function(a, b)
		return a.distance < b.distance
	end)
	local moving, still = 0, 0
	local wanted: { [Screen]: boolean } = {}
	playing = {}
	for _, one in near do
		local calm = one.screen.kind == "canvas"
		if calm and still < STILL or not calm and moving < MOVING then
			if calm then
				still += 1
			else
				moving += 1
			end
			wanted[one.screen] = true
			table.insert(playing, one.screen)
		end
	end
	for _, screen in screens do
		if wanted[screen] then
			if screen.look ~= lookOf(screen) or not screen.gui and not screen.part:GetAttribute("Off") then
				draw(screen)
			end
		elseif screen.gui then
			clear(screen)
			screen.look = ""
		end
	end
end

local function add(part: Instance)
	if part:IsA("BasePart") and KINDS[part:GetAttribute("Kind")] and not screens[part] then
		local wide, high = measure(part)
		screens[part] = { part = part, kind = part:GetAttribute("Kind"), reach = math.clamp(math.max(wide, high) * 9, 34, if part:GetAttribute("Kind") == "match" then 260 else 150), gui = nil, look = "", update = nil, banner = nil, changed = 0, clock = nil }
	end
end
local function remove(part: Instance)
	local screen = screens[part :: BasePart]
	if screen then
		clear(screen)
		screens[part :: BasePart] = nil
	end
end

function Screens.start()
	folder = Instance.new("Folder")
	folder.Name = "DreamCityPictures"
	folder.Parent = Players.LocalPlayer:WaitForChild("PlayerGui")
	for _, tag in { "DreamScreen", "DreamUse" } do
		for _, part in CollectionService:GetTagged(tag) do
			add(part)
		end
		CollectionService:GetInstanceAddedSignal(tag):Connect(add)
		CollectionService:GetInstanceRemovedSignal(tag):Connect(remove)
	end
	task.spawn(function()
		while true do
			choose()
			task.wait(0.3)
		end
	end)
	local waited = 0
	RunService.Heartbeat:Connect(function(dt)
		-- thirty pictures a second is plenty for a TV
		waited += dt
		if waited >= 1 / 30 then
			waited = 0
			for _, screen in playing do
				refresh(screen)
			end
		end
	end)
end

return Screens
