--!strict
-- DREAM CITY: driving. The same way of driving as the cars that are already in Dream Builders:
-- W and S for gas and brake, A and D to steer, Shift to drift. On a phone the thumbstick does all of it.
local CollectionService = game:GetService("CollectionService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local UserInputService = game:GetService("UserInputService")
local city = ReplicatedStorage:WaitForChild("DreamCity")
local Sounds = require(city.Sounds)
local Remotes = city.Remotes
local Ui = require(script.Parent.Ui)

local me = Players.LocalPlayer
local Drive = {}

local steer, upside = 0, 0
local controls: Frame?
local rush: Sound?
local speedLabel: TextLabel?

local function level(v: Vector3): Vector3
	return Vector3.new(v.X, 0, v.Z)
end

-- the car I am driving, if I am driving one of the cars of this city
local function myCar(): (Model?, BasePart?, VehicleSeat?)
	local character = me.Character
	local humanoid = if character then character:FindFirstChildOfClass("Humanoid") else nil
	local seat = if humanoid then humanoid.SeatPart else nil
	if not seat or not seat:IsA("VehicleSeat") then
		return nil, nil, nil
	end
	local model = seat:FindFirstAncestorOfClass("Model")
	local chassis = if model then model.PrimaryPart or model:FindFirstChild("Chassis") else nil
	if model and chassis and chassis:IsA("BasePart") and CollectionService:HasTag(chassis, "DreamCar") then
		return model, chassis, seat
	end
	return nil, nil, nil
end

local function step(dt: number)
	local model, chassis, seat = myCar()
	if not model or not chassis or not seat or chassis.Anchored then
		steer = 0
		return
	end
	local cf = chassis.CFrame
	local ahead = level(cf.LookVector)
	if ahead.Magnitude < 0.05 then
		return
	end
	ahead = ahead.Unit
	local right = ahead:Cross(Vector3.yAxis)
	local v = chassis.AssemblyLinearVelocity
	local forward, sideways = v:Dot(ahead), v:Dot(right)
	local gas, turn = seat.ThrottleFloat, seat.SteerFloat
	if math.abs(gas) < 0.3 then
		gas = 0
	end
	if math.abs(turn) < 0.15 then
		turn = 0
	end
	local top = chassis:GetAttribute("TopSpeed") or 80
	local drift = UserInputService:IsKeyDown(Enum.KeyCode.LeftShift) or UserInputService:IsKeyDown(Enum.KeyCode.RightShift) or UserInputService:IsGamepadButtonDown(Enum.UserInputType.Gamepad1, Enum.KeyCode.ButtonB)
	local most = if drift then math.rad(40) else math.rad(34) * (1 - math.clamp(math.abs(forward) / top, 0, 1) * 0.6)
	steer += (turn * most - steer) * math.min(1, 7 * dt)
	local rays = RaycastParams.new()
	rays.FilterDescendantsInstances = { model, me.Character :: any }
	if workspace:Raycast(chassis.Position, Vector3.new(0, -(chassis.Size.Y + 6), 0), rays) then
		local push = math.max(25, top * 0.5)
		if gas > 0 then
			forward = if forward < -1 then forward + push * 2.5 * dt else math.min(forward + push * dt * gas, top)
		elseif gas < 0 then
			forward = if forward > 1 then forward - push * 2.5 * dt else math.max(forward - push * 0.6 * dt, -top * 0.3)
		else
			forward -= forward * 0.6 * dt
			if math.abs(forward) < 0.5 then
				forward = 0
			end
		end
		sideways -= sideways * math.min(1, (if drift then 2.6 else 30) * dt)
		if drift then
			forward -= forward * 0.12 * dt
		end
		chassis.AssemblyLinearVelocity = ahead * forward + right * sideways + Vector3.new(0, v.Y, 0)
		local yaw = forward * math.tan(steer) / math.max(4, chassis:GetAttribute("Wheelbase") or 10) * (if drift then 1.3 else 1)
		local spin = chassis.AssemblyAngularVelocity
		chassis.AssemblyAngularVelocity = Vector3.new(spin.X * 0.85, -yaw, spin.Z * 0.85)
	end
	-- a car on its roof turns itself back over
	upside = if cf.UpVector.Y < 0.4 then upside + dt else 0
	if upside > 1.2 then
		upside = 0
		local at = chassis.Position + Vector3.new(0, 4, 0)
		chassis.CFrame = CFrame.lookAt(at, at + ahead)
		chassis.AssemblyLinearVelocity, chassis.AssemblyAngularVelocity = Vector3.zero, Vector3.zero
	end
	if speedLabel then
		speedLabel.Text = tostring(math.floor(math.abs(forward) + 0.5))
	end
	if rush then
		local u = math.clamp(math.abs(forward) / top, 0, 1)
		rush.Volume = 0.05 + 0.3 * u
		rush.PlaybackSpeed = 0.5 + 0.9 * u
	end
end

-- wheels of every moving car nearby, also the ones other players drive
local angles: { [Motor6D]: number } = setmetatable({}, { __mode = "k" }) :: any
local function wheels(dt: number)
	local camera = workspace.CurrentCamera
	for _, chassis in CollectionService:GetTagged("DreamCar") do
		if chassis:IsA("BasePart") and not chassis.Anchored and camera and (chassis.Position - camera.CFrame.Position).Magnitude < 220 then
			local ahead = chassis.CFrame.LookVector
			local forward = chassis.AssemblyLinearVelocity:Dot(ahead)
			local _, mine = myCar()
			local front = if mine == chassis then steer else math.clamp(math.atan(-chassis.AssemblyAngularVelocity.Y * 10 / math.max(8, math.abs(forward))), -0.6, 0.6)
			for _, joint in chassis:GetChildren() do
				if joint:IsA("Motor6D") then
					local angle = ((angles[joint] or 0) + forward / (joint:GetAttribute("Radius") or 1.5) * dt) % (2 * math.pi)
					angles[joint] = angle
					-- the wheel stands on its side, so the turn is made around the car's own axis
					local upright = joint.C0.Rotation
					local turn = (if joint:GetAttribute("Front") then CFrame.Angles(0, -front, 0) else CFrame.identity) * CFrame.Angles(-angle, 0, 0)
					joint.Transform = upright:Inverse() * turn * upright
				end
			end
		end
	end
end

-- blue lights on the fire engine and the patrol car
local function beacons(t: number)
	for _, chassis in CollectionService:GetTagged("DreamCar") do
		local model = chassis.Parent
		-- the server writes down here whether the driver has the blue light on
		local wanted = if model then model:GetAttribute("Beacon") else nil
		local beacon = if model and wanted ~= nil then model:FindFirstChild("Beacon", true) else nil
		if beacon and beacon:IsA("BasePart") then
			local on = wanted == true and math.floor(t * 5) % 2 == 0
			local light = beacon:FindFirstChildOfClass("PointLight")
			if on and not light then
				light = Instance.new("PointLight")
				light.Color, light.Range, light.Brightness = Color3.fromRGB(70, 130, 255), 34, 4
				light.Parent = beacon
			end
			if light then
				light.Enabled = on
			end
			beacon.LocalTransparencyModifier = if wanted and not on then 0.6 else 0
		end
	end
end

-- the buttons at the bottom, for fingers and for the mouse
local function showControls(chassis: BasePart?)
	if controls then
		controls:Destroy()
		controls = nil
		speedLabel = nil
	end
	if rush then
		rush:Destroy()
		rush = nil
	end
	if not chassis then
		return
	end
	local frame: Frame = Ui.make("Frame", { Name = "Driving", BackgroundTransparency = 1, AnchorPoint = Vector2.new(0.5, 1), Position = UDim2.new(0.5, 0, 1, -14), Size = UDim2.fromOffset(330, 56) }, Ui.screen)
	local dial = Ui.make("Frame", { BackgroundColor3 = Ui.look.card, BackgroundTransparency = 0.1, Size = UDim2.fromOffset(84, 56) }, frame)
	Ui.round(dial, 12)
	speedLabel = Ui.words(dial, "0", UDim2.fromScale(0.1, 0.06), UDim2.fromScale(0.8, 0.58), 30, { Font = Enum.Font.GothamBold, TextColor3 = Ui.look.gold })
	Ui.words(dial, "speed", UDim2.fromScale(0.1, 0.64), UDim2.fromScale(0.8, 0.26), 13, { TextColor3 = Ui.look.dim })
	local names: { { string } } = { { "Horn", "horn" }, { "Lights", "lights" } }
	local model = chassis.Parent
	if model and model:FindFirstChild("Beacon", true) then
		table.insert(names, { "Blue", "beacon" })
	end
	for i, one in names do
		Ui.button(frame, one[1], UDim2.fromOffset(92 + (i - 1) * 80, 0), UDim2.fromOffset(74, 56), function()
			Remotes.Car:FireServer(one[2])
		end, { BackgroundColor3 = Ui.look.card })
	end
	controls = frame
	local sound = Instance.new("Sound")
	sound.Name = "Rush"
	sound.SoundId, sound.Looped, sound.Volume = Sounds.wind.id, true, 0
	sound.Parent = chassis
	sound:Play()
	rush = sound
end

function Drive.start()
	RunService.Stepped:Connect(function(_, dt)
		step(math.min(dt, 1 / 20))
		wheels(dt)
	end)
	task.spawn(function()
		local before: BasePart?
		while true do
			local _, chassis = myCar()
			if chassis ~= before then
				before = chassis
				showControls(chassis)
			end
			beacons(workspace:GetServerTimeNow())
			task.wait(0.1)
		end
	end)
	UserInputService.InputBegan:Connect(function(input, busy)
		if busy or not controls then
			return
		end
		if input.KeyCode == Enum.KeyCode.H then
			Remotes.Car:FireServer("horn")
		elseif input.KeyCode == Enum.KeyCode.L then
			Remotes.Car:FireServer("lights")
		elseif input.KeyCode == Enum.KeyCode.B then
			Remotes.Car:FireServer("beacon")
		end
	end)
end

return Drive
