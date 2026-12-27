--!strict
--!native
--!optimize 2
-- DREAM CITY: the real ground. When the game starts the flat lawns get grass that moves in the wind, and the huge land
-- around the cities is written: dunes, beach, sea, canyon, river, lake, fields, forests and snowy mountains.
-- The shapes come from the shared modules World and Dunes. The land near the cities and near players is always written first.
local CollectionService = game:GetService("CollectionService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Workspace = game:GetService("Workspace")
local city = ReplicatedStorage:WaitForChild("DreamCity")
local Config = require(city.Config)
local Dunes = require(city.Dunes)
local Highways = require(city.Highways)
local World = require(city.World)
local Lawns = require(script.Parent.Lawns)
local Water = require(script.Parent.Water)

local Land = {}

local GRID = 4 -- the ground is made of cubes of 4 studs
local PIECE = 128 -- and is written in squares of this many studs
local BASE = -80 -- the land goes down to here, so that it stays closed when somebody looks at it from far away
local M = Enum.Material
local LAWN = 0.92 -- how full the cubes of a lawn are: a little lower than the pavement next to it

type Cell = (x: number, y: number, z: number) -> (Enum.Material, number, number)
-- writes one block. cell: what is in the cube whose lowest corner is x, y, z: the material, how full it is, how much water there is
local function write(low: Vector3, high: Vector3, cell: Cell)
	local n = (high - low) / GRID
	local nx, ny, nz = math.round(n.X), math.round(n.Y), math.round(n.Z)
	local solid, amount, liquid = table.create(nx), table.create(nx), table.create(nx)
	for i = 1, nx do
		local a, b, c = table.create(ny), table.create(ny), table.create(ny)
		for j = 1, ny do
			local d, e, f = table.create(nz), table.create(nz), table.create(nz)
			for k = 1, nz do
				d[k], e[k], f[k] = cell(low.X + (i - 1) * GRID, low.Y + (j - 1) * GRID, low.Z + (k - 1) * GRID)
			end
			a[j], b[j], c[j] = d, e, f
		end
		solid[i], amount[i], liquid[i] = a, b, c
	end
	Workspace.Terrain:WriteVoxelChannels(Region3.new(low, high), GRID, { SolidMaterial = solid, SolidOccupancy = amount, LiquidOccupancy = liquid } :: any)
end

-- how full a cube is when the ground goes up to this height
local function full(height: number, y: number): number
	return math.clamp((height - y) / GRID, 0, 1)
end

-- the flat pieces stay as a floor, but a little lower, so you never see them through the new ground
local function lower(kind: string)
	for _, part in CollectionService:GetTagged("DreamGround") do
		if part:IsA("BasePart") and part:GetAttribute("Ground") == kind then
			part.CFrame += Vector3.new(0, -0.55, 0)
			part.CastShadow = false
		end
	end
end

local function lawns()
	local count = 0
	for i, row in Lawns.rows do
		local x, z = Lawns.x + (i - 1) * GRID, Lawns.z
		for kind, times in row:gmatch("([%.lg])(%d*)") do
			local long = (tonumber(times) or 1) * GRID
			if kind ~= "." then
				local material = if kind == "g" then M.Grass else M.LeafyGrass
				write(Vector3.new(x, -GRID, z), Vector3.new(x + GRID, 0, z + long), function()
					return material, LAWN, 0
				end)
				count += 1
				if count % 220 == 0 then
					task.wait()
				end
			end
			z += long
		end
	end
	-- where a road or a pool begins in the middle of a square, a flat piece of lawn stays
	local folder = Instance.new("Folder")
	folder.Name = "LawnEdges"
	for _, e in Lawns.edges do
		local part = Instance.new("Part")
		part.Name = "LawnEdge"
		part.Anchored = true
		part.CastShadow = false
		part.Material = M.Grass
		part.Color = Color3.fromRGB(94, 124, 64)
		part.TopSurface, part.BottomSurface = Enum.SurfaceType.Smooth, Enum.SurfaceType.Smooth
		part.Size = Vector3.new(e[2] - e[1], 0.5, e[4] - e[3])
		part.CFrame = CFrame.new((e[1] + e[2]) / 2, -0.35, (e[3] + e[4]) / 2)
		part.Parent = folder
	end
	folder.Parent = Workspace
	lower("lawn")
end

-- the pond of the park: real banks inside the square basin, and the water again, because a write replaces everything in its block
local BED = { [0] = M.Sand, [1] = M.Mud, [2] = M.Grass }
local function lake()
	local l = Dunes.LAKE
	write(Vector3.new(l[1], -8, l[3]), Vector3.new(l[2], 0, l[4]), function(x, y, z)
		local h, kind = Dunes.lake(x + 2, z + 2)
		local f = full(h, y)
		local water = if h < -0.45 then full(l[5], y) else 0
		return if f > 0 then BED[kind] else M.Air, f, water
	end)
end

-- The huge land ------------------------------------------------------------------------------------------
local MATERIAL = {
	[0] = M.Sand,
	[1] = M.Limestone,
	[2] = M.Ground,
	[3] = M.Grass,
	[4] = M.LeafyGrass,
	[5] = M.Rock,
	[6] = M.Snow,
	[7] = M.Sandstone,
	[8] = M.Ground,
	[9] = M.Mud,
	[10] = M.Sand,
	[11] = M.Sand,
	[12] = M.Concrete,
}
-- what is deep down, under every kind of ground
local UNDER = { [0] = M.Sand, [1] = M.Sand, [2] = M.Sand, [5] = M.Rock, [6] = M.Rock, [7] = M.Sandstone, [10] = M.Sand, [11] = M.Sand }
local CELLS = PIECE / GRID
local ACROSS, DOWN = (World.X1 - World.X0) / PIECE, (World.Z1 - World.Z0) / PIECE
local WHOLE = 48 -- a square with more difference in height than this is written in four smaller ones

local written = buffer.create(ACROSS * DOWN) -- 1: this square is there
local heights, kinds = buffer.create(CELLS * CELLS * 4), buffer.create(CELLS * CELLS)
local LEAVE = 255 -- the cities keep their own floor

-- all the ground deep down in one go
local function under(x0: number, z0: number, x1: number, z1: number, low: number, kind: number)
	if low > BASE then
		Workspace.Terrain:FillBlock(CFrame.new((x0 + x1) / 2, (BASE + low) / 2, (z0 + z1) / 2), Vector3.new(x1 - x0, low - BASE, z1 - z0), UNDER[kind] or M.Ground)
	end
end

-- writes the cells a0 to a1, b0 to b1 of the square that begins at x0, z0
local function part(x0: number, z0: number, a0: number, a1: number, b0: number, b1: number, deep: boolean)
	local low, top, wet = math.huge, -math.huge, false
	for a = a0, a1 do
		for b = b0, b1 do
			local h = buffer.readf32(heights, (a * CELLS + b) * 4)
			low, top = math.min(low, h), math.max(top, h)
			wet = wet or h < World.SEA + 0.8
		end
	end
	if deep and top - low > WHOLE and a1 - a0 > 7 then
		local a, b = (a0 + a1 + 1) // 2, (b0 + b1 + 1) // 2
		part(x0, z0, a0, a - 1, b0, b - 1, true)
		part(x0, z0, a, a1, b0, b - 1, true)
		part(x0, z0, a0, a - 1, b, b1, true)
		part(x0, z0, a, a1, b, b1, true)
		return
	end
	local from = math.floor((low - 5) / GRID) * GRID
	local to = math.max(math.ceil(top / GRID) * GRID, if wet then World.SEA else -math.huge)
	local nx, ny, nz = a1 - a0 + 1, (to - from) / GRID, b1 - b0 + 1
	local solid, amount, liquid = table.create(nx), table.create(nx), table.create(nx)
	for i = 1, nx do
		local s, f, w = table.create(ny), table.create(ny), table.create(ny)
		for j = 1, ny do
			s[j], f[j], w[j] = table.create(nz, M.Air), table.create(nz, 0), table.create(nz, 0)
		end
		for k = 1, nz do
			local at = (a0 + i - 1) * CELLS + b0 + k - 1
			local h = buffer.readf32(heights, at * 4)
			local material = MATERIAL[buffer.readu8(kinds, at)]
			local full_ = (h - from) / GRID
			local whole = math.floor(full_)
			for j = 1, math.min(whole, ny) do
				s[j][k], f[j][k] = material, 1
			end
			if full_ - whole > 0.004 and whole < ny then
				s[whole + 1][k], f[whole + 1][k] = material, full_ - whole
			end
			if h < World.SEA + 0.8 then
				-- water from the ground up to the level of the sea. A cube that is partly ground gets water too
				for j = whole + 1, (World.SEA - from) / GRID do
					w[j][k] = 1
				end
			end
		end
		solid[i], amount[i], liquid[i] = s, f, w
	end
	local x, z = x0 + a0 * GRID, z0 + b0 * GRID
	Workspace.Terrain:WriteVoxelChannels(Region3.new(Vector3.new(x, from, z), Vector3.new(x + nx * GRID, to, z + nz * GRID)), GRID, { SolidMaterial = solid, SolidOccupancy = amount, LiquidOccupancy = liquid } :: any)
	if deep then
		under(x, z, x + nx * GRID, z + nz * GRID, from, buffer.readu8(kinds, a0 * CELLS + b0))
	end
end

-- far out in the sea every square is the same, so its tables are made only once
local open: any = nil
local function sea(x0: number, z0: number)
	if not open then
		local f = { 1, 0.05, 0, 0 }
		local solid, amount, liquid = table.create(CELLS), table.create(CELLS), table.create(CELLS)
		for i = 1, CELLS do
			solid[i], amount[i], liquid[i] = {}, {}, {}
			for j = 1, 4 do
				solid[i][j] = table.create(CELLS, if f[j] > 0 then M.Sand else M.Air)
				amount[i][j] = table.create(CELLS, f[j])
				liquid[i][j] = table.create(CELLS, if j > 1 then 1 else 0)
			end
		end
		open = { SolidMaterial = solid, SolidOccupancy = amount, LiquidOccupancy = liquid }
	end
	Workspace.Terrain:WriteVoxelChannels(Region3.new(Vector3.new(x0, -20, z0), Vector3.new(x0 + PIECE, World.SEA, z0 + PIECE)), GRID, open)
	under(x0, z0, x0 + PIECE, z0 + PIECE, -20, 11)
end

-- one square of the big land
local function piece(index: number)
	buffer.writeu8(written, index, 1)
	local x0, z0 = World.X0 + index // DOWN * PIECE, World.Z0 + index % DOWN * PIECE
	if World.open(x0, z0, PIECE) then
		sea(x0, z0)
		return
	end
	local town = x0 < 906 and x0 + PIECE > -304 and z0 < 440 and z0 + PIECE > -600
	local some, all = false, true
	for a = 0, CELLS - 1 do
		local x = x0 + a * GRID + 2
		for b = 0, CELLS - 1 do
			local z, at = z0 + b * GRID + 2, a * CELLS + b
			if town and x < 904 and not Dunes.desert(x, z) then
				buffer.writeu8(kinds, at, LEAVE)
				all = false
			else
				local h, kind = World.height(x, z)
				buffer.writef32(heights, at * 4, h)
				buffer.writeu8(kinds, at, kind)
				some = true
			end
		end
	end
	if all then
		part(x0, z0, 0, CELLS - 1, 0, CELLS - 1, true)
		Water.again(x0, z0, PIECE)
	elseif some then
		-- at the edge of the cities: only strips that are really land, so lawns and pools stay as they are
		for a = 0, CELLS - 1 do
			local from: number? = nil
			for b = 0, CELLS do
				local on = b < CELLS and buffer.readu8(kinds, a * CELLS + b) ~= LEAVE
				if on and not from then
					from = b
				elseif not on and from then
					part(x0, z0, a, a, from, b - 1, false)
					from = nil
				end
			end
		end
	end
end

local function square(x: number, z: number): number?
	local i, j = math.floor((x - World.X0) / PIECE), math.floor((z - World.Z0) / PIECE)
	return if i >= 0 and i < ACROSS and j >= 0 and j < DOWN then i * DOWN + j else nil
end

-- is the land at this place (and right around it) already there?
function Land.ready(position: Vector3): boolean
	if not Config.RealGround or city:GetAttribute("World") then
		return true
	end
	for _, d in { { 0, 0 }, { 70, 0 }, { -70, 0 }, { 0, 70 }, { 0, -70 } } do
		local at = square(position.X + d[1], position.Z + d[2])
		if at and buffer.readu8(written, at) == 0 then
			return false
		end
	end
	return true
end

-- the squares around this place come next
local hurry: { number } = {}
function Land.hurry(position: Vector3, reach: number)
	local found = {}
	for dx = -reach, reach, PIECE do
		for dz = -reach, reach, PIECE do
			local at = square(position.X + dx, position.Z + dz)
			if at and buffer.readu8(written, at) == 0 then
				table.insert(found, { at, dx * dx + dz * dz })
			end
		end
	end
	table.sort(found, function(a, b)
		return a[2] > b[2]
	end)
	for _, one in found do
		table.insert(hurry, one[1]) -- the last one of the list is taken first
	end
end

-- which square when: first the cities, then the towns of the big world, then everything else from the inside to the outside
local function plan(): { number }
	local order: { { number } } = {}
	for index = 0, ACROSS * DOWN - 1 do
		local x, z = World.X0 + (index // DOWN + 0.5) * PIECE, World.Z0 + (index % DOWN + 0.5) * PIECE
		local dx, dz = math.max(-306 - x, 0, x - 1300), math.max(-602 - z, 0, z - 442)
		local far = math.sqrt(dx * dx + dz * dz)
		if far <= Config.WorldReach then
			local when = far
			for _, pad in Highways.pads do
				local by = math.sqrt(math.max(pad.x0 - x, 0, x - pad.x1) ^ 2 + math.max(pad.z0 - z, 0, z - pad.z1) ^ 2)
				if by < 500 then
					when = math.min(when, 420 + by)
				end
			end
			table.insert(order, { index, when })
		end
	end
	table.sort(order, function(a, b)
		return a[2] < b[2]
	end)
	local list = table.create(#order)
	for i, one in order do
		list[i] = one[1]
	end
	return list
end

-- the whole land, a little in every frame, so the server never stands still
local function land(near: () -> ())
	World.load()
	local list, nextOne, started = plan(), 1, os.clock()
	local told = false
	while true do
		local index = table.remove(hurry)
		if not index then
			index = list[nextOne]
			nextOne += 1
			if index and not told then
				-- the first part is done when everything around the cities is there
				local x, z = World.X0 + (index // DOWN + 0.5) * PIECE, World.Z0 + (index % DOWN + 0.5) * PIECE
				if math.max(-306 - x, x - 1300, -602 - z, z - 442) > 360 then
					told = true
					near()
					started = os.clock()
				end
			end
		end
		if not index then
			break
		end
		if buffer.readu8(written, index) == 0 then
			piece(index)
			if os.clock() - started > Config.LandWork then
				city:SetAttribute("WorldDone", math.floor(100 * math.min(nextOne, #list) / #list))
				task.wait()
				started = os.clock()
			end
		end
	end
	if not told then
		near()
	end
end

-- where players are, the land must be there before they arrive
local function watch()
	while not city:GetAttribute("World") do
		for _, player in Players:GetPlayers() do
			local character = player.Character
			local root = character and character:FindFirstChild("HumanoidRootPart")
			if root and root:IsA("BasePart") and not Land.ready(root.Position) then
				Land.hurry(root.Position, 384)
			end
		end
		task.wait(0.5)
	end
end

-- Writes the whole land at once, for the command bar in Edit mode: afterwards it is saved with the place and the game
-- starts without this work. require(game.ServerScriptService.DreamCity.Land).bake()
function Land.bake()
	World.load()
	for index = 0, ACROSS * DOWN - 1 do
		piece(index)
	end
	Workspace.Terrain:SetAttribute("Baked", true)
end

function Land.start()
	if not Config.RealGround then
		return
	end
	local terrain = Workspace.Terrain
	for material, colour in
		{
			[M.Grass] = Color3.fromRGB(92, 128, 62),
			[M.LeafyGrass] = Color3.fromRGB(94, 124, 64),
			[M.Sand] = Color3.fromRGB(222, 192, 146),
			[M.Sandstone] = Color3.fromRGB(196, 108, 70),
			[M.Limestone] = Color3.fromRGB(196, 156, 116),
			[M.Rock] = Color3.fromRGB(128, 120, 112),
			[M.Snow] = Color3.fromRGB(236, 242, 250),
			[M.Concrete] = Color3.fromRGB(150, 148, 142),
			[M.Ground] = Color3.fromRGB(176, 140, 98),
			[M.Mud] = Color3.fromRGB(104, 98, 74),
		} :: { [Enum.Material]: Color3 }
	do
		terrain:SetMaterialColor(material, colour)
	end
	-- one after the other. If a step goes wrong, the flat ground of that step simply stays as it is
	task.spawn(function()
		local function step(name: string, make: () -> ())
			local ok, problem: any = pcall(make)
			if not ok then
				warn("Dream City: the real ground (" .. name .. ") did not work, the flat ground stays. " .. tostring(problem))
			end
		end
		local function done()
			lower("desert")
			lower("beach")
			for _, lid in CollectionService:GetTagged("DreamGround") do
				if lid:GetAttribute("Ground") == "pond" then
					lid:Destroy()
				end
			end
			city:SetAttribute("Ground", true)
		end
		step("lawns", lawns)
		step("park pond", lake)
		if terrain:GetAttribute("Baked") then
			done()
		else
			task.spawn(watch)
			step("land", function()
				land(done)
			end)
		end
		city:SetAttribute("WorldDone", 100)
		city:SetAttribute("World", true)
	end)
end

return Land
