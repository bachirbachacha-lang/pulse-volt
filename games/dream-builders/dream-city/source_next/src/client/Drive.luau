--!strict
-- DREAM CITY: driving. The same way of driving as the cars that are already in Dream Builders:
-- W and S for gas and brake, A and D to steer, Shift to drift. On a phone the thumbstick does all of it.
-- Boats work the same way, but they glide: they need time to get going and time to stop.
local CollectionService = game:GetService("CollectionService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local UserInputService = game:GetService("UserInputService")
local city = ReplicatedStorage:WaitForChild("DreamCity")
local Clock = require(city.Clock)
local Config = require(city.Config)
local Particles = require(city.Particles)
local Places = require(city.Places)
local Sounds = require(city.Sounds)
local World = require(city.World)
local Remotes = city.Remotes
local Ui = require(script.Parent.Ui)

local me = Players.LocalPlayer
local Drive = {}

local steer, upside = 0, 0
local controls: Frame?
local rush: Sound?
local speedLabel: TextLabel?
local lapLabel: TextLabel?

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

local SEA = -4 -- the top of the sea
-- keeps a boat on the water: the sea, the lake and the river. It slides along the shore and never drives up on the land
local function shore(at: Vector3, flow: Vector3, half: number): Vector3
	if not Config.RealGround then
		-- without the big land there is only the square of sea in front of the beach
		local sea = Places.sea
		local x = (if at.X < sea.x0 then sea.x0 - at.X elseif at.X > sea.x1 then sea.x1 - at.X else 0)
		local z = (if at.Z < sea.z0 then sea.z0 - at.Z elseif at.Z > sea.z1 then sea.z1 - at.Z else 0)
		return Vector3.new(if x ~= 0 and flow.X * x < 0 then x * 1.5 else flow.X, 0, if z ~= 0 and flow.Z * z < 0 then z * 1.5 else flow.Z)
	end
	if not World.sails(at.X, at.Z) then
		-- too shallow: gently back to where the ground goes down, or to the inside of the map
		local dx = (World.height(at.X - 8, at.Z)) - (World.height(at.X + 8, at.Z))
		local dz = (World.height(at.X, at.Z - 8)) - (World.height(at.X, at.Z + 8))
		local middle = Vector3.new((World.X0 + World.X1) / 2 - at.X, 0, (World.Z0 + World.Z1) / 2 - at.Z)
		local closed = at.X < World.X0 + 100 or at.X > World.X1 - 100 or at.Z < World.Z0 + 100 or at.Z > World.Z1 - 100
		local down = if closed then middle else Vector3.new(dx, 0, dz)
		if down.Magnitude < 1e-3 then
			return flow * 0.5
		end
		local out = down.Unit
		return if flow:Dot(out) > 7 then flow else out * 7
	end
	local quick = flow.Magnitude
	if quick < 0.5 then
		return flow
	end
	local far = half * 0.8 + quick * 0.22
	local function free(way: Vector3): boolean
		local there = at + way * far
		return World.sails(there.X, there.Z)
	end
	if free(flow / quick) then
		return flow
	end
	local x, z = Vector3.new(flow.X, 0, 0), Vector3.new(0, 0, flow.Z)
	local first, second = if math.abs(flow.X) > math.abs(flow.Z) then x else z, if math.abs(flow.X) > math.abs(flow.Z) then z else x
	for _, part in { first, second } do
		if part.Magnitude > 0.5 and free(part.Unit) then
			return part
		end
	end
	return Vector3.zero
end

local rock = 0
local function sail(chassis: BasePart, seat: VehicleSeat, dt: number): number
	local cf, v = chassis.CFrame, chassis.AssemblyLinearVelocity
	local ahead = level(cf.LookVector)
	if ahead.Magnitude < 0.05 then
		ahead = Vector3.zAxis
	end
	ahead = ahead.Unit
	local right = ahead:Cross(Vector3.yAxis)
	local forward, sideways = v:Dot(ahead), v:Dot(right)
	local gas = if math.abs(seat.ThrottleFloat) < 0.3 then 0 else seat.ThrottleFloat
	local turn = if math.abs(seat.SteerFloat) < 0.15 then 0 else seat.SteerFloat
	local top = chassis:GetAttribute("TopSpeed") or 60
	if gas > 0 then
		forward = math.min(forward + top * 0.45 * gas * dt, top)
	elseif gas < 0 then
		forward = math.max(forward + top * (if forward > 0 then 0.6 else 0.25) * gas * dt, -top * 0.25)
	else
		forward -= forward * 0.35 * dt
	end
	sideways -= sideways * math.min(1, 1.9 * dt)
	-- a boat only turns while it moves
	local quick = math.clamp(math.abs(forward) / top, 0, 1)
	steer += (turn - steer) * math.min(1, 4 * dt)
	local yaw = -steer * (0.35 + 0.65 * math.min(1, quick * 3)) * (1.35 - 0.6 * quick) * (if forward < -1 then -1 else 1) * math.min(1, math.abs(forward) / 6)
	rock += dt
	local wave = 0.14 * math.sin(rock * 1.6) + 0.35 * quick * math.sin(rock * 5.3)
	local height = SEA + chassis.Size.Y / 2 - (chassis:GetAttribute("Low") or 1.2) + wave
	local flow = ahead * forward + right * sideways
	local at = chassis.Position
	flow = shore(at, flow, chassis.Size.Z / 2)
	chassis.AssemblyLinearVelocity = flow + Vector3.new(0, math.clamp((height - at.Y) * 6, -40, 24), 0)
	-- the bow comes up when it goes fast, and it leans into the bend
	local want = CFrame.lookAlong(at, ahead) * CFrame.Angles(0.13 * quick * math.sign(forward) + 0.02 * math.sin(rock * 1.3), 0, -0.3 * steer * quick + 0.02 * math.sin(rock * 1.1))
	local axis, angle = (want.Rotation * cf.Rotation:Inverse()):ToAxisAngle()
	if angle > math.pi then
		angle -= 2 * math.pi
	end
	local tilt = if angle == angle and math.abs(angle) > 1e-4 then axis * angle * 5 else Vector3.zero
	chassis.AssemblyAngularVelocity = Vector3.new(tilt.X, yaw, tilt.Z)
	return forward
end

local function dials(forward: number, top: number)
	if speedLabel then
		speedLabel.Text = tostring(math.floor(math.abs(forward) + 0.5))
	end
	if rush then
		local u = math.clamp(math.abs(forward) / top, 0, 1)
		rush.Volume = 0.05 + 0.3 * u
		rush.PlaybackSpeed = 0.5 + 0.9 * u
	end
end

local function step(dt: number)
	local model, chassis, seat = myCar()
	if not model or not chassis or not seat or chassis.Anchored then
		steer = 0
		return
	end
	if chassis:GetAttribute("Boat") then
		dials(sail(chassis, seat, dt), chassis:GetAttribute("TopSpeed") or 60)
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
	rays.IgnoreWater = true -- wheels do not work in the sea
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
	dials(forward, top)
end

-- white water behind every boat that moves
local wakes: { [BasePart]: ParticleEmitter } = setmetatable({}, { __mode = "k" }) :: any
local function foam()
	local camera = workspace.CurrentCamera
	for _, chassis in CollectionService:GetTagged("DreamCar") do
		if chassis:IsA("BasePart") and chassis:GetAttribute("Boat") then
			local speed = if chassis.Anchored or not camera or (chassis.Position - camera.CFrame.Position).Magnitude > 420 then 0 else level(chassis.AssemblyLinearVelocity).Magnitude
			local wake = wakes[chassis]
			if not wake and speed > 3 then
				wake = Particles.at(chassis, "foam", chassis.CFrame.LookVector * (-chassis.Size.Z / 2 - 1) - Vector3.new(0, chassis.Size.Y / 2 - 1.2, 0))
				wakes[chassis] = wake
			end
			if wake then
				wake.Rate = math.clamp(speed * 0.9, 0, 50)
			end
		end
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
	lapLabel = nil
	if chassis:GetAttribute("Kart") then
		local card = Ui.make("Frame", { BackgroundColor3 = Ui.look.card, BackgroundTransparency = 0.1, Position = UDim2.fromOffset(0, -50), Size = UDim2.fromOffset(318, 42) }, frame)
		Ui.round(card, 12)
		lapLabel = Ui.words(card, "", UDim2.fromScale(0.04, 0.12), UDim2.fromScale(0.92, 0.76), 20, { Font = Enum.Font.GothamBold })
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
			if chassis and lapLabel then
				-- the server measures the time, this only shows it
				local from, best, last = chassis:GetAttribute("LapFrom"), chassis:GetAttribute("LapBest"), chassis:GetAttribute("LapLast")
				lapLabel.Text = if from then string.format("Lap %.1f", math.max(0, Clock.now() - from)) .. (if last then string.format("   Last %.1f", last) else "") .. (if best then string.format("   Best %.1f", best) else "") else "Drive over the start line"
			end
			foam()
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
