--!strict
-- DREAM CITY: what your own character does. Running on a treadmill, bouncing, sliding down the pole, getting up and dancing.
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local UserInputService = game:GetService("UserInputService")
local Remotes = ReplicatedStorage:WaitForChild("DreamCity").Remotes
local Fx = require(script.Parent.Fx)

local me = Players.LocalPlayer
local Body = {}

function Body.parts(): (Humanoid?, BasePart?)
	local character = me.Character
	local humanoid = if character then character:FindFirstChildOfClass("Humanoid") else nil
	local root = if character then character:FindFirstChild("HumanoidRootPart") else nil
	if humanoid and humanoid.Health > 0 and root and root:IsA("BasePart") then
		return humanoid, root
	end
	return nil, nil
end

local parts = Body.parts

-- the usable part right under your feet
local function under(root: BasePart, reach: number): BasePart?
	local rays = RaycastParams.new()
	rays.FilterDescendantsInstances = { me.Character :: any }
	rays.RespectCanCollide = true -- only what you can stand on, not the painted lines on the ice
	local hit = workspace:Raycast(root.Position, Vector3.new(0, -reach, 0), rays)
	return if hit and hit.Instance:IsA("BasePart") and (hit.Instance:GetAttribute("Use") or hit.Instance:HasTag("DreamIce")) then hit.Instance else nil
end

-- what the player is pressing, from the normal Roblox controls
local stick: any
function Body.push(): Vector3?
	if stick == nil then
		local ok, found = pcall(function()
			local playerScripts = me:FindFirstChild("PlayerScripts")
			local module = if playerScripts then playerScripts:FindFirstChild("PlayerModule") else nil
			return (require(module :: any) :: any):GetControls()
		end)
		stick = if ok and found then found else false
	end
	if not stick then
		return nil
	end
	local ok, move = pcall(function()
		return stick:GetMoveVector()
	end)
	return if ok then move else nil
end
local function pushing(): boolean
	local move = Body.push()
	return move ~= nil and move.Magnitude > 0.2
end

local floor: BasePart?
-- the part under your feet that has something special: a treadmill, a trampoline, the ice
function Body.floor(): BasePart?
	return floor
end
local lastBounce = 0

function Body.start()
	-- look at the floor ten times a second
	task.spawn(function()
		while true do
			local humanoid, root = parts()
			floor = if humanoid and root and humanoid.FloorMaterial ~= Enum.Material.Air then under(root, 5) else nil
			task.wait(0.1)
		end
	end)
	-- trampolines
	RunService.Heartbeat:Connect(function()
		local humanoid, root = parts()
		if not humanoid or not root or os.clock() - lastBounce < 0.35 or root.AssemblyLinearVelocity.Y > 5 then
			return
		end
		local bed = under(root, humanoid.HipHeight + root.Size.Y / 2 + 0.8)
		if bed and bed:GetAttribute("Use") == "bounce" then
			lastBounce = os.clock()
			local v = root.AssemblyLinearVelocity
			humanoid:ChangeState(Enum.HumanoidStateType.Freefall)
			root.AssemblyLinearVelocity = Vector3.new(v.X, 78, v.Z)
			Fx.run("hop", bed)
		end
	end)
	-- treadmills: you run on the spot until you walk away yourself
	RunService:BindToRenderStep("DreamCityTreadmill", Enum.RenderPriority.Input.Value + 1, function()
		local belt = floor
		if not belt or belt:GetAttribute("Use") ~= "belt" or (belt:GetAttribute("Speed") or 0) == 0 then
			return
		end
		local humanoid, root = parts()
		if not humanoid or not root or pushing() then
			return
		end
		local ahead = -belt.CFrame.LookVector
		local offset = belt.CFrame:PointToObjectSpace(root.Position)
		-- run exactly as fast as the belt, and drift gently back to its middle
		local speed = belt:GetAttribute("Speed") + offset.Z * -2.5
		local side = belt.CFrame.RightVector * math.clamp(-offset.X * 0.12, -0.2, 0.2)
		humanoid:Move(ahead * math.clamp(speed / math.max(1, humanoid.WalkSpeed), 0, 1) + side, false)
	end)
	-- jump means: get up
	local lastAsk = 0
	UserInputService.JumpRequest:Connect(function()
		if me:GetAttribute("Resting") and os.clock() - lastAsk > 0.5 then
			lastAsk = os.clock()
			Remotes.GetUp:FireServer()
		end
	end)
end

-- Things the server asks this character to do ---------------------------------------------------------
Body.windows = {} :: { [string]: (data: any) -> () }

function Body.windows.emote(data)
	local character = me.Character
	local animate = if character then character:FindFirstChild("Animate") else nil
	local play = if animate then animate:FindFirstChild("PlayEmote") else nil
	if play and play:IsA("BindableFunction") then
		pcall(function()
			play:Invoke(data.name)
		end)
	end
end

function Body.windows.pole(data)
	local humanoid, root = parts()
	if not humanoid or not root then
		return
	end
	-- wait until the server has put us on the pole
	local started = os.clock()
	while (root.Position - Vector3.new(data.x, root.Position.Y, data.z)).Magnitude > 2 and os.clock() - started < 1 do
		task.wait()
	end
	humanoid.PlatformStand = true
	started = os.clock()
	while root.Position.Y > data.floor + 0.2 and os.clock() - started < 4 and humanoid.Health > 0 do
		root.AssemblyLinearVelocity = Vector3.new(0, -15, 0)
		root.AssemblyAngularVelocity = Vector3.new(0, 1.5, 0)
		RunService.Heartbeat:Wait()
	end
	root.AssemblyLinearVelocity = Vector3.zero
	humanoid.PlatformStand = false
	humanoid:ChangeState(Enum.HumanoidStateType.GettingUp)
end

return Body
