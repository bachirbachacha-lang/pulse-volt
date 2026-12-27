--!strict
-- DREAM CITY: real water. Swimming pools, the pond and the sea are filled when the game starts.
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Workspace = game:GetService("Workspace")
local Config = require(ReplicatedStorage:WaitForChild("DreamCity").Config)
local Kit = require(script.Parent.Kit)

local Water = {}

local GRID = 4 -- Roblox keeps water in cubes of 4 studs
local PIECE = 256 -- the sea is filled in squares of this many studs

-- the corners of a part, measured in the world
local function corners(part: BasePart): (Vector3, Vector3)
	local half, cf = part.Size / 2, part.CFrame
	local x, y, z = cf.XVector * half.X, cf.YVector * half.Y, cf.ZVector * half.Z
	local reach = Vector3.new(math.abs(x.X) + math.abs(y.X) + math.abs(z.X), math.abs(x.Y) + math.abs(y.Y) + math.abs(z.Y), math.abs(x.Z) + math.abs(y.Z) + math.abs(z.Z))
	return cf.Position - reach, cf.Position + reach
end

-- the whole cubes that fit inside, so water never leaks out next to the pool
function Water.cubes(low: Vector3, high: Vector3): (Vector3, Vector3)
	local e = 0.05
	local function up(n: number): number
		return math.ceil((n - e) / GRID) * GRID
	end
	local function down(n: number): number
		return math.floor((n + e) / GRID) * GRID
	end
	return Vector3.new(up(low.X), up(low.Y), up(low.Z)), Vector3.new(down(high.X), down(high.Y), down(high.Z))
end

-- level: how high the water stands, when that is not at the top of the highest cube
local function fill(low: Vector3, high: Vector3, level: number)
	local n = (high - low) / GRID
	local nx, ny, nz = math.round(n.X), math.round(n.Y), math.round(n.Z)
	local solid, amount, liquid = {}, {}, {}
	for x = 1, nx do
		solid[x], amount[x], liquid[x] = {}, {}, {}
		for y = 1, ny do
			solid[x][y] = table.create(nz, Enum.Material.Air)
			amount[x][y] = table.create(nz, 0)
			liquid[x][y] = table.create(nz, math.clamp((level - low.Y - (y - 1) * GRID) / GRID, 0, 1))
		end
	end
	-- all three in one go: writing only the water would keep any ground that is in the same place
	Workspace.Terrain:WriteVoxelChannels(Region3.new(low, high), GRID, { SolidMaterial = solid, SolidOccupancy = amount, LiquidOccupancy = liquid } :: any)
end

type Pool = { low: Vector3, high: Vector3, level: number }
local pools: { Pool } = {}

-- the big land is written a square at a time, also over the pools that stand on it: their water comes back right after that
function Water.again(x0: number, z0: number, size: number)
	for _, pool in pools do
		local low = Vector3.new(math.max(pool.low.X, x0), pool.low.Y, math.max(pool.low.Z, z0))
		local high = Vector3.new(math.min(pool.high.X, x0 + size), pool.high.Y, math.min(pool.high.Z, z0 + size))
		if high.X > low.X and high.Z > low.Z then
			fill(low, high, pool.level)
		end
	end
end

Kit.uses.water = {
	start = function(part)
		local low, high = Water.cubes(corners(part))
		if high.X > low.X and high.Y > low.Y and high.Z > low.Z then
			local pieces, level = 0, part:GetAttribute("Level") or high.Y
			table.insert(pools, { low = low, high = high, level = level })
			for x = low.X, high.X - 1, PIECE do
				for z = low.Z, high.Z - 1, PIECE do
					fill(Vector3.new(x, low.Y, z), Vector3.new(math.min(x + PIECE, high.X), high.Y, math.min(z + PIECE, high.Z)), level)
					pieces += 1
					if pieces % 4 == 0 then
						task.wait() -- a little rest, so the server never stands still
					end
				end
			end
			part.Transparency = 1
		else
			warn("Dream City: " .. part:GetFullName() .. " is too small for real water.")
		end
	end,
}

function Water.start()
	if Config.SetWaterLook then
		local terrain = Workspace.Terrain
		terrain.WaterColor = Color3.fromRGB(38, 122, 142)
		terrain.WaterTransparency = 0.75
		terrain.WaterReflectance = 0.7
		terrain.WaterWaveSize = 0.18
		terrain.WaterWaveSpeed = 9
	end
end

return Water
