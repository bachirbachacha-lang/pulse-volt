--!strict
-- DREAM CITY: the fair rides, the carousel and the city map with fast travel.
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local city = ReplicatedStorage:WaitForChild("DreamCity")
local Config = require(city.Config)
local Clock = require(city.Clock)
local Places = require(city.Places)
local RideMath = require(city.RideMath)
local Kit = require(script.Parent.Kit)
local Land = require(script.Parent.Land)
local Remotes = city.Remotes

local uses = Kit.uses
local Town = {}

-- Rides ------------------------------------------------------------------------------------
-- The rides move on every player's own device. For the server a passenger stays where they got in,
-- so when somebody gets off they are put back next to the ride, wherever the seat is by then.
local function board(player: Player, seat: Seat, exit: CFrame): boolean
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
		while humanoid.Parent and humanoid.SeatPart == seat do
			task.wait(0.1)
		end
		local character = player.Character
		if character and humanoid.Health > 0 and humanoid.Parent == character then
			character:PivotTo(exit)
		end
	end)
	return true
end

local function standing(player: Player): CFrame?
	local root = Kit.root(player)
	return if root then CFrame.new(root.Position + Vector3.new(0, 0.5, 0)) * root.CFrame.Rotation else nil
end

local function rideWheel(player: Player, group: Instance)
	local centre = group:FindFirstChild("WheelCentre")
	local exit = standing(player)
	if not centre or not centre:IsA("BasePart") or not exit then
		return
	end
	-- the cabin that is lowest right now
	local turn = RideMath.turn(Clock.now(), centre:GetAttribute("Period"))
	local best: Seat?, lowest = nil, math.huge
	for _, cabin in group:GetChildren() do
		local hanger, seat = cabin:FindFirstChild("Hanger"), Kit.freeSeat(cabin, "CabinSeat")
		if hanger and hanger:IsA("BasePart") and seat then
			local arm = centre.CFrame:PointToObjectSpace(hanger.Position)
			local height = arm.X * math.sin(turn) + arm.Y * math.cos(turn)
			if height < lowest then
				best, lowest = seat, height
			end
		end
	end
	if best and board(player, best, exit) then
		Kit.toast(player, "Enjoy the view! Jump to get off.")
	else
		Kit.toast(player, "The wheel is full. Try again in a moment.")
	end
end

local waiting: { [Player]: boolean } = {}
local function rideTrain(player: Player, button: BasePart)
	local fair = button.Parent and button.Parent.Parent
	local train = if fair then fair:FindFirstChild("FairTrain", true) else nil
	local centre = if train then train:FindFirstChild("TrainCentre") else nil
	local exit = standing(player)
	if not train or not centre or not exit or waiting[player] then
		return
	end
	local due = RideMath.trainDue(Clock.now(), centre:GetAttribute("Period"))
	if due > 0 then
		waiting[player] = true
		Kit.toast(player, "The train comes back in " .. math.ceil(due) .. " seconds. Wait here, you will get on by yourself.")
		task.wait(due + 0.3)
		waiting[player] = nil
		if not Kit.near(player, button.Position, 22) then
			return
		end
	end
	local seat = Kit.freeSeat(train, "TrainSeat")
	if seat and board(player, seat, standing(player) or exit) then
		Kit.toast(player, "All aboard! Jump to get off.")
	else
		Kit.toast(player, "The train is full. It comes back soon.")
	end
end

uses.ride = {
	action = "Ride",
	object = "Get on",
	distance = 12,
	wait = 1,
	run = function(player, button)
		local group = button.Parent
		if group and button.Name == "WheelButton" then
			rideWheel(player, group)
		elseif group then
			rideTrain(player, button)
		end
	end,
}

uses.carousel = {
	action = "Ride a horse",
	object = "Carousel",
	distance = 19,
	wait = 1,
	run = function(player, centre)
		local root = Kit.root(player)
		if not root or not centre.Parent then
			return
		end
		-- get off outside the carousel, on the side where you got on
		local away = (root.Position - centre.Position) * Vector3.new(1, 0, 1)
		local out = if away.Magnitude > 1 then away.Unit else Vector3.new(0, 0, -1)
		local spot = Vector3.new(centre.Position.X, centre.Position.Y + 2.5, centre.Position.Z) + out * (centre:GetAttribute("Out") or 18)
		local seat = Kit.freeSeat(centre.Parent, "HorseSaddle")
		if seat and board(player, seat, CFrame.lookAt(spot, spot + out)) then
			Kit.toast(player, centre:GetAttribute("Cheer") or "Giddy up! Jump to get off.")
		else
			Kit.toast(player, "All the seats are taken.")
		end
	end,
}

-- The map -----------------------------------------------------------------------------------
-- The player only sends the number of a place. The server knows where that is.
function Town.travel(player: Player, index: number)
	local place = Places.list[index]
	local character, humanoid = player.Character, Kit.humanoid(player)
	if not place or not character or not humanoid or not Kit.ready(player, "travel", Config.TravelWait) then
		return
	end
	if Kit.standUp then
		Kit.standUp(player)
	end
	if humanoid.SeatPart then
		humanoid.Sit = false
		task.wait(0.25)
	end
	local spot = Vector3.new(place.doorX, place.doorY + 3.4, place.doorZ)
	-- the big land is written while the game starts. If this place is not there yet, it comes next
	if not Land.ready(spot) then
		Land.hurry(spot, 320)
		Kit.toast(player, "One moment, " .. place.name .. " is being built ...")
		local started = os.clock()
		while not Land.ready(spot) and os.clock() - started < 15 do
			task.wait(0.1)
		end
	end
	pcall(function()
		player:RequestStreamAroundAsync(spot, 4)
	end)
	if player.Character == character and humanoid.Health > 0 then
		local face = Vector3.new(place.x, spot.Y, place.z)
		character:PivotTo(if (face - spot).Magnitude > 1 then CFrame.lookAt(spot, face) else CFrame.new(spot))
		Kit.toast(player, place.name)
	end
end

local function openMap(player: Player, sign: BasePart?)
	Kit.ask(player, "map", {}, #Places.list, sign, function(choice)
		Town.travel(player, choice)
	end)
end

uses.map = {
	action = "Look at the map",
	object = "City map",
	distance = 11,
	run = openMap,
}

Remotes.Ask.OnServerEvent:Connect(function(player: Player, what: unknown)
	if what == "map" and Config.MapButton and Kit.ready(player, "map", 0.5) then
		openMap(player)
	end
end)

function Town.start()
	-- the moment this server started: all clocks, films and rides count from here
	city:SetAttribute("Began", Clock.now())
end

return Town
