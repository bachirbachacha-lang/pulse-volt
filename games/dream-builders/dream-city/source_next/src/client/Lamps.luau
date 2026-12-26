--!strict
-- DREAM CITY: real shadows from the lamps that are close to you. Only the nearest few, because every one of them costs work.
local CollectionService = game:GetService("CollectionService")
local Workspace = game:GetService("Workspace")
local Quality = require(script.Parent.Quality)

local Lamps = {}

local MOST, REACH = 7, 70

function Lamps.start()
	local lamps: { [BasePart]: Light } = {}
	local function add(part: Instance)
		if part:IsA("BasePart") then
			local light = part:FindFirstChildWhichIsA("Light")
			if light then
				lamps[part] = light
			end
		end
	end
	for _, part in CollectionService:GetTagged("DreamLamp") do
		add(part)
	end
	CollectionService:GetInstanceAddedSignal("DreamLamp"):Connect(function(part)
		-- its light can arrive a moment later
		task.delay(0.5, add, part)
	end)
	CollectionService:GetInstanceRemovedSignal("DreamLamp"):Connect(function(part)
		lamps[part :: BasePart] = nil
	end)
	task.spawn(function()
		local shining: { [Light]: boolean } = {}
		while true do
			local camera = Workspace.CurrentCamera
			local near: { { light: Light, far: number } } = {}
			if camera and Quality.full() then
				local eye = camera.CFrame.Position
				for part, light in lamps do
					local far = (part.Position - eye).Magnitude
					if far < REACH and light.Enabled then
						table.insert(near, { light = light, far = far })
					end
				end
				table.sort(near, function(a, b)
					return a.far < b.far
				end)
			end
			local now: { [Light]: boolean } = {}
			for i = 1, math.min(MOST, #near) do
				now[near[i].light] = true
			end
			for light in shining do
				if not now[light] then
					light.Shadows = false
				end
			end
			for light in now do
				if not shining[light] then
					light.Shadows = true
				end
			end
			shining = now
			task.wait(0.6)
		end
	end)
end

return Lamps
