--!strict
-- DREAM WORLD: puts trees, rocks, flowers and crops around the camera. Where they stand comes from the shared module Growth, so
-- every player sees the same forest. Close to the camera they have all their parts, further away only a few, far away one.
-- Shapes that are not needed any more are kept and used again, so nothing is made twice.
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")
local city = ReplicatedStorage:WaitForChild("DreamCity")
local Config = require(city.Config)
local Growth = require(city.Growth)
local World = require(city.World)
local Quality = require(script.Parent.Quality)

local Wild = {}

type Shape = { parts: { BasePart }, places: { CFrame } }
type Copy = { shape: string, parts: { BasePart } }
type Cell = { level: number, copies: { Copy }, plan: Growth.Cell? }

local CELL = Growth.CELL
-- how far the three kinds of detail go: all parts, a few parts, one part
local REACH = { full = { 120, 340, 760 }, light = { 0, 170, 420 } }
local AWAY = CFrame.new(0, -4000, 0) -- shapes that wait are parked far under the world
local TIME = 0.0016 -- seconds a frame for this work

local shapes: { [string]: Shape } = {}
local waiting: { [string]: { Copy } } = {}
local cells: { [number]: Cell } = {}
local todo: { number } = {} -- cells that must change, the nearest one last
local wanted: { [number]: number } = {}
local folder: Folder
Wild.count = 0

local function read()
	local plan = city:FindFirstChild("WildThings")
	if not plan then
		return
	end
	for _, model in plan:GetChildren() do
		local parts: { BasePart }, places: { CFrame } = {}, {}
		for _, part in model:GetDescendants() do
			if part:IsA("BasePart") then
				table.insert(parts, part)
				table.insert(places, part.CFrame)
			end
		end
		shapes[model.Name] = { parts = parts, places = places }
	end
end

local moveParts: { BasePart }, movePlaces: { CFrame } = {}, {}
local function put(copy: Copy, at: CFrame?)
	local shape = shapes[copy.shape]
	for i, part in copy.parts do
		table.insert(moveParts, part)
		table.insert(movePlaces, if at then at * shape.places[i] else AWAY)
	end
end

local function take(name: string): Copy?
	local shape = shapes[name]
	if not shape then
		return nil
	end
	local list = waiting[name]
	local copy = if list then table.remove(list) else nil
	if not copy then
		local parts = table.create(#shape.parts)
		for i, part in shape.parts do
			local new = part:Clone()
			new.Parent = folder
			parts[i] = new
		end
		copy = { shape = name, parts = parts }
		Wild.count += #parts
	end
	return copy
end

local function clear(cell: Cell)
	for _, copy in cell.copies do
		put(copy, nil)
		local list = waiting[copy.shape]
		if not list then
			list = {}
			waiting[copy.shape] = list
		end
		table.insert(list, copy)
	end
	table.clear(cell.copies)
end

local ENDS = { "", "_m", "_f" }
local function grow(cell: Cell, things: { Growth.Thing }, level: number)
	for _, thing in things do
		if level == 3 and not thing.far then
			continue
		end
		local copy = take(thing.name .. ENDS[level])
		if not copy and level == 2 and thing.far then
			copy = take(thing.name)
		end
		if copy then
			put(copy, CFrame.new(thing.x, thing.y, thing.z) * CFrame.Angles(thing.side, 0, thing.lean) * CFrame.Angles(0, thing.turn, 0))
			table.insert(cell.copies, copy)
		end
	end
end

-- gives one cell the detail it needs now
local function change(index: number)
	local level = wanted[index] or 0
	local cell = cells[index]
	if not cell then
		if level == 0 then
			return
		end
		cell = { level = 0, copies = {}, plan = nil }
		cells[index] = cell
	end
	if cell.level == level then
		return
	end
	clear(cell)
	cell.level = level
	if level == 0 then
		cells[index] = nil
		return
	end
	local plan = cell.plan or Growth.cell(index // 4096, index % 4096)
	cell.plan = plan
	grow(cell, plan.things, level)
	grow(cell, if level == 3 then plan.fields else plan.rows, level)
end

-- which detail every cell around the camera should have
local lastX, lastZ, lastFull = math.huge, math.huge, true
local function look(x: number, z: number, height: number)
	local full = Quality.full()
	if math.abs(x - lastX) < 20 and math.abs(z - lastZ) < 20 and full == lastFull then
		return
	end
	lastX, lastZ, lastFull = x, z, full
	local reach = if full then REACH.full else REACH.light
	-- high up in a plane the ground is far away: no small things there
	local near = if height > 90 then 0 else reach[1]
	local far = reach[3]
	local new: { [number]: number } = {}
	local distance: { [number]: number } = {}
	for i = (x - far - World.X0) // CELL, (x + far - World.X0) // CELL do
		for j = (z - far - World.Z0) // CELL, (z + far - World.Z0) // CELL do
			if i < 0 or j < 0 or i >= 128 or j >= 128 then
				continue
			end
			local dx = math.max(math.abs(World.X0 + (i + 0.5) * CELL - x) - CELL / 2, 0)
			local dz = math.max(math.abs(World.Z0 + (j + 0.5) * CELL - z) - CELL / 2, 0)
			local by = math.sqrt(dx * dx + dz * dz)
			local index = i * 4096 + j
			local level = if by < near then 1 elseif by < reach[2] then 2 elseif by < far then 3 else 0
			-- a cell changes back only when it is clearly on the other side, so nothing flickers at a border
			local cell = cells[index]
			if cell and cell.level > 0 and cell.level < level and by < (if cell.level == 1 then near else reach[cell.level]) + 26 then
				level = cell.level
			end
			if level > 0 then
				new[index] = level
				distance[index] = by
			end
		end
	end
	wanted = new
	table.clear(todo)
	for index, cell in cells do
		if new[index] ~= cell.level then
			table.insert(todo, index)
		end
	end
	for index in new do
		if not cells[index] then
			table.insert(todo, index)
		end
	end
	table.sort(todo, function(a, b)
		return (distance[a] or 1e6 + a) > (distance[b] or 1e6 + b)
	end)
end

local function step()
	local camera = Workspace.CurrentCamera
	if not camera then
		return
	end
	local at = camera.CFrame.Position
	look(at.X, at.Z, at.Y - math.max(World.height(math.clamp(at.X, World.X0 + 8, World.X1 - 8), math.clamp(at.Z, World.Z0 + 8, World.Z1 - 8)), World.SEA))
	if #todo > 0 then
		local start = os.clock()
		repeat
			change(table.remove(todo) :: number)
		until #todo == 0 or os.clock() - start > TIME
	end
	if #moveParts > 0 then
		Workspace:BulkMoveTo(moveParts, movePlaces, Enum.BulkMoveMode.FireCFrameChanged)
		table.clear(moveParts)
		table.clear(movePlaces)
	end
end

function Wild.start()
	if not Config.Wild then
		return
	end
	read()
	if not next(shapes) then
		return
	end
	folder = Instance.new("Folder")
	folder.Name = "Wild"
	folder.Parent = Workspace
	World.load()
	RunService.Heartbeat:Connect(step)
end

return Wild
