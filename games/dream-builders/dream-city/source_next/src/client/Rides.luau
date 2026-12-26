--!strict
-- DREAM CITY: everything that swings, turns and rolls. Every device works out the same place from the same clock,
-- so the big wheel turns smoothly and nothing has to be sent over the internet.
local CollectionService = game:GetService("CollectionService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local city = ReplicatedStorage:WaitForChild("DreamCity")
local Clock = require(city.Clock)
local RideMath = require(city.RideMath)

local Rides = {}

-- the parts of one moving thing and where they belong when it stands still
export type Piece = { parts: { BasePart }, homes: { CFrame }, seats: { BasePart }, seatHomes: { CFrame } }
-- reach: from how far away it moves. close: how near it must be to move on every single picture. where: only for rides that travel.
export type Ride = { part: BasePart, reach: number, move: (t: number) -> (), still: (() -> boolean)?, close: number?, where: ((t: number) -> Vector3)? }
local rides: { [BasePart]: Ride } = {}

-- a ride remembers where its parts belong, even when the ride has already moved them
local homes: { [BasePart]: CFrame } = {}
local function homeOf(part: BasePart): CFrame
	local home = homes[part]
	if not home then
		home = part.CFrame
		homes[part] = home
	end
	return home
end

local function piece(group: Instance, names: { string }?): Piece
	local found: Piece = { parts = {}, homes = {}, seats = {}, seatHomes = {} }
	for _, part in group:GetDescendants() do
		if part:IsA("BasePart") and (not names or table.find(names, part.Name)) then
			if part:IsA("Seat") then
				table.insert(found.seats, part)
				table.insert(found.seatHomes, homeOf(part))
			else
				table.insert(found.parts, part)
				table.insert(found.homes, homeOf(part))
			end
		end
	end
	return found
end

-- moves a whole piece: around says how the world is turned and pushed
local function carry(one: Piece, around: CFrame)
	local places = table.create(#one.parts)
	for i, home in one.homes do
		places[i] = around * home
	end
	workspace:BulkMoveTo(one.parts, places, Enum.BulkMoveMode.FireCFrameChanged)
	-- a seat is moved on its own, because it takes its passenger along
	for i, seat in one.seats do
		seat.CFrame = around * one.seatHomes[i]
	end
end

local function about(centre: CFrame, turn: CFrame): CFrame
	return centre * turn * centre:Inverse()
end

-- one maker for every kind of use. Other modules add their own (see Trips, Animals and Machines).
local makers: { [string]: (part: BasePart, group: Instance) -> Ride? } = {}
Rides.makers = makers
Rides.homeOf, Rides.piece, Rides.carry, Rides.about = homeOf, piece, carry, about

-- am I sitting on something in this group?
function Rides.mine(group: Instance): boolean
	local character = Players.LocalPlayer.Character
	local humanoid = if character then character:FindFirstChildOfClass("Humanoid") else nil
	local seat = if humanoid then humanoid.SeatPart else nil
	return seat ~= nil and seat:IsDescendantOf(group)
end

function makers.wheel(part, group)
	local centre = part.CFrame
	local period = part:GetAttribute("Period")
	local rim = group:FindFirstChild("Rim")
	local cabins: { { piece: Piece, hub: Vector3 } } = {}
	for _, cabin in group:GetChildren() do
		local hanger = cabin:FindFirstChild("Hanger")
		if hanger and hanger:IsA("BasePart") then
			table.insert(cabins, { piece = piece(cabin), hub = homeOf(hanger).Position + Vector3.new(0, 0.2, 0) })
		end
	end
	local frame = if rim then piece(rim) else nil
	return {
		part = part,
		reach = 520,
		move = function(t)
			local around = about(centre, CFrame.Angles(0, 0, RideMath.turn(t, period)))
			if frame then
				carry(frame, around)
			end
			-- a cabin goes round with the wheel but always hangs straight down
			for _, cabin in cabins do
				carry(cabin.piece, CFrame.new(around * cabin.hub - cabin.hub))
			end
		end,
	}
end

function makers.carousel(part, group)
	local centre = part.CFrame
	local period = part:GetAttribute("Period")
	local turning = group:FindFirstChild("Turn")
	if not turning then
		return nil
	end
	local floor: Piece = { parts = {}, homes = {}, seats = {}, seatHomes = {} }
	local horses: { Piece } = {}
	for _, thing in turning:GetChildren() do
		if thing:IsA("BasePart") then
			table.insert(floor.parts, thing)
			table.insert(floor.homes, homeOf(thing))
		else
			table.insert(horses, piece(thing))
		end
	end
	return {
		part = part,
		reach = 420,
		move = function(t)
			local around = about(centre, CFrame.Angles(0, RideMath.turn(t, period), 0))
			carry(floor, around)
			for i, horse in horses do
				carry(horse, CFrame.new(0, 0.75 * math.sin(t * 1.7 + i * 1.9), 0) * around)
			end
		end,
	}
end

function makers.train(part, group)
	local centre = part.CFrame
	local rx, rz = part:GetAttribute("RX"), part:GetAttribute("RZ")
	local period = part:GetAttribute("Period")
	local track = RideMath.track(rx, rz)
	local cars: { { piece: Piece, base: CFrame, behind: number } } = {}
	for _, thing in group:GetChildren() do
		if thing.Name == "TrainCar" then
			local base = if thing:IsA("BasePart") then thing else thing:FindFirstChild("TrainCarBase")
			if base and base:IsA("BasePart") then
				local one = piece(thing)
				if thing:IsA("BasePart") then
					one = { parts = { thing }, homes = { homeOf(thing) }, seats = {}, seatHomes = {} }
				end
				table.insert(cars, { piece = one, base = homeOf(base), behind = 0 })
			end
		end
	end
	-- the front car is the one that stands furthest along the track
	table.sort(cars, function(a, b)
		return centre:PointToObjectSpace(a.base.Position).X > centre:PointToObjectSpace(b.base.Position).X
	end)
	for i, car in cars do
		car.behind = (i - 1) * (if period then 6.4 else 0.95)
	end
	return {
		part = part,
		reach = if period then 420 else 60,
		move = function(t)
			local studs = if period then RideMath.train(t, period) * track.length else t * 1.6 % track.length
			for _, car in cars do
				local x, z, dx, dz = RideMath.along(track, studs - car.behind)
				local y = centre:PointToObjectSpace(car.base.Position).Y
				local place = centre * CFrame.lookAt(Vector3.new(x, y, z), Vector3.new(x + dx, y, z + dz))
				carry(car.piece, place * car.base:Inverse())
			end
		end,
	}
end

function makers.swing(part, group)
	local home = homeOf(part)
	local pivot = home * CFrame.new(0, part:GetAttribute("PivotY"), 0)
	local whole = piece(group)
	return {
		part = part,
		reach = 160,
		still = function()
			return not part:GetAttribute("Moving") and Clock.now() - (part:GetAttribute("Since") or 0) > 4
		end,
		move = function(t)
			local angle = RideMath.swing(t, part:GetAttribute("Since") or 0, part:GetAttribute("Moving") == true, 0.62)
			carry(whole, about(pivot, CFrame.Angles(angle, 0, 0)))
		end,
	}
end

function makers.seesaw(part, group)
	local home = homeOf(part)
	local whole = piece(group, { "Plank", "SawSeat", "Handle" })
	return {
		part = part,
		reach = 160,
		still = function()
			return not part:GetAttribute("Moving") and Clock.now() - (part:GetAttribute("Since") or 0) > 4
		end,
		move = function(t)
			local angle = RideMath.swing(t, part:GetAttribute("Since") or 0, part:GetAttribute("Moving") == true, 0.157)
			carry(whole, about(home, CFrame.Angles(angle, 0, 0)))
		end,
	}
end

function makers.spin(part, group)
	local centre = CFrame.new(homeOf(part).Position)
	local whole = piece(group, { "Disc", "SpinSeat", "Bar" })
	return {
		part = part,
		reach = 160,
		still = function()
			return Clock.now() - (part:GetAttribute("Since") or 0) > 30
		end,
		move = function(t)
			local age = math.max(0, t - (part:GetAttribute("Since") or 0))
			local angle = (part:GetAttribute("Angle") or 0) + (part:GetAttribute("Speed") or 0) * 6 * (1 - math.exp(-age / 6))
			carry(whole, about(centre, CFrame.Angles(0, angle, 0)))
		end,
	}
end

function makers.duck(part, group)
	local home = homeOf(part)
	local whole = piece(group)
	local seed = home.Position.X * 0.37 + home.Position.Z * 0.11
	local size = 3 + (home.Position.X % 3)
	return {
		part = part,
		reach = 170,
		move = function(t)
			-- a slow lazy round through the pond, always looking where it swims
			local a = t * 0.16 + seed
			local at = Vector3.new(math.cos(a) * size, 0.07 * math.sin(t * 1.9 + seed), math.sin(a) * size)
			local ahead = Vector3.new(-math.sin(a), 0, math.cos(a))
			local place = CFrame.lookAt(home.Position + at, home.Position + at + ahead)
			carry(whole, place * home:Inverse())
		end,
	}
end

local function add(part: Instance)
	local use = part:GetAttribute("Use")
	if not part:IsA("BasePart") or not makers[use] or rides[part] then
		return
	end
	-- wait a moment, so all parts of the ride have arrived
	task.wait(0.6)
	local group = part.Parent
	if group and part:IsDescendantOf(workspace) then
		local ok, ride = pcall(makers[use], part, group)
		if ok and ride then
			rides[part] = ride
		elseif not ok then
			warn("Dream City: " .. part.Name .. " does not move. " .. tostring(ride))
		end
	end
end
local function remove(part: Instance)
	-- homes are kept: when the ride is loaded again it may still be turned
	rides[part :: BasePart] = nil
end

function Rides.start()
	for _, part in CollectionService:GetTagged("DreamUse") do
		task.spawn(add, part)
	end
	CollectionService:GetInstanceAddedSignal("DreamUse"):Connect(add)
	CollectionService:GetInstanceRemovedSignal("DreamUse"):Connect(remove)
	local frame = 0
	RunService.PreSimulation:Connect(function()
		local camera = workspace.CurrentCamera
		if not camera then
			return
		end
		frame += 1
		local eye, t = camera.CFrame.Position, Clock.now()
		for part, ride in rides do
			local distance = ((if ride.where then ride.where(t) else part.Position) - eye).Magnitude
			-- far away things move less often, and things that stand still are left alone
			if distance < ride.reach and (distance < (ride.close or 170) or frame % 3 == 0) and not (ride.still and ride.still()) then
				ride.move(t)
			end
		end
	end)
end

return Rides
