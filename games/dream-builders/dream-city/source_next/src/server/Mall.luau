--!strict
-- DREAM CITY: Bay Mall. Escalators, bowling, the claw machines, the hair salon and the ice skates.
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local city = ReplicatedStorage:WaitForChild("DreamCity")
local BowlMath = require(city.BowlMath)
local Items = require(script.Parent.Items)
local Kit = require(script.Parent.Kit)
local Looks = require(script.Parent.Looks)

local uses = Kit.uses
local Mall = {}

-- Escalators -------------------------------------------------------------------------------------------------
-- The long sloping part pushes everybody who stands on it. The steps you see are drawn by every device (see Machines).
uses.escalator = {
	start = function(belt)
		-- its front looks down to the lower floor or up, so take the end that is higher
		local way = belt.CFrame.LookVector
		if way.Y < 0 then
			way = -way
		end
		belt.CustomPhysicalProperties = PhysicalProperties.new(1, 2, 0, 100, 1)
		belt.AssemblyLinearVelocity = way * (belt:GetAttribute("Speed") or 7)
	end,
}

-- Bowling ----------------------------------------------------------------------------------------------------
type LanePin = { parts: { BasePart }, homes: { CFrame }, x: number, z: number }
type Lane = { floor: BasePart, ball: BasePart, pins: { LanePin }, spots: { BowlMath.Pin }, screen: BasePart?, player: Player? }
local lanes: { [BasePart]: Lane } = {}
local HIDE = Vector3.new(0, 6, 0) -- up there is the box above the pins

local function laneOf(rack: BasePart): Lane?
	local known = lanes[rack]
	if known then
		return known
	end
	local group = if rack.Parent then rack.Parent.Parent else nil
	local floor = if group then group:FindFirstChild("LaneFloor") else nil
	local ball = if group then group:FindFirstChild("RollingBall") else nil
	local screen = if group then group:FindFirstChild("BowlScreen") else nil
	if not group or not floor or not floor:IsA("BasePart") or not ball or not ball:IsA("BasePart") then
		return nil
	end
	local lane: Lane = { floor = floor, ball = ball, pins = {}, spots = {}, screen = if screen and screen:IsA("BasePart") then screen else nil, player = nil }
	local heads = Kit.all(group, "PinHead")
	for _, body in Kit.all(group, "Pin") do
		for _, head in heads do
			if ((head.Position - body.Position) * Vector3.new(1, 0, 1)).Magnitude < 0.1 then
				local at = floor.CFrame:PointToObjectSpace(body.Position)
				table.insert(lane.pins, { parts = { body, head }, homes = { body.CFrame, head.CFrame }, x = at.X, z = -at.Z })
				table.insert(lane.spots, { x = at.X, z = -at.Z })
				break
			end
		end
	end
	lanes[rack] = lane
	return lane
end

-- up into the box, or down onto the lane
local function putPins(lane: Lane, down: boolean, only: { [number]: boolean }?)
	for i, pin in lane.pins do
		if not only or only[i] then
			for k, part in pin.parts do
				Kit.move(part, if down then pin.homes[k] else pin.homes[k] + HIDE, 0.6)
			end
		end
	end
end

-- the pin tips over around its foot and slides a little further
local function dropPin(lane: Lane, hit: BowlMath.Hit)
	local pin = lane.pins[hit.pin]
	local foot = pin.homes[1].Position - Vector3.new(0, pin.parts[1].Size.X / 2, 0)
	local way = lane.floor.CFrame:VectorToWorldSpace(Vector3.new(hit.x, 0, -hit.z))
	local axis = Vector3.yAxis:Cross(way)
	local turn = CFrame.new(foot + way * 0.5) * CFrame.fromAxisAngle(if axis.Magnitude > 0.01 then axis.Unit else Vector3.xAxis, math.rad(86)) * CFrame.new(-foot)
	for k, part in pin.parts do
		Kit.move(part, turn * pin.homes[k] + Vector3.new(0, 0.3, 0), 0.32)
	end
end

local function writeScore(lane: Lane, name: string?, throws: { number })
	local screen = lane.screen
	if screen then
		screen:SetAttribute("Player", name)
		screen:SetAttribute("Throws", table.concat(throws, ","))
	end
end

-- rolls the ball and waits until it is over. Returns how many pins fell.
local function rollBall(lane: Lane, choice: number, standing: { [number]: boolean }): number
	local floor, ball = lane.floor, lane.ball
	local half, long = floor.Size.X / 2 - 0.5, floor.Size.Z
	local u = (choice - 1) / (BowlMath.AIM - 1) * 2 - 1
	local x = u * half + (math.random() - 0.5) * 0.16
	local high = floor.Size.Y / 2 + ball.Size.Y / 2
	local function at(side: number, along: number, lower: number?): CFrame
		return floor.CFrame * CFrame.new(side, high - (lower or 0), long / 2 - along)
	end
	local start = math.clamp(x * 0.3, -1.2, 1.2)
	ball.CFrame = at(start, 1.5)
	ball.Transparency = 0
	Kit.fx("thud", ball, nil, 90)
	task.wait(0.1)
	-- too far to the side: the ball ends up in the gutter
	if math.abs(u) > 0.9 then
		local side = math.sign(u) * (floor.Size.X / 2 + 0.4)
		Kit.move(ball, at(side, long * 0.45, 0.1), 0.6, nil, true)
		task.wait(0.6)
		Kit.move(ball, at(side, long + 1, 0.1), 0.9, nil, true)
		task.wait(1)
		ball.Transparency = 1
		return 0
	end
	local first = math.huge
	for _, spot in lane.spots do
		first = math.min(first, spot.z)
	end
	-- z of the pins is measured from the middle of the lane
	local toPins = long / 2 + first - 1.5
	local seconds = toPins / 34
	Kit.move(ball, at(x, toPins), seconds, nil, true)
	task.wait(seconds)
	local hits = BowlMath.roll(lane.spots, standing, x, math.random)
	Kit.move(ball, at(x, long + 1), 0.22, nil, true)
	table.sort(hits, function(a, b)
		return a.after < b.after
	end)
	if #hits > 0 then
		Kit.fx("drums", lane.pins[hits[1].pin].parts[1], nil, 110)
	end
	local gone = 0
	for _, hit in hits do
		if hit.after > gone then
			task.wait(hit.after - gone)
			gone = hit.after
		end
		standing[hit.pin] = false
		dropPin(lane, hit)
	end
	task.wait(0.9)
	ball.Transparency = 1
	return #hits
end

local function bowl(player: Player, rack: BasePart, lane: Lane)
	lane.player = player
	local throws: { number } = {}
	local standing: { [number]: boolean } = {}
	writeScore(lane, player.DisplayName, throws)
	while true do
		local turn, fresh = BowlMath.next(throws)
		if not turn then
			break
		end
		if fresh then
			for i in lane.pins do
				standing[i] = true
			end
			putPins(lane, true)
			task.wait(0.6)
		end
		-- ask for the direction
		local choice: number?
		Kit.ask(player, "bowl", { title = "Turn " .. turn .. " of " .. BowlMath.TURNS, lane = lane.floor }, BowlMath.AIM, rack, function(answer)
			choice = answer
		end)
		local till = os.clock() + 42
		while not choice and os.clock() < till and Kit.near(player, rack.Position, 10) do
			task.wait(0.1)
		end
		if not choice then
			break
		end
		local fallen = rollBall(lane, choice, standing)
		local before = 0
		if not fresh then
			before = throws[#throws]
		end
		table.insert(throws, fallen)
		writeScore(lane, player.DisplayName, throws)
		if player.Parent then
			if fallen == 10 then
				Kit.toast(player, "STRIKE! All ten!")
				Kit.fx("sparkle", rack, "confetti", 90)
			elseif not fresh and before + fallen == 10 then
				Kit.toast(player, "Spare! Well done.")
				Kit.fx("sparkle", rack, "sparkle", 90)
			elseif fallen == 0 then
				Kit.toast(player, if math.random(2) == 1 then "Oh no, no pins this time." else "The pins are laughing. Try again!")
			else
				Kit.toast(player, fallen .. (if fallen == 1 then " pin!" else " pins!"))
			end
		end
		-- the fallen pins go up
		local lying: { [number]: boolean } = {}
		for i in lane.pins do
			lying[i] = not standing[i]
		end
		putPins(lane, false, lying)
		task.wait(0.5)
	end
	if BowlMath.next(throws) == nil and player.Parent then
		local _, total = BowlMath.score(throws)
		Kit.toast(player, "Your score: " .. total .. (if total >= 100 then ". You are a star!" elseif total >= 60 then ". Very good!" else ". Nice game!"))
	end
	putPins(lane, true)
	lane.player = nil
end

uses.bowl = {
	action = "Play",
	object = "Bowling",
	distance = 8,
	wait = 1,
	start = function(rack)
		local lane = laneOf(rack)
		if lane then
			lane.ball.CanQuery = false
		end
	end,
	run = function(player, rack)
		local lane = laneOf(rack)
		if not lane then
			return
		end
		if lane.player then
			if lane.player ~= player then
				Kit.toast(player, "Somebody is playing on this lane. Take the next one.")
			end
			return
		end
		-- a mistake in one game must not close the lane for ever
		local ok, problem: any = pcall(bowl, player, rack, lane)
		if not ok then
			lane.player = nil
			warn("Dream City: bowling stopped. " .. tostring(problem))
		end
	end,
}

-- Claw machines ------------------------------------------------------------------------------------------------
-- Free to play, and not a matter of luck: when the claw is right above a toy you always get it.
type Claw = { claw: BasePart, rod: BasePart, glass: BasePart, x: number, z: number, player: Player?, busy: boolean, last: number, clawHome: CFrame, rodHome: CFrame, rodSize: Vector3 }
local claws: { [BasePart]: Claw } = {}
local STEP, GRAB = 0.3, 0.42
local PRIZES = { "Teddy bear", "Toy car", "Toy star", "Balloon", "Wooden toy", "Toy plane", "Bracelet" }

local function placeClaw(one: Claw, down: number, seconds: number)
	-- the claw hangs on its rod; x and z are measured from the middle of the glass box
	local side = one.glass.CFrame:VectorToWorldSpace(Vector3.new(one.x, 0, one.z))
	Kit.move(one.claw, one.clawHome + side - Vector3.new(0, down, 0), seconds)
	Kit.move(one.rod, one.rodHome + side - Vector3.new(0, down / 2, 0), seconds, one.rodSize + Vector3.new(down, 0, 0))
end

local function grab(player: Player, one: Claw, button: BasePart)
	one.busy = true
	local toy: BasePart?, distance = nil, math.huge
	for _, ball in Kit.all(button.Parent, "Toy") do
		if ball.Transparency < 1 then
			local at = one.glass.CFrame:PointToObjectSpace(ball.Position)
			local d = math.sqrt((at.X - one.x) ^ 2 + (at.Z - one.z) ^ 2)
			if d < distance then
				toy, distance = ball, d
			end
		end
	end
	local deep = 1.55
	placeClaw(one, deep, 0.9)
	Kit.fx("roller", one.claw, nil, 40)
	task.wait(1)
	local won = toy ~= nil and distance <= GRAB
	if toy and won then
		local home = toy.CFrame
		Kit.move(toy, home + Vector3.new(0, deep, 0), 0.9)
		placeClaw(one, 0, 0.9)
		task.wait(1)
		-- to the hatch at the front, and down
		one.x, one.z = -0.65, -1.2
		placeClaw(one, 0, 0.8)
		local hatch = one.glass.CFrame * Vector3.new(-0.65, 0, -1.2)
		Kit.move(toy, CFrame.new(hatch.X, home.Y + deep, hatch.Z), 0.8)
		task.wait(0.9)
		Kit.move(toy, CFrame.new(hatch.X, home.Y - 1.6, hatch.Z), 0.35)
		task.wait(0.4)
		toy.Transparency = 1
		Kit.fx("sparkle", button, "confetti", 60)
		Kit.fx("ding", button, 12, 60)
		if player.Parent then
			local prize = PRIZES[math.random(#PRIZES)]
			Kit.toast(player, "You got it! A prize for you: " .. prize .. ".")
			Items.give(player, prize)
		end
		-- a new toy after a while
		local old = toy
		task.delay(12, function()
			old.CFrame = home
			old.Transparency = 0
		end)
	else
		placeClaw(one, 0, 0.9)
		task.wait(1)
		if player.Parent then
			Kit.toast(player, if distance < 0.75 then "So close! Move it a tiny bit more to the middle of the toy." else "Nothing there. Stop right above a toy.")
		end
	end
	one.busy = false
end

uses.claw = {
	action = "Play",
	object = "Claw machine",
	distance = 7,
	wait = 0.5,
	start = function(button)
		local claw, rod, glass = Kit.nearest(button, "Claw"), Kit.nearest(button, "ClawRod"), Kit.nearest(button, "ClawGlass")
		if claw and rod and glass then
			claws[button] = { claw = claw, rod = rod, glass = glass, x = 0, z = 0, player = nil, busy = false, last = 0, clawHome = claw.CFrame, rodHome = rod.CFrame, rodSize = rod.Size }
		end
	end,
	run = function(player, button)
		local one = claws[button]
		if not one then
			return
		end
		local other = one.player
		if one.busy or other and other ~= player and os.clock() - one.last < 20 and Kit.near(other, button.Position, 6) then
			Kit.toast(player, "Somebody is playing. Try the machine next to it.")
			return
		end
		one.player, one.last = player, os.clock()
		Kit.ask(player, "claw", {}, 5, button, function(choice)
			if one.player ~= player or one.busy then
				return
			end
			one.last = os.clock()
			if choice == 5 then
				grab(player, one, button)
				return
			end
			-- left and right as you see them from the front
			local wide, deep = one.glass.Size.X / 2 - 0.45, one.glass.Size.Z / 2 - 0.45
			one.x = math.clamp(one.x + (if choice == 1 then STEP elseif choice == 2 then -STEP else 0), -wide, wide)
			one.z = math.clamp(one.z + (if choice == 3 then STEP elseif choice == 4 then -STEP else 0), -deep, deep)
			placeClaw(one, 0, 0.18)
			Kit.fx("click", button, nil, 30)
		end, true)
	end,
}

-- The hair salon ---------------------------------------------------------------------------------------------------
local HAIR: { { string } } = {
	{ "Midnight black", "#1c1a1e" },
	{ "Chocolate brown", "#5a3a26" },
	{ "Golden blond", "#e2b762" },
	{ "Copper red", "#b2502c" },
	{ "Candy pink", "#f47fb0" },
	{ "Ocean blue", "#3f8fe0" },
	{ "Mint green", "#5ecfa0" },
	{ "Dream purple", "#8f62d6" },
	{ "Snow white", "#f1efec" },
}
local STYLES = { "short", "long", "bun", "curly" }
-- The lucky wheel ------------------------------------------------------------------------------------------------
-- Free, no money: every spin gives a toy or something sweet. The server picks the field, the devices turn the wheel.
-- The same order as the fields on the wheel (see wonder.py).
local FIELDS = { "Teddy bear", "Candy", "Toy star", "Cap", "Basketball", "Cupcake", "Balloon", "Toy car", "Comic", "Donut", "Scarf", "?" }
local SURPRISE = { "Rose", "Wooden toy", "Party cake", "Bracelet", "Cloud cake" }
local SPIN, AGAIN = 4.6, 30 -- how long a spin takes, and how long the same player waits for the next one
local turning: { [BasePart]: boolean } = {}

uses.prizewheel = {
	action = "Spin (free)",
	object = "Lucky wheel",
	distance = 11,
	wait = 0.5,
	run = function(player, spot)
		if turning[spot] then
			Kit.toast(player, "The wheel is still turning.")
			return
		end
		if not Kit.ready(player, "prize wheel", AGAIN) then
			Kit.toast(player, "Let somebody else spin. You can go again in half a minute.")
			return
		end
		turning[spot] = true
		local field = math.random(#FIELDS)
		Kit.fx("prizewheel", spot, { field = field, seconds = SPIN }, 120)
		task.wait(SPIN + 0.2)
		turning[spot] = nil
		local prize = FIELDS[field]
		if prize == "?" then
			prize = SURPRISE[math.random(#SURPRISE)]
		end
		if player.Parent and Items.give(player, prize) then
			Kit.toast(player, "The wheel says: " .. prize .. "!")
		end
	end,
}

-- how the hair looked before, so it can be put back
type Before = { mesh: SpecialMesh?, texture: string, vertex: Vector3, part: BasePart, colour: Color3, look: SurfaceAppearance?, paint: string? }
local before: { [Player]: { Before } } = {}

local function hairParts(character: Model): { BasePart }
	local found = {}
	for _, thing in character:GetChildren() do
		if thing:IsA("Accessory") and thing.AccessoryType == Enum.AccessoryType.Hair then
			local handle = thing:FindFirstChild("Handle")
			if handle and handle:IsA("BasePart") then
				table.insert(found, handle)
			end
		end
	end
	return found
end

local function colourHair(player: Player, character: Model, colour: string): boolean
	local parts = hairParts(character)
	local kept = before[player]
	if not kept then
		kept = {}
		before[player] = kept
	end
	for _, part in parts do
		local mesh, look = part:FindFirstChildOfClass("SpecialMesh"), part:FindFirstChildOfClass("SurfaceAppearance")
		local known = false
		for _, one in kept do
			known = known or one.part == part
		end
		if not known then
			table.insert(kept, { mesh = mesh, texture = if mesh then mesh.TextureId else "", vertex = if mesh then mesh.VertexColor else Vector3.one, part = part, colour = part.Color, look = look, paint = if part:IsA("MeshPart") then part.TextureID else nil })
		end
		local c = Color3.fromHex(colour)
		if mesh then
			mesh.TextureId = ""
			mesh.VertexColor = Vector3.one
		elseif part:IsA("MeshPart") then
			part.TextureID = ""
		end
		if look then
			look.Parent = nil
		end
		part.Color = c
	end
	return #parts > 0
end

local function ownHair(player: Player, character: Model)
	local kept: { Before } = before[player] or ({} :: { Before })
	for _, one in kept do
		if one.part.Parent then
			one.part.Color = one.colour
			if one.mesh then
				one.mesh.TextureId, one.mesh.VertexColor = one.texture, one.vertex
			elseif one.paint and one.part:IsA("MeshPart") then
				one.part.TextureID = one.paint
			end
			if one.look then
				one.look.Parent = one.part
			end
		end
	end
	before[player] = nil
	for _, style in STYLES do
		local folder = character:FindFirstChild("DreamHat_" .. style)
		if folder then
			folder:Destroy()
		end
	end
	character:SetAttribute("HairStyle", nil)
end

uses.hair = {
	action = "New hair colour",
	object = "Hair and Glow",
	distance = 7,
	wait = 1,
	run = function(player, menu)
		local options = {}
		for i, one in HAIR do
			options[i] = one[1]
		end
		table.insert(options, "My own hair")
		Kit.ask(player, "choose", { title = "Which colour today?", options = options }, #options, menu, function(choice)
			local character = player.Character
			if not character then
				return
			end
			Kit.fx("hiss", menu, nil, 50)
			local pick = HAIR[choice]
			if not pick then
				ownHair(player, character)
				Kit.toast(player, "Your own hair is back. It is lovely too.")
				return
			end
			if not colourHair(player, character, pick[2]) then
				-- no hair to colour: a new hair style, another one every time
				local last = character:GetAttribute("HairStyle") or math.random(#STYLES)
				local nextStyle = last % #STYLES + 1
				for _, style in STYLES do
					local folder = character:FindFirstChild("DreamHat_" .. style)
					if folder then
						folder:Destroy()
					end
				end
				character:SetAttribute("HairStyle", nextStyle)
				Looks.add(character, STYLES[nextStyle], pick[2])
			end
			local root = Kit.root(player)
			if root then
				Kit.fx("sparkle", root, "sparkle", 60)
			end
			Kit.toast(player, pick[1] .. ". You look amazing!")
		end)
	end,
}

-- Ice skates ----------------------------------------------------------------------------------------------------------
-- The skates only count on the ice: there your own device lets you glide (see Play).
local rinks: { Vector3 } = {}
local function atRink(place: Vector3): boolean
	for _, rink in rinks do
		if (place - rink).Magnitude < 85 then
			return true
		end
	end
	return false
end
local function setSkates(player: Player, on: boolean)
	player:SetAttribute("Skates", if on then true else nil)
	local character = player.Character
	if character then
		Looks.skates(character, on)
	end
end
uses.skate = {
	action = "Put on or take off",
	object = "Ice skates",
	distance = 9,
	wait = 1,
	start = function(button)
		table.insert(rinks, button.Position)
	end,
	run = function(player, button)
		local on = player:GetAttribute("Skates") ~= true
		setSkates(player, on)
		Kit.fx("rustle", button, nil, 40)
		Kit.toast(player, if on then "Skates on! Now step onto the ice." else "Skates off. Come back soon!")
	end,
}

function Mall.start()
	-- skates stay at the rink
	task.spawn(function()
		while true do
			task.wait(1)
			for _, player in Players:GetPlayers() do
				local root = Kit.root(player)
				if player:GetAttribute("Skates") and root and not atRink(root.Position) then
					setSkates(player, false)
					Kit.toast(player, "You gave the skates back.")
				end
			end
		end
	end)
	local function watch(player: Player)
		player.CharacterAdded:Connect(function()
			before[player] = nil
			player:SetAttribute("Skates", nil)
		end)
	end
	Players.PlayerAdded:Connect(watch)
	for _, player in Players:GetPlayers() do
		watch(player)
	end
	Players.PlayerRemoving:Connect(function(player)
		before[player] = nil
	end)
end

return Mall
