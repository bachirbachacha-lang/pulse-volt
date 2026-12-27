--!strict
-- DREAM CITY: the shape of the land around the two cities. Only sums, no parts: the same numbers are used by land.py for the pictures.
local Dunes = {}

Dunes.LOW = -0.3 -- the flat desert next to the city
Dunes.EDGE = { -1000, 1030, -1200, 900 } -- the whole map without the sea: x from, x to, z from, z to
local CITY = { -306, 314, -594, 306 }
local BAY = { 314, 906, -602, 442 }
-- places in the desert that stay flat: x, z, radius
Dunes.FLAT = { { -470, -120, 74 } }
-- hollows with water in the sand: x, z, radius, how deep. The water is at -4, like the sea
Dunes.PONDS = { { -500, -98, 34, 9.5 } }
-- tracks of hard earth stay flat: from x, z to x, z, half as wide as this
Dunes.TRACKS = { { -302, -109, -410, -118, 5 } }

-- a number between 0 and 1 that looks random but is always the same for the same place
local function dice(i: number, j: number): number
	local n = (i * 73 + j * 179 + 100003) % 4093
	n = (n * n * 7 + n * 131 + 37) % 4093
	n = (n * n * 11 + n * 17 + 5) % 4093
	return n / 4092
end
local function smooth(t: number): number
	t = math.clamp(t, 0, 1)
	return t * t * (3 - 2 * t)
end
Dunes.smooth = smooth

-- soft hills of height 0 to 1
function Dunes.noise(x: number, z: number): number
	local i, j = math.floor(x), math.floor(z)
	local u, v = smooth(x - i), smooth(z - j)
	local a, b, c, d = dice(i, j), dice(i + 1, j), dice(i, j + 1), dice(i + 1, j + 1)
	return (a + (b - a) * u) * (1 - v) + (c + (d - c) * u) * v
end
local noise = Dunes.noise

local function outside(box: { number }, x: number, z: number): number
	local dx, dz = math.max(box[1] - x, 0, x - box[2]), math.max(box[3] - z, 0, z - box[4])
	return math.sqrt(dx * dx + dz * dz)
end

-- is this the desert? Not the cities, and not the beach
function Dunes.desert(x: number, z: number): boolean
	return x < Dunes.BEACH[1] and not (x > -304 and x < 312 and z > -592 and z < 304) and not (x > 330 and x < 906 and z > -600 and z < 440) and not (x > 304 and x < 338 and z > -116 and z < -68)
end

-- how high the land is here, and what it is made of: 0 sand, 1 rock, 2 a track of hard earth
function Dunes.height(x: number, z: number): (number, number)
	local far = math.min(outside(CITY, x, z), outside(BAY, x, z))
	local open = smooth((far - 6) / 120) * smooth((896 - x) / 150)
	for _, flat in Dunes.FLAT do
		local dx, dz = x - flat[1], z - flat[2]
		open *= smooth((math.sqrt(dx * dx + dz * dz) - flat[3]) / 70)
	end
	local kind = 0
	for _, track in Dunes.TRACKS do
		local ux, uz = track[3] - track[1], track[4] - track[2]
		local t = math.clamp(((x - track[1]) * ux + (z - track[2]) * uz) / (ux * ux + uz * uz), 0, 1)
		local dx, dz = x - track[1] - t * ux, z - track[2] - t * uz
		local by = math.sqrt(dx * dx + dz * dz) - track[5]
		open *= smooth(by / 34)
		if by < 0 then
			kind = 2
		end
	end
	if open <= 0 then
		local low = Dunes.LOW
		for _, pond in Dunes.PONDS do
			local dx, dz = x - pond[1], z - pond[2]
			low -= pond[4] * smooth((1 - math.sqrt(dx * dx + dz * dz) / pond[3]) / 0.9)
		end
		return low, kind
	end
	-- long sand dunes across the wind, with smaller waves on top
	local u, v = x * 0.87 + z * 0.5, z * 0.87 - x * 0.5
	local bend = 26 * noise(v / 140 + 31, 7.5)
	local a = 1 - math.abs(2 * noise((u + bend) / 118, v / 300) - 1)
	local b = 1 - math.abs(2 * noise((u + bend) / 47 + 19, v / 95 + 4) - 1)
	local sand = 36 * a * a * (0.35 + 0.65 * noise(x / 260 + 3, z / 260 + 8)) + 7 * b * b + 1.6 * noise(x / 17, z / 17)
	-- rocky hills with steps, further away
	local border = far + 150 * (noise(x / 90 + 13, z / 90 + 77) - 0.5) + 60 * (noise(x / 31, z / 31 + 5) - 0.5)
	local hills = smooth((border - 260) / 110) * smooth((noise(x / 165 + 50, z / 165 + 20) - 0.5) / 0.09)
	if hills > 0 then
		-- not next to the roads that leave the two cities
		local road = math.huge
		if x < 0 then
			road = math.abs(z - 94 + (306 + x) * 0.16)
		end
		if z > 90 then
			road = math.min(road, if z < 470 then math.abs(x + 435) else math.abs(x + 900 - z) * 0.7)
		elseif z < 0 then
			road = math.min(road, math.abs(x - 126), math.abs(x - 785))
		end
		hills *= smooth((road - 80) / 120)
	end
	local rock = 0
	if hills > 0 then
		local high = 40 + 58 * noise(x / 110 + 5, z / 110 + 60)
		local step = 13
		local whole = high * hills
		local level = math.floor(whole / step)
		rock = step * (level + smooth((whole / step - level - 0.55) / 0.45)) + 3 * noise(x / 21 + 9, z / 21)
	end
	return Dunes.LOW + open * (sand * (1 - 0.8 * hills) + rock), if open * rock > 3.5 then 1 else 0
end

-- the pond of Sunset Park: a hollow with crooked, sloping banks. x from, x to, z from, z to, how high the water stands
Dunes.LAKE = { -256, -192, 168, 220, -0.8 }
-- how high the ground is there, and what it is made of: 0 sand, 1 mud, 2 grass
function Dunes.lake(x: number, z: number): (number, number)
	local l = Dunes.LAKE
	local dx = (x - (l[1] + l[2]) / 2) / ((l[2] - l[1]) / 2 - 4)
	local dz = (z - (l[3] + l[4]) / 2) / ((l[4] - l[3]) / 2 - 4)
	local far = math.sqrt(dx * dx + dz * dz) + 0.3 * (noise(x / 11 + 65, z / 11 + 9) - 0.5) + 0.1 * (noise(x / 4.3 + 99, z / 4.3) - 0.5)
	local h = -0.32 - 7.2 * smooth((1 - far) / 0.55)
	return h, if h > -0.62 then 2 elseif h > -3.6 then 0 else 1
end

-- the beach: flat sand, then slowly into the sea. Small waves in the sand make the waterline crooked.
Dunes.BEACH = { 904, 1032, -1200, 900 }
Dunes.SHORE = 956 -- from here on the lower part is filled with water
function Dunes.beach(x: number, z: number): number
	local wave = 0.5 * noise(x / 13 + 70, z / 19) + 0.35 * noise(x / 5, z / 7 + 40)
	if x < 930 then
		return -0.62 + 0.18 * wave
	end
	return -0.62 - (x - 930) * 0.121 + wave * smooth((x - 930) / 18) + 0.18 * wave * (1 - smooth((x - 930) / 18))
end

-- green rocks in the sea: middle x, z, radius, how high
Dunes.ISLES = { { 1560, 360, 86, 40 }, { 1240, 420, 48, 20 } }
function Dunes.isle(isle: { number }, x: number, z: number): number
	local dx, dz = x - isle[1], z - isle[2]
	local far = math.sqrt(dx * dx + dz * dz) / isle[3] + 0.34 * (noise(x / 19 + 11, z / 19 + 3) - 0.5) + 0.12 * (noise(x / 7, z / 7) - 0.5)
	return -16 + (isle[4] + 16) * smooth((1 - far) / 0.62) + 2.5 * noise(x / 9, z / 9 + 30)
end

return Dunes
