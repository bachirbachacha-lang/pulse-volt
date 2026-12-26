--!strict
-- DREAM CITY: the people in the city. They only exist while a player is near, they talk, and some of them go for walks.
local CollectionService = game:GetService("CollectionService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local TweenService = game:GetService("TweenService")
local Workspace = game:GetService("Workspace")
local Config = require(ReplicatedStorage:WaitForChild("DreamCity").Config)
local Folk = require(ReplicatedStorage:WaitForChild("DreamCity").Folk)
local Kit = require(script.Parent.Kit)

local People = {}

export type Info = { Name: string, Role: string, Lines: { string }, Shirt: string, Pants: string, Pose: string, Path: { Vector3 }?, Place: CFrame }
type Person = { info: Info, model: Model?, seat: Seat?, line: number, talking: number, busy: boolean, gone: boolean }
local persons: { Person } = {}

-- movements that ship with Roblox
local MOVES = { idle = 507766388, walk = 507777826, run = 507767714, sit = 2506281703, wave = 507770239, dance = 507771019, dance2 = 507776043, cheer = 507770677, point = 507770453 }

local function pick<T>(list: { T }, name: string): T
	local n = 0
	for i = 1, #name do
		n += name:byte(i) * i
	end
	return list[n % #list + 1]
end

-- One plain body of every kind is made once and copied for everybody. The round shapes, faces and clothes are drawn by each
-- device (client module Dress, shared module Folk); here the body only gets its colours.
type Build = { HeightScale: number, WidthScale: number, DepthScale: number, HeadScale: number, BodyTypeScale: number, ProportionScale: number }
local BUILD: { [string]: Build } = {
	man = { HeightScale = 1, WidthScale = 0.84, DepthScale = 0.84, HeadScale = 0.95, BodyTypeScale = 0, ProportionScale = 0 },
	woman = { HeightScale = 0.96, WidthScale = 0.74, DepthScale = 0.76, HeadScale = 0.95, BodyTypeScale = 0, ProportionScale = 0 },
	child = { HeightScale = 0.74, WidthScale = 0.7, DepthScale = 0.7, HeadScale = 0.88, BodyTypeScale = 0, ProportionScale = 0 },
}
local bodies: { [string]: Model } = {}
local triedBody: { [string]: boolean } = {}
local function plainBody(kind: string): Model?
	if bodies[kind] or triedBody[kind] then
		return bodies[kind]
	end
	triedBody[kind] = true
	local description = Instance.new("HumanoidDescription")
	for name, value in BUILD[kind] :: any do
		(description :: any)[name] = value
	end
	local made, model = false, nil :: any
	for _, method in { "CreateHumanoidModelFromDescriptionAsync", "CreateHumanoidModelFromDescription" } do
		if not made then
			made, model = pcall(function()
				local maker = (Players :: any)[method]
				return maker(Players, description, Enum.HumanoidRigType.R15)
			end)
		end
	end
	if made and model then
		bodies[kind] = model
		model.Archivable = true
	else
		warn("Dream City: people could not be made. " .. tostring(model))
	end
	return bodies[kind]
end

local function paint(model: Model, info: Info, look: Folk.Look)
	local skin, shirt, pants = Color3.fromHex(look.skin), Color3.fromHex(look.shirt), Color3.fromHex(look.pants)
	local colours = model:FindFirstChildOfClass("BodyColors")
	if colours then
		colours.HeadColor3, colours.LeftArmColor3, colours.RightArmColor3 = skin, skin, skin
		colours.TorsoColor3, colours.LeftLegColor3, colours.RightLegColor3 = shirt, pants, pants
	end
	for _, part in model:GetChildren() do
		if part:IsA("BasePart") then
			local name = part.Name
			part.Color = if name:match("Torso") then shirt elseif name:match("Leg") or name:match("Foot") then pants else skin
		end
	end
	-- what every device needs to draw this person
	model:SetAttribute("Role", info.Role)
	model:SetAttribute("Shirt", info.Shirt)
	model:SetAttribute("Pants", info.Pants)
	model:SetAttribute("Pose", info.Pose)
	model:SetAttribute("Person", true)
end

local function play(humanoid: Humanoid, move: string, speed: number?): AnimationTrack?
	local animator = humanoid:FindFirstChildOfClass("Animator") or Instance.new("Animator")
	animator.Parent = humanoid
	local animation = Instance.new("Animation")
	animation.AnimationId = "rbxassetid://" .. MOVES[move]
	local ok, track = pcall(function()
		return animator:LoadAnimation(animation)
	end)
	if not ok then
		return nil
	end
	track.Looped = move ~= "wave" and move ~= "point"
	track:Play(0.2, 1, speed or 1)
	return track
end

local function nameTag(model: Model, info: Info)
	local head = model:FindFirstChild("Head")
	if head and head:IsA("BasePart") then
		local tag = Instance.new("BillboardGui")
		tag.Name = "NameTag"
		tag.Size = UDim2.fromScale(5, 1.3)
		tag.StudsOffsetWorldSpace = Vector3.new(0, 2, 0)
		tag.MaxDistance = 32
		tag.LightInfluence = 0
		for i, words in { info.Name, info.Role } do
			local label = Instance.new("TextLabel")
			label.Size = UDim2.fromScale(1, if i == 1 then 0.58 else 0.4)
			label.Position = UDim2.fromScale(0, if i == 1 then 0 else 0.6)
			label.BackgroundTransparency = 1
			label.Text = words
			label.TextScaled = true
			label.Font = if i == 1 then Enum.Font.GothamBold else Enum.Font.GothamMedium
			label.TextColor3 = if i == 1 then Color3.new(1, 1, 1) else Color3.fromRGB(255, 221, 140)
			label.TextStrokeTransparency = 0.6
			label.Parent = tag
		end
		tag.Parent = head
	end
end

local function say(person: Person, text: string)
	local head = if person.model then person.model:FindFirstChild("Head") else nil
	if not head then
		return
	end
	local old = head:FindFirstChild("Bubble")
	if old then
		old:Destroy()
	end
	local bubble = Instance.new("BillboardGui")
	bubble.Name = "Bubble"
	bubble.Size = UDim2.fromScale(math.clamp(#text * 0.2, 4, 10), if #text > 44 then 2.1 else 1.2)
	bubble.StudsOffsetWorldSpace = Vector3.new(0, 4, 0)
	bubble.MaxDistance = 60
	bubble.LightInfluence = 0
	local label = Instance.new("TextLabel")
	label.Size = UDim2.fromScale(1, 1)
	label.BackgroundColor3 = Color3.new(1, 1, 1)
	label.TextColor3 = Color3.fromRGB(28, 30, 38)
	label.Font = Enum.Font.GothamMedium
	label.TextScaled = true
	label.TextWrapped = true
	label.Text = text
	label.Parent = bubble
	local corner = Instance.new("UICorner")
	corner.CornerRadius = UDim.new(0.28, 0)
	corner.Parent = label
	local pad = Instance.new("UIPadding")
	pad.PaddingLeft, pad.PaddingRight, pad.PaddingTop, pad.PaddingBottom = UDim.new(0.05, 0), UDim.new(0.05, 0), UDim.new(0.12, 0), UDim.new(0.12, 0)
	pad.Parent = label
	bubble.Parent = head
	person.talking += 1
	local this = person.talking
	task.delay(5, function()
		if person.talking == this and bubble.Parent then
			bubble:Destroy()
		end
	end)
end

local function talk(player: Player, person: Person)
	local model, info = person.model, person.info
	if not model then
		return
	end
	person.line = person.line % #info.Lines + 1
	say(person, info.Lines[person.line])
	local humanoid, root, theirs = model:FindFirstChildOfClass("Humanoid"), model:FindFirstChild("HumanoidRootPart"), Kit.root(player)
	if humanoid and root and root:IsA("BasePart") and theirs and info.Pose == "stand" and root.Anchored then
		local to = Vector3.new(theirs.Position.X, root.Position.Y, theirs.Position.Z)
		if (to - root.Position).Magnitude > 0.5 then
			TweenService:Create(root, TweenInfo.new(0.35), { CFrame = CFrame.lookAt(root.Position, to) }):Play()
		end
		play(humanoid, if person.line == 1 then "wave" else "point")
	end
end

-- Walking ---------------------------------------------------------------------------------------------------
local function stroll(person: Person, humanoid: Humanoid, root: BasePart, points: { Vector3 })
	local at = 1
	while person.model and person.model.Parent do
		local goal = points[at]
		local started = os.clock()
		while person.model and person.model.Parent do
			local flat = Vector3.new(goal.X, root.Position.Y, goal.Z)
			if (flat - root.Position).Magnitude < 2.5 or os.clock() - started > 60 then
				break
			end
			local bubble = person.model:FindFirstChild("Bubble", true)
			humanoid:MoveTo(if bubble then root.Position else flat)
			task.wait(0.5)
		end
		at = at % #points + 1
	end
end

local function appear(person: Person)
	local info = person.info
	local look = Folk.look(info.Name, info.Role, info.Shirt, info.Pants, info.Pose)
	local plain = plainBody(look.kind)
	if not plain or person.model then
		return
	end
	local seat: Seat?
	if info.Pose == "sit" then
		local best = 4.5
		for _, part in Workspace:GetPartBoundsInRadius(info.Place.Position + Vector3.new(0, 1.5, 0), 5) do
			if part:IsA("Seat") and not part.Occupant then
				local d = (part.Position - info.Place.Position).Magnitude
				if d < best then
					seat, best = part, d
				end
			end
		end
		if not seat then
			return
		end
	end
	local model = plain:Clone()
	model.Name = info.Name
	person.model = model
	local humanoid, root = model:FindFirstChildOfClass("Humanoid"), model:FindFirstChild("HumanoidRootPart")
	if not humanoid or not root or not root:IsA("BasePart") then
		model:Destroy()
		person.model = nil
		return
	end
	humanoid.DisplayDistanceType = Enum.HumanoidDisplayDistanceType.None
	humanoid.HealthDisplayType = Enum.HumanoidHealthDisplayType.AlwaysOff
	humanoid.BreakJointsOnDeath = false
	paint(model, info, look)
	nameTag(model, info)
	-- feet on the ground: half of the middle part, plus the legs
	model:PivotTo(info.Place * CFrame.new(0, root.Size.Y / 2 + humanoid.HipHeight, 0))
	local walking = info.Pose == "walk" and info.Path ~= nil
	root.Anchored = not walking and seat == nil
	model.ModelStreamingMode = Enum.ModelStreamingMode.Atomic
	model.Parent = Workspace
	Kit.prompt(root, "Talk", info.Name, function(player)
		talk(player, person)
	end, { distance = 9 })
	if seat then
		play(humanoid, "sit")
		seat:Sit(humanoid)
		person.seat = seat
	elseif walking then
		local running = info.Role == "Runner"
		humanoid.WalkSpeed = if running then 14 else 7
		play(humanoid, if running then "run" else "walk", if running then 0.9 else 0.8)
		root:SetNetworkOwner(nil)
		root:AddTag("DreamWalker") -- the cars in the streets stop for them
		task.spawn(stroll, person, humanoid, root, info.Path :: { Vector3 })
	else
		play(humanoid, if info.Pose == "dance" then pick({ "dance", "dance2" }, info.Name) elseif info.Pose == "cheer" then "cheer" else "idle")
	end
end

local function vanish(person: Person)
	local model, seat = person.model, person.seat
	person.model, person.seat = nil, nil
	-- get up first, so the chair is really free again
	local weld = if seat then seat:FindFirstChild("SeatWeld") else nil
	local sitter = if weld and weld:IsA("Weld") then weld.Part1 else nil
	if weld and model and sitter and sitter:IsDescendantOf(model) then
		weld:Destroy()
	end
	if model then
		model:Destroy()
	end
end

-- somebody extra, for a party. Returns the person, so the party can send them home again.
function People.add(info: Info): any
	local person: Person = { info = info, model = nil, seat = nil, line = 0, talking = 0, busy = false, gone = false }
	table.insert(persons, person)
	return person
end
function People.remove(person: any)
	local i = table.find(persons, person)
	if i then
		table.remove(persons, i)
	end
	person.gone = true
	vanish(person)
end

function People.start()
	if not Config.People then
		return
	end
	for _, spot in CollectionService:GetTagged("DreamUse") do
		if spot:GetAttribute("Use") == "npc" and spot:IsA("BasePart") then
			local path: { Vector3 }?
			local text = spot:GetAttribute("Path")
			if text and text ~= "" then
				local points = {}
				for _, pair in text:split("|") do
					local xz = pair:split(",")
					table.insert(points, Vector3.new(tonumber(xz[1]) or 0, spot.Position.Y, tonumber(xz[2]) or 0))
				end
				path = points
			end
			People.add({
				Name = spot:GetAttribute("Name"),
				Role = spot:GetAttribute("Role"),
				Lines = spot:GetAttribute("Lines"):split("|"),
				Shirt = spot:GetAttribute("Shirt"),
				Pants = spot:GetAttribute("Pants"),
				Pose = spot:GetAttribute("Pose"),
				Path = path,
				Place = spot.CFrame * CFrame.new(0, -spot.Size.Y / 2, 0),
			})
		end
	end
	task.spawn(function()
		while true do
			local wanted: { { person: Person, far: number } } = {}
			for _, person in persons do
				local model = person.model
				local root = if model then model:FindFirstChild("HumanoidRootPart") else nil
				local here = if root and root:IsA("BasePart") then root.Position else person.info.Place.Position
				if model and (not model.Parent or here.Y < -60 or #Kit.around(here, Config.PeopleVanish) == 0) then
					vanish(person)
				elseif not model and not person.busy then
					local far = Kit.howFar(person.info.Place.Position)
					if far < Config.PeopleAppear then
						table.insert(wanted, { person = person, far = far })
					end
				end
			end
			-- a few at a time, and the closest ones first
			table.sort(wanted, function(a, b)
				return a.far < b.far
			end)
			for i = 1, math.min(4, #wanted) do
				local person = wanted[i].person
				person.busy = true
				task.spawn(function()
					local ok, problem: any = pcall(appear :: any, person)
					person.busy = false
					if not ok then
						warn("Dream City: " .. person.info.Name .. " could not come. " .. tostring(problem))
						vanish(person)
					elseif person.gone then
						vanish(person)
					end
				end)
			end
			task.wait(0.4)
		end
	end)
end

return People
