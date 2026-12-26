--!strict
-- DREAM CITY: where the rides are at any moment. The server and every device use the same sums, so nothing has to be sent.
local RideMath = {}

local TURN = 2 * math.pi

-- the big wheel and the carousel turn all the time
function RideMath.turn(t: number, period: number): number
	return (t % period) / period * TURN
end

-- the fair train waits at the station, then goes round once. Returns 0 to 1 along the track.
RideMath.WAIT = 8
function RideMath.train(t: number, period: number): number
	local u = t % period
	if u < RideMath.WAIT then
		return 0
	end
	local f = (u - RideMath.WAIT) / (period - RideMath.WAIT)
	return f * f * (3 - 2 * f)
end

-- seconds until the train stands at the station (0 = it is there now)
function RideMath.trainDue(t: number, period: number): number
	local u = t % period
	return if u < RideMath.WAIT - 2 then 0 else period - u
end

-- an oval track, cut into equal steps so the train does not speed up in the bends
export type Track = { x: { number }, z: { number }, length: number }
function RideMath.track(rx: number, rz: number): Track
	local n = 720
	local far = { 0 }
	local xs, zs = { 0 }, { -rz }
	for i = 1, n do
		local a = i / n * TURN
		xs[i + 1], zs[i + 1] = rx * math.sin(a), -rz * math.cos(a)
		local dx, dz = xs[i + 1] - xs[i], zs[i + 1] - zs[i]
		far[i + 1] = far[i] + math.sqrt(dx * dx + dz * dz)
	end
	local total = far[n + 1]
	local track: Track = { x = {}, z = {}, length = total }
	local steps, k = 400, 1
	for i = 0, steps do
		local want = total * i / steps
		while k < n and far[k + 1] < want do
			k += 1
		end
		local f = (want - far[k]) / math.max(1e-6, far[k + 1] - far[k])
		track.x[i + 1], track.z[i + 1] = xs[k] + (xs[k + 1] - xs[k]) * f, zs[k] + (zs[k + 1] - zs[k]) * f
	end
	return track
end

-- the place on the track after so many studs, and the direction the train looks there
function RideMath.along(track: Track, studs: number): (number, number, number, number)
	local steps = #track.x - 1
	local u = (studs / track.length) % 1 * steps
	local i = math.floor(u)
	local f = u - i
	local x1, z1, x2, z2 = track.x[i + 1], track.z[i + 1], track.x[i + 2], track.z[i + 2]
	local dx, dz = x2 - x1, z2 - z1
	local d = math.sqrt(dx * dx + dz * dz)
	return x1 + dx * f, z1 + dz * f, dx / d, dz / d
end

-- a swing: it starts softly, swings, and comes to rest softly
function RideMath.swing(t: number, since: number, moving: boolean, most: number): number
	local age = math.max(0, t - since)
	local size = if moving then most * math.min(1, age / 5) else most * math.max(0, 1 - age / 3.5)
	return size * math.sin(t * 2.5)
end

-- Long rides: the sky train, the plane, the helicopter, the tour boat, the lazy river, the camels ----------------------------------
-- A route is written down as "x,y,z,speed[,wait]|x,y,z,speed|..." measured from the middle part of the ride.
-- loop: it ends where it began. back: it goes there and comes back the same way.
export type Leg = { from: number, till: number, at: number, speed: number, gain: number }
export type Stop = { at: number, from: number, till: number }
export type Trip = { pos: { Vector3 }, far: { number }, length: number, legs: { Leg }, stops: { Stop }, half: number, period: number, loop: boolean, back: boolean }

-- a smooth line through points: between b and c, on the way from a to d. It never makes loops (centripetal Catmull-Rom).
local function smooth(a: Vector3, b: Vector3, c: Vector3, d: Vector3, u: number): Vector3
	local t1 = math.sqrt(math.max(1e-4, (b - a).Magnitude))
	local t2 = t1 + math.sqrt(math.max(1e-4, (c - b).Magnitude))
	local t3 = t2 + math.sqrt(math.max(1e-4, (d - c).Magnitude))
	local t = t1 + (t2 - t1) * u
	local a1 = a * ((t1 - t) / t1) + b * (t / t1)
	local a2 = b * ((t2 - t) / (t2 - t1)) + c * ((t - t1) / (t2 - t1))
	local a3 = c * ((t3 - t) / (t3 - t2)) + d * ((t - t2) / (t3 - t2))
	local b1 = a1 * ((t2 - t) / t2) + a2 * (t / t2)
	local b2 = a2 * ((t3 - t) / (t3 - t1)) + a3 * ((t - t1) / (t3 - t1))
	return b1 * ((t2 - t) / (t2 - t1)) + b2 * ((t - t1) / (t2 - t1))
end

-- reads a list of numbers like "1,2,3|4,5,6"
local function points(path: string): { { number } }
	local list = {}
	for _, one in path:split("|") do
		local numbers = {}
		for _, word in one:split(",") do
			table.insert(numbers, tonumber(word) or 0)
		end
		table.insert(list, numbers)
	end
	return list
end

function RideMath.trip(path: string, loop: boolean?, back: boolean?): Trip
	local place, speed, wait = {}, {}, {}
	for i, p in points(path) do
		place[i], speed[i], wait[i] = Vector3.new(p[1], p[2], p[3]), p[4] or 10, p[5] or 0
	end
	if loop then
		table.insert(place, place[1])
		table.insert(speed, speed[1])
		table.insert(wait, 0)
	end
	local n = #place
	local trip: Trip = { pos = { place[1] }, far = { 0 }, length = 0, legs = {}, stops = {}, half = 0, period = 0, loop = loop == true, back = back == true }
	local mark = { 0 }
	for i = 1, n - 1 do
		local b, c = place[i], place[i + 1]
		local a = if i > 1 then place[i - 1] elseif loop then place[n - 1] else b * 2 - c
		local d = if i + 2 <= n then place[i + 2] elseif loop then place[2] else c * 2 - b
		local steps = math.max(8, math.ceil((c - b).Magnitude / 3))
		for j = 1, steps do
			local p = smooth(a, b, c, d, j / steps)
			table.insert(trip.far, trip.far[#trip.far] + (p - trip.pos[#trip.pos]).Magnitude)
			table.insert(trip.pos, p)
		end
		mark[i + 1] = trip.far[#trip.far]
	end
	trip.length = mark[n]
	local t = 0
	for i = 1, n do
		if wait[i] > 0 then
			table.insert(trip.stops, { at = mark[i], from = t, till = t + wait[i] })
			t += wait[i]
		end
		if i < n then
			-- from one point to the next the speed changes evenly
			local seconds = 2 * (mark[i + 1] - mark[i]) / math.max(2, speed[i] + speed[i + 1])
			table.insert(trip.legs, { from = t, till = t + seconds, at = mark[i], speed = speed[i], gain = (speed[i + 1] - speed[i]) / seconds })
			t += seconds
		end
	end
	trip.half = t
	trip.period = if back then 2 * t else t
	return trip
end

-- how many studs along the route it is at a moment
function RideMath.tripStuds(trip: Trip, t: number): number
	local u = t % trip.period
	if u > trip.half then
		u = 2 * trip.half - u
	end
	for _, leg in trip.legs do
		if u < leg.from then
			return leg.at
		elseif u < leg.till then
			local d = u - leg.from
			return leg.at + leg.speed * d + leg.gain * d * d / 2
		end
	end
	return trip.length
end

-- the place after so many studs. A straight piece is added before the start and after the end, for the carriages of a train.
function RideMath.tripAt(trip: Trip, studs: number): Vector3
	local far, pos = trip.far, trip.pos
	local d = if trip.loop then studs % trip.length else studs
	local low, high = 1, #far
	while high - low > 1 do
		local middle = (low + high) // 2
		if far[middle] <= d then
			low = middle
		else
			high = middle
		end
	end
	return pos[low] + (pos[low + 1] - pos[low]) * ((d - far[low]) / math.max(1e-9, far[low + 1] - far[low]))
end

-- the direction it looks there. A longer reach makes turns softer.
function RideMath.tripLook(trip: Trip, studs: number, reach: number?): Vector3
	local e = reach or 3
	local way = RideMath.tripAt(trip, studs + e) - RideMath.tripAt(trip, studs - e)
	return if way.Magnitude > 1e-6 then way.Unit else Vector3.new(0, 0, -1)
end

-- the direction seen from above, also while a helicopter goes straight up
function RideMath.tripFlat(trip: Trip, studs: number): Vector3
	for _, e in { 6, 12, 24, 40 } do
		local way = (RideMath.tripAt(trip, studs + e) - RideMath.tripAt(trip, studs - e)) * Vector3.new(1, 0, 1)
		if way.Magnitude > e * 0.3 then
			return way.Unit
		end
	end
	return Vector3.new(0, 0, -1)
end

-- all the times it stands at a stop, in one round. There and back means twice.
local function windows(trip: Trip, index: number): { { number } }
	local stop = trip.stops[index]
	if not stop then
		return {}
	end
	local list = { { stop.from, stop.till } }
	if trip.back then
		table.insert(list, { trip.period - stop.till, trip.period - stop.from })
	end
	return list
end

-- seconds until it stands at this stop with enough time left to get on. 0 means: it is there now.
function RideMath.tripDue(trip: Trip, index: number, t: number): number
	local u = t % trip.period
	local best = math.huge
	for _, one in windows(trip, index) do
		if u >= one[1] and u < one[2] - 1.5 then
			return 0
		end
		best = math.min(best, (one[1] - u) % trip.period)
	end
	return best
end

-- the stop where it stands right now, and how many seconds it stays. nil means: it is on its way.
function RideMath.tripStop(trip: Trip, t: number): (number?, number)
	local u = t % trip.period
	for i in trip.stops do
		for _, one in windows(trip, i) do
			if u >= one[1] and u < one[2] then
				return i, one[2] - u
			end
		end
	end
	return nil, 0
end

-- the stop it comes to next
function RideMath.tripNext(trip: Trip, t: number): number
	local here = RideMath.tripStop(trip, t)
	local best, soon = 1, math.huge
	for i in trip.stops do
		if i ~= here then
			for _, one in windows(trip, i) do
				local due = (one[1] - t) % trip.period
				if due < soon then
					best, soon = i, due
				end
			end
		end
	end
	return best
end

-- Slides and the zip line: a smooth line through points, and how far you are after a while --------------------------------------------
export type Way = { trip: Trip, speed: number }
function RideMath.way(path: string, speed: number): Way
	return { trip = RideMath.trip(path), speed = speed }
end

-- one small step down a slide: steep pieces are fast, flat pieces slow you down
function RideMath.slideStep(way: Way, studs: number, speed: number, dt: number): (number, number)
	local look = RideMath.tripLook(way.trip, studs, 1.5)
	local quick = speed + (-look.Y * 60 - 0.4 * (speed - 16)) * dt
	quick = math.clamp(quick, 11, way.speed)
	return studs + quick * dt, quick
end

return RideMath
