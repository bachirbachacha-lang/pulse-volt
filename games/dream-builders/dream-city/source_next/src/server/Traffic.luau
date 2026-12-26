--!strict
-- DREAM CITY: cars that drive by themselves. The server only thinks: it decides when a car goes, slows down or stops.
-- The cars themselves are drawn by every device (client module Traffic), from the same sums.
local CollectionService = game:GetService("CollectionService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local city = ReplicatedStorage:WaitForChild("DreamCity")
local Clock = require(city.Clock)
local Config = require(city.Config)
local Roads = require(city.Roads)

local Traffic = {}

type Auto = { route: Roads.Route, motion: Roads.Motion, long: number, state: Instance, waited: number, passing: BasePart? }
type Thing = { x: number, z: number, what: BasePart, wide: number, empty: boolean }

-- how many cars on every route, and which kinds
local HOW_MANY: { [string]: number } = { Tower = 2, ["Old Town"] = 3, ["Palm Lane"] = 2, ["Sky Needle"] = 2, Mall = 3, Stadium = 2, ["Big Loop"] = 8 }
local KINDS = { "Saloon", "Taxi", "Small", "Family", "Van", "Saloon", "Pickup", "Small", "Taxi", "Family" }
local LONG: { [string]: number } = { Saloon = 17, Taxi = 17, Small = 13.8, Family = 16.8, Van = 20, Pickup = 18.6 }
local COLOURS = { "f2f2f0", "20242b", "8f969e", "a3262c", "2b4a7d", "c9ccd0", "5f6b58", "d9cdb6", "b9612f", "f2f2f0", "3d4a55" }

local STEP = 0.1
local FAST, TURN = 25, 10 -- studs a second on a straight street, and around a corner
local GO, BRAKE, HARD = 8, 13, 60
local SEE = 46 -- how far a driver looks
local SIDE = 5 -- a person this close to the middle of the lane is in the way
local GAP = 4.5 -- room left in front of a car that waits

local autos: { { Auto } } = {}
Traffic.autos = autos

-- everything that can stand on a street: people, and the cars that players drive or leave behind
local function things(): { Thing }
	local list: { Thing } = {}
	local function person(root: Instance?)
		if root and root:IsA("BasePart") then
			local p = root.Position
			if p.Y > -4 and p.Y < 9 then
				table.insert(list, { x = p.X, z = p.Z, what = root, wide = SIDE, empty = false })
			end
		end
	end
	for _, player in Players:GetPlayers() do
		local character = player.Character
		person(if character then character:FindFirstChild("HumanoidRootPart") else nil)
	end
	for _, root in CollectionService:GetTagged("DreamWalker") do
		person(root)
	end
	for _, chassis in CollectionService:GetTagged("DreamCar") do
		if chassis:IsA("BasePart") and chassis.Position.Y < 8 and chassis:IsDescendantOf(workspace) then
			local seat = if chassis.Parent then chassis.Parent:FindFirstChild("DriverSeat") else nil
			local empty = not (seat and seat:IsA("VehicleSeat") and seat.Occupant)
			local half = chassis.Size / 2
			for _, corner in { { 1, 1 }, { 1, 0 }, { 1, -1 }, { 0, 1 }, { 0, -1 }, { -1, 1 }, { -1, 0 }, { -1, -1 } } do
				local p = chassis.CFrame:PointToWorldSpace(Vector3.new(half.X * corner[1], 0, half.Z * corner[2]))
				table.insert(list, { x = p.X, z = p.Z, what = chassis, wide = 3.9, empty = empty })
			end
		end
	end
	return list
end

-- how far it is from the front of a car to the first thing in its way
local function ahead(auto: Auto, s: number, list: { Thing }): (number, Thing?)
	local route = auto.route
	local fx, fz = Roads.at(route, s + auto.long / 2)
	local near: { Thing } = {}
	for _, thing in list do
		if math.abs(thing.x - fx) < SEE and math.abs(thing.z - fz) < SEE and thing.what ~= auto.passing then
			table.insert(near, thing)
		end
	end
	if #near == 0 then
		return math.huge, nil
	end
	for d = 0, SEE, 2 do
		local x, z = Roads.at(route, s + auto.long / 2 + d)
		for _, thing in near do
			local dx, dz = thing.x - x, thing.z - z
			if dx * dx + dz * dz < thing.wide * thing.wide then
				return d, thing
			end
		end
	end
	return math.huge, nil
end

local function publish(auto: Auto, s: number, v: number, goal: number, a: number, now: number)
	auto.motion = { t = now, s = s % auto.route.length, v = v, a = a, goal = goal }
	auto.state:SetAttribute("Motion", Roads.write(auto.motion))
end

local function think(auto: Auto, before: Auto, now: number, lights: number, list: { Thing })
	local route = auto.route
	local s, v = Roads.motion(auto.motion, now)
	local front = s + auto.long / 2
	-- the first place where the car has to stand still, and the first place where it has to be slow
	local stop, slow = math.huge, math.huge
	for _, line in route.stops do
		local far = (line[1] - front) % route.length
		if far > route.length - 3 then
			far -= route.length -- just over the line
		end
		if far < SEE and far > -1.5 then
			local light = Clock.signal(line[2], lights)
			-- yellow: only somebody who cannot stop any more drives on
			if light == "red" and far > -1 or light == "amber" and (auto.motion.goal == 0 or far > v * v / (2 * BRAKE)) then
				stop = math.min(stop, math.max(0, far - 0.5))
			end
		end
	end
	if before ~= auto then
		local other, speed = Roads.motion(before.motion, now)
		local far = (other - before.long / 2 - front) % route.length
		-- the one in front needs some way to stop too
		stop = math.min(stop, math.max(0, far - GAP) + speed * speed / (2 * BRAKE))
	end
	local far, thing = ahead(auto, s, list)
	if thing then
		stop = math.min(stop, math.max(0, far - GAP))
	end
	-- a car that somebody left on the street does not stop the city for ever
	if thing and thing.empty and v < 0.2 and far < GAP + 3 then
		auto.waited += STEP
		if auto.waited > 14 then
			auto.passing, auto.waited = thing.what, 0
		end
	elseif thing and v < 0.2 and far < GAP + 3 then
		-- somebody stands in the way: wait politely, and beep now and then
		auto.waited += STEP
		if auto.waited > 6 then
			auto.waited = -6
			auto.state:SetAttribute("Beep", now)
		end
	else
		auto.waited = 0
	end
	if auto.passing then
		local chassis = auto.passing
		local x, z = Roads.at(route, s - auto.long)
		if not chassis.Parent or (chassis.Position - Vector3.new(x, chassis.Position.Y, z)).Magnitude < 8 then
			auto.passing = nil
		end
	end
	local piece, into, i = Roads.piece(route, s + 3)
	local limit = FAST
	if piece.radius > 0 then
		limit = TURN
	else
		local turn = route.pieces[i % #route.pieces + 1]
		if turn.radius > 0 then
			slow = piece.long - into
		end
	end

	-- what does that mean for the speed?
	local goal, a = limit, GO
	if v > limit + 0.3 then
		goal, a = limit, BRAKE
	end
	if slow < math.huge and v > TURN and v * v - TURN * TURN >= 2 * BRAKE * math.max(slow, 0.1) * 0.92 then
		goal, a = TURN, math.clamp((v * v - TURN * TURN) / (2 * math.max(slow, 0.3)), BRAKE * 0.8, HARD)
	end
	if stop < math.huge then
		local needed = v * v / (2 * math.max(stop, 0.2))
		local braking = auto.motion.goal == 0
		-- brake in time; and once it is almost there roll out, and stay until there is really room
		if needed >= BRAKE * 0.92 or stop < 1.5 or (braking and (stop < 4 or (v > 0 and needed > BRAKE * 0.5))) then
			goal, a = 0, if stop < 1.5 and v < 0.5 then HARD else math.clamp(needed, 4, HARD)
		end
	end
	local m = auto.motion
	if goal ~= m.goal or (v ~= goal and math.abs(a - m.a) > 0.3 * m.a) then
		publish(auto, s, v, goal, a, now)
	end
end

function Traffic.start()
	if not Config.Traffic then
		return
	end
	local folder = Instance.new("Folder")
	folder.Name = "TrafficNow"
	local n, now = 0, Clock.elapsed()
	for r, route in Roads.routes do
		local count = HOW_MANY[route.name] or 0
		local line: { Auto } = {}
		for i = 1, count do
			n += 1
			local kind = KINDS[(n * 3 + r) % #KINDS + 1]
			local state = Instance.new("Configuration")
			state.Name = "Car" .. n
			state:SetAttribute("Route", r)
			state:SetAttribute("Kind", kind)
			state:SetAttribute("Colour", COLOURS[(n * 5 + r) % #COLOURS + 1])
			local auto: Auto = { route = route, motion = { t = now, s = 0, v = 0, a = GO, goal = FAST }, long = LONG[kind], state = state, waited = 0, passing = nil }
			publish(auto, route.length * (i - 0.6) / count, 0, 0, GO, now)
			state.Parent = folder
			table.insert(line, auto)
		end
		table.insert(autos, line)
	end
	folder.Parent = city
	task.spawn(function()
		while true do
			task.wait(STEP)
			now = Clock.elapsed()
			local lights = Clock.now() -- the traffic lights use this clock
			local list = things()
			for _, line in autos do
				for i, auto in line do
					think(auto, line[i % #line + 1], now, lights, list)
				end
			end
		end
	end)
end

return Traffic
