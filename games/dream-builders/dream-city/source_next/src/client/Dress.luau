--!strict
-- DREAM CITY: draws the people of the city nicely on this device: round bodies, faces, hair, work clothes.
-- The server only sends a plain body with a name and a job. Far away people keep the plain body, so phones stay fast.
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Workspace = game:GetService("Workspace")
local Folk = require(ReplicatedStorage:WaitForChild("DreamCity").Folk)
local Quality = require(script.Parent.Quality)

local Dress = {}

local NEAR, FAR = 120, 170 -- dressed when closer than this, plain again when further away than that
local MOST, FEW = 28, 9 -- never more dressed people than this at the same time: with full effects, with light effects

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

function Dress.start()
	local dressed: { [Instance]: boolean } = {}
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
