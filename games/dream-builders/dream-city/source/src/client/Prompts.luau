--!strict
-- DREAM CITY: hides the "press E" signs of things that are behind a wall, under the floor or in the next flat.
-- Only what this player sees changes. The server still checks the distance by itself.
local CollectionService = game:GetService("CollectionService")
local Players = game:GetService("Players")

local Prompts = {}

local WALLS = {
	Wall = true,
	OuterWall = true,
	Partition = true,
	PartyWall = true,
	FeatureWall = true,
	CubicleWall = true,
	CourtyardWall = true,
	ClimbWall = true,
	WallPanel = true,
	CorePanel = true,
	CabinSide = true,
	CabinBack = true,
	CabinCeiling = true,
	HallCeiling = true,
	DropCeiling = true,
	NightCeiling = true,
	Slab = true,
	RoofDeck = true,
	RoofSlope = true,
}
function Prompts.isWall(name: string): boolean
	return WALLS[name] == true or name:sub(-6) == " floor"
end

-- a sign hangs on a part, or on a spot below it when the thing itself is high up
function Prompts.placeOf(thing: Instance): Vector3?
	return if thing:IsA("BasePart") then thing.Position elseif thing:IsA("Attachment") then thing.WorldPosition else nil
end

-- is there nothing solid between two points? Tables, lamps and people do not count, only walls and floors.
function Prompts.clear(from: Vector3, thing: Instance, character: Instance?): boolean
	local way = (Prompts.placeOf(thing) or from) - from
	local long = way.Magnitude
	if long < 1.5 then
		return true
	end
	-- stop a little earlier: a light switch sits inside the wall it belongs to
	local goal = from + way * ((long - 0.9) / long)
	local rays = RaycastParams.new()
	rays.IgnoreWater = true
	local skip: { Instance } = { if thing:IsA("Attachment") and thing.Parent then thing.Parent else thing }
	if character then
		table.insert(skip, character)
	end
	for _ = 1, 8 do
		rays.FilterDescendantsInstances = skip
		local hit = workspace:Raycast(from, goal - from, rays)
		if not hit then
			return true
		end
		if Prompts.isWall(hit.Instance.Name) then
			return false
		end
		table.insert(skip, hit.Instance)
	end
	return true
end

local true_: { [ProximityPrompt]: number } = setmetatable({}, { __mode = "k" }) :: any
local function look(thing: Instance, place: Vector3, eye: Vector3, root: Vector3, character: Instance)
	local seen: boolean?
	for _, prompt in thing:GetChildren() do
		if prompt:IsA("ProximityPrompt") then
			-- remember how far this prompt really reaches
			local reach = true_[prompt] or prompt.MaxActivationDistance
			true_[prompt] = reach
			local near = (place - root).Magnitude < reach + 5
			if near and seen == nil then
				seen = Prompts.clear(eye, thing, character) or Prompts.clear(root, thing, character)
			end
			local want = if near and not seen then 0 else reach
			if prompt.MaxActivationDistance ~= want then
				prompt.MaxActivationDistance = want
			end
		end
	end
end

-- the signs in the neighbourhood. Only these are looked at five times a second, not the whole city.
local near: { Instance } = {}
local gathered: Vector3?
local function gather(at: Vector3)
	gathered = at
	near = {}
	for _, thing in CollectionService:GetTagged("DreamPrompt") do
		local place = Prompts.placeOf(thing)
		if place and (place - at).Magnitude < 80 then
			table.insert(near, thing)
		end
	end
end

function Prompts.start()
	local me = Players.LocalPlayer
	task.spawn(function()
		local round = 0
		while true do
			local character = me.Character
			local root = if character then character:FindFirstChild("HumanoidRootPart") else nil
			if character and root and root:IsA("BasePart") then
				local at = root.Position
				local eye = at + Vector3.new(0, 1.6, 0)
				if not gathered or (at - gathered).Magnitude > 40 or round % 10 == 0 then
					gather(at)
				end
				round += 1
				for _, thing in near do
					local place = Prompts.placeOf(thing)
					if place and (place - at).Magnitude < 32 then
						look(thing, place, eye, at, character)
					end
				end
			end
			task.wait(0.2)
		end
	end)
end

return Prompts
