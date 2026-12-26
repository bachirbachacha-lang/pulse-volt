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

local function fill(low: Vector3, high: Vector3)
	local n = (high - low) / GRID
	local nx, ny, nz = math.round(n.X), math.round(n.Y), math.round(n.Z)
	local solid, amount, liquid = {}, {}, {}
	for x = 1, nx do
		solid[x], amount[x], liquid[x] = {}, {}, {}
		for y = 1, ny do
			solid[x][y] = table.create(nz, Enum.Material.Air)
			amount[x][y] = table.create(nz, 0)
			liquid[x][y] = table.create(nz, 1)
		end
	end
	-- all three in one go: writing only the water would keep any ground that is in the same place
	Workspace.Terrain:WriteVoxelChannels(Region3.new(low, high), GRID, { SolidMaterial = solid, SolidOccupancy = amount, LiquidOccupancy = liquid } :: any)
end

Kit.uses.water = {
	start = function(part)
		local low, high = Water.cubes(corners(part))
		if high.X > low.X and high.Y > low.Y and high.Z > low.Z then
			local pieces = 0
			for x = low.X, high.X - 1, PIECE do
				for z = low.Z, high.Z - 1, PIECE do
					fill(Vector3.new(x, low.Y, z), Vector3.new(math.min(x + PIECE, high.X), high.Y, math.min(z + PIECE, high.Z)))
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
		terrain.WaterColor = Color3.fromRGB(38, 158, 196)
		terrain.WaterTransparency = 0.72
		terrain.WaterReflectance = 0.35
		terrain.WaterWaveSize = 0.08
		terrain.WaterWaveSpeed = 8
	end
end

return Water
