--!strict
-- DREAM CITY: short effects. Sounds, sparkles, a spinning globe, a song on the piano.
-- The server only says what happened and where; every device nearby plays it.
local Debris = game:GetService("Debris")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local TweenService = game:GetService("TweenService")
local city = ReplicatedStorage:WaitForChild("DreamCity")
local Particles = require(city.Particles)
local Songs = require(city.Songs)
local Sounds = require(city.Sounds)

local Fx = {}
local effects: { [string]: (part: BasePart, data: any) -> () } = {}

-- plays a sound at a part. seconds: stop it after that time, for sounds that go on.
local function play(part: BasePart, name: string, speed: number?, volume: number?, seconds: number?): Sound
	local info = Sounds[name]
	local sound = Instance.new("Sound")
	sound.SoundId = info.id
	sound.Volume = info.volume * (volume or 1)
	sound.PlaybackSpeed = info.speed * (speed or 1)
	sound.RollOffMode = Enum.RollOffMode.InverseTapered
	sound.RollOffMinDistance = 8
	sound.RollOffMaxDistance = info.reach
	sound.Looped = seconds ~= nil
	sound.Parent = part
	sound:Play()
	Debris:AddItem(sound, seconds or 4)
	return sound
end

-- plays a bell note, n half tones above G
local function note(part: BasePart, n: number, volume: number?)
	play(part, "note", 2 ^ (n / 12), volume)
end
local function tune(part: BasePart, notes: { number }, gap: number, volume: number?)
	for i, n in notes do
		task.delay((i - 1) * gap, function()
			if part.Parent then
				note(part, n, volume)
			end
		end)
	end
end

-- throws some particles once
local function burst(part: BasePart, kind: string, count: number, offset: Vector3?)
	local emitter = Particles.at(part, kind, offset)
	emitter.Rate = 0
	emitter:Emit(count)
	if emitter.Parent then
		Debris:AddItem(emitter.Parent, 6)
	end
end

-- runs something on every frame for some seconds. u goes from 0 to 1.
local function animate(seconds: number, step: (u: number, age: number) -> (), done: (() -> ())?)
	local started = os.clock()
	local link: RBXScriptConnection
	link = RunService.RenderStepped:Connect(function()
		local age = os.clock() - started
		local over = age >= seconds
		local ok = pcall(step, math.min(1, age / seconds), age)
		if over or not ok then
			link:Disconnect()
			if done then
				done()
			end
		end
	end)
end

-- where a part belongs while an effect moves it, so two effects at once can never push it away for good
local homes: { [BasePart]: CFrame } = {}
local function hold(part: BasePart): CFrame
	local home = homes[part] or part.CFrame
	homes[part] = home
	return home
end
local function release(part: BasePart)
	local home = homes[part]
	if home then
		part.CFrame = home
		homes[part] = nil
	end
end

local function siblings(part: BasePart, name: string, distance: number): { BasePart }
	local found = {}
	if part.Parent then
		for _, other in part.Parent:GetChildren() do
			if other.Name == name and other:IsA("BasePart") and (other.Position - part.Position).Magnitude < distance then
				table.insert(found, other)
			end
		end
	end
	return found
end

-- Small sounds ----------------------------------------------------------------------------------
for _, name in { "click", "hop", "thud", "rustle" } do
	effects[name] = function(part)
		play(part, name)
	end
end
function effects.door(part, open)
	play(part, "rustle", if open then 1.5 else 1.2, 0.35)
	if not open then
		task.delay(0.5, play, part, "thud", 1.2, 0.5)
	end
end
function effects.roller(part)
	play(part, "wind", 2.4, 1.6, 2.1)
	task.delay(2.1, play, part, "thud", 0.8, 0.8)
end
-- a cloud of paint, in the colour that was chosen
function effects.spray(part, colour)
	local emitter = Particles.at(part, "paint")
	emitter.Color = ColorSequence.new(Color3.fromHex(if type(colour) == "string" then colour else "#ffffff"))
	-- towards the middle of the paint box
	emitter:Emit(9)
	play(part, "bubbles", 2.6, 0.5, 0.9)
	if emitter.Parent then
		Debris:AddItem(emitter.Parent, 4)
	end
end
function effects.ding(part, n)
	local first = if type(n) == "number" then n else 5
	tune(part, { first, first + 5 }, 0.14, 0.8)
end
function effects.right(part)
	tune(part, { 0, 4, 7, 12 }, 0.11)
	burst(part, "confetti", 45)
end
function effects.wrong(part)
	tune(part, { -3, -8 }, 0.22)
end
function effects.bell(part)
	local ring = {}
	for i = 1, 22 do
		ring[i] = if i % 2 == 0 then 9 else 13
	end
	tune(part, ring, 0.07, 1.6)
end
function effects.horn(part)
	for i = 0, 5 do
		task.delay(i * 0.055, function()
			if part.Parent then
				play(part, "horn")
				play(part, "horn", 1.26)
			end
		end)
	end
end
function effects.quack(part)
	play(part, "quack")
	task.delay(0.24, play, part, "quack", 0.9, 0.8)
	burst(part, "splash", 6)
end

-- Water and food ------------------------------------------------------------------------------------
function effects.flush(part)
	play(part, "splash", 0.8, 0.7)
	play(part, "water", 1.6, 1, 3)
end
function effects.splash(part)
	play(part, "splash")
	burst(part, "splash", 40)
end
function effects.pour(part)
	play(part, "water", 1.7, 0.8, 1.6)
end
function effects.hiss(part)
	play(part, "water", 3, 0.8, 0.7)
	burst(part, "steam", 10)
end
function effects.sizzle(part, seconds)
	play(part, "water", 2.6, 0.7, if type(seconds) == "number" then seconds else 4)
end
function effects.fizz(part)
	play(part, "bubbles", 1.5, 1, 2.2)
	burst(part, "bubbles", 30, Vector3.new(0, 0.3, 0))
	burst(part, "mist", 8, Vector3.new(0, 0.5, 0))
	tune(part, { 7, 11, 9, 14 }, 0.3, 0.4)
end
function effects.bite(part)
	play(part, "click", 0.7, 1.6)
	burst(part, "dust", 3)
end
function effects.sip(part)
	play(part, "water", 2, 0.7, 0.45)
end

function effects.sparkle(part, kind)
	local which = if type(kind) == "string" then kind else "sparkle"
	if which == "confetti" then
		burst(part, which, 90)
		tune(part, { 4, 7, 11, 16 }, 0.08)
	elseif which == "petals" then
		burst(part, which, 80, Vector3.new(0, 7, 0))
		play(part, "rustle", 1.3)
	elseif which == "drops" then
		-- an umbrella that is turned around
		burst(part, "splash", 16, Vector3.new(0, 3, 0))
		play(part, "splash", 1.7, 0.25)
	elseif which == "hearts" then
		burst(part, which, 14)
		tune(part, { 9, 14 }, 0.12, 0.6)
	else
		burst(part, "sparkle", 14)
		tune(part, { 12, 16 }, 0.09, 0.4)
	end
end

-- Music --------------------------------------------------------------------------------------------------
local function press(key: BasePart)
	local home = hold(key)
	key.CFrame = home * CFrame.new(0, -0.07, 0)
	task.delay(0.16, release, key)
end
function effects.note(part, n)
	if type(n) == "number" then
		note(part, n)
		if part:GetAttribute("Use") == "note" then
			press(part)
		end
	end
end
function effects.song(part, index)
	local events = Songs.events(if type(index) == "number" then index else 1)
	-- the keys of this piano, by their note
	local keys: { [number]: BasePart } = {}
	if part.Parent then
		for _, key in part.Parent:GetChildren() do
			local n = key:GetAttribute("N")
			if n and key:IsA("BasePart") then
				keys[n] = key
			end
		end
	end
	task.spawn(function()
		local started = os.clock()
		for _, event in events do
			local wait_ = event.at - (os.clock() - started)
			if wait_ > 0 then
				task.wait(wait_)
			end
			if not part.Parent then
				return
			end
			note(part, event.note, 0.75)
			-- a small piano has fewer keys: the same note one octave lower or higher moves instead
			local key = keys[event.note] or keys[event.note - 12] or keys[event.note + 12]
			if key then
				press(key)
			end
		end
	end)
end
function effects.drums(part)
	-- B bass, S snare, H cymbal, T tom, one letter for every half beat
	local pattern = "BHSHBBSHBHSHBTTTBHSHBBSHBHSHTTSB"
	for i = 1, #pattern do
		task.delay((i - 1) * 0.25, function()
			if not part.Parent then
				return
			end
			local hit = pattern:sub(i, i)
			if hit == "B" then
				play(part, "drum", 0.7)
			elseif hit == "S" then
				play(part, "thud", 1.9, 1)
			elseif hit == "T" then
				play(part, "thud", 1.1 + (i % 3) * 0.2, 1)
			else
				play(part, "click", 1.3, 1)
			end
		end)
	end
end

-- Things that move ------------------------------------------------------------------------------------------
function effects.spin(earth, seconds)
	local long = if type(seconds) == "number" then seconds else 6
	local lands = siblings(earth, "Land", 3)
	local centre = CFrame.new(earth.Position)
	local places = {}
	for _, land in lands do
		places[land] = hold(land)
	end
	play(earth, "rustle", 1.6, 0.6)
	animate(long, function(u)
		-- fast at first, then slower and slower; whole turns, so it ends exactly where it began
		local turn = CFrame.Angles(0, (1 - (1 - u) ^ 3) * 2 * math.pi * 7, 0)
		for land, home in places do
			land.CFrame = centre * turn * centre:Inverse() * home
		end
	end, function()
		for land in places do
			release(land)
		end
	end)
end

function effects.wash(drum, seconds)
	local long = if type(seconds) == "number" then seconds else 8
	local clothes = {}
	for _, cloth in siblings(drum, "Cloth", 1.2) do
		clothes[cloth] = hold(cloth)
	end
	play(drum, "water", 0.8, 1, long)
	animate(long, function(u, age)
		-- turns one way, then the other way, like a real machine
		local angle = 14 * math.sin(age * 1.1) * math.min(1, (1 - u) * 6)
		local axis = drum.CFrame
		for cloth, home in clothes do
			cloth.CFrame = axis * CFrame.Angles(angle, 0, 0) * axis:Inverse() * home
		end
	end, function()
		for cloth in clothes do
			release(cloth)
		end
	end)
end

function effects.lift(pad, times)
	local count = if type(times) == "number" then times else 10
	local bar = siblings(pad, "Bar", 6)[1]
	if not bar then
		return
	end
	local moving = { bar }
	for _, plate in siblings(pad, "Plate", 6) do
		table.insert(moving, plate)
	end
	local from = {}
	for i, part in moving do
		from[i] = hold(part)
	end
	local rest = pad.CFrame:PointToObjectSpace(from[1].Position)
	local top = pad.Size.Y / 2
	-- first over the chest, then up and down, then back on the stand
	local high, low = Vector3.new(0, top + 2.35, 0.62), Vector3.new(0, top + 1.2, 0.62)
	local seconds = count * 1.4 + 2
	animate(seconds, function(_, age)
		local at
		if age < 1 then
			at = rest:Lerp(high, age)
		elseif age > seconds - 1 then
			at = high:Lerp(rest, age - seconds + 1)
		else
			at = high:Lerp(low, 0.5 - 0.5 * math.cos((age - 1) / 1.4 * 2 * math.pi))
		end
		local push = pad.CFrame:VectorToWorldSpace(at - rest)
		for i, part in moving do
			part.CFrame = from[i] + push
		end
	end, function()
		for _, part in moving do
			release(part)
		end
		play(bar, "click", 0.7)
	end)
end

-- Gas stations ------------------------------------------------------------------------------------------------
-- a hose from the pump to the car, and the numbers on the pump run up
function effects.fuel(pump, data)
	local chassis: any = if type(data) == "table" then data.car else nil
	local seconds = if type(data) == "table" and type(data.seconds) == "number" then data.seconds else 3
	play(pump, "water", 1.5, 0.6, seconds)
	play(pump, "click", 0.8, 1)
	if typeof(chassis) == "Instance" and chassis:IsA("BasePart") then
		-- the filler cap is at the back of the car, on the side of the pump
		local side = if chassis.CFrame:PointToObjectSpace(pump.Position).X > 0 then 1 else -1
		local from, to = Instance.new("Attachment"), Instance.new("Attachment")
		from.Position = Vector3.new(0, -pump.Size.Y / 2 - 1, 0)
		from.Parent = pump
		to.Position = Vector3.new(side * (chassis.Size.X / 2 + 0.1), chassis.Size.Y / 2, chassis.Size.Z * 0.3)
		to.Parent = chassis
		local hose = Instance.new("RopeConstraint")
		hose.Attachment0, hose.Attachment1 = from, to
		hose.Visible = true
		hose.Thickness = 0.22
		hose.Color = BrickColor.new("Black")
		hose.Length = (from.WorldPosition - to.WorldPosition).Magnitude * 1.22
		hose.Parent = pump
		for _, thing in { from, to, hose } :: { Instance } do
			Debris:AddItem(thing, seconds)
		end
	end
	local gui = pump:FindFirstChild("Count")
	if gui then
		gui:Destroy()
	end
	local screen = Instance.new("SurfaceGui")
	screen.Name = "Count"
	screen.Face = if pump.CFrame:VectorToWorldSpace(Vector3.zAxis):Dot((workspace.CurrentCamera :: Camera).CFrame.Position - pump.Position) > 0 then Enum.NormalId.Back else Enum.NormalId.Front
	screen.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud
	screen.PixelsPerStud = 60
	local label = Instance.new("TextLabel")
	label.Size = UDim2.fromScale(1, 1)
	label.BackgroundTransparency = 1
	label.TextColor3 = Color3.fromRGB(255, 255, 255)
	label.TextScaled = true
	label.Font = Enum.Font.GothamBold
	label.Text = "0"
	label.Parent = screen
	screen.Parent = pump
	animate(seconds, function(u)
		label.Text = string.format("%d%%", math.floor(100 * u + 0.5))
	end)
	Debris:AddItem(screen, seconds + 4)
end

-- the car wash: the brushes turn, water and foam come out of the nozzles
function effects.carwash(spot, data)
	local seconds = if type(data) == "number" then data else 6
	local brushes = {}
	for _, brush in siblings(spot, "WashBrush", 40) do
		brushes[brush] = hold(brush)
	end
	local nozzles = siblings(spot, "WashNozzle", 40)
	play(spot, "water", 0.9, 1.2, seconds)
	play(spot, "bubbles", 0.7, 0.8, seconds)
	local last = -1
	animate(seconds, function(u, age)
		-- slowly at first and at the end
		local turn = 9 * (age - 0.5 * math.min(age, 1)) * math.min(1, (1 - u) * 8 + 0.2)
		for brush, home in brushes do
			brush.CFrame = home * CFrame.Angles(0, turn, 0)
		end
		local beat = math.floor(age * 3)
		if beat ~= last and u < 0.92 then
			last = beat
			for i, nozzle in nozzles do
				if (i + beat) % 3 == 0 then
					burst(nozzle, if (i + beat) % 2 == 0 then "bubbles" else "splash", 5)
				end
			end
		end
	end, function()
		for brush in brushes do
			release(brush)
		end
	end)
end

-- the car lift: the plate and the car on it, softly up or down
function effects.carlift(plate, data)
	if type(data) ~= "table" or typeof(data.push) ~= "Vector3" then
		return
	end
	local seconds = if type(data.seconds) == "number" then data.seconds else 2
	local from = plate.CFrame
	local car: any = data.car
	local pivot = if typeof(car) == "Instance" and car:IsA("Model") then car:GetPivot() else nil
	play(plate, "wind", 1.8, 1, seconds)
	animate(seconds, function(u)
		local push = data.push * (u * u * (3 - 2 * u))
		plate.CFrame = from + push
		if pivot and car.Parent then
			car:PivotTo(pivot + push)
		end
	end, function()
		play(plate, "thud", 0.9, 0.6)
	end)
end

-- the lucky wheel: turns a few times and stops with the chosen field under the pointer
local wheelTurns: { [Instance]: { homes: { [BasePart]: CFrame }, angle: number, centre: CFrame } } = {}
function effects.prizewheel(spot, data)
	local group = if spot.Parent then spot.Parent:FindFirstChild("Wheel") else nil
	local disc = if group then group:FindFirstChild("Wheel") else nil
	if not group or not disc or not disc:IsA("BasePart") or type(data) ~= "table" or type(data.field) ~= "number" then
		return
	end
	local one = wheelTurns[group]
	if not one then
		-- the middle of the wheel, looking along its axle; the round part is a cylinder, and that lies along its own X
		one = { homes = {}, angle = 0, centre = CFrame.lookAt(disc.Position, disc.Position + disc.CFrame.RightVector) }
		wheelTurns[group] = one
	end
	local field: BasePart?
	for _, part in group:GetChildren() do
		if part:IsA("BasePart") then
			if not one.homes[part] then
				one.homes[part] = one.centre * CFrame.Angles(0, 0, -one.angle) * one.centre:Inverse() * part.CFrame
			end
			if part:GetAttribute("Field") == data.field then
				field = part
			end
		end
	end
	if not field then
		return
	end
	local seconds = if type(data.seconds) == "number" then data.seconds else 4.5
	-- how far this field has to turn to stand at the top
	local at = one.centre:PointToObjectSpace(one.homes[field].Position)
	local goal = math.pi / 2 - math.atan2(at.Y, at.X)
	local from = one.angle
	local way = (goal - from) % (2 * math.pi) + 2 * math.pi * 4
	local pegs = 0
	animate(seconds, function(u)
		local angle = from + way * (1 - (1 - u) ^ 3)
		one.angle = angle
		local turn = one.centre * CFrame.Angles(0, 0, angle) * one.centre:Inverse()
		for part, home in one.homes do
			part.CFrame = turn * home
		end
		-- the pointer clicks on every peg
		local now = math.floor(angle / (math.pi / 6))
		if now ~= pegs then
			pegs = now
			play(spot, "click", 1.5, 0.5)
		end
	end, function()
		one.angle = goal
		burst(spot, "confetti", 40, Vector3.new(0, 3, 0))
		tune(spot, { 4, 7, 11, 16 }, 0.08)
	end)
end

function effects.print(tray)
	local paper = Instance.new("Part")
	paper.Name = "Paper"
	paper.Anchored, paper.CanCollide, paper.CanQuery, paper.CanTouch = true, false, false, false
	paper.Size = Vector3.new(0.7, 0.03, 0.95)
	paper.Color = Color3.fromRGB(252, 252, 250)
	paper.Material = Enum.Material.SmoothPlastic
	paper.CFrame = tray.CFrame * CFrame.new(0, tray.Size.Y / 2 + 0.03, 0.8)
	paper.Parent = workspace
	for i = 0, 4 do
		task.delay(i * 0.32, play, tray, "rustle", 2.4, 0.4)
	end
	TweenService:Create(paper, TweenInfo.new(1.7, Enum.EasingStyle.Linear), { CFrame = tray.CFrame * CFrame.new(0, tray.Size.Y / 2 + 0.03, 0) }):Play()
	Debris:AddItem(paper, 3)
end

function effects.flash(spot)
	local light = Instance.new("PointLight")
	light.Brightness, light.Range = 9, 40
	light.Parent = spot
	Debris:AddItem(light, 0.14)
	play(spot, "click", 1, 2)
end

-- a splash or some sparkles at a place where there is no part, for example on the sea
function Fx.at(place: Vector3, kind: string, count: number)
	local spot = Instance.new("Part")
	spot.Name = "EffectSpot"
	spot.Anchored, spot.CanCollide, spot.CanQuery, spot.CanTouch = true, false, false, false
	spot.Transparency = 1
	spot.Size = Vector3.new(0.4, 0.4, 0.4)
	spot.CFrame = CFrame.new(place)
	spot.Parent = workspace
	if kind == "splash" then
		play(spot, "splash", 0.9 + math.random() * 0.3)
	end
	burst(spot, kind, count)
	Debris:AddItem(spot, 5)
end

-- plays one of the sounds of the list at a part, for the other modules on this device
function Fx.sound(part: BasePart, name: string, speed: number?, volume: number?)
	play(part, name, speed, volume)
end

-- Start ---------------------------------------------------------------------------------------------------------
function Fx.run(effect: string, part: BasePart, data: any?)
	local run = effects[effect]
	if run then
		run(part, data)
	end
end

function Fx.start()
	city.Remotes.Fx.OnClientEvent:Connect(function(effect: string, part: BasePart?, data: any)
		-- the part can be missing when it is too far away to be loaded
		if part then
			Fx.run(effect, part, data)
		end
	end)
	-- your own piano keys sound at once, without waiting for the server
	local CollectionService = game:GetService("CollectionService")
	local function listen(key: Instance)
		if key:IsA("BasePart") and key:GetAttribute("Use") == "note" then
			local click = key:WaitForChild("ClickDetector", 60)
			if click and click:IsA("ClickDetector") then
				click.MouseClick:Connect(function()
					Fx.run("note", key, key:GetAttribute("N"))
				end)
			end
		end
	end
	for _, key in CollectionService:GetTagged("DreamUse") do
		task.spawn(listen, key)
	end
	CollectionService:GetInstanceAddedSignal("DreamUse"):Connect(listen)
end

return Fx
