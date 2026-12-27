--!strict
-- DREAM CITY: cars, the van, the buses, the fire engine, the karts and the boats.
-- The same idea as the cars already in Dream Builders: parked cars stand completely still, the driver's own device drives,
-- and when the driver gets out the car brakes and parks itself.
local CollectionService = game:GetService("CollectionService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local city = ReplicatedStorage:WaitForChild("DreamCity")
local Clock = require(city.Clock)
local Config = require(city.Config)
local Places = require(city.Places)
local World = require(city.World)
local Kit = require(script.Parent.Kit)
local Remotes = city.Remotes

local Cars = {}
local SEA = -4 -- the top of the sea

type Car = { model: Model, chassis: BasePart, seat: VehicleSeat, home: CFrame, trip: number, left: number, parts: { BasePart }, boat: boolean }
local cars: { Car } = {}

local function weld(a: BasePart, b: BasePart)
	local w = Instance.new("WeldConstraint")
	w.Part0, w.Part1 = a, b
	w.Parent = b
end

local function setLights(car: Car, on: boolean)
	car.model:SetAttribute("Lights", on)
	for _, part in car.parts do
		if part.Name == "HeadLight" then
			local beam = part:FindFirstChildOfClass("SpotLight")
			if beam then
				beam.Enabled = on
			elseif on then
				local fresh = Instance.new("SpotLight")
				fresh.Face, fresh.Range, fresh.Angle, fresh.Brightness = Enum.NormalId.Front, 44, 70, 2
				fresh.Color = Color3.fromRGB(255, 244, 220)
				fresh.Parent = part
			end
		end
	end
end

local function park(car: Car, still: boolean)
	for _, part in car.parts do
		part.Anchored = still
	end
end

-- joins the loose parts into one car: the body to the chassis, and four wheels that can turn
local function rig(chassis: BasePart): Car?
	local model = chassis.Parent
	local seat = if model then model:FindFirstChild("DriverSeat", true) else nil
	if not model or not model:IsA("Model") or not seat or not seat:IsA("VehicleSeat") then
		return nil
	end
	model.PrimaryPart = chassis
	local boat = chassis:GetAttribute("Boat") == true
	-- a boat is light, so the water carries it at the right height: the lowest part is under water
	chassis.CustomPhysicalProperties = PhysicalProperties.new(if boat then math.clamp((chassis:GetAttribute("Low") or 1.2) / chassis.Size.Y, 0.2, 0.9) else 2, 0.2, 0.1)
	chassis.CanCollide = true
	seat.MaxSpeed, seat.Torque, seat.TurnSpeed, seat.HeadsUpDisplay = 0, 0, 0, false
	for _, part in model:GetDescendants() do
		if part:IsA("BasePart") and part ~= chassis then
			part.CanCollide, part.Massless = false, true
			local corner = part.Name:match("^Hub_(%a%a)")
			local wheel = if corner then model:FindFirstChild("Wheel_" .. corner, true) else nil
			if wheel and wheel:IsA("BasePart") then
				weld(wheel, part)
			elseif not part.Name:match("^Wheel_") then
				weld(chassis, part)
			end
		end
	end
	for _, corner in { "FL", "FR", "RL", "RR" } do
		local wheel = model:FindFirstChild("Wheel_" .. corner, true)
		if wheel and wheel:IsA("BasePart") then
			local size = wheel.Size.Y
			local ball = Instance.new("Part")
			ball.Name = "Collider_" .. corner
			ball.Shape = Enum.PartType.Ball
			ball.Size = Vector3.new(size, size, size)
			ball.CFrame = CFrame.new(wheel.Position)
			ball.Transparency = 1
			ball.CanQuery = false
			ball.Anchored = true
			ball.CustomPhysicalProperties = PhysicalProperties.new(1, 0, 0, 100, 1)
			ball.Parent = model
			weld(chassis, ball)
			local joint = Instance.new("Motor6D")
			joint.Name = "Spin_" .. corner
			joint.Part0, joint.Part1 = chassis, wheel
			joint.C0 = chassis.CFrame:ToObjectSpace(wheel.CFrame)
			joint:SetAttribute("Front", corner:sub(1, 1) == "F")
			joint:SetAttribute("Radius", size / 2)
			joint.Parent = chassis
		end
	end
	local parts = {}
	for _, part in model:GetDescendants() do
		if part:IsA("BasePart") then
			part.Anchored = true
			table.insert(parts, part)
		end
	end
	return { model = model, chassis = chassis, seat = seat, home = model:GetPivot(), trip = 0, left = 0, parts = parts, boat = boat }
end

-- the height of the middle of a boat when it floats
local function floats(chassis: BasePart): number
	return SEA + chassis.Size.Y / 2 - (chassis:GetAttribute("Low") or 1.2)
end

-- brakes a car that nobody drives any more, then parks it
local function rollOut(car: Car, trip: number)
	local chassis = car.chassis
	pcall(function()
		chassis:SetNetworkOwner(nil)
	end)
	local started = os.clock()
	while os.clock() - started < 6 do
		local dt = RunService.Heartbeat:Wait()
		if car.trip ~= trip then
			return
		end
		local v = chassis.AssemblyLinearVelocity
		local flat = Vector3.new(v.X, 0, v.Z)
		local speed = flat.Magnitude
		local slower = math.max(0, speed - (if car.boat then 36 else 70) * dt)
		local up = if car.boat then math.clamp((floats(chassis) - chassis.Position.Y) * 6, -30, 20) else v.Y
		chassis.AssemblyLinearVelocity = (if speed > 0 then flat.Unit * slower else Vector3.zero) + Vector3.new(0, up, 0)
		local turn = chassis.AssemblyAngularVelocity
		chassis.AssemblyAngularVelocity = Vector3.new(turn.X * 0.9, turn.Y * 0.8, turn.Z * 0.9)
		if slower < 0.5 and math.abs(up) < 1 then
			break
		end
	end
	if car.trip ~= trip or car.seat.Occupant then
		return
	end
	task.wait(0.3)
	park(car, true)
	setLights(car, false)
	if chassis.CFrame.UpVector.Y < 0.7 then
		local look = chassis.CFrame.LookVector
		local flat = Vector3.new(look.X, 0, look.Z)
		local at = car.model:GetPivot().Position + Vector3.new(0, 3, 0)
		car.model:PivotTo(CFrame.lookAt(at, at + (if flat.Magnitude > 0.01 then flat.Unit else Vector3.zAxis)))
	end
	if car.boat then
		-- quiet and level on the water
		local look = chassis.CFrame.LookVector * Vector3.new(1, 0, 1)
		local at = Vector3.new(chassis.Position.X, floats(chassis), chassis.Position.Z)
		local level = CFrame.lookAt(at, at + (if look.Magnitude > 0.01 then look.Unit else Vector3.zAxis))
		car.model:PivotTo(level * chassis.CFrame:ToObjectSpace(car.model:GetPivot()))
	end
end

local function setUp(chassis: BasePart)
	local car = rig(chassis)
	if not car then
		return
	end
	table.insert(cars, car)
	local title = chassis:GetAttribute("Title") or "Car"
	local reach = math.max(chassis.Size.X, chassis.Size.Z) * 0.5 + 8
	local drive = Kit.prompt(chassis, if car.boat then "Drive the boat" else "Drive", title, function(player)
		if car.model:GetAttribute("OnLift") then
			Kit.toast(player, "The car is up on the lift. Press the green button first, then it comes down.")
			return
		end
		Kit.sit(player, car.seat)
	end, { distance = reach })
	local others = Kit.freeSeat(car.model, "Seat")
	if others then
		Kit.prompt(chassis, "Ride along", title, function(player)
			local seat = Kit.freeSeat(car.model, "Seat")
			if seat then
				Kit.sit(player, seat)
			else
				Kit.toast(player, "All the seats are taken.")
			end
		end, { distance = reach, key = Enum.KeyCode.F })
	end
	local hands: { Instance } = {}
	car.seat:GetPropertyChangedSignal("Occupant"):Connect(function()
		car.trip += 1
		car.left = os.clock()
		for _, hand in hands do
			hand:Destroy()
		end
		hands = {}
		local humanoid = car.seat.Occupant
		drive.Enabled = humanoid == nil
		local character = if humanoid then humanoid.Parent else nil
		local player = if character and character:IsA("Model") then Players:GetPlayerFromCharacter(character) else nil
		if humanoid and character and player then
			park(car, false)
			pcall(function()
				chassis:SetNetworkOwner(player)
			end)
			setLights(car, Clock.isNight(Clock.hour()))
			-- both hands on the wheel
			local wheel = car.model:FindFirstChild("SteeringWheel", true)
			if wheel and wheel:IsA("BasePart") then
				for _, side in { "Left", "Right" } do
					local hand, arm = character:FindFirstChild(side .. "Hand"), character:FindFirstChild(side .. "UpperArm")
					if hand and arm then
						local grip = Instance.new("Attachment")
						grip.CFrame = wheel.CFrame:ToObjectSpace(CFrame.new(wheel.Position + chassis.CFrame.RightVector * (if side == "Left" then -0.55 else 0.55)))
						grip.Parent = wheel
						local hold = Instance.new("IKControl")
						hold.Type = Enum.IKControlType.Position
						hold.ChainRoot, hold.EndEffector, hold.Target = arm, hand, grip
						hold.Parent = humanoid
						table.insert(hands, hold)
						table.insert(hands, grip)
					end
				end
			end
			Kit.toast(player, if car.boat then "W A S D to steer, H for the horn, L for the lights. Jump to get off." else "W A S D to drive, Shift to drift, H for the horn, L for the lights. Jump to get out.")
		elseif not humanoid then
			task.spawn(rollOut, car, car.trip)
		end
	end)
end

-- horn and lights: only for the person who really sits behind the wheel
Remotes.Car.OnServerEvent:Connect(function(player: Player, what: unknown)
	if type(what) ~= "string" or not Kit.ready(player, "car", 0.25) then
		return
	end
	local humanoid = Kit.humanoid(player)
	for _, car in cars do
		if humanoid and car.seat.Occupant == humanoid then
			if what == "horn" then
				Kit.fx("horn", car.chassis, nil, 160)
			elseif what == "lights" then
				setLights(car, car.model:GetAttribute("Lights") ~= true)
			elseif what == "beacon" and car.model:FindFirstChild("Beacon", true) then
				car.model:SetAttribute("Beacon", car.model:GetAttribute("Beacon") ~= true)
			end
		end
	end
end)

-- is this no place for a boat?
local function stranded(at: Vector3): boolean
	if at.Y > 6 then
		return true
	end
	if Config.RealGround then
		return not World.inside(at.X, at.Z) or (World.height(at.X, at.Z)) > SEA + 1.5
	end
	local sea = Places.sea
	return at.X < sea.x0 - 30 or at.X > sea.x1 + 30 or at.Z < sea.z0 - 30 or at.Z > sea.z1 + 30
end

function Cars.start()
	for _, chassis in CollectionService:GetTagged("DreamCar") do
		if chassis:IsA("BasePart") then
			setUp(chassis)
		end
	end
	-- a car that was left somewhere goes back to its parking place when nobody is looking
	task.spawn(function()
		while true do
			task.wait(10)
			for _, car in cars do
				local at = car.chassis.Position
				local away = (at - car.home.Position).Magnitude > 12
				-- a boat on dry land, or a car that fell into the water
				local lost = at.Y < -30 or car.boat and stranded(at) or not car.boat and at.Y < -3
				if away and not car.seat.Occupant and (lost or os.clock() - car.left > 150 and #Kit.around(at, 120) == 0 and #Kit.around(car.home.Position, 60) == 0) then
					car.trip += 1
					park(car, true)
					car.model:PivotTo(car.home)
					setLights(car, false)
					car.model:SetAttribute("Beacon", nil)
					car.model:SetAttribute("OnLift", nil)
				end
			end
		end
	end)
end

return Cars
