--!strict
-- DREAM CITY: the long rides. The sky train, the plane, the helicopter, the tour boat, the lazy river and the camels.
-- They move on every player's own device (see the other Trips). The server knows the same sums, so it knows where everything is:
-- it decides who may get on, loads the world around the passengers, and puts them back on the ground where they get off.
local CollectionService = game:GetService("CollectionService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local city = ReplicatedStorage:WaitForChild("DreamCity")
local Clock = require(city.Clock)
local RideMath = require(city.RideMath)
local Kit = require(script.Parent.Kit)

local Trips = {}

local WAIT_REACH = 22 -- how far you may walk while you wait
local LONG = 400 -- rides longer than this take you to places that are not loaded yet

type Car = { seats: { Seat }, along: number }
type Ride = { name: string, group: Instance, centre: CFrame, trip: RideMath.Trip, title: string, spread: number, cars: { Car } }
local rides: { [string]: Ride } = {}

-- how far along the route a car stands when the ride is at its beginning
local function carOf(thing: Instance, centre: CFrame, trip: RideMath.Trip, spread: number): Car?
	local base = thing:FindFirstChild("TripBase")
	if not base or not base:IsA("BasePart") then
		return nil
	end
	local seats: { Seat } = {}
	for _, seat in Kit.all(thing, "TripSeat") do
		if seat:IsA("Seat") then
			table.insert(seats, seat)
		end
	end
	local along = 0
	if spread > 0 then
		along = -(base:GetAttribute("Car") or 0) * spread
	else
		local push = centre:PointToObjectSpace(base.Position) - RideMath.tripAt(trip, 0)
		along = push:Dot(RideMath.tripFlat(trip, 0))
	end
	return { seats = seats, along = along }
end

local function setUp(part: BasePart)
	local group = part.Parent
	local path = part:GetAttribute("Path")
	if not group or type(path) ~= "string" then
		return
	end
	local trip = RideMath.trip(path, part:GetAttribute("Loop"), part:GetAttribute("Back"))
	local ride: Ride = { name = group.Name, group = group, centre = part.CFrame, trip = trip, title = part:GetAttribute("Title") or "", spread = part:GetAttribute("Spread") or 0, cars = {} }
	for _, thing in group:GetChildren() do
		if thing.Name == "TripCar" then
			local car = carOf(thing, ride.centre, trip, ride.spread)
			if car then
				table.insert(ride.cars, car)
			end
		end
	end
	rides[ride.name] = ride
end

Kit.uses.trip = { start = setUp }

function Trips.find(name: any): RideMath.Trip?
	local ride = rides[name]
	return if ride then ride.trip else nil
end

-- where the ride is now. along: for one of its cars.
local function placeOf(ride: Ride, along: number?): Vector3
	return ride.centre:PointToWorldSpace(RideMath.tripAt(ride.trip, RideMath.tripStuds(ride.trip, Clock.now()) + (along or 0)))
end

-- where you stand after the ride: the exit that is closest to where the ride is at that moment
local function exitOf(ride: Ride, place: Vector3): BasePart?
	local best: BasePart?, distance = nil, math.huge
	for _, spot in CollectionService:GetTagged("DreamExit") do
		if spot:IsA("BasePart") and spot:GetAttribute("Trip") == ride.name then
			local d = (spot.Position - place).Magnitude
			if d < distance then
				best, distance = spot, d
			end
		end
	end
	return best
end

-- Riding ---------------------------------------------------------------------------------------------------
local function getOff(player: Player, humanoid: Humanoid, ride: Ride, place: Vector3)
	local character = player.Character
	local exit = exitOf(ride, place)
	if not character or not exit or humanoid.Health <= 0 or humanoid.Parent ~= character then
		return
	end
	local root = Kit.root(player)
	if not root then
		return
	end
	-- a little to the side, so people who get off together do not stand inside each other
	local spot = exit.Position + Vector3.new(math.random() * 2 - 1, 3.2, math.random() * 2 - 1)
	local away = (spot - place) * Vector3.new(1, 0, 1)
	-- stand still until the ground under your feet is really there
	root.Anchored = true
	character:PivotTo(CFrame.lookAt(spot, spot + (if away.Magnitude > 1 then away.Unit else Vector3.new(0, 0, -1))))
	if ride.trip.length > LONG then
		pcall(function()
			player:RequestStreamAroundAsync(spot, 3)
		end)
	end
	root.Anchored = false
	local name = exit:GetAttribute("Name")
	if type(name) == "string" then
		Kit.toast(player, "You got off: " .. name)
	end
end

local function ridePlayer(player: Player, ride: Ride, seat: Seat, along: number): boolean
	if not Kit.sit(player, seat) then
		return false
	end
	local humanoid = Kit.humanoid(player)
	if not humanoid then
		return false
	end
	task.spawn(function()
		local started = os.clock()
		while humanoid.SeatPart ~= seat and os.clock() - started < 1 do
			task.wait()
		end
		-- The seat stays at its first place for the server. This small helper tells Roblox which part of the world to load.
		local focus: Part?
		if ride.trip.length > LONG then
			local part = Instance.new("Part")
			part.Name = "TripFocus"
			part.Size = Vector3.new(1, 1, 1)
			part.Transparency = 1
			part.Anchored, part.CanCollide, part.CanQuery, part.CanTouch = true, false, false, false
			part.CFrame = CFrame.new(placeOf(ride, along))
			part.Parent = workspace
			player.ReplicationFocus = part
			focus = part
		end
		while player.Parent and humanoid.Parent and humanoid.SeatPart == seat do
			if focus then
				focus.CFrame = CFrame.new(placeOf(ride, along))
			end
			task.wait(0.15)
		end
		local place = placeOf(ride, along)
		if player.Parent and player.ReplicationFocus == focus then
			player.ReplicationFocus = nil
		end
		if player.Parent then
			getOff(player, humanoid, ride, place)
		end
		if focus then
			focus:Destroy()
		end
	end)
	return true
end

-- Getting on ---------------------------------------------------------------------------------------------------
local waiting: { [Player]: number } = {}
local lastWait = 0

-- waits until the ride is there. The player sees the seconds count down and only has to stay close.
local function waitFor(player: Player, button: BasePart, title: string, seconds: number, ready: () -> boolean): boolean
	lastWait += 1
	local this = lastWait
	waiting[player] = this
	Kit.show(player, "waiting", { title = title, till = Clock.now() + seconds })
	local came = false
	local till = os.clock() + seconds + 12
	while os.clock() < till do
		if ready() then
			came = true
			break
		end
		if waiting[player] ~= this or not player.Parent or not Kit.near(player, button.Position, WAIT_REACH) then
			break
		end
		task.wait(0.15)
	end
	if waiting[player] == this then
		waiting[player] = nil
		if player.Parent then
			Kit.show(player, "waiting", {})
		end
	end
	return came
end

-- the free seat that is closest to where you stand
local function seatNear(ride: Ride, stop: number, player: Player): (Seat?, number)
	local root = Kit.root(player)
	local at = ride.trip.stops[stop]
	if not root or not at then
		return nil, 0
	end
	local shift = ride.centre:VectorToWorldSpace(RideMath.tripAt(ride.trip, at.at) - RideMath.tripAt(ride.trip, 0))
	local here = root.Position - shift
	local best: Seat?, along, distance = nil, 0, math.huge
	for _, car in ride.cars do
		for _, seat in car.seats do
			local d = (seat.Position - here).Magnitude
			if not seat.Occupant and d < distance then
				best, along, distance = seat, car.along, d
			end
		end
	end
	return best, along
end

-- the ring that floats past the dock right now
local function ringNear(ride: Ride, dock: Vector3): (Seat?, number)
	local best: Seat?, along, distance = nil, 0, 13
	for _, car in ride.cars do
		local seat = car.seats[1]
		if seat and not seat.Occupant then
			local d = (placeOf(ride, car.along) - dock).Magnitude
			if d < distance then
				best, along, distance = seat, car.along, d
			end
		end
	end
	return best, along
end

function Trips.board(player: Player, button: BasePart)
	local ride = rides[button:GetAttribute("Trip")]
	local stop = button:GetAttribute("Stop") or 1
	if not ride or waiting[player] then
		return
	end
	local title = button:GetAttribute("What") or ride.title
	local seat: Seat?, along = nil, 0
	if #ride.trip.stops == 0 then
		local dock = exitOf(ride, button.Position)
		if not dock then
			return
		end
		local function look(): boolean
			seat, along = ringNear(ride, dock.Position)
			return seat ~= nil
		end
		if not look() and not waitFor(player, button, title, ride.trip.period / math.max(1, #ride.cars), look) then
			Kit.toast(player, "No free place yet. Try again in a moment.")
			return
		end
	else
		local due = RideMath.tripDue(ride.trip, stop, Clock.now())
		if due > 0 then
			local came = waitFor(player, button, title, due, function()
				return RideMath.tripDue(ride.trip, stop, Clock.now()) == 0
			end)
			if not came then
				return
			end
		end
		seat, along = seatNear(ride, stop, player)
	end
	if not seat then
		Kit.toast(player, "All the seats are taken. It comes back soon.")
	elseif ridePlayer(player, ride, seat, along) then
		Kit.fx("ding", button, 5, 40)
		Kit.toast(player, "Enjoy the ride! Jump when you want to get off.")
	end
end

Kit.uses.board = {
	action = "Get on",
	object = "Ticket machine",
	distance = 9,
	wait = 1,
	run = Trips.board,
}

Players.PlayerRemoving:Connect(function(player)
	waiting[player] = nil
end)

return Trips
