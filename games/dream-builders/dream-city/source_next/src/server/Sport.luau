--!strict
-- DREAM CITY: lap times on Bay Karts and on the Speedway, the football match in Dream Bay Stadium, and the paint box of Dream Drive.
local CollectionService = game:GetService("CollectionService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local city = ReplicatedStorage:WaitForChild("DreamCity")
local Clock = require(city.Clock)
local Kit = require(script.Parent.Kit)

local uses = Kit.uses
local Sport = {}

-- Lap times -----------------------------------------------------------------------------------------------------
-- Four gates lie across every track. Only somebody who passes them in the right order gets a lap time. The gates, the karts
-- and the boards of one track carry its name in the attribute Track. Without it they belong to Bay Karts.
type Lap = { player: Player, next: number, began: number?, last: Vector3?, at: number, best: number?, laps: number }
type Track = { gates: { BasePart }, records: { { name: string, id: number, time: number } }, boards: { BasePart } }
type Kart = { chassis: BasePart, seat: VehicleSeat, track: Track, lap: Lap? }
local karts: { Kart } = {}
local tracks: { [string]: Track } = {}

local function trackOf(part: BasePart): Track
	local name = part:GetAttribute("Track") or "Bay Karts"
	local track = tracks[name]
	if not track then
		track = { gates = {}, records = {}, boards = {} }
		tracks[name] = track
	end
	return track
end

local function writeRecords(track: Track)
	for _, board in track.boards do
		for i = 1, 5 do
			local one = track.records[i]
			board:SetAttribute("Name" .. i, if one then one.name else nil)
			board:SetAttribute("Time" .. i, if one then one.time else nil)
		end
	end
end

local function finished(kart: Kart, lap: Lap, time: number)
	local player, records = lap.player, kart.track.records
	lap.laps += 1
	local better = lap.best == nil or time < (lap.best :: number)
	if better then
		lap.best = time
	end
	kart.chassis:SetAttribute("LapLast", time)
	kart.chassis:SetAttribute("LapBest", lap.best)
	-- every player stands in the list once, with the fastest lap
	local known = false
	for _, one in records do
		if one.id == player.UserId then
			known = true
			one.time = math.min(one.time, time)
		end
	end
	if not known then
		table.insert(records, { name = player.DisplayName, id = player.UserId, time = time })
	end
	table.sort(records, function(a, b)
		return a.time < b.time
	end)
	while #records > 20 do
		table.remove(records)
	end
	writeRecords(kart.track)
	Kit.fx("ding", kart.chassis, if better then 12 else 5, 80)
	if records[1].id == player.UserId and records[1].time == time then
		Kit.toast(player, string.format("%.1f seconds. The fastest lap of the day!", time))
		Kit.fx("sparkle", kart.chassis, "confetti", 120)
	else
		Kit.toast(player, string.format(if better and lap.laps > 1 then "%.1f seconds. Your best lap!" else "Lap time: %.1f seconds.", time))
	end
end

local function watchKart(kart: Kart, now: number)
	local humanoid = kart.seat.Occupant
	local character = if humanoid then humanoid.Parent else nil
	local player = if character and character:IsA("Model") then Players:GetPlayerFromCharacter(character) else nil
	local lap = kart.lap
	if not player then
		if lap then
			kart.lap = nil
			for _, name in { "LapFrom", "LapLast", "LapBest" } do
				kart.chassis:SetAttribute(name, nil)
			end
		end
		return
	end
	if not lap or lap.player ~= player then
		lap = { player = player, next = 1, began = nil, last = nil, at = now, best = nil, laps = 0 }
		kart.lap = lap
	end
	local me = lap :: Lap
	local place, last, before = kart.chassis.Position, me.last, me.at
	me.last, me.at = place, now
	-- nobody drives 30 studs in a tenth of a second; that is a kart that was put back
	if not last or (place - last).Magnitude > 60 then
		return
	end
	local gates = kart.track.gates
	local gate = gates[me.next]
	if not gate then
		return
	end
	local a, b = gate.CFrame:PointToObjectSpace(last), gate.CFrame:PointToObjectSpace(place)
	if a.Z * b.Z > 0 or a.Z == b.Z or math.abs(b.X) > gate.Size.X / 2 or math.abs(b.Y) > 8 then
		return
	end
	-- the exact moment, somewhere between the two looks
	local moment = before + (now - before) * (a.Z / (a.Z - b.Z))
	if me.next == 1 then
		local began = me.began
		if began and moment - began > 5 then
			finished(kart, me, moment - began)
		elseif not began then
			Kit.toast(me.player, "Go! Drive one round as fast as you can.")
			Kit.fx("bell", kart.chassis, nil, 60)
		end
		me.began = moment
		kart.chassis:SetAttribute("LapFrom", moment)
	end
	me.next = me.next % #gates + 1
end

-- The football match ---------------------------------------------------------------------------------------------------
-- Every goal in the stadium counts for the team that plays towards it. Five goals win.
local WIN = 5
local function startMatch(screen: BasePart)
	local building = Kit.building(screen)
	local goals = {}
	for _, goal in CollectionService:GetTagged("DreamUse") do
		if goal:IsA("BasePart") and goal:GetAttribute("Use") == "goal" and building and goal:IsDescendantOf(building) then
			table.insert(goals, goal)
		end
	end
	table.sort(goals, function(a, b)
		return a.Position.X < b.Position.X
	end)
	screen:SetAttribute("Left", 0)
	screen:SetAttribute("Right", 0)
	local over = false
	for i, goal in goals do
		goal:GetAttributeChangedSignal("Scored"):Connect(function()
			if over then
				return
			end
			-- the ball is in the left goal, so the right team has scored
			local side = if i == 1 then "Right" else "Left"
			local points = (screen:GetAttribute(side) or 0) + 1
			screen:SetAttribute(side, points)
			screen:SetAttribute("Scorer", goal:GetAttribute("Scorer"))
			screen:SetAttribute("GoalAt", Clock.now())
			if points >= WIN then
				over = true
				screen:SetAttribute("Winner", side)
				Kit.fx("sparkle", goal, "confetti", 260)
				task.delay(9, function()
					screen:SetAttribute("Left", 0)
					screen:SetAttribute("Right", 0)
					screen:SetAttribute("Winner", nil)
					screen:SetAttribute("Scorer", nil)
					over = false
				end)
			end
		end)
	end
end

-- The paint box ------------------------------------------------------------------------------------------------------------
local COLOURS: { { string } } = {
	{ "Cherry red", "#b93432" },
	{ "Ocean blue", "#2f62a8" },
	{ "Jungle green", "#4b7f62" },
	{ "Sunny yellow", "#f2bd35" },
	{ "Snow white", "#f1f3f4" },
	{ "Silver", "#b4babf" },
	{ "Night black", "#25272b" },
	{ "Aqua", "#59c3cf" },
	{ "Coral", "#f0806a" },
	{ "Purple", "#8465b5" },
	{ "Orange", "#ee8a3c" },
	{ "Candy pink", "#f3b9c9" },
}
local function carOn(spot: BasePart): Model?
	local best: Model?, distance = nil, 13
	for _, chassis in CollectionService:GetTagged("DreamCar") do
		if chassis:IsA("BasePart") and chassis.Parent and chassis.Parent:IsA("Model") then
			local d = ((chassis.Position - spot.Position) * Vector3.new(1, 0, 1)).Magnitude
			if d < distance and math.abs(chassis.Position.Y - spot.Position.Y) < 8 then
				best, distance = chassis.Parent, d
			end
		end
	end
	return best
end

uses.paintcar = {
	action = "Choose a colour",
	object = "Paint box",
	distance = 11,
	wait = 1,
	run = function(player, panel)
		local spot = Kit.nearest(panel, "PaintSpot")
		if not spot or not carOn(spot) then
			Kit.toast(player, "Drive a car into the paint box first and stop on the line.")
			return
		end
		local options = {}
		for i, one in COLOURS do
			options[i] = one[1]
		end
		Kit.ask(player, "choose", { title = "Which colour?", options = options }, #options, panel, function(choice)
			local car = carOn(spot)
			local body = if car then car:FindFirstChild("BodyLow", true) else nil
			if not car or not body or not body:IsA("BasePart") or not Kit.ready(player, "paint car", 2) then
				Kit.toast(player, "The car is gone. Drive it into the paint box again.")
				return
			end
			local colour, old = Color3.fromHex(COLOURS[choice][2]), body.Color
			for _, nozzle in Kit.all(panel.Parent, "PaintNozzle") do
				if math.random(3) == 1 then
					Kit.fx("spray", nozzle, COLOURS[choice][2], 90)
				end
			end
			task.wait(0.9)
			-- everything that has the colour of the body gets the new one
			for _, part in car:GetDescendants() do
				if part:IsA("BasePart") and part.Color == old then
					part.Color = colour
				end
			end
			Kit.fx("sparkle", spot, "sparkle", 90)
			Kit.toast(player, COLOURS[choice][1] .. ". Fresh as new!")
		end)
	end,
}

function Sport.start()
	for _, gate in CollectionService:GetTagged("DreamGate") do
		if gate:IsA("BasePart") then
			trackOf(gate).gates[gate:GetAttribute("Gate") or 0] = gate
		end
	end
	for _, chassis in CollectionService:GetTagged("DreamCar") do
		local model = chassis.Parent
		local seat = if model then model:FindFirstChild("DriverSeat", true) else nil
		if chassis:IsA("BasePart") and chassis:GetAttribute("Kart") and seat and seat:IsA("VehicleSeat") then
			table.insert(karts, { chassis = chassis, seat = seat, track = trackOf(chassis), lap = nil })
		end
	end
	for _, screen in CollectionService:GetTagged("DreamScreen") do
		if screen:IsA("BasePart") then
			if screen:GetAttribute("Kind") == "laps" then
				table.insert(trackOf(screen).boards, screen)
			elseif screen:GetAttribute("Kind") == "match" then
				startMatch(screen)
			end
		end
	end
	if #karts > 0 then
		task.spawn(function()
			while true do
				task.wait(0.1)
				for _, kart in karts do
					watchKart(kart, Clock.now())
				end
			end
		end)
	end
end

return Sport
