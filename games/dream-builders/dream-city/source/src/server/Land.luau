--!strict
-- DREAM CITY: the real ground. When the game starts the flat lawns get grass that moves in the wind, the desert gets
-- dunes and rocky hills, and the beach slopes into the sea. The shapes are sums in the shared module Dunes.
local CollectionService = game:GetService("CollectionService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Workspace = game:GetService("Workspace")
local city = ReplicatedStorage:WaitForChild("DreamCity")
local Config = require(city.Config)
local Dunes = require(city.Dunes)
local Lawns = require(script.Parent.Lawns)

local Land = {}

local GRID = 4 -- the ground is made of cubes of 4 studs
local PIECE = 128 -- and is written in squares of this many studs
local BASE = -4 -- the lowest layer of the desert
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

local function rest(count: number)
	if count % 2 == 0 then
		task.wait() -- a little rest, so the server never stands still
	end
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

local KINDS = { [0] = M.Sand, [1] = M.Sandstone, [2] = M.Ground }

-- a pond in the sand. Its lid is a flat piece that is only needed when there is no real ground
local function pond(one: { number })
	-- the block has to begin and end on the lines of the 4-stud grid
	local r = one[3] + GRID
	local low = Vector3.new(math.floor((one[1] - r) / GRID) * GRID, -16, math.floor((one[2] - r) / GRID) * GRID)
	local high = Vector3.new(math.ceil((one[1] + r) / GRID) * GRID, 0, math.ceil((one[2] + r) / GRID) * GRID)
	write(low, high, function(x, y, z)
		local h, kind = Dunes.height(x + 2, z + 2)
		local f = full(h, y)
		return if f > 0 then KINDS[kind] else M.Air, f, if y < -4 and h < -3.2 then 1 else 0
	end)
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

local function desert()
	local edge, count = Dunes.EDGE, 0
	for x0 = edge[1], edge[2] - 1, PIECE do
		for z0 = edge[3], edge[4] - 1, PIECE do
			local x1, z1 = math.min(x0 + PIECE, edge[2] - 2), math.min(z0 + PIECE, edge[4])
			x1 = x0 + math.floor((x1 - x0) / GRID) * GRID
			-- the height of every column first
			local heights: { [number]: { [number]: number } }, rocks: { [number]: { [number]: number } } = {}, {}
			local top, some, all = Dunes.LOW, false, true
			for x = x0, x1 - GRID, GRID do
				local line, stone = {}, {}
				for z = z0, z1 - GRID, GRID do
					if Dunes.desert(x + 2, z + 2) then
						local h, rock = Dunes.height(x + 2, z + 2)
						line[z], stone[z] = h, rock
						top = math.max(top, h)
						some = true
					else
						all = false
					end
				end
				heights[x], rocks[x] = line, stone
			end
			local roof = BASE + math.ceil((top - BASE) / GRID) * GRID
			local function cell(x: number, y: number, z: number): (Enum.Material, number, number)
				local f = full(heights[x][z], y)
				if f <= 0 then
					return M.Air, 0, 0
				end
				return KINDS[rocks[x][z]], f, 0
			end
			if all then
				write(Vector3.new(x0, BASE, z0), Vector3.new(x1, roof, z1), cell)
			elseif some then
				-- at the edge of the city: only strips that are really desert, so lawns and ponds stay
				for x = x0, x1 - GRID, GRID do
					local from: number? = nil
					for z = z0, z1, GRID do
						local on = z < z1 and heights[x][z] ~= nil
						if on and not from then
							from = z
						elseif not on and from then
							write(Vector3.new(x, BASE, from), Vector3.new(x + GRID, roof, z), cell)
							from = nil
						end
					end
				end
			end
			if some then
				count += 1
				rest(count)
			end
		end
	end
	for _, one in Dunes.PONDS do
		pond(one)
	end
	for _, lid in CollectionService:GetTagged("DreamGround") do
		if lid:GetAttribute("Ground") == "pond" then
			lid:Destroy()
		end
	end
	lower("desert")
end

local function beach()
	local edge, count = Dunes.BEACH, 0
	for z = edge[3], edge[4] - 1, PIECE do
		write(Vector3.new(edge[1], -16, z), Vector3.new(edge[2], 0, math.min(z + PIECE, edge[4])), function(x, y, zz)
			local f = full(Dunes.beach(x + 2, zz + 2), y)
			local water = if x >= Dunes.SHORE and y < -4 then 1 else 0
			return if f > 0 then M.Sand else M.Air, f, water
		end)
		count += 1
		rest(count)
	end
	lower("beach")
end

local function isles()
	for _, isle in Dunes.ISLES do
		local r = math.ceil(isle[3] * 1.3 / GRID) * GRID
		write(Vector3.new(isle[1] - r, -16, isle[2] - r), Vector3.new(isle[1] + r, math.ceil((isle[4] + 4) / GRID) * GRID, isle[2] + r), function(x, y, z)
			local h = Dunes.isle(isle, x + 2, z + 2)
			local f = full(h, y)
			local water = if y < -4 then 1 else 0
			if f <= 0 then
				return M.Air, 0, water
			end
			-- grass where it is nearly flat, rock on the steep sides
			local steep = math.max(math.abs(Dunes.isle(isle, x + 5, z + 2) - h), math.abs(Dunes.isle(isle, x + 2, z + 5) - h))
			return if h > 4 and steep < 2.6 then M.Grass elseif h < -2 then M.Sand else M.Rock, f, water
		end)
		task.wait()
	end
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
			[M.Sandstone] = Color3.fromRGB(186, 142, 106),
			[M.Rock] = Color3.fromRGB(132, 122, 112),
			[M.Ground] = Color3.fromRGB(176, 140, 98),
			[M.Mud] = Color3.fromRGB(104, 98, 74),
		} :: { [Enum.Material]: Color3 }
	do
		terrain:SetMaterialColor(material, colour)
	end
	-- one after the other. If a step goes wrong, the flat ground of that step simply stays as it is
	task.spawn(function()
		for _, step in { { lawns, "lawns" }, { lake, "park pond" }, { beach, "beach" }, { isles, "islands" }, { desert, "desert" } } :: { { any } } do
			local ok, problem: any = pcall(step[1])
			if not ok then
				warn("Dream City: the real ground (" .. step[2] .. ") did not work, the flat ground stays. " .. tostring(problem))
			end
		end
		city:SetAttribute("Ground", true)
	end)
end

return Land
