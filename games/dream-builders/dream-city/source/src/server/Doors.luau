--!strict
-- DREAM CITY: doors, garage doors and lifts.
local CollectionService = game:GetService("CollectionService")
local Players = game:GetService("Players")
local Kit = require(script.Parent.Kit)

local Doors = {}

local DOOR_TIME = 0.6
local ROLLER_TIME = 2.2
local LIFT_DOOR_TIME = 1
local LIFT_OPEN_FOR = 8
local AUTO_DISTANCE = 11

type Door = { part: BasePart, closed: CFrame, opened: CFrame, size: Vector3, small: Vector3?, open: boolean, busy: boolean, time: number }

local function swing(part: BasePart): CFrame
	local hinge = part:GetAttribute("Hinge")
	local angle = math.rad(95) * part:GetAttribute("Swing") * math.sign(hinge)
	return part.CFrame * CFrame.new(hinge, 0, 0) * CFrame.Angles(0, angle, 0) * CFrame.new(-hinge, 0, 0)
end

local function setDoor(door: Door, open: boolean)
	if door.busy or door.open == open then
		return
	end
	door.busy, door.open = true, open
	door.part.CanCollide = false
	Kit.move(door.part, if open then door.opened else door.closed, door.time, if door.small then (if open then door.small else door.size) else nil)
	Kit.fx(if door.small then "roller" else "door", door.part, open, 60)
	task.wait(door.time)
	door.part.CanCollide = not open
	door.busy = false
end

local auto: { Door } = {}

local function setUpDoor(part: BasePart, kind: string)
	local closed = part.CFrame
	local door: Door = { part = part, closed = closed, opened = closed, size = part.Size, open = false, busy = false, time = DOOR_TIME }
	if kind == "slide" or kind == "auto" then
		door.opened = closed * CFrame.new(part:GetAttribute("Slide"), 0, 0)
	elseif kind == "roller" then
		door.time = ROLLER_TIME
		door.small = Vector3.new(part.Size.X, 0.8, part.Size.Z)
		door.opened = closed * CFrame.new(0, part.Size.Y / 2 - 0.4, 0)
	else
		door.opened = swing(part)
	end
	if kind == "auto" or part:GetAttribute("Auto") then
		table.insert(auto, door)
		return
	end
	Kit.prompt(part, "Open", if kind == "roller" then "Garage door" else "Door", function(_, prompt)
		setDoor(door, not door.open)
		prompt.ActionText = if door.open then "Close" else "Open"
	end, { distance = if kind == "roller" then 13 else 8 })
end

-- Lifts --------------------------------------------------------------------------
-- Every floor has its own cabin. A ride closes the doors, then moves everybody inside to the same spot in the other cabin.
type Cabin = { doors: { Door }, zone: BasePart?, busy: boolean, opening: number }
local cabins: { [string]: Cabin } = {}

local function cabinFor(bank: string, shaft: number, level: number): Cabin
	local key = bank .. "/" .. shaft .. "/" .. level
	local cabin = cabins[key]
	if not cabin then
		cabin = { doors = {}, zone = nil, busy = false, opening = 0 }
		cabins[key] = cabin
	end
	return cabin
end

local function inside(zone: BasePart, position: Vector3): boolean
	local p = zone.CFrame:PointToObjectSpace(position)
	local half = zone.Size / 2
	return math.abs(p.X) <= half.X and math.abs(p.Y) <= half.Y + 2 and math.abs(p.Z) <= half.Z
end

local function moveLiftDoors(cabin: Cabin, open: boolean)
	for _, door in cabin.doors do
		if not open then
			door.part.CanCollide = true
		end
		Kit.move(door.part, if open then door.opened else door.closed, LIFT_DOOR_TIME)
	end
	if open then
		task.delay(LIFT_DOOR_TIME * 0.5, function()
			for _, door in cabin.doors do
				door.part.CanCollide = false
			end
		end)
	end
end

local function openLift(cabin: Cabin)
	cabin.opening += 1
	local this = cabin.opening
	moveLiftDoors(cabin, true)
	if cabin.zone then
		Kit.fx("ding", cabin.zone, 5, 50)
	end
	task.delay(LIFT_OPEN_FOR, function()
		if cabin.opening == this and not cabin.busy then
			moveLiftDoors(cabin, false)
		end
	end)
end

function Doors.ride(player: Player, bank: string, shaft: number, from: number, to: number)
	local start, finish = cabinFor(bank, shaft, from), cabinFor(bank, shaft, to)
	local root = Kit.root(player)
	local startZone, finishZone = start.zone, finish.zone
	if not root or start.busy or not startZone or not finishZone or not inside(startZone, root.Position) then
		return
	end
	if from == to then
		openLift(start)
		return
	end
	start.busy = true
	start.opening += 1
	moveLiftDoors(start, false)
	task.wait(LIFT_DOOR_TIME + 0.2)
	for _, rider in Players:GetPlayers() do
		local riderRoot = Kit.root(rider)
		if riderRoot and inside(startZone, riderRoot.Position) then
			task.spawn(function()
				pcall(function()
					rider:RequestStreamAroundAsync(finishZone.Position, 3)
				end)
			end)
		end
	end
	task.wait(1.2)
	for _, rider in Players:GetPlayers() do
		local riderRoot, character = Kit.root(rider), rider.Character
		if riderRoot and character and inside(startZone, riderRoot.Position) then
			character:PivotTo(finishZone.CFrame * startZone.CFrame:ToObjectSpace(character:GetPivot()))
		end
	end
	start.busy = false
	openLift(finish)
end

local function setUpLift(part: BasePart)
	local bank, shaft, level = part:GetAttribute("Bank") or "", part:GetAttribute("Shaft"), part:GetAttribute("Level")
	local role = part:GetAttribute("Lift")
	local cabin = cabinFor(bank, shaft, level)
	if role == "door" then
		table.insert(cabin.doors, { part = part, closed = part.CFrame, opened = part.CFrame * CFrame.new(part:GetAttribute("Slide"), 0, 0), size = part.Size, open = false, busy = false, time = LIFT_DOOR_TIME })
	elseif role == "zone" then
		cabin.zone = part
	elseif role == "call" then
		Kit.prompt(part, "Call lift", "Lift " .. shaft, function()
			if not cabin.busy then
				openLift(cabin)
			end
		end)
	elseif role == "button" then
		local goTo = part:GetAttribute("GoTo")
		local click = Instance.new("ClickDetector")
		click.MaxActivationDistance = 12
		click.Parent = part
		click.MouseClick:Connect(function(player)
			if Kit.near(player, part.Position, 12) and Kit.ready(player, "lift", 0.3) then
				Doors.ride(player, bank, shaft, level, goTo)
			end
		end)
	end
end

function Doors.start()
	for _, part in CollectionService:GetTagged("DreamDoor") do
		if part:IsA("BasePart") then
			setUpDoor(part, part:GetAttribute("Door"))
		end
	end
	for _, part in CollectionService:GetTagged("DreamLift") do
		if part:IsA("BasePart") then
			setUpLift(part)
		end
	end
	-- shop doors and the tower entrance open by themselves
	task.spawn(function()
		while true do
			for _, door in auto do
				local someone = #Kit.around(door.closed.Position, AUTO_DISTANCE) > 0
				if someone ~= door.open and not door.busy then
					task.spawn(setDoor, door, someone)
				end
			end
			task.wait(0.2)
		end
	end)
end

return Doors
