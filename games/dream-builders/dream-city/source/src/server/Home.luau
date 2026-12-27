--!strict
-- DREAM CITY: things you use at home. Water, baths, beds, lights, curtains, screens, books and wardrobes.
local CollectionService = game:GetService("CollectionService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local city = ReplicatedStorage:WaitForChild("DreamCity")
local Particles = require(city.Particles)
local Stories = require(city.Stories)
local Kit = require(script.Parent.Kit)
local Looks = require(script.Parent.Looks)
local Rest = require(script.Parent.Rest)

local F = Enum.KeyCode.F
local uses = Kit.uses
local Home = {}

-- something that is on for a while and then turns itself off
local function switchable(seconds: number, set: (part: BasePart, on: boolean) -> ())
	local turns: { [BasePart]: number } = setmetatable({}, { __mode = "k" }) :: any
	return function(part: BasePart, on: boolean, prompt: ProximityPrompt?, words: { string }?)
		local this = (turns[part] or 0) + 1
		turns[part] = this
		part:SetAttribute("On", on)
		set(part, on)
		if prompt and words then
			prompt.ActionText = if on then words[2] else words[1]
		end
		if on then
			task.delay(seconds, function()
				if turns[part] == this and part.Parent then
					part:SetAttribute("On", false)
					set(part, false)
					if prompt and words then
						prompt.ActionText = words[1]
					end
				end
			end)
		end
	end
end

-- Taps and showers ----------------------------------------------------------------------
local setTap = switchable(12, function(part, on)
	local stream = Kit.nearest(part, "Stream")
	if not stream then
		return
	end
	stream.Transparency = if on then 0.45 else 1
	local drops = stream:FindFirstChild("Particles_drops", true)
	if not drops and on then
		drops = Particles.at(stream, "drops", Vector3.new(0, -stream.Size.X / 2, 0))
	end
	if drops and drops:IsA("ParticleEmitter") then
		drops.Enabled = on
	end
	Kit.loop(part, "water").Playing = on
end)
uses.tap = {
	action = "Turn on",
	object = "Tap",
	distance = 7,
	run = function(_, part, prompt)
		setTap(part, not part:GetAttribute("On"), prompt, { "Turn on", "Turn off" })
	end,
}

local setShower = switchable(30, function(part, on)
	for _, kind in { "shower", "mist" } do
		local spray = part:FindFirstChild("Particles_" .. kind, true)
		if not spray and on then
			spray = Particles.at(part, kind, Vector3.new(0, if kind == "mist" then -7 else -0.1, 0))
		end
		if spray and spray:IsA("ParticleEmitter") then
			spray.Enabled = on
		end
	end
	Kit.loop(part, "water").Playing = on
end)
uses.shower = {
	action = "Turn on",
	object = "Shower",
	distance = 9,
	run = function(_, part, prompt)
		setShower(part, not part:GetAttribute("On"), prompt, { "Turn on", "Turn off" })
	end,
}

uses.toilet = {
	action = "Flush",
	object = "Toilet",
	distance = 6,
	wait = 3,
	run = function(_, part)
		Kit.fx("flush", part, nil, 45)
	end,
}

-- Baths: empty, then filling, then ready to get in ------------------------------------------
type Bath = { water: BasePart, full: CFrame, size: Vector3, foam: { BasePart }, state: string, seat: Seat?, prompt: ProximityPrompt? }
local baths: { [BasePart]: Bath } = {}
uses.bath = {
	action = "Run a bath",
	object = "Bath",
	distance = 7,
	start = function(tap)
		local water = Kit.nearest(tap, "Water")
		if not water then
			return
		end
		local seat = Kit.nearest(tap, "BathSeat")
		local bath: Bath = { water = water, full = water.CFrame, size = water.Size, foam = Kit.all(tap.Parent, "Foam"), state = "empty", seat = if seat and seat:IsA("Seat") then seat else nil }
		baths[tap] = bath
		water.Transparency = 1
		water.Size = Vector3.new(bath.size.X, 0.05, bath.size.Z)
		water.CFrame = bath.full * CFrame.new(0, 0.03 - bath.size.Y / 2, 0)
		for _, foam in bath.foam do
			foam.Transparency = 1
		end
		local place = bath.seat
		if place then
			local prompt = Kit.prompt(place, "Get in", "Bath", function(player)
				if bath.state == "full" and Kit.sit(player, place) then
					Kit.toast(player, "Aaah. Warm water and bubbles.")
				end
			end, { distance = 6 })
			prompt.Enabled = false
			bath.prompt = prompt
		end
	end,
	run = function(_, tap, prompt)
		local bath = baths[tap]
		if not bath or bath.state == "moving" then
			return
		end
		local filling = bath.state == "empty"
		bath.state = "moving"
		prompt.Enabled = false
		if bath.prompt then
			bath.prompt.Enabled = false
		end
		local stream = Kit.nearest(tap, "Stream")
		if stream and filling then
			stream.Transparency = 0.45
		end
		bath.water.Transparency = 0.45
		Kit.loop(tap, "water").Playing = true
		local low = Vector3.new(bath.size.X, 0.05, bath.size.Z)
		Kit.move(bath.water, if filling then bath.full else bath.full * CFrame.new(0, 0.03 - bath.size.Y / 2, 0), 5, if filling then bath.size else low)
		for _, foam in bath.foam do
			if not filling then
				foam.Transparency = 1
			end
		end
		task.wait(5.1)
		Kit.loop(tap, "water").Playing = false
		if stream then
			stream.Transparency = 1
		end
		for _, foam in bath.foam do
			foam.Transparency = if filling then 0.1 else 1
		end
		bath.water.Transparency = if filling then 0.45 else 1
		bath.state = if filling then "full" else "empty"
		if filling and not bath.water:FindFirstChild("Particles_steam", true) then
			Particles.at(bath.water, "steam", Vector3.new(0, bath.size.Y / 2, 0))
		end
		local steam = bath.water:FindFirstChild("Particles_steam", true)
		if steam and steam:IsA("ParticleEmitter") then
			steam.Enabled = filling
		end
		if bath.prompt then
			bath.prompt.Enabled = filling
		end
		prompt.ActionText = if filling then "Empty the bath" else "Run a bath"
		prompt.Enabled = true
	end,
}

-- Hot tubs ------------------------------------------------------------------------------------
local TUB_LOOKS = { { "Pink lights", "#ff8ad0" }, { "Green lights", "#7dffb0" }, { "Golden lights", "#ffd27a" }, { "Bubbles off", "" }, { "Bubbles on", "#7fd8ff" } }
uses.hottub = {
	action = TUB_LOOKS[1][1],
	object = "Hot tub",
	distance = 10,
	start = function(panel)
		local water = Kit.nearest(panel, "HotTubWater")
		if not water then
			return
		end
		local bubbles = Particles.new("bubbles")
		bubbles.Parent = water
		local steam = Particles.new("mist")
		steam.Parent = water
		Kit.loop(water, "bubbles").Playing = true
		for _, seat in Kit.all(panel.Parent, "TubSeat") do
			if seat:IsA("Seat") then
				Kit.prompt(seat, "Relax", "Hot tub", function(player)
					Kit.sit(player, seat)
				end, { distance = 8 })
			end
		end
	end,
	run = function(_, panel, prompt)
		local water = Kit.nearest(panel, "HotTubWater")
		if not water then
			return
		end
		local at = (panel:GetAttribute("Look") or 0) % #TUB_LOOKS + 1
		panel:SetAttribute("Look", at)
		prompt.ActionText = TUB_LOOKS[at % #TUB_LOOKS + 1][1]
		local on = TUB_LOOKS[at][2] ~= ""
		for _, thing in water:GetChildren() do
			if thing:IsA("ParticleEmitter") or thing:IsA("Light") then
				(thing :: any).Enabled = on
				if on and thing:IsA("Light") then
					thing.Color = Color3.fromHex(TUB_LOOKS[at][2])
				end
			end
		end
		Kit.loop(water, "bubbles").Playing = on
		Kit.fx("click", panel, nil, 40)
	end,
}

-- Beds --------------------------------------------------------------------------------------------
local inBed: { [BasePart]: { [number]: Player } } = {}
uses.bed = {
	action = "Lie down",
	object = "Bed",
	distance = 8,
	start = function(bed)
		inBed[bed] = {}
	end,
	run = function(player, bed)
		local root = Kit.root(player)
		if not root or Rest.isResting(player) then
			return
		end
		-- a wide bed has two places: you get the side you are standing on
		local side = bed.CFrame:PointToObjectSpace(root.Position).X
		local offset = if bed:GetAttribute("Wide") then (if side < 0 then -1 else 1) * bed.Size.X / 4 else 0
		local places = inBed[bed]
		if places[offset] and offset ~= 0 and not places[-offset] then
			offset = -offset
		end
		if places[offset] then
			Kit.toast(player, "Somebody is sleeping here.")
			return
		end
		local exit = CFrame.new(root.Position) * root.CFrame.Rotation
		places[offset] = player
		local ok = Rest.down(player, bed.CFrame * CFrame.new(offset, bed.Size.Y / 2 + 0.72, 0.3), exit, function()
			places[offset] = nil
		end)
		if not ok then
			places[offset] = nil
			return
		end
		Kit.show(player, "sleep", {})
	end,
}

-- Lamps, light switches and the cinema lights -----------------------------------------------------
uses.lamp = {
	action = "Lamp",
	key = F,
	distance = 9,
	high = true,
	run = function(_, part)
		Kit.lamp(part, part:GetAttribute("Off") == true)
		Kit.fx("click", part, nil, 30)
	end,
}

local rooms: { [Instance]: { [number]: { BasePart } } } = {}
local nowhere = Instance.new("Folder")
local function lightsOf(part: BasePart): { BasePart }
	local building = rooms[Kit.building(part) or nowhere]
	return if building then building[part:GetAttribute("Room")] or {} else {}
end
uses.switch = {
	action = "Lights",
	key = F,
	distance = 6,
	run = function(_, part)
		local lights = lightsOf(part)
		local off = false
		for _, light in lights do
			off = off or light:GetAttribute("Off") ~= true
		end
		for _, light in lights do
			Kit.lamp(light, not off)
		end
		Kit.fx("click", part, nil, 30)
	end,
}
uses.houselight = {
	start = function(part)
		part:SetAttribute("Off", false)
	end,
	action = "House lights",
	key = F,
	distance = 14,
	high = true,
	run = function(_, part)
		Kit.lamp(part, part:GetAttribute("Off") == true)
		Kit.fx("click", part, nil, 40)
	end,
}

-- Curtains --------------------------------------------------------------------------------------------
type Curtain = { left: BasePart?, right: BasePart?, homes: { [BasePart]: CFrame }, sizes: { [BasePart]: Vector3 }, folds: { [BasePart]: { BasePart } }, closed: boolean, busy: boolean }
local curtains: { [BasePart]: Curtain } = {}
uses.curtain = {
	action = "Close",
	object = "Curtains",
	key = F,
	distance = 9,
	high = true,
	start = function(rail)
		local curtain: Curtain = { left = Kit.nearest(rail, "CurtainL"), right = Kit.nearest(rail, "CurtainR"), homes = {}, sizes = {}, folds = {}, closed = false, busy = false }
		for side, part in { FoldL = curtain.left, FoldR = curtain.right } :: { [string]: BasePart? } do
			if part then
				curtain.homes[part], curtain.sizes[part] = part.CFrame, part.Size
				curtain.folds[part] = Kit.all(rail.Parent, side)
				for _, fold in curtain.folds[part] do
					curtain.sizes[fold], curtain.homes[fold] = fold.Size, fold.CFrame
				end
			end
		end
		curtains[rail] = curtain
	end,
	run = function(_, rail, prompt)
		local curtain = curtains[rail]
		if not curtain or curtain.busy then
			return
		end
		curtain.busy, curtain.closed = true, not curtain.closed
		local half = rail:GetAttribute("Wide") / 2
		for part, folds in curtain.folds do
			local home, size = curtain.homes[part], curtain.sizes[part]
			-- a closed curtain reaches from its own end to the middle of the window
			local x = rail.CFrame:PointToObjectSpace(home.Position).X
			local goal = if curtain.closed then home + rail.CFrame.RightVector * (math.sign(x) * half / 2 - x) else home
			Kit.move(part, goal, 1.1, if curtain.closed then Vector3.new(half, size.Y, size.Z) else size)
			-- the folds spread out over the wider cloth
			for _, fold in folds do
				local from = curtain.homes[fold]
				local at = rail.CFrame:PointToObjectSpace(from.Position).X
				local to = if curtain.closed then math.sign(x) * half / 2 + (at - x) * half / size.X else at
				Kit.move(fold, from + rail.CFrame.RightVector * (to - at), 1.1)
			end
		end
		Kit.fx("rustle", rail, nil, 40)
		task.wait(1.15)
		prompt.ActionText = if curtain.closed then "Open" else "Close"
		curtain.busy = false
	end,
}

-- Fires ---------------------------------------------------------------------------------------------------
uses.fire = {
	action = "Put out",
	object = "Fire",
	key = F,
	distance = 9,
	start = function(flame)
		if flame.Size.Magnitude > 1.4 then
			local fire = Particles.at(flame, "flame")
			fire.Parent = flame
		else
			Particles.at(flame, "incense", Vector3.new(0, 0.2, 0))
		end
		flame:SetAttribute("On", true)
	end,
	run = function(_, flame, prompt)
		local on = not flame:GetAttribute("On")
		flame:SetAttribute("On", on)
		-- a fire with tongues has one invisible part for the light, and the tongues you see
		if flame:GetAttribute("Look") == "tongues" then
			for _, tongue in (flame.Parent :: Instance):GetChildren() do
				if tongue:IsA("BasePart") and tongue.Name == "FlameTongue" then
					local look = tongue:GetAttribute("Clear")
					if type(look) ~= "number" then
						look = tongue.Transparency
						tongue:SetAttribute("Clear", look)
					end
					tongue.Transparency = if on then look else 1
				end
			end
		else
			flame.Transparency = if on then 0 else 1
		end
		for _, thing in flame:GetDescendants() do
			if thing:IsA("ParticleEmitter") or thing:IsA("Light") then
				(thing :: any).Enabled = on
			end
		end
		prompt.ActionText = if on then "Put out" else "Light"
		Kit.fx(if on then "click" else "hiss", flame, nil, 40)
	end,
}

-- Screens ----------------------------------------------------------------------------------------------------
-- The server only keeps which channel is on. Every device draws the picture itself.
Home.channels = 10
Home.apps = 5
local function place(part: BasePart): number
	local p = part.Position
	return math.floor(math.abs(p.X * 3 + p.Y * 5 + p.Z * 7))
end
local press: { [string]: (part: BasePart, prompt: ProximityPrompt) -> () } = {
	tv = function(part)
		part:SetAttribute("Channel", (part:GetAttribute("Channel") or 0) % Home.channels + 1)
	end,
	pc = function(part)
		part:SetAttribute("Channel", (part:GetAttribute("Channel") or 0) % Home.apps + 1)
	end,
	fish = function(part)
		part:SetAttribute("Fed", workspace:GetServerTimeNow())
	end,
	cinema = function(part)
		part:SetAttribute("Since", workspace:GetServerTimeNow())
	end,
}
uses.tv = {
	start = function(part)
		local kind = part:GetAttribute("Kind") or "tv"
		if kind == "tv" or kind == "pc" then
			if not part:GetAttribute("Channel") then
				part:SetAttribute("Channel", place(part) % (if kind == "tv" then Home.channels else Home.apps) + 1)
			end
		end
		local words = { tv = "Next channel", pc = "Use computer", fish = "Feed the fish", cinema = "Start the film again" }
		local names = { tv = "TV", pc = "Computer", fish = "Aquarium", cinema = "Cinema" }
		local sign = Kit.sign(part)
		Kit.prompt(sign, words[kind] or "Use", names[kind], function(_, prompt)
			local act = press[kind]
			if act then
				act(part, prompt)
				Kit.fx("click", part, nil, 40)
			end
		end, { distance = if kind == "cinema" then 22 elseif part.Size.X > 5 then 13 else 8 })
		if kind == "tv" then
			Kit.prompt(sign, "On / off", "TV", function()
				part:SetAttribute("Off", part:GetAttribute("Off") ~= true)
				Kit.fx("click", part, nil, 40)
			end, { key = F, distance = if part.Size.X > 5 then 13 else 8 })
		end
	end,
}

-- Washing machines, wardrobes, mail and books ---------------------------------------------------------------------
uses.washer = {
	action = "Start",
	object = "Washing machine",
	distance = 7,
	wait = 9,
	run = function(player, part, prompt)
		prompt.Enabled = false
		Kit.fx("wash", part, 8, 70)
		task.wait(8.2)
		prompt.Enabled = true
		Kit.fx("ding", part, 7, 40)
		Kit.toast(player, "Clean, dry and soft!")
	end,
}

uses.wardrobe = {
	action = "Change clothes",
	object = "Wardrobe",
	distance = 8,
	run = function(player, part)
		local outfit = part:GetAttribute("Outfit")
		local function wear(name: string)
			local character = player.Character
			if character then
				Looks.wear(character, name)
				if name == "My own clothes" then
					for _, thing in character:GetChildren() do
						if thing.Name:match("^DreamHat_") then
							thing:Destroy()
						end
					end
				end
				Kit.fx("rustle", part, nil, 40)
			end
		end
		if outfit then
			local character = player.Character
			wear(if character and character:GetAttribute("Outfit") == outfit then "My own clothes" else outfit)
			return
		end
		Kit.ask(player, "choose", { title = "What will you wear?", options = Looks.choices }, #Looks.choices, part, function(choice)
			wear(Looks.choices[choice])
		end)
	end,
}

uses.mail = {
	action = "Check mail",
	object = "Mailbox",
	distance = 8,
	wait = 1,
	run = function(player, part)
		Kit.fx("rustle", part, nil, 30)
		Kit.show(player, "letter", { index = math.random(#Stories.letters) })
	end,
}

local lastBook: { [Player]: number } = setmetatable({}, { __mode = "k" }) :: any
uses.read = {
	action = "Read a story",
	object = "Books",
	distance = 7,
	wait = 1,
	run = function(player)
		local index = (lastBook[player] or math.random(0, #Stories.books - 1)) % #Stories.books + 1
		lastBook[player] = index
		Kit.show(player, "book", { index = index })
	end,
}

function Home.start()
	for _, light in CollectionService:GetTagged("DreamLight") do
		local room = light:GetAttribute("Room")
		if room and light:IsA("BasePart") then
			local building = Kit.building(light) or nowhere
			rooms[building] = rooms[building] or {}
			rooms[building][room] = rooms[building][room] or {}
			table.insert(rooms[building][room], light)
		end
	end
end

return Home
