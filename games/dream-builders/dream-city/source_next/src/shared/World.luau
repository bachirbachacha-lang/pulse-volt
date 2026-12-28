--!strict
--!native
--!optimize 2
-- DREAM WORLD: the shape of the huge land around the two cities, 8192 by 8192 studs: mountains, a canyon, a river, a lake,
-- fields, islands and the sea. The big shape comes from a map with one height every 16 studs (Earth1 to Earth3, made by
-- worldfile.py), the small bumps are sums. The same place always has the same height, on the server and on every device.
local Dunes = require(script.Parent.Dunes)
local Highways = require(script.Parent.Highways)

local World = {}

World.X0, World.X1, World.Z0, World.Z1 = -4608, 3584, -4096, 4096
World.SEA = -4 -- the water of the sea, the river and the lake stands here
World.FLOOR = -15.8 -- the bottom of the sea
-- what the ground is made of
World.KIND = { sand = 0, sandstone = 1, track = 2, meadow = 3, forest = 4, rock = 5, snow = 6, red = 7, bank = 8, soil = 9, beach = 10, bed = 11, pad = 12 }
-- what grows there
World.GROWS = { none = 0, pines = 1, mixed = 2, meadow = 3, desert = 4, red = 5, snowpines = 6, stones = 7, beach = 8, wheat = 9, vines = 10, orchard = 11, river = 12, sunflowers = 13, lavender = 14, grove = 15, greens = 16 }

local X0, Z0 = World.X0, World.Z0
local STEP, N = 16, 513
local LOW, FINE = -16, 0.077
local CITY = { -306, 314, -594, 306 }
local BAY = { 314, 906, -602, 442 }

local heights: buffer = buffer.create(0) -- one number for every point of the map
local ground: buffer = buffer.create(0)
local grows: buffer = buffer.create(0)
local ready = false

-- the 90 letters the map is written with
local function letters(): buffer
	local b, n = buffer.create(256), 0
	for c = 33, 126 do
		if c ~= 34 and c ~= 92 and c ~= 93 and c ~= 96 then
			buffer.writeu8(b, c, n)
			n += 1
		end
	end
	return b
end

local function runs(text: string, letter: buffer): buffer
	local from, to, at = buffer.fromstring(text), buffer.create(N * N), 0
	for i = 0, buffer.len(from) - 2, 2 do
		local value, times = buffer.readu8(letter, buffer.readu8(from, i)), buffer.readu8(letter, buffer.readu8(from, i + 1)) + 1
		buffer.fill(to, at, value, times)
		at += times
	end
	return to
end

-- the roads and the flat places are exact. They are kept by squares of 128 studs, so only the ones that are close count
local SQUARE = 128
local LAWN = 0.32 -- the grass of a town lies this much under its floor
local DEEP = 0.9 -- the ground of a town lies this much under its floors
local BESIDE, SOFT = 8, 40 -- next to a road the ground is flat for 8 studs and then goes over into the land for 40
local ways: { [number]: { { number } } } = {}
local pads: { [number]: { Highways.Pad } } = {}
local greens: { [number]: { { number } } } = {} -- grass and basins in the towns, by square
local function squares(x0: number, x1: number, z0: number, z1: number, add: (key: number) -> ())
	for i = (x0 - X0) // SQUARE, (x1 - X0) // SQUARE do
		for j = (z0 - Z0) // SQUARE, (z1 - Z0) // SQUARE do
			add(i * 64 + j)
		end
	end
end
local function plan()
	for _, list in { Highways.greens, Highways.holes } do
		for _, one in list do
			squares(one[1], one[2], one[3], one[4], function(key)
				greens[key] = greens[key] or {}
				table.insert(greens[key], one)
			end)
		end
	end
	for _, pad in Highways.pads do
		squares(pad.x0 - SOFT, pad.x1 + SOFT, pad.z0 - SOFT, pad.z1 + SOFT, function(key)
			pads[key] = pads[key] or {}
			table.insert(pads[key], pad)
		end)
	end
	for _, road in Highways.roads do
		local way, half = road.way, road.wide / 2 + BESIDE
		for i = 1, #way - 5, 3 do
			local x, y, z, u, v, w = way[i], way[i + 1], way[i + 2], way[i + 3], way[i + 4], way[i + 5]
			local at = (i - 1) // 3 + 1
			local bridge = road.bridge:sub(at, at) == "1" or road.bridge:sub(at + 1, at + 1) == "1"
			local one = { x, z, u - x, w - z, (u - x) ^ 2 + (w - z) ^ 2, y, v - y, half, if bridge then 1 else 0 }
			local far = half + SOFT
			squares(math.min(x, u) - far, math.max(x, u) + far, math.min(z, w) - far, math.max(z, w) + far, function(key)
				ways[key] = ways[key] or {}
				table.insert(ways[key], one)
			end)
		end
	end
end

-- reads the map. This happens once, the first time somebody asks for a height
function World.load()
	if ready then
		return
	end
	ready = true
	local letter, at = letters(), 0
	heights = buffer.create(N * N * 4)
	for _, name in { "Earth1", "Earth2", "Earth3" } do
		local text = buffer.fromstring((require :: any)(script.Parent:FindFirstChild(name)))
		for i = 0, buffer.len(text) - 2, 2 do
			local v = buffer.readu8(letter, buffer.readu8(text, i)) * 90 + buffer.readu8(letter, buffer.readu8(text, i + 1))
			buffer.writef32(heights, at, LOW + v * FINE)
			at += 4
		end
	end
	local kinds = require(script.Parent.EarthKinds)
	ground, grows = runs(kinds.ground, letter), runs(kinds.grows, letter)
	plan()
end

local function outside(box: { number }, x: number, z: number): number
	local dx, dz = math.max(box[1] - x, 0, x - box[2]), math.max(box[3] - z, 0, z - box[4])
	return math.sqrt(dx * dx + dz * dz)
end

-- 1 next to the two cities, where the land of the module Dunes counts, 0 far away
function World.core(x: number, z: number): number
	local far = math.min(outside(CITY, x, z), outside(BAY, x, z))
	local dx, dz = x + 470, z + 120
	local t = math.clamp((330 - math.min(far, math.sqrt(dx * dx + dz * dz) - 90)) / 150, 0, 1)
	return t * t * (3 - 2 * t)
end

-- the big map between its points, soft in every direction: the height and how it rises to the east and to the south
local function big(x: number, z: number): (number, number, number)
	local u, v = (x - X0) / STEP, (z - Z0) / STEP
	local i, j = math.clamp(math.round(u), 1, N - 2), math.clamp(math.round(v), 1, N - 2)
	local a, b = math.clamp(u - i, -0.5, 0.5), math.clamp(v - j, -0.5, 0.5)
	local a0, a1, a2 = 0.5 * (0.5 - a) * (0.5 - a), 0.75 - a * a, 0.5 * (0.5 + a) * (0.5 + a)
	local b0, b1, b2 = 0.5 * (0.5 - b) * (0.5 - b), 0.75 - b * b, 0.5 * (0.5 + b) * (0.5 + b)
	local at = ((i - 1) * N + j - 1) * 4
	local p, q, r = buffer.readf32(heights, at), buffer.readf32(heights, at + 4), buffer.readf32(heights, at + 8)
	local r0, d0 = p * b0 + q * b1 + r * b2, p * (b - 0.5) - 2 * b * q + r * (b + 0.5)
	at += N * 4
	p, q, r = buffer.readf32(heights, at), buffer.readf32(heights, at + 4), buffer.readf32(heights, at + 8)
	local r1, d1 = p * b0 + q * b1 + r * b2, p * (b - 0.5) - 2 * b * q + r * (b + 0.5)
	at += N * 4
	p, q, r = buffer.readf32(heights, at), buffer.readf32(heights, at + 4), buffer.readf32(heights, at + 8)
	local r2, d2 = p * b0 + q * b1 + r * b2, p * (b - 0.5) - 2 * b * q + r * (b + 0.5)
	return r0 * a0 + r1 * a1 + r2 * a2, (r0 * (a - 0.5) - 2 * a * r1 + r2 * (a + 0.5)) / STEP, (d0 * a0 + d1 * a1 + d2 * a2) / STEP
end

local function point(x: number, z: number): number
	return math.clamp(math.round((x - X0) / STEP), 0, N - 1) * N + math.clamp(math.round((z - Z0) / STEP), 0, N - 1)
end

-- what grows here (a number of World.GROWS). 0: nothing, this is a road, a town or water
function World.growsAt(x: number, z: number): number
	World.load()
	return buffer.readu8(grows, point(x, z))
end

-- 0 on roads and in towns, 1 in the wild, and in between on the way
local function wild(x: number, z: number): number
	local u, v = math.clamp((x - X0) / STEP, 0, N - 1.001), math.clamp((z - Z0) / STEP, 0, N - 1.001)
	local i, j = math.floor(u), math.floor(v)
	local a, b, at = u - i, v - j, i * N + j
	local p, q = math.min(buffer.readu8(grows, at), 1), math.min(buffer.readu8(grows, at + 1), 1)
	local r, s = math.min(buffer.readu8(grows, at + N), 1), math.min(buffer.readu8(grows, at + N + 1), 1)
	return (p * (1 - b) + q * b) * (1 - a) + (r * (1 - b) + s * b) * a
end

local noise = math.noise

-- the distance to the flat strip of the nearest road (below 0 on the road and right next to it), how high the road is there, and if it is a bridge
local function road(key: number, x: number, z: number): (number, number, boolean)
	local best, high, bridge = math.huge, 0, false
	for _, one in ways[key] do
		local px, pz = x - one[1], z - one[2]
		local t = math.clamp((px * one[3] + pz * one[4]) / one[5], 0, 1)
		px -= t * one[3]
		pz -= t * one[4]
		local by = math.sqrt(px * px + pz * pz) - one[8]
		if by < best then
			best, high, bridge = by, one[6] + t * one[7], one[9] == 1
		end
	end
	return best, high, bridge
end

-- how far it is from here to the edge of the nearest road or town (big numbers only say: far away)
function World.clear(x: number, z: number): number
	if not ready then
		World.load()
	end
	local best = math.huge
	if x < X0 or z < Z0 or x >= World.X1 or z >= World.Z1 then
		return best
	end
	local key = (x - X0) // SQUARE * 64 + (z - Z0) // SQUARE
	if ways[key] then
		best = (road(key, x, z)) + BESIDE
	end
	local flat = pads[key]
	if flat then
		for _, pad in flat do
			local dx, dz = math.max(pad.x0 - x, 0, x - pad.x1), math.max(pad.z0 - z, 0, z - pad.z1)
			best = math.min(best, math.sqrt(dx * dx + dz * dz))
		end
	end
	return best
end

-- the lawn or basin of a town at this place. A basin comes after the grass around it
local function basin(key: number, x: number, z: number): { number }?
	local special: { number }? = nil
	if greens[key] then
		for _, one in greens[key] do
			if x > one[1] and x < one[2] and z > one[3] and z < one[4] then
				special = one
			end
		end
	end
	return special
end

-- the land with its flat places and roads: gives back the height and what the ground is made of
local function level(x: number, z: number, h: number, kind: number): (number, number)
	local key = (x - X0) // SQUARE * 64 + (z - Z0) // SQUARE
	local flat = pads[key]
	if flat then
		for _, pad in flat do
			local dx, dz = math.max(pad.x0 - x, 0, x - pad.x1), math.max(pad.z0 - z, 0, z - pad.z1)
			local d = math.sqrt(dx * dx + dz * dz)
			if d <= 4 then
				local special = basin(key, x, z)
				if not special then
					-- at the edge of the flat place: where a harbour goes on into the sea there is no wall of sand
					local nx, nz = math.clamp(x, pad.x0 + 1, pad.x1 - 1), math.clamp(z, pad.z0 + 1, pad.z1 - 1)
					local by = basin((nx - X0) // SQUARE * 64 + (nz - Z0) // SQUARE, nx, nz)
					special = if by and by[6] == 11 then by else nil
				end
				if special then
					if special[6] then
						return special[5], special[6]
					end
					return special[5] - LAWN, 3
				end
				return pad.y - DEEP, kind
			elseif d < SOFT then
				local t, edge = (d - 4) / (SOFT - 4), pad.y - DEEP
				-- where the harbour of a town goes on into the sea, the bed of the harbour goes on too
				local nx, nz = math.clamp(x, pad.x0 + 1, pad.x1 - 1), math.clamp(z, pad.z0 + 1, pad.z1 - 1)
				local by = basin((nx - X0) // SQUARE * 64 + (nz - Z0) // SQUARE, nx, nz)
				if by and by[6] == 11 then
					edge = by[5]
				end
				h = edge + (h - edge) * t * t * (3 - 2 * t)
			end
		end
	end
	if ways[key] then
		local by, high, bridge = road(key, x, z)
		by = math.max(by, 0)
		if by < SOFT then
			local t = by / SOFT
			t = t * t * (3 - 2 * t)
			if not bridge then
				h = high - 0.7 + (h - high + 0.7) * t
				if by < 1 and (kind == 3 or kind == 4) then
					kind = 2
				end
			elseif h > high - 0.7 then
				h = high - 0.7 + (h - high + 0.7) * t
			end
		end
	end
	return h, kind
end

-- how high the ground is here, and what it is made of (a number of World.KIND)
function World.height(x: number, z: number): (number, number)
	if not ready then
		World.load()
	end
	-- the beach of Dream Bay
	if x >= 904 and x < 1032 and z >= -1200 and z < 900 then
		return Dunes.beach(x, z), 0
	end
	local core = if x < 904 then World.core(x, z) else 0
	if core >= 1 then
		local old, made = Dunes.height(x, z)
		return level(x, z, old, made)
	end
	local h, ax, az = big(x, z)
	local steep = math.sqrt(ax * ax + az * az)
	-- the border between two kinds of ground is never a straight line
	local jx, jz = noise(x / 19, z / 19, 3.7), noise(x / 19, z / 19, 11.3)
	local kind = buffer.readu8(ground, point(x + 15 * jx, z + 15 * jz))
	if h < World.SEA - 0.3 then
		if x > 1100 then
			for _, isle in Dunes.ISLES do
				if math.abs(x - isle[1]) < isle[3] * 1.3 and math.abs(z - isle[2]) < isle[3] * 1.3 then
					local top = Dunes.isle(isle, x, z)
					if top > h then
						local rise = math.max(math.abs(Dunes.isle(isle, x + 3, z) - top), math.abs(Dunes.isle(isle, x, z + 3) - top))
						return top, if top > 4 and rise < 2.6 then 3 elseif top < -2 then 11 else 5
					end
				end
			end
		end
		return level(x, z, h, if core > 0 then 0 else 11)
	end
	-- small bumps: hardly any in a meadow, big ones on the rocks, none on the roads and in the towns
	local free = wild(x, z)
	if free > 0 then
		local t = math.clamp((steep - 0.4) / 0.9, 0, 1)
		local rough = t * t * (3 - 2 * t)
		local bumps = 0.9 * noise(x / 31, z / 31, 0.5) + 0.35 * jx
		if rough > 0 then
			bumps += rough * (7 * (0.42 - math.abs(noise(x / 46, h / 60, z / 46))) + 3.4 * (0.4 - math.abs(noise(x / 17, z / 17, h / 40))))
		end
		if kind == 0 or kind == 1 then
			bumps += 0.8 * (0.3 - math.abs(noise((x * 0.87 + z * 0.5) / 13, (z * 0.87 - x * 0.5) / 60, 2)))
		end
		h += free * bumps
	end
	-- bare rock where it is steep, a little green where a rock is flat
	if (steep > 0.82 + 0.5 * jx and (kind == 3 or kind == 4)) or (kind == 6 and steep > 1.35 + 0.6 * jx) then
		kind = 5
	elseif kind == 5 and steep < 0.42 + 0.3 * jz and h < 300 then
		kind = 4
	end
	if core > 0 then
		local near, made = Dunes.height(x, z)
		h += (near - h) * core
		if core > 0.5 + 0.3 * jx then
			kind = made
		end
	end
	return level(x, z, h, kind)
end

-- is this square nothing but deep sea? Then nobody has to work out its heights
function World.open(x0: number, z0: number, size: number): boolean
	World.load()
	if x0 < 1040 then
		return false
	end
	for _, isle in Dunes.ISLES do
		local r = isle[3] * 1.4
		if isle[1] + r > x0 and isle[1] - r < x0 + size and isle[2] + r > z0 and isle[2] - r < z0 + size then
			return false
		end
	end
	for i = (x0 - X0) // STEP - 1, (x0 + size - X0) // STEP + 1 do
		for j = (z0 - Z0) // STEP - 1, (z0 + size - Z0) // STEP + 1 do
			if i >= 0 and i < N and j >= 0 and j < N and buffer.readf32(heights, (i * N + j) * 4) > World.FLOOR + 0.06 then
				return false
			end
		end
	end
	return true
end

-- can a boat float here? The water must be deep enough, and the edge of the map is closed
function World.sails(x: number, z: number): boolean
	if x < X0 + 100 or x > World.X1 - 100 or z < Z0 + 100 or z > World.Z1 - 100 then
		return false
	end
	World.load()
	return (World.height(x, z)) < World.SEA - 1.4
end

-- is this place inside the map?
function World.inside(x: number, z: number): boolean
	return x > X0 and x < World.X1 and z > Z0 and z < World.Z1
end

return World
