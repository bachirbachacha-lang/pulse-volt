--!strict
-- DREAM CITY: draws the people of the city nicely on this device: round bodies, faces, hair, work clothes.
-- The server only sends a plain body with a name and a job. Far away people keep the plain body, so phones stay fast.
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")
local city = ReplicatedStorage:WaitForChild("DreamCity")
local Folk = require(city.Folk)
local Umbrella = require(city.Umbrella)
local Quality = require(script.Parent.Quality)

local Dress = {}

local NEAR, FAR = 120, 170 -- dressed when closer than this, plain again when further away than that
local MOST, FEW = 28, 9 -- never more dressed people than this at the same time: with full effects, with light effects
local UMBRELLAS, SOME = 12, 3 -- the same for open umbrellas

local function word(model: Instance, name: string, other: string): string
	local value = model:GetAttribute(name)
	return if type(value) == "string" and value ~= "" then value else other
end

local function ready(model: Instance): BasePart?
	if model:IsA("Model") and model:GetAttribute("Person") == true and model:FindFirstChild("RightFoot") and model:FindFirstChild("RightHand") and model:FindFirstChild("LeftFoot") then
		local head = model:FindFirstChild("Head")
		return if head and head:IsA("BasePart") then head else nil
	end
	return nil
end

-- Umbrellas ----------------------------------------------------------------------------------------------------------
type Open = { folder: Folder, joints: Umbrella.Joints }
local open: { [Instance]: Open } = {}

local function jointsOf(model: Model): Umbrella.Joints
	local found: Umbrella.Joints = {}
	for _, thing in model:GetDescendants() do
		if thing:IsA("Motor6D") or thing.ClassName == "AnimationConstraint" then
			found[thing.Name] = thing
		end
	end
	return found
end

local function close(model: Instance)
	local one = open[model]
	open[model] = nil
	if one then
		one.folder:Destroy()
	end
end

-- somebody who stands or walks under the open sky and has a hand free
local function getsWet(model: Model, rays: RaycastParams): boolean
	local pose, head = model:GetAttribute("Pose"), model:FindFirstChild("Head")
	if (pose ~= "stand" and pose ~= "walk") or word(model, "Role", "") == "Runner" or not head or not head:IsA("BasePart") then
		return false
	end
	rays.FilterDescendantsInstances = { model }
	return Workspace:Raycast(head.Position + Vector3.new(0, head.Size.Y, 0), Vector3.new(0, 90, 0), rays) == nil
end

local function unfold(model: Model)
	local torso, head = model:FindFirstChild("UpperTorso"), model:FindFirstChild("Head")
	if not torso or not torso:IsA("BasePart") or not head or not head:IsA("BasePart") then
		return
	end
	local folder = Instance.new("Folder")
	folder.Name = "Umbrella"
	local joints = jointsOf(model)
	local hand = Umbrella.hand(torso, joints).Position
	local over = Vector3.new(0, torso.Size.Y / 2 + head.Size.Y + 1.15, -0.1)
	local one, two = Umbrella.colours(model.Name)
	Umbrella.hang(folder, torso, Umbrella.lean(hand, over), Umbrella.pieces(one, two, (over - hand).Magnitude, if torso.Size.Y < 1.4 then 3.4 else 4.6, false), "Look")
	folder.Parent = model
	open[model] = { folder = folder, joints = joints }
end

local function umbrellas(dressed: { [Instance]: boolean })
	local rays = RaycastParams.new()
	rays.IgnoreWater = true
	while true do
		local weather = city:GetAttribute("Weather")
		local wet = weather == "rain" or weather == "storm"
		local count = 0
		for model in open do
			if not model.Parent or not dressed[model] or not wet then
				close(model)
			else
				count += 1
			end
		end
		if wet then
			for model in dressed do
				if model:IsA("Model") and model.Parent then
					local out = getsWet(model, rays)
					if open[model] and not out then
						close(model)
						count -= 1
					elseif out and not open[model] and count < (if Quality.full() then UMBRELLAS else SOME) then
						unfold(model)
						count += 1
						task.wait()
					end
				end
			end
		end
		task.wait(0.7)
	end
end

function Dress.start()
	local dressed: { [Instance]: boolean } = {}
	task.spawn(umbrellas, dressed)
	-- the arm with the umbrella stays up, whatever the rest of the body does
	RunService.PreSimulation:Connect(function()
		for _, one in open do
			Umbrella.bend(one.joints)
		end
	end)
	task.spawn(function()
		while true do
			local camera = Workspace.CurrentCamera
			if camera then
				local eye = camera.CFrame.Position
				local near: { { model: Model, far: number } } = {}
				local count = 0
				for _, model in Workspace:GetChildren() do
					local head = ready(model)
					if head then
						local far = (head.Position - eye).Magnitude
						if dressed[model] and model:FindFirstChild("Dressed") then
							if far > FAR then
								close(model)
								Folk.undress(model :: Model)
								dressed[model] = nil
							else
								count += 1
							end
						elseif far < NEAR then
							table.insert(near, { model = model :: Model, far = far })
						end
					end
				end
				for model in dressed do
					if not model.Parent then
						dressed[model] = nil
					end
				end
				-- the closest ones first, a few at a time so nothing stutters
				table.sort(near, function(a, b)
					return a.far < b.far
				end)
				for i = 1, math.min(3, #near, (if Quality.full() then MOST else FEW) - count) do
					local model = near[i].model
					local ok, problem = pcall(function()
						Folk.dress(model, Folk.look(model.Name, word(model, "Role", "Neighbour"), word(model, "Shirt", "#3a9a98"), word(model, "Pants", "#2f3237"), word(model, "Pose", "stand")))
					end)
					dressed[model] = true
					if not ok then
						warn("Dream City: could not dress " .. model.Name .. ". " .. tostring(problem))
					end
					task.wait()
				end
			end
			task.wait(0.3)
		end
	end)
end

return Dress
