--!strict
-- DREAM CITY: the gas stations. Pumps and chargers, the car wash, air for the tyres and the car lift in the garage.
-- Everything here is free. A car that was filled up gets the attribute Fuel = 100 on its Chassis, so a job or fuel script can use it.
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local city = ReplicatedStorage:WaitForChild("DreamCity")
local Clock = require(city.Clock)
local Kit = require(script.Parent.Kit)

local uses = Kit.uses
local Station = {}

local FILL, WASH, LIFT, HIGH = 3.2, 7, 2.4, 5 -- seconds, seconds, seconds, studs
local busy: { [BasePart]: boolean } = {}

-- does something that takes a while with a machine that can only do one thing at a time
local function work(player: Player, machine: BasePart, run: () -> ())
	if busy[machine] then
		Kit.toast(player, "One moment, somebody is using it.")
		return
	end
	busy[machine] = true
	local ok, problem: any = pcall(run :: any)
	busy[machine] = nil
	if not ok then
		warn("Dream City: " .. machine.Name .. ". " .. tostring(problem))
	end
end

uses.fuel = {
	action = "Fill up the car",
	object = "Pump",
	distance = 10,
	wait = 1,
	run = function(player, pump)
		local car, chassis = Kit.carAt(pump.Position, 17)
		if not car or not chassis then
			Kit.toast(player, "Park your car next to the pump first.")
			return
		end
		work(player, pump, function()
			Kit.fx("fuel", pump, { car = chassis, seconds = FILL }, 90)
			task.wait(FILL)
			if not chassis.Parent or (chassis.Position - pump.Position).Magnitude > 24 then
				Kit.toast(player, "The car has gone. Stop next to the pump and try again.")
				return
			end
			chassis:SetAttribute("Fuel", 100)
			chassis:SetAttribute("FuelAt", Clock.now())
			Kit.fx("ding", pump, 7, 50)
			Kit.toast(player, (chassis:GetAttribute("Title") or "Your car") .. ": full! Have a good trip.")
		end)
	end,
}

uses.carwash = {
	action = "Wash my car",
	object = "Car wash",
	distance = 24,
	wait = 1,
	run = function(player, panel)
		local spot = Kit.nearest(panel, "WashSpot")
		if not spot then
			return
		end
		local _, chassis = Kit.carAt(spot.Position, 11)
		if not chassis then
			Kit.toast(player, "Drive into the car wash and stop in the middle. Then press again.")
			return
		end
		work(player, panel, function()
			Kit.fx("carwash", spot, WASH, 120)
			task.wait(WASH)
			chassis:SetAttribute("Clean", Clock.now())
			Kit.fx("sparkle", spot, "sparkle", 90)
			Kit.toast(player, "Squeaky clean! You can drive out at the other side.")
		end)
	end,
}

uses.airpump = {
	action = "Pump up the tyres",
	object = "Air for the tyres",
	distance = 16,
	wait = 2,
	run = function(player, button)
		local _, chassis = Kit.carAt(button.Position, 18)
		Kit.fx("hiss", button, nil, 60)
		if chassis then
			task.wait(0.8)
			Kit.fx("ding", button, 3, 40)
			Kit.toast(player, "All four tyres are full of air.")
		else
			Kit.toast(player, "Pffff! Only air. Park your car next to it to fill the tyres.")
		end
	end,
}

-- The car lift: the plate goes up and takes the car with it. Every device draws the way, the server puts the parts in their place.
uses.carlift = {
	action = "Up and down",
	object = "Car lift",
	distance = 9,
	wait = 0.6,
	run = function(player, button)
		local plate = Kit.nearest(button, "LiftPlate")
		if not plate then
			return
		end
		work(player, button, function()
			local up = plate:GetAttribute("Up") ~= true
			local home = plate:GetAttribute("Home")
			if typeof(home) ~= "CFrame" then
				home = plate.CFrame
				plate:SetAttribute("Home", home)
			end
			local goal = home + Vector3.new(0, if up then HIGH else 0, 0)
			local push = goal.Position - plate.Position
			local car, chassis = Kit.carAt(plate.Position, 7, 9)
			local seat = if car then car:FindFirstChild("DriverSeat", true) else nil
			if car and seat and seat:IsA("VehicleSeat") and seat.Occupant then
				Kit.toast(player, "Somebody is sitting in the car. Get out first.")
				return
			end
			-- a car that rolls in right now is not standing still yet
			if car and chassis and not chassis.Anchored then
				Kit.toast(player, "Wait until the car stands still.")
				return
			end
			if car then
				car:SetAttribute("OnLift", true)
			end
			Kit.fx("carlift", plate, { push = push, seconds = LIFT, car = car }, 140)
			task.wait(LIFT)
			plate.CFrame = goal
			plate:SetAttribute("Up", up)
			if car and car.Parent and chassis and chassis.Anchored then
				car:PivotTo(car:GetPivot() + push)
				if not up then
					car:SetAttribute("OnLift", nil)
				end
			end
		end)
	end,
}

return Station
