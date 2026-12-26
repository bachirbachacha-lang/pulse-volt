--!strict
-- DREAM CITY: the sums of bowling. Which pins fall, and how many points a game has.
local BowlMath = {}

BowlMath.TURNS = 5
BowlMath.AIM = 41 -- the arrow over the lane has this many places, the middle one is 21

export type Pin = { x: number, z: number } -- x: to the side, z: how far down the lane

local BALL, PIN = 0.55, 0.24

-- Rolls the ball along the line x and tells which pins fall, and when and in which direction.
-- standing: which pins still stand. luck gives numbers between 0 and 1.
export type Hit = { pin: number, x: number, z: number, after: number }
function BowlMath.roll(pins: { Pin }, standing: { [number]: boolean }, x: number, luck: () -> number): { Hit }
	local hits: { Hit } = {}
	local down: { [number]: boolean } = {}
	local at, slip = x, 0
	local first, last = math.huge, -math.huge
	for _, pin in pins do
		first, last = math.min(first, pin.z), math.max(last, pin.z)
	end
	-- a falling pin knocks over the pins it lands on
	local function fall(i: number, dx: number, dz: number, after: number)
		if down[i] or not standing[i] then
			return
		end
		down[i] = true
		table.insert(hits, { pin = i, x = dx, z = dz, after = after })
		for j, other in pins do
			if standing[j] and not down[j] then
				local ox, oz = other.x - pins[i].x, other.z - pins[i].z
				local along = ox * dx + oz * dz
				local aside = math.abs(ox * dz - oz * dx)
				if along > 0 and along < 1.5 and aside < 0.5 and luck() < 0.86 then
					-- it goes on a little to the side where it was hit
					local d = math.sqrt(ox * ox + oz * oz)
					local nx, nz = dx * 0.55 + ox / d * 0.45, dz * 0.55 + oz / d * 0.45
					local n = math.sqrt(nx * nx + nz * nz)
					fall(j, nx / n, nz / n, after + 0.05 + 0.05 * along)
				end
			end
		end
	end
	local z = first - 1.5
	while z < last + 1 do
		z += 0.05
		at += slip * 0.05
		for i, pin in pins do
			if standing[i] and not down[i] then
				local dx, dz = pin.x - at, pin.z - z
				local d = math.sqrt(dx * dx + dz * dz)
				if d < BALL + PIN then
					local nx, nz = dx / math.max(d, 1e-3), dz / math.max(d, 1e-3)
					slip = math.clamp(slip - nx * 0.16, -0.5, 0.5)
					fall(i, nx, math.max(0.15, nz), (z - first + 1.5) / 40)
				end
			end
		end
	end
	return hits
end

-- The points. A strike counts the next two balls too, a spare the next one.
-- Returns the points of every turn so far (nil while they still wait for the next ball).
export type Turn = { balls: { number }, points: number? }
function BowlMath.score(throws: { number }): ({ Turn }, number)
	local turns: { Turn } = {}
	local i, total = 1, 0
	for turn = 1, BowlMath.TURNS do
		if i > #throws then
			break
		end
		local a, b, c = throws[i], throws[i + 1], throws[i + 2]
		local one: Turn = { balls = {}, points = nil }
		if turn == BowlMath.TURNS then
			for k = i, math.min(#throws, i + 2) do
				table.insert(one.balls, throws[k])
			end
			local bonus = a == 10 or b ~= nil and a + b == 10
			if b ~= nil and (not bonus or c ~= nil) then
				one.points = a + b + (if bonus then c else 0)
			end
			i += 3
		elseif a == 10 then
			one.balls = { 10 }
			if b ~= nil and c ~= nil then
				one.points = 10 + b + c
			end
			i += 1
		else
			one.balls = { a, b }
			if b ~= nil then
				if a + b < 10 then
					one.points = a + b
				elseif c ~= nil then
					one.points = 10 + c
				end
			end
			i += 2
		end
		total += one.points or 0
		table.insert(turns, one)
	end
	return turns, total
end

-- what comes next: the number of the turn and whether all pins stand again. nil: the game is over.
function BowlMath.next(throws: { number }): (number?, boolean)
	local i = 1
	for turn = 1, BowlMath.TURNS do
		local a, b, c = throws[i], throws[i + 1], throws[i + 2]
		if a == nil then
			return turn, true
		end
		if turn < BowlMath.TURNS then
			if a == 10 then
				i += 1
			elseif b == nil then
				return turn, false
			else
				i += 2
			end
		else
			if b == nil then
				return turn, a == 10
			end
			local bonus = a == 10 or a + b == 10
			if bonus and c == nil then
				return turn, if a == 10 then b == 10 else true
			end
		end
	end
	return nil, false
end

return BowlMath
