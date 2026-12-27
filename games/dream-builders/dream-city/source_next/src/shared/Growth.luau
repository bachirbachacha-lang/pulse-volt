--!strict
--!native
--!optimize 2
-- DREAM WORLD: what grows where on the open land. Every device works out the same trees, rocks, flowers and crops from the same
-- numbers, so nothing has to be saved in the file or sent by the server. The shapes themselves are in the folder WildThings.
local Highways = require(script.Parent.Highways)
local Planted = require(script.Parent.Planted)
local World = require(script.Parent.World)

local Growth = {}

export type Thing = { name: string, x: number, y: number, z: number, turn: number, lean: number, side: number, far: boolean }
export type Cell = { things: { Thing }, rows: { Thing }, fields: { Thing } }
type Plant = { name: string, share: number, kinds: number, wild: number, wet: boolean? }

local CELL = 64
Growth.CELL = CELL

-- for every kind of land (World.GROWS): the plant, how much of the land it takes, how many shapes there are, how steep it may be
local LAND: { [number]: { Plant } } = {
	[1] = { -- fir forest
		{ name = "Pine", share = 0.40, kinds = 3, wild = 1.1 },
		{ name = "Fern", share = 0.10, kinds = 2, wild = 0.8 },
		{ name = "Rock", share = 0.045, kinds = 3, wild = 3 },
		{ name = "Mushrooms", share = 0.03, kinds = 1, wild = 0.4 },
		{ name = "Log", share = 0.012, kinds = 1, wild = 0.25 },
	},
	[2] = { -- mixed forest
		{ name = "Oak", share = 0.17, kinds = 3, wild = 0.9 },
		{ name = "Birch", share = 0.09, kinds = 2, wild = 0.9 },
		{ name = "Pine", share = 0.07, kinds = 3, wild = 1.1 },
		{ name = "Bush", share = 0.10, kinds = 2, wild = 0.8 },
		{ name = "Flowers", share = 0.05, kinds = 3, wild = 0.5 },
		{ name = "Fern", share = 0.05, kinds = 2, wild = 0.8 },
		{ name = "Rock", share = 0.03, kinds = 3, wild = 3 },
		{ name = "Log", share = 0.01, kinds = 1, wild = 0.25 },
	},
	[3] = { -- meadow
		{ name = "Oak", share = 0.024, kinds = 3, wild = 0.7 },
		{ name = "Bush", share = 0.045, kinds = 2, wild = 0.8 },
		{ name = "Flowers", share = 0.17, kinds = 3, wild = 0.5 },
		{ name = "Rock", share = 0.012, kinds = 3, wild = 3 },
	},
	[4] = { -- desert
		{ name = "DryBush", share = 0.075, kinds = 2, wild = 0.7 },
		{ name = "DesertRock", share = 0.018, kinds = 2, wild = 3 },
		{ name = "Acacia", share = 0.008, kinds = 2, wild = 0.4 },
		{ name = "Palm", share = 0.004, kinds = 2, wild = 0.3 },
	},
	[5] = { -- red canyon
		{ name = "Cactus", share = 0.045, kinds = 2, wild = 0.5 },
		{ name = "DryBush", share = 0.06, kinds = 2, wild = 0.7 },
		{ name = "RedRock", share = 0.045, kinds = 2, wild = 3 },
	},
	[6] = { -- high in the mountains
		{ name = "SnowPine", share = 0.24, kinds = 2, wild = 1.7 },
		{ name = "SnowRock", share = 0.045, kinds = 2, wild = 3 },
	},
	[7] = { -- stony slopes
		{ name = "Rock", share = 0.09, kinds = 3, wild = 3 },
		{ name = "Pine", share = 0.05, kinds = 3, wild = 1.1 },
		{ name = "Bush", share = 0.03, kinds = 2, wild = 0.8 },
	},
	[8] = { -- beach
		{ name = "Palm", share = 0.035, kinds = 2, wild = 0.4 },
		{ name = "Shells", share = 0.06, kinds = 2, wild = 0.4, wet = true },
		{ name = "Driftwood", share = 0.014, kinds = 1, wild = 0.4, wet = true },
	},
	[12] = { -- the banks of the river and the lake
		{ name = "Reeds", share = 0.17, kinds = 2, wild = 0.9, wet = true },
		{ name = "RiverStones", share = 0.09, kinds = 2, wild = 0.9, wet = true },
		{ name = "Bush", share = 0.05, kinds = 2, wild = 0.8 },
		{ name = "Birch", share = 0.03, kinds = 2, wild = 0.7 },
	},
	[15] = { -- a group of trees in the meadows
		{ name = "Oak", share = 0.15, kinds = 3, wild = 0.8 },
		{ name = "Birch", share = 0.06, kinds = 2, wild = 0.8 },
		{ name = "Bush", share = 0.09, kinds = 2, wild = 0.8 },
		{ name = "Flowers", share = 0.10, kinds = 3, wild = 0.5 },
		{ name = "Log", share = 0.01, kinds = 1, wild = 0.25 },
	},
}
local CROPS: { [number]: string } = { [9] = "Wheat", [10] = "Vine", [13] = "Sunflower", [14] = "Lavender", [16] = "Greens" }
local PLANTED: { [number]: string } = { [11] = "AppleTree1" } -- in straight lines
local BIG = { Pine = true, SnowPine = true, Oak = true, Birch = true, Acacia = true, Palm = true, Rock = true, RedRock = true, DesertRock = true, SnowRock = true }
-- the two cities and the camp keep their own plants
local KEEP = { { -316, 324, -604, 316 }, { 320, 918, -612, 452 }, { -585, -350, -235, -10 } }

-- the posts with reflectors along the roads and the trees of the towns, by cell
local posts: { [number]: { Thing } }? = nil
local function key(i: number, j: number): number
	return i * 4096 + j
end
local function roads(): { [number]: { Thing } }
	local found: { [number]: { Thing } } = {}
	for _, road in Highways.roads do
		if road.name:find("Drive") then
			continue
		end
		local way = road.way
		for i = 7, #way - 9, 9 do
			local dx, dz = way[i + 3] - way[i - 3], way[i + 5] - way[i - 1]
			local long = math.sqrt(dx * dx + dz * dz)
			local at = (i - 1) // 3 + 1
			if road.bridge:sub(at, at) == "1" or long < 1 then
				continue
			end
			dx, dz = dx / long, dz / long
			for _, side in { -1, 1 } do
				local by = (road.wide / 2 + 4.4) * side
				local x, z = way[i] - dz * by, way[i + 2] + dx * by
				local clear = World.clear(x, z)
				if clear < 3.5 or clear > 5.5 or math.abs(World.height(x, z) - way[i + 1] + 0.7) > 0.9 then
					continue -- another road begins here
				end
				local k = key((x - World.X0) // CELL, (z - World.Z0) // CELL)
				found[k] = found[k] or {}
				table.insert(found[k], { name = "RoadPost", x = x, y = way[i + 1] - 0.7, z = z, turn = math.atan2(-dx * side, -dz * side), lean = 0, side = 0, far = false })
			end
		end
	end
	-- the trees of the towns
	local list = Planted.list
	for i = 1, #list - 4, 5 do
		local name, x, z = Planted.names[list[i]], list[i + 1], list[i + 2]
		local k = key((x - World.X0) // CELL, (z - World.Z0) // CELL)
		found[k] = found[k] or {}
		table.insert(found[k], { name = name, x = x, y = list[i + 4], z = z, turn = list[i + 3], lean = 0, side = 0, far = BIG[(name:gsub("%d+$", ""))] == true })
	end
	return found
end

-- everything that grows in one square of 64 studs
function Growth.cell(i: number, j: number): Cell
	posts = posts or roads()
	local things: { Thing }, rows: { Thing }, fields: { Thing } = {}, {}, {}
	local x0, z0 = World.X0 + i * CELL, World.Z0 + j * CELL
	local here = (posts :: any)[key(i, j)]
	if here then
		table.move(here, 1, #here, 1, things)
	end
	-- luck that is the same on every device
	local seed = (i * 7919 + j * 104729 + 12345) % 2147483646 + 1
	local function luck(): number
		seed = seed * 48271 % 2147483647
		return seed / 2147483647
	end
	luck()
	luck()
	for a = 0, 3 do
		for b = 0, 3 do
			local u, v, pick, turn, shape = luck(), luck(), luck(), luck(), luck()
			local mx, mz = x0 + a * 16 + 8, z0 + b * 16 + 8
			local mix = World.growsAt(mx, mz)
			if mix == 0 then
				continue
			end
			local kept = false
			for _, box in KEEP do
				kept = kept or (mx > box[1] and mx < box[2] and mz > box[3] and mz < box[4])
			end
			if kept then
				continue
			end
			local crop, planted = CROPS[mix], PLANTED[mix]
			if crop then
				if World.clear(mx, mz) > 16 then
					local west, east = World.height(mx - 8, mz), World.height(mx + 8, mz)
					local lean = math.atan2(east - west, 16)
					if math.abs(east + west - 2 * World.height(mx, mz)) > 1.3 or math.abs(east - west) > 6 then
						continue -- too crooked for a field
					end
					for _, dz in { -4, 4 } do
						local y = (World.height(mx - 6, mz + dz) + World.height(mx + 6, mz + dz)) / 2
						table.insert(rows, { name = crop, x = mx, y = y, z = mz + dz, turn = 0, lean = lean, side = 0, far = false })
					end
					if a % 2 == 0 and b % 2 == 0 and World.growsAt(mx + 16, mz + 16) == mix and World.growsAt(mx + 16, mz) == mix and World.growsAt(mx, mz + 16) == mix then
						local cx, cz = mx + 8, mz + 8
						local e, w, s, n = World.height(cx + 12, cz), World.height(cx - 12, cz), World.height(cx, cz + 12), World.height(cx, cz - 12)
						table.insert(fields, { name = crop, x = cx, y = (e + w + s + n) / 4, z = cz, turn = 0, lean = math.atan2(e - w, 24), side = math.atan2(n - s, 24), far = true })
					end
				end
				continue
			end
			local x, z = x0 + (a + 0.12 + 0.76 * u) * 16, z0 + (b + 0.12 + 0.76 * v) * 16
			local name: string?, wild, wet = nil, 0.7, false
			if planted then
				if (a + b) % 2 == 0 then
					x, z, name = mx, mz, planted
				end
			else
				local list = LAND[World.growsAt(x, z)]
				if list then
					for _, plant in list do
						pick -= plant.share
						if pick < 0 then
							name, wild, wet = plant.name .. (1 + math.floor(shape * plant.kinds)), plant.wild, plant.wet == true
							break
						end
					end
				end
			end
			if not name then
				continue
			end
			local big = BIG[(name:gsub("%d+$", ""))] == true or planted ~= nil
			if World.clear(x, z) < (if big then 15 else 9) then
				continue
			end
			local y = World.height(x, z)
			if (y < World.SEA + 0.9 and not wet) or y < World.SEA - 0.7 then
				continue
			end
			local dx, dz = World.height(x + 4, z) - y, World.height(x, z + 4) - y
			local steep = math.sqrt(dx * dx + dz * dz) / 4
			if steep > wild then
				continue
			end
			local lies = wild < 0.5 -- things that lie on the ground lean with it
			table.insert(things, {
				name = name,
				x = x,
				y = y - (if name:find("Rock") then math.min(3.6, 0.3 + 3.4 * steep) else math.min(1.6, 1.4 * steep * (if lies then 0.2 else 1))),
				z = z,
				turn = turn * 2 * math.pi,
				lean = if lies then math.atan2(dx, 4) else 0,
				side = if lies then -math.atan2(dz, 4) else 0,
				far = big,
			})
		end
	end
	return { things = things, rows = rows, fields = fields }
end

return Growth
