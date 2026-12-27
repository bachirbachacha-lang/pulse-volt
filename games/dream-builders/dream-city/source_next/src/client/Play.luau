--!strict
-- DREAM CITY: what your own character does in Dream Bay. Sliding, hanging on the zip line, surfing, skating, and looking through a telescope.
local ContextActionService = game:GetService("ContextActionService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local UserInputService = game:GetService("UserInputService")
local city = ReplicatedStorage:WaitForChild("DreamCity")
local Clock = require(city.Clock)
local RideMath = require(city.RideMath)
local Body = require(script.Parent.Body)
local Fx = require(script.Parent.Fx)
local Quality = require(script.Parent.Quality)
local Ui = require(script.Parent.Ui)
local Remotes = city.Remotes

local me = Players.LocalPlayer
local Play = {}
local SEA = -4

local function flat(v: Vector3): Vector3
	return Vector3.new(v.X, 0, v.Z)
end

-- where the player pushes the stick or presses the keys, as a direction in the world
local function wanted(): Vector3
	local push, camera = Body.push(), workspace.CurrentCamera
	if not push then
		local humanoid = Body.parts()
		return if humanoid then humanoid.MoveDirection else Vector3.zero
	end
	if not camera or push.Magnitude < 0.05 then
		return Vector3.zero
	end
	local ahead = flat(camera.CFrame.LookVector)
	if ahead.Magnitude < 0.01 then
		ahead = flat(camera.CFrame.UpVector)
	end
	ahead = ahead.Unit
	local right = ahead:Cross(Vector3.yAxis)
	local way = right * push.X - ahead * push.Z
	return if way.Magnitude > 1 then way.Unit else way
end

-- Slides and the zip line ---------------------------------------------------------------------------------------
local sliding = false
function Body.windows.slide(data)
	local mat: BasePart = data.mat
	local humanoid, root = Body.parts()
	local path = if mat then mat:GetAttribute("Path") else nil
	if not humanoid or not root or type(path) ~= "string" or sliding then
		return
	end
	sliding = true
	local way = RideMath.way(path, mat:GetAttribute("Speed") or 40)
	local frame, hang, sled = mat.CFrame, mat:GetAttribute("Hang") == true, mat:GetAttribute("Sled") == true
	local studs, speed, puff = 0, 14, 0
	humanoid.PlatformStand = true
	Fx.sound(mat, "wind", 1.4, 1.5)
	while studs < way.trip.length and humanoid.Health > 0 and root.Parent do
		local _, dt = RunService.Stepped:Wait()
		studs, speed = RideMath.slideStep(way, studs, speed, math.min(dt, 0.1))
		local at = frame:PointToWorldSpace(RideMath.tripAt(way.trip, studs))
		local look = frame:VectorToWorldSpace(RideMath.tripLook(way.trip, studs, 1.5))
		if hang then
			-- hang straight down, only the face looks along the rope
			local level = flat(look)
			root.CFrame = CFrame.lookAlong(at, if level.Magnitude > 0.01 then level.Unit else Vector3.zAxis) * CFrame.Angles(0.12, 0, 0)
		else
			root.CFrame = CFrame.lookAlong(at, look)
		end
		root.AssemblyLinearVelocity = look * speed
		root.AssemblyAngularVelocity = Vector3.zero
		puff += dt
		if sled and puff > 0.16 then
			-- the snow flies up behind a sledge
			puff = 0
			Fx.at(at - look * 2 - Vector3.new(0, 1.4, 0), "powder", if Quality.full() then 5 else 2)
		end
	end
	sliding = false
	local look = frame:VectorToWorldSpace(RideMath.tripLook(way.trip, way.trip.length - 1, 1.5))
	humanoid.PlatformStand = false
	if humanoid.Health > 0 and root.Parent then
		root.CFrame = CFrame.lookAlong(root.Position, if flat(look).Magnitude > 0.01 then flat(look).Unit else Vector3.zAxis)
		if mat:GetAttribute("Splash") then
			Fx.at(root.Position - Vector3.new(0, 1.5, 0), "splash", 90)
			root.AssemblyLinearVelocity = flat(look) * 16 + Vector3.new(0, 4, 0)
		elseif sled then
			Fx.at(root.Position - Vector3.new(0, 1.5, 0), "powder", 60)
			root.AssemblyLinearVelocity = flat(look) * 10
			humanoid:ChangeState(Enum.HumanoidStateType.GettingUp)
		else
			root.AssemblyLinearVelocity = flat(look) * 8
			humanoid:ChangeState(Enum.HumanoidStateType.GettingUp)
		end
	end
end

-- Surfing -------------------------------------------------------------------------------------------------------------
local surfing = false
function Body.windows.surf()
	local humanoid, root = Body.parts()
	if not humanoid or not root or surfing then
		return
	end
	surfing = true
	humanoid.PlatformStand = true
	local speed, heading = 0, math.atan2(-root.CFrame.LookVector.X, -root.CFrame.LookVector.Z)
	local jumped = false
	local jump = UserInputService.JumpRequest:Connect(function()
		jumped = true
	end)
	local dry, foam, started = 0, 0, os.clock()
	local rays = RaycastParams.new()
	rays.FilterDescendantsInstances = { me.Character :: any }
	while humanoid.Health > 0 and root.Parent and (not jumped or os.clock() - started < 0.6) do
		local _, step = RunService.Stepped:Wait()
		local dt = math.min(step, 0.1)
		local push = wanted()
		if push.Magnitude > 0.1 then
			local want = math.atan2(-push.X, -push.Z)
			heading += ((want - heading + math.pi) % (2 * math.pi) - math.pi) * math.min(1, 2.6 * dt)
			speed += (34 - speed) * math.min(1, 0.9 * dt)
		else
			speed += (6 - speed) * math.min(1, 0.5 * dt)
		end
		local turn = CFrame.Angles(0, heading, 0)
		local at = root.Position + turn.LookVector * speed * dt
		-- is there still water under the board?
		local hit = workspace:Raycast(Vector3.new(at.X, SEA + 3, at.Z), Vector3.new(0, -8, 0), rays)
		dry = if hit and hit.Material == Enum.Material.Water then 0 else dry + dt
		if dry > 0.25 then
			break
		end
		local t = Clock.now()
		local height = SEA + 3.1 + 0.22 * math.sin(t * 1.4) + 0.1 * math.sin(t * 2.9)
		-- stands sideways on the board, like a real surfer
		root.CFrame = CFrame.new(at.X, root.Position.Y + (height - root.Position.Y) * math.min(1, 8 * dt), at.Z) * turn * CFrame.Angles(0.03 * math.sin(t * 1.4), 0, 0.05 * math.sin(t * 1.1)) * CFrame.Angles(0, math.rad(-90), 0)
		root.AssemblyLinearVelocity = turn.LookVector * speed
		root.AssemblyAngularVelocity = Vector3.zero
		foam += dt
		if foam > 0.3 and speed > 12 then
			foam = 0
			Fx.at(at - turn.LookVector * 3 - Vector3.new(0, 2.9, 0), "foam", 5)
		end
	end
	jump:Disconnect()
	surfing = false
	humanoid.PlatformStand = false
	if humanoid.Health > 0 and root.Parent then
		humanoid:ChangeState(Enum.HumanoidStateType.GettingUp)
	end
	Remotes.Ask:FireServer("surf end")
end

-- Skating ------------------------------------------------------------------------------------------------------------------
local glide = Vector3.zero
local before: number?
local function skate(dt: number)
	local humanoid, root = Body.parts()
	local ice = Body.floor()
	local on = humanoid ~= nil and root ~= nil and me:GetAttribute("Skates") == true and ice ~= nil and ice:HasTag("DreamIce")
	if not on or not humanoid or not root then
		if before and humanoid then
			humanoid.WalkSpeed = before
		end
		before = nil
		glide = Vector3.zero
		return
	end
	if not before then
		before = humanoid.WalkSpeed
		humanoid.WalkSpeed = 27
	end
	-- slow to start and slow to stop: that is what ice feels like
	local want = wanted()
	glide = glide:Lerp(want, 1 - math.exp(-(if want.Magnitude > 0.1 then 1.5 else 0.7) * dt))
	humanoid:Move(if glide.Magnitude > 0.04 then glide else Vector3.zero, false)
end

-- Telescopes -----------------------------------------------------------------------------------------------------------------
function Body.windows.telescope(data)
	local tube: BasePart, camera = data.tube, workspace.CurrentCamera
	local _, root = Body.parts()
	if not tube or not camera or not root or Ui.screen:FindFirstChild("Telescope") then
		return
	end
	Ui.close()
	local make = Ui.make
	local view = make("Frame", { Name = "Telescope", BackgroundTransparency = 1, Size = UDim2.new(1, 0, 1, 60), Position = UDim2.fromOffset(0, -60) }, Ui.screen)
	-- a round picture in a black screen: a ring with a thick edge, and black bars around it
	local ring = make("Frame", { BackgroundTransparency = 1, AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.48), Size = UDim2.fromScale(0.86, 0.86) }, view)
	make("UIAspectRatioConstraint", { AspectRatio = 1 }, ring)
	make("UICorner", { CornerRadius = UDim.new(0.5, 0) }, ring)
	local edge = make("UIStroke", { Color = Color3.new(0, 0, 0), Thickness = 100 }, ring)
	local bars = {}
	for i = 1, 4 do
		bars[i] = make("Frame", { BackgroundColor3 = Color3.new(0, 0, 0) }, view)
	end
	local function fit()
		local size, all = ring.AbsoluteSize.X, view.AbsoluteSize
		local x, y = (all.X - size) / 2, all.Y * 0.48 - size / 2
		edge.Thickness = size * 0.22
		bars[1].Position, bars[1].Size = UDim2.fromOffset(0, 0), UDim2.fromOffset(x, all.Y)
		bars[2].Position, bars[2].Size = UDim2.fromOffset(x + size, 0), UDim2.fromOffset(x + 2, all.Y)
		bars[3].Position, bars[3].Size = UDim2.fromOffset(0, 0), UDim2.fromOffset(all.X, y)
		bars[4].Position, bars[4].Size = UDim2.fromOffset(0, y + size), UDim2.fromOffset(all.X, all.Y - y - size)
	end
	fit()
	ring:GetPropertyChangedSignal("AbsoluteSize"):Connect(fit)

	-- the big glass is at the end with the golden ring, on whatever side you stand
	local axis = tube.CFrame.XVector
	local gold = if tube.Parent then tube.Parent:FindFirstChild("Ring") else nil
	local front = if gold and gold:IsA("BasePart") then gold.Position - tube.Position else tube.Position - root.Position
	if axis:Dot(front) < 0 then
		axis = -axis
	end
	local eye = tube.Position + axis * (tube.Size.X / 2 + 0.6)
	local yaw, pitch, zoom = math.atan2(-axis.X, -axis.Z), 0.02, 24
	local nowYaw, nowPitch, nowZoom = yaw, pitch, 60
	local first, stopped = yaw, false
	local kind, field = camera.CameraType, camera.FieldOfView
	camera.CameraType = Enum.CameraType.Scriptable
	-- your own body is not in the picture, also when you stand in front of the glass
	local hidden: { [any]: number } = {}
	if me.Character then
		for _, part in me.Character:GetDescendants() do
			if part:IsA("BasePart") or part:IsA("Decal") then
				hidden[part] = part.LocalTransparencyModifier
				part.LocalTransparencyModifier = 1
			end
		end
	end

	local function turn(dx: number, dy: number)
		local step = zoom / 24 * 0.14
		yaw = math.clamp(yaw + dx * step, first - 1.5, first + 1.5)
		pitch = math.clamp(pitch + dy * step, -0.5, 0.7)
	end
	local function closer()
		zoom = if zoom > 20 then 14 elseif zoom > 10 then 8 else 24
	end
	local row = make("Frame", { BackgroundTransparency = 1, AnchorPoint = Vector2.new(0.5, 1), Position = UDim2.new(0.5, 0, 1, -16), Size = UDim2.fromOffset(468, 54), ZIndex = 5 }, view)
	local names: { { any } } = { { "Left", 1, 0 }, { "Right", -1, 0 }, { "Up", 0, 1 }, { "Down", 0, -1 } }
	for i, one in names do
		Ui.button(row, one[1], UDim2.fromOffset((i - 1) * 78, 0), UDim2.fromOffset(72, 54), function()
			turn(one[2], one[3])
		end, { ZIndex = 6 })
	end
	Ui.button(row, "Closer", UDim2.fromOffset(4 * 78, 0), UDim2.fromOffset(72, 54), closer, { ZIndex = 6, TextColor3 = Ui.look.gold })
	Ui.button(row, "Stop", UDim2.fromOffset(5 * 78, 0), UDim2.fromOffset(72, 54), function()
		stopped = true
	end, { ZIndex = 6 })
	-- keys, and sliding with a finger or the mouse
	local drag: Vector2?
	local links = {
		UserInputService.InputBegan:Connect(function(input)
			if input.UserInputType == Enum.UserInputType.MouseButton1 or input.UserInputType == Enum.UserInputType.Touch then
				drag = Vector2.new(input.Position.X, input.Position.Y)
			elseif input.KeyCode == Enum.KeyCode.Left then
				turn(1, 0)
			elseif input.KeyCode == Enum.KeyCode.Right then
				turn(-1, 0)
			elseif input.KeyCode == Enum.KeyCode.Up then
				turn(0, 1)
			elseif input.KeyCode == Enum.KeyCode.Down then
				turn(0, -1)
			end
		end),
		UserInputService.InputChanged:Connect(function(input)
			if drag and (input.UserInputType == Enum.UserInputType.MouseMovement or input.UserInputType == Enum.UserInputType.Touch) then
				local here = Vector2.new(input.Position.X, input.Position.Y)
				local by = here - drag
				drag = here
				yaw = math.clamp(yaw + by.X * 0.0022 * zoom / 24, first - 1.5, first + 1.5)
				pitch = math.clamp(pitch + by.Y * 0.0022 * zoom / 24, -0.5, 0.7)
			end
		end),
		UserInputService.InputEnded:Connect(function(input)
			if input.UserInputType == Enum.UserInputType.MouseButton1 or input.UserInputType == Enum.UserInputType.Touch then
				drag = nil
			end
		end),
	}
	local from = root.Position
	while not stopped and root.Parent and (root.Position - from).Magnitude < 5 do
		local dt = RunService.RenderStepped:Wait()
		local u = 1 - math.exp(-7 * dt)
		nowYaw += (yaw - nowYaw) * u
		nowPitch += (pitch - nowPitch) * u
		nowZoom += (zoom - nowZoom) * u
		-- hands are never perfectly still
		local t = os.clock()
		camera.CFrame = CFrame.new(eye) * CFrame.Angles(0, nowYaw + 0.0015 * math.sin(t * 1.3), 0) * CFrame.Angles(nowPitch + 0.0012 * math.sin(t * 1.9), 0, 0)
		camera.FieldOfView = nowZoom
	end
	for _, link in links do
		link:Disconnect()
	end
	for part, was in hidden do
		part.LocalTransparencyModifier = was
	end
	view:Destroy()
	camera.CameraType = if kind == Enum.CameraType.Scriptable then Enum.CameraType.Custom else kind
	camera.FieldOfView = field
end

-- Bowling: an arrow swings over the lane. Press at the right moment ------------------------------------------------------------
local AIM = 41 -- the arrow has this many places, the middle one is 21
function Body.windows.bowl(data)
	local lane: BasePart = data.lane
	if not lane or Ui.screen:FindFirstChild("Bowling") then
		return
	end
	Ui.close()
	local make = Ui.make
	local card = make("Frame", { Name = "Bowling", BackgroundColor3 = Ui.look.card, BackgroundTransparency = 0.06, AnchorPoint = Vector2.new(0.5, 1), Position = UDim2.new(0.5, 0, 1, -20), Size = UDim2.fromOffset(380, 132) }, Ui.screen)
	Ui.round(card, 14)
	make("UIStroke", { Color = Ui.look.gold, Transparency = 0.45, Thickness = 1.5 }, card)
	Ui.words(card, data.title, UDim2.fromOffset(16, 8), UDim2.new(1, -32, 0, 24), 18, { Font = Enum.Font.GothamBold, TextColor3 = Ui.look.gold })
	local bar = make("Frame", { BackgroundColor3 = Color3.fromRGB(214, 180, 132), Position = UDim2.fromOffset(20, 40), Size = UDim2.new(1, -40, 0, 22) }, card)
	Ui.round(bar, 8)
	make("Frame", { BackgroundColor3 = Ui.look.gold, AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.fromScale(0.5, 0), Size = UDim2.new(0.09, 0, 1, 0) }, bar)
	local mark = make("Frame", { BackgroundColor3 = Color3.fromRGB(226, 60, 76), AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Size = UDim2.fromOffset(12, 32), ZIndex = 3 }, bar)
	Ui.round(mark, 6)
	-- the same arrow on the lane itself
	local arrow = Instance.new("Part")
	arrow.Name = "AimArrow"
	arrow.Anchored, arrow.CanCollide, arrow.CanQuery, arrow.CanTouch, arrow.CastShadow = true, false, false, false, false
	arrow.Material, arrow.Color = Enum.Material.Neon, Color3.fromRGB(255, 110, 120)
	arrow.Transparency = 0.3
	arrow.Size = Vector3.new(0.3, 0.05, 9)
	arrow.Parent = workspace
	local u, over = 0, false
	local started = os.clock()
	local function throw()
		if over or os.clock() - started < 0.35 then
			return
		end
		over = true
		Remotes.Answer:FireServer(data.token, math.clamp(math.round((u + 1) / 2 * (AIM - 1)) + 1, 1, AIM))
	end
	Ui.button(card, "Throw!", UDim2.new(0.5, -80, 0, 76), UDim2.fromOffset(160, 46), throw, { TextColor3 = Ui.look.gold })
	ContextActionService:BindActionAtPriority("DreamCityBowl", function(_, state)
		if state == Enum.UserInputState.Begin then
			throw()
		end
		return Enum.ContextActionResult.Sink
	end, false, 3000, Enum.KeyCode.Space, Enum.KeyCode.E, Enum.KeyCode.ButtonA, Enum.KeyCode.ButtonX)
	local _, root = Body.parts()
	local from = if root then root.Position else Vector3.zero
	local half = lane.Size.X / 2 - 0.5
	local line = lane.CFrame * CFrame.new(0, lane.Size.Y / 2 + 0.05, lane.Size.Z / 2 - 6)
	while not over and root and root.Parent and (root.Position - from).Magnitude < 14 and os.clock() - started < 40 do
		RunService.RenderStepped:Wait()
		u = math.sin((os.clock() - started) * 2.3)
		mark.Position = UDim2.fromScale(0.5 + 0.47 * u, 0.5)
		arrow.CFrame = line * CFrame.new(u * half, 0, 0)
	end
	ContextActionService:UnbindAction("DreamCityBowl")
	arrow:Destroy()
	card:Destroy()
end

-- Poses that everybody sees ---------------------------------------------------------------------------------------------------------
-- The server writes the name of the pose on the player. Every device bends the arms and legs by itself.
type Bend = { [string]: CFrame }
local function bend(x: number, y: number?, z: number?): CFrame
	return CFrame.Angles(math.rad(x), math.rad(y or 0), math.rad(z or 0))
end
local POSES: { [string]: (t: number, quick: number) -> Bend } = {
	slide = function(t)
		local wave = 9 * math.sin(t * 7)
		return { LeftHip = bend(82, 0, 5), RightHip = bend(82, 0, -5), LeftKnee = bend(-8), RightKnee = bend(-8), LeftShoulder = bend(158 + wave, 0, -14), RightShoulder = bend(158 - wave, 0, 14), LeftElbow = bend(8), RightElbow = bend(8), Waist = bend(6), Neck = bend(4) }
	end,
	hang = function(t)
		local kick = 13 * math.sin(t * 3.2)
		return { LeftShoulder = bend(176, 0, -6), RightShoulder = bend(176, 0, 6), LeftElbow = bend(2), RightElbow = bend(2), LeftHip = bend(14 + kick), RightHip = bend(14 - kick), LeftKnee = bend(-32), RightKnee = bend(-32), Waist = bend(0), Neck = bend(8) }
	end,
	surf = function(t)
		local sway = 6 * math.sin(t * 1.4)
		return { LeftHip = bend(24, 0, -20), RightHip = bend(24, 0, 20), LeftKnee = bend(-44), RightKnee = bend(-44), LeftShoulder = bend(14, 0, -78 + sway), RightShoulder = bend(14, 0, 78 + sway), LeftElbow = bend(14), RightElbow = bend(14), Waist = bend(-10, 0, sway), Neck = bend(0, 62, 0) }
	end,
	skate = function(t, quick)
		local push = math.sin(t * 5.4)
		local left, right = math.max(0, push) * quick, math.max(0, -push) * quick
		return { LeftHip = bend(18 - 40 * left, 0, -26 * left), RightHip = bend(18 - 40 * right, 0, 26 * right), LeftKnee = bend(-26 - 14 * left), RightKnee = bend(-26 - 14 * right), LeftShoulder = bend(26 * push * quick, 0, -30 - 14 * quick), RightShoulder = bend(-26 * push * quick, 0, 30 + 14 * quick), LeftElbow = bend(26), RightElbow = bend(26), Waist = bend(-16 * quick, 0, 6 * push * quick), Neck = bend(12 * quick) }
	end,
}

-- the joints of a character by their name. New characters may use another kind of joint, both can be bent.
type Joints = { [string]: any }
local joints: { [Model]: Joints } = setmetatable({}, { __mode = "k" }) :: any
local function jointsOf(character: Model): Joints
	local known = joints[character]
	if known and next(known) ~= nil then
		return known
	end
	local found: Joints = {}
	for _, thing in character:GetDescendants() do
		if thing:IsA("Motor6D") or thing.ClassName == "AnimationConstraint" then
			found[thing.Name] = thing
		end
	end
	joints[character] = found
	return found
end

local function poses()
	local camera, t = workspace.CurrentCamera, os.clock()
	if not camera then
		return
	end
	for _, player in Players:GetPlayers() do
		local character = player.Character
		local root = if character then character:FindFirstChild("HumanoidRootPart") else nil
		if character and root and root:IsA("BasePart") and (root.Position - camera.CFrame.Position).Magnitude < 260 then
			local name, quick = player:GetAttribute("Pose"), 0
			if not name and player:GetAttribute("Skates") then
				-- skating: only while you are gliding over the ice
				local humanoid = character:FindFirstChildOfClass("Humanoid")
				quick = math.clamp(flat(root.AssemblyLinearVelocity).Magnitude / 14, 0, 1)
				if humanoid and humanoid.FloorMaterial == Enum.Material.Ice and quick > 0.1 then
					name = "skate"
				end
			end
			local make = if name then POSES[name] else nil
			if make then
				local all = jointsOf(character)
				for joint, turn in make(t, quick) do
					local thing = all[joint]
					if thing then
						thing.Transform = turn
					end
				end
			end
		end
	end
end

function Play.start()
	RunService:BindToRenderStep("DreamCitySkate", Enum.RenderPriority.Input.Value + 2, skate)
	RunService.Stepped:Connect(poses)
end

return Play
