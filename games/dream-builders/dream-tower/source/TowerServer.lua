--[[
	DREAM TOWER: doors, lifts and the automatic entrance.
	Runs on the server. Nothing here trusts the player's device: the server checks where the player really is.
	It only works on parts inside this model, so the model can be moved or copied.
]]
local Players = game:GetService("Players")
local TweenService = game:GetService("TweenService")

local tower = script.Parent
local DOOR_TIME = 0.6
local LIFT_DOOR_TIME = 1
local LIFT_OPEN_FOR = 8
local AUTO_DOOR_DISTANCE = 16

local function slideOrSwing(part, goal, seconds)
	local info = TweenInfo.new(seconds, Enum.EasingStyle.Quad, Enum.EasingDirection.InOut)
	TweenService:Create(part, info, { CFrame = goal }):Play()
end

local function rootOf(player)
	local character = player.Character
	return character and character:FindFirstChild("HumanoidRootPart")
end

local function isInside(zone, position)
	local p = zone.CFrame:PointToObjectSpace(position)
	local half = zone.Size / 2
	return math.abs(p.X) <= half.X and math.abs(p.Y) <= half.Y + 2 and math.abs(p.Z) <= half.Z
end

-- Room doors and balcony doors ------------------------------------------------
local function setUpDoor(leaf, kind)
	local closed = leaf.CFrame
	local opened
	if kind == "slide" then
		opened = closed * CFrame.new(leaf:GetAttribute("Slide"), 0, 0)
	else
		local hinge = leaf:GetAttribute("Hinge")
		local angle = math.rad(95) * leaf:GetAttribute("Swing") * math.sign(hinge)
		opened = closed * CFrame.new(hinge, 0, 0) * CFrame.Angles(0, angle, 0) * CFrame.new(-hinge, 0, 0)
	end

	local prompt = Instance.new("ProximityPrompt")
	prompt.ActionText = "Open"
	prompt.ObjectText = "Door"
	prompt.MaxActivationDistance = 8
	prompt.RequiresLineOfSight = false
	prompt.Parent = leaf

	local isOpen, busy = false, false
	prompt.Triggered:Connect(function()
		if busy then
			return
		end
		busy = true
		isOpen = not isOpen
		leaf.CanCollide = false
		slideOrSwing(leaf, if isOpen then opened else closed, DOOR_TIME)
		task.wait(DOOR_TIME)
		leaf.CanCollide = not isOpen
		prompt.ActionText = if isOpen then "Close" else "Open"
		busy = false
	end)
end

-- Lifts -----------------------------------------------------------------------
-- Every floor has its own cabin. Riding closes the doors, then moves everyone inside to the same spot in the other cabin.
local cabins = {}
local function cabinFor(shaft, level)
	local key = shaft .. "_" .. level
	if not cabins[key] then
		cabins[key] = { doors = {}, zone = nil, busy = false, opening = 0 }
	end
	return cabins[key]
end

local function moveLiftDoors(cabin, open)
	for _, door in ipairs(cabin.doors) do
		if not open then
			door.part.CanCollide = true
		end
		slideOrSwing(door.part, if open then door.opened else door.closed, LIFT_DOOR_TIME)
	end
	if open then
		task.delay(LIFT_DOOR_TIME * 0.5, function()
			for _, door in ipairs(cabin.doors) do
				door.part.CanCollide = false
			end
		end)
	end
end

local function openLift(cabin)
	cabin.opening = cabin.opening + 1
	local thisOpening = cabin.opening
	moveLiftDoors(cabin, true)
	task.delay(LIFT_OPEN_FOR, function()
		if cabin.opening == thisOpening and not cabin.busy then
			moveLiftDoors(cabin, false)
		end
	end)
end

local function ride(player, shaft, from, to)
	local start, finish = cabinFor(shaft, from), cabinFor(shaft, to)
	local root = rootOf(player)
	if not root or start.busy or not start.zone or not finish.zone or not isInside(start.zone, root.Position) then
		return
	end
	if from == to then
		openLift(start)
		return
	end
	start.busy = true
	start.opening = start.opening + 1
	moveLiftDoors(start, false)
	task.wait(LIFT_DOOR_TIME + 0.2)
	for _, rider in ipairs(Players:GetPlayers()) do
		local riderRoot = rootOf(rider)
		if riderRoot and isInside(start.zone, riderRoot.Position) then
			task.spawn(function()
				pcall(function()
					rider:RequestStreamAroundAsync(finish.zone.Position, 3)
				end)
			end)
		end
	end
	task.wait(1.2)
	for _, rider in ipairs(Players:GetPlayers()) do
		local riderRoot = rootOf(rider)
		if riderRoot and isInside(start.zone, riderRoot.Position) then
			local character = rider.Character
			character:PivotTo(finish.zone.CFrame * start.zone.CFrame:ToObjectSpace(character:GetPivot()))
		end
	end
	start.busy = false
	openLift(finish)
end

local function setUpCallButton(part, shaft, level)
	local prompt = Instance.new("ProximityPrompt")
	prompt.ActionText = "Call lift"
	prompt.ObjectText = "Lift " .. shaft
	prompt.MaxActivationDistance = 9
	prompt.RequiresLineOfSight = false
	prompt.Parent = part
	prompt.Triggered:Connect(function()
		local cabin = cabinFor(shaft, level)
		if not cabin.busy then
			openLift(cabin)
		end
	end)
end

local function setUpFloorButton(part, shaft, from, to)
	local click = Instance.new("ClickDetector")
	click.MaxActivationDistance = 12
	click.Parent = part
	click.MouseClick:Connect(function(player)
		ride(player, shaft, from, to)
	end)
end

-- Find everything -------------------------------------------------------------
local autoDoors = {}
for _, part in ipairs(tower:GetDescendants()) do
	if part:IsA("BasePart") then
		local kind = part:GetAttribute("Door")
		local role = part:GetAttribute("Lift")
		local shaft, level = part:GetAttribute("Shaft"), part:GetAttribute("Level")
		if kind == "hinge" or kind == "slide" then
			setUpDoor(part, kind)
		elseif kind == "lift" then
			table.insert(cabinFor(shaft, level).doors, { part = part, closed = part.CFrame, opened = part.CFrame * CFrame.new(part:GetAttribute("Slide"), 0, 0) })
		elseif kind == "auto" then
			table.insert(autoDoors, { part = part, closed = part.CFrame, opened = part.CFrame * CFrame.new(part:GetAttribute("Slide"), 0, 0) })
		elseif role == "zone" then
			cabinFor(shaft, level).zone = part
		elseif role == "call" then
			setUpCallButton(part, shaft, level)
		elseif role == "button" then
			setUpFloorButton(part, shaft, level, part:GetAttribute("GoTo"))
		end
	end
end

-- Front entrance opens by itself ------------------------------------------------
if #autoDoors > 0 then
	local centre = Vector3.zero
	for _, door in ipairs(autoDoors) do
		centre = centre + door.closed.Position / #autoDoors
	end
	local isOpen = false
	while tower.Parent do
		local someoneNear = false
		for _, player in ipairs(Players:GetPlayers()) do
			local root = rootOf(player)
			if root and (root.Position - centre).Magnitude < AUTO_DOOR_DISTANCE then
				someoneNear = true
			end
		end
		if someoneNear ~= isOpen then
			isOpen = someoneNear
			for _, door in ipairs(autoDoors) do
				door.part.CanCollide = not isOpen
				slideOrSwing(door.part, if isOpen then door.opened else door.closed, DOOR_TIME)
			end
		end
		task.wait(0.25)
	end
end
