--!strict
-- DREAM CITY: playing pool. You look at the table from above, point where you want to shoot, and press SHOOT at the right power.
-- The server plays the real shot. Every device then shows the same shot, because everybody uses the same sum.
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local UserInputService = game:GetService("UserInputService")
local city = ReplicatedStorage:WaitForChild("DreamCity")
local PoolSim = require(city.PoolSim)
local Sounds = require(city.Sounds)
local Remotes = city.Remotes
local Ui = require(script.Parent.Ui)

local PoolView = {}

local function fromList(list: { number }): { PoolSim.Ball }
	local balls: { PoolSim.Ball } = {}
	for i = 1, #list, 3 do
		table.insert(balls, { x = list[i], z = list[i + 1], vx = 0, vz = 0, down = list[i + 2] == 1 })
	end
	return balls
end

-- the eleven ball parts of a table, the white one first
local function partsOf(felt: BasePart): { BasePart }
	local parts = {}
	if felt.Parent then
		for i = 0, PoolSim.BALLS - 1 do
			local part = felt.Parent:FindFirstChild(string.format("Ball%02d", i))
			if part and part:IsA("BasePart") then
				table.insert(parts, part)
			end
		end
	end
	return parts
end
local function place(felt: BasePart, parts: { BasePart }, balls: { PoolSim.Ball })
	for i, ball in balls do
		local part = parts[i]
		if part then
			part.CFrame = felt.CFrame * CFrame.new(ball.x, felt.Size.Y / 2 + PoolSim.RADIUS, ball.z)
			part.Transparency = if ball.down then 1 else 0
		end
	end
end

local function knock(felt: BasePart, volume: number)
	local sound = Instance.new("Sound")
	sound.SoundId, sound.Volume, sound.PlaybackSpeed = Sounds.click.id, math.clamp(volume, 0.05, 1) * 0.6, 3.1
	sound.RollOffMaxDistance = 50
	sound.Parent = felt
	sound:Play()
	game:GetService("Debris"):AddItem(sound, 1)
end

-- Shows one shot ------------------------------------------------------------------------------------
local showing: { [BasePart]: number } = {}
function PoolView.play(felt: BasePart, before: { number }, dx: number, dz: number, power: number)
	local this = (showing[felt] or 0) + 1
	showing[felt] = this
	local balls, parts = fromList(before), partsOf(felt)
	if #balls == 0 or #parts == 0 then
		return
	end
	PoolSim.hit(balls, dx, dz, power)
	knock(felt, power)
	local steps, late, moving = 0, 0, true
	local link: RBXScriptConnection
	link = RunService.RenderStepped:Connect(function(dt)
		if showing[felt] ~= this or not felt.Parent then
			link:Disconnect()
			return
		end
		late = math.min(late + dt, 0.25)
		local loudest = 0
		while late >= PoolSim.STEP and moving and steps < 180 * 25 do
			local fast = {}
			for i, ball in balls do
				fast[i] = ball.vx * ball.vx + ball.vz * ball.vz
			end
			moving = PoolSim.step(balls)
			for i, ball in balls do
				-- a ball that suddenly gets faster was hit by another one
				local now = ball.vx * ball.vx + ball.vz * ball.vz
				if now > fast[i] + 0.3 then
					loudest = math.max(loudest, math.sqrt(now) / PoolSim.TOP_SPEED)
				end
			end
			steps += 1
			late -= PoolSim.STEP
		end
		if loudest > 0.04 then
			knock(felt, loudest)
		end
		place(felt, parts, balls)
		if not moving then
			link:Disconnect()
		end
	end)
end

-- how far the white ball rolls before it meets a cushion or another ball
function PoolView.reach(balls: { PoolSim.Ball }, dx: number, dz: number): number
	local white = balls[1]
	local far = 12
	local function wall(from: number, speed: number, half: number)
		if math.abs(speed) > 1e-6 then
			far = math.min(far, ((if speed > 0 then half else -half) - from) / speed)
		end
	end
	wall(white.x, dx, PoolSim.HALF_LENGTH - PoolSim.RADIUS)
	wall(white.z, dz, PoolSim.HALF_WIDTH - PoolSim.RADIUS)
	for i = 2, #balls do
		local ball = balls[i]
		if not ball.down then
			local x, z = ball.x - white.x, ball.z - white.z
			local along = x * dx + z * dz
			local off = x * x + z * z - along * along
			local reach2 = 4 * PoolSim.RADIUS * PoolSim.RADIUS
			if along > 0 and off < reach2 then
				far = math.min(far, along - math.sqrt(reach2 - off))
			end
		end
	end
	return math.max(0, far)
end

-- The view from above -----------------------------------------------------------------------------------
type View = { felt: BasePart, balls: { PoolSim.Ball }, frame: Frame, guides: { BasePart }, link: RBXScriptConnection, inputs: { RBXScriptConnection }, before: Enum.CameraType }
local view: View?

function PoolView.close()
	local now = view
	view = nil
	if now then
		now.link:Disconnect()
		for _, input in now.inputs do
			input:Disconnect()
		end
		now.frame:Destroy()
		for _, guide in now.guides do
			guide:Destroy()
		end
		local camera = workspace.CurrentCamera
		if camera then
			camera.CameraType = if now.before == Enum.CameraType.Scriptable then Enum.CameraType.Custom else now.before
		end
	end
end

local function guide(size: Vector3, colour: string, clear: number): BasePart
	local part = Instance.new("Part")
	part.Name = "PoolGuide"
	part.Anchored, part.CanCollide, part.CanQuery, part.CanTouch, part.CastShadow = true, false, false, false, false
	part.Material = Enum.Material.Neon
	part.Color = Color3.fromHex(colour)
	part.Transparency = clear
	part.Size = size
	part.Parent = workspace
	return part
end

function PoolView.open(data: any)
	local felt, camera = data.felt, workspace.CurrentCamera
	if typeof(felt) ~= "Instance" or not felt:IsA("BasePart") or not camera then
		return
	end
	-- the camera stays above the table between two shots
	local before = if view then view.before else camera.CameraType
	PoolView.close()
	Ui.close()
	local balls = fromList(data.balls)
	if #balls == 0 then
		return
	end
	local frame: Frame = Ui.make("Frame", { Name = "Pool", BackgroundTransparency = 1, Size = UDim2.fromScale(1, 1) }, Ui.screen)
	local help = Ui.words(frame, "Point where you want to shoot, then press SHOOT", UDim2.new(0.5, -230, 0, 12), UDim2.fromOffset(460, 30), 20, { Font = Enum.Font.GothamBold, TextStrokeTransparency = 0.5 })
	Ui.button(frame, "Leave", UDim2.new(0, 14, 1, -70), UDim2.fromOffset(110, 52), PoolView.close, { BackgroundColor3 = Ui.look.card })
	local meter = Ui.make("Frame", { BackgroundColor3 = Ui.look.card, AnchorPoint = Vector2.new(0.5, 1), Position = UDim2.new(0.5, 0, 1, -84), Size = UDim2.fromOffset(280, 20) }, frame)
	Ui.round(meter, 10)
	local fill = Ui.make("Frame", { BackgroundColor3 = Ui.look.gold, Size = UDim2.fromScale(0, 1) }, meter)
	Ui.round(fill, 10)

	-- start by pointing at the nearest ball
	local white = balls[1]
	local aimX, aimZ, closest = 1, 0, math.huge
	for i = 2, #balls do
		local ball = balls[i]
		local x, z = ball.x - white.x, ball.z - white.z
		local d = math.sqrt(x * x + z * z)
		if not ball.down and d < closest and d > 0.01 then
			aimX, aimZ, closest = x / d, z / d, d
		end
	end
	local power, clock = 0.5, 0
	local line = guide(Vector3.new(0.05, 0.02, 1), "#ffffff", 0.35)
	local ring = guide(Vector3.new(0.02, PoolSim.RADIUS * 2, PoolSim.RADIUS * 2), "#ffffff", 0.45);
	(ring :: Part).Shape = Enum.PartType.Cylinder
	local stick = guide(Vector3.new(0.09, 0.09, 3.6), "#d9a566", 0)
	stick.Material = Enum.Material.Wood

	local function lookAt(x: number, y: number)
		-- a line from the camera through the finger, down to the table
		local ray = camera:ScreenPointToRay(x, y)
		local level = felt.CFrame:PointToWorldSpace(Vector3.new(0, felt.Size.Y / 2 + PoolSim.RADIUS, 0)).Y
		if ray.Direction.Y < -0.01 then
			local hit = felt.CFrame:PointToObjectSpace(ray.Origin + ray.Direction * ((level - ray.Origin.Y) / ray.Direction.Y))
			local dx, dz = hit.X - white.x, hit.Z - white.z
			local d = math.sqrt(dx * dx + dz * dz)
			if d > 0.05 then
				aimX, aimZ = dx / d, dz / d
			end
		end
	end
	local done = false
	local function shoot()
		local now = view
		if now and now.frame == frame and not done then
			done = true
			local x, z, p = aimX, aimZ, power
			frame:Destroy()
			now.link:Disconnect()
			for _, input in now.inputs do
				input:Disconnect()
			end
			for _, part in now.guides do
				part:Destroy()
			end
			Remotes.PoolShot:FireServer(felt, x, z, p)
			-- the server opens the view again after the shot; if nothing comes, the camera goes back by itself
			task.delay(30, function()
				if view == now then
					PoolView.close()
				end
			end)
		end
	end
	Ui.button(frame, "SHOOT", UDim2.new(0.5, -90, 1, -72), UDim2.fromOffset(180, 56), shoot, { BackgroundColor3 = Color3.fromRGB(63, 145, 92) })

	local inputs = {}
	table.insert(inputs, UserInputService.InputChanged:Connect(function(input, busy)
		if not busy and (input.UserInputType == Enum.UserInputType.MouseMovement or input.UserInputType == Enum.UserInputType.Touch) then
			lookAt(input.Position.X, input.Position.Y)
		end
	end))
	table.insert(inputs, UserInputService.InputBegan:Connect(function(input, busy)
		if busy then
			return
		end
		if input.UserInputType == Enum.UserInputType.Touch then
			lookAt(input.Position.X, input.Position.Y)
		elseif input.UserInputType == Enum.UserInputType.MouseButton1 or input.KeyCode == Enum.KeyCode.ButtonR2 then
			shoot()
		end
	end))

	camera.CameraType = Enum.CameraType.Scriptable
	local link = RunService.RenderStepped:Connect(function(dt)
		clock += dt
		if not felt.Parent then
			PoolView.close()
			return
		end
		-- high enough to see the whole table, also on a narrow phone
		local size = camera.ViewportSize
		local tall = 2 * math.tan(math.rad(camera.FieldOfView) / 2)
		local wide = tall * size.X / math.max(1, size.Y)
		local high = math.max(10.4 / wide, 8 / tall)
		local above = felt.CFrame:PointToWorldSpace(Vector3.new(0, high, 0.6))
		camera.CFrame = CFrame.lookAt(above, felt.CFrame:PointToWorldSpace(Vector3.new(0, 0, 0.6)), -felt.CFrame.ZVector)
		-- keys and thumbstick turn the aim
		local turn = 0
		if UserInputService:IsKeyDown(Enum.KeyCode.Left) then
			turn -= 1
		end
		if UserInputService:IsKeyDown(Enum.KeyCode.Right) then
			turn += 1
		end
		for _, one in UserInputService:GetGamepadState(Enum.UserInputType.Gamepad1) do
			if one.KeyCode == Enum.KeyCode.Thumbstick1 and math.abs(one.Position.X) > 0.2 then
				turn += one.Position.X
			end
		end
		if turn ~= 0 then
			local a = turn * 0.9 * dt
			aimX, aimZ = aimX * math.cos(a) - aimZ * math.sin(a), aimX * math.sin(a) + aimZ * math.cos(a)
		end
		power = 0.08 + 0.92 * (0.5 - 0.5 * math.cos(clock * 2.1))
		fill.Size = UDim2.fromScale(power, 1)
		fill.BackgroundColor3 = Ui.look.gold:Lerp(Color3.fromRGB(230, 70, 60), power)
		local y = felt.Size.Y / 2 + PoolSim.RADIUS
		local from = Vector3.new(white.x, y, white.z)
		local aim = Vector3.new(aimX, 0, aimZ)
		local far = PoolView.reach(balls, aimX, aimZ)
		line.Size = Vector3.new(0.05, 0.02, math.max(0.05, far))
		line.CFrame = felt.CFrame * CFrame.lookAt(from + aim * far / 2, from + aim * (far / 2 + 1))
		ring.CFrame = felt.CFrame * CFrame.new(from + aim * far) * CFrame.Angles(0, 0, math.rad(90))
		local back = 0.3 + power * 0.9
		stick.CFrame = felt.CFrame * CFrame.lookAt(from - aim * (back + 1.8) + Vector3.new(0, 0.25, 0), from + Vector3.new(0, 0.05, 0))
	end)
	view = { felt = felt, balls = balls, frame = frame, guides = { line, ring, stick }, link = link, inputs = inputs, before = before }
	task.delay(6, function()
		if help.Parent then
			help:Destroy()
		end
	end)
	-- walking away or jumping up ends the game
	task.spawn(function()
		while view and view.frame == frame do
			local character = game:GetService("Players").LocalPlayer.Character
			local root = if character then character:FindFirstChild("HumanoidRootPart") else nil
			if not root or not root:IsA("BasePart") or (root.Position - felt.Position).Magnitude > 13 then
				PoolView.close()
			end
			task.wait(0.3)
		end
	end)
end

function PoolView.start()
	Remotes.PoolPlay.OnClientEvent:Connect(function(felt: BasePart?, before: { number }, dx: number, dz: number, power: number)
		if felt then
			PoolView.play(felt, before, dx, dz, power)
		end
	end)
	game:GetService("Players").LocalPlayer.CharacterRemoving:Connect(PoolView.close)
end

return PoolView
