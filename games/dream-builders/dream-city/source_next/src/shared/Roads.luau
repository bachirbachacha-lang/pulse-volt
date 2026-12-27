--!strict
-- DREAM CITY: the way along a street. The server and every device work out the same place for a car, so only few messages are needed.
local Routes = require(script.Parent.Routes)

local Roads = {}

export type Piece = { from: number, long: number, x: number, z: number, ux: number, uz: number, vx: number, vz: number, radius: number }
export type Route = { name: string, y: number, cars: number, length: number, pieces: { Piece }, stops: { { number } } }

local TOP = -0.6 -- the asphalt lies this much under the floor of its town

local routes: { Route } = {}
Roads.routes = routes

for _, plan in Routes do
	local corners, pieces, at = plan.corners, {} :: { Piece }, 0
	local n = #corners
	local function unit(a: { number }, b: { number }): (number, number)
		local x, z = b[1] - a[1], b[2] - a[2]
		local far = math.sqrt(x * x + z * z)
		return x / far, z / far
	end
	local before, here = corners[n], corners[1]
	local px, pz = unit(before, here)
	local lx, lz = before[1] + px * before[3], before[2] + pz * before[3] -- where the last turn ended
	for i = 1, n do
		here = corners[i]
		local after = corners[i % n + 1]
		local ux, uz = unit(corners[(i - 2) % n + 1], here)
		local vx, vz = unit(here, after)
		local r = here[3]
		local qx, qz = here[1] - ux * r, here[2] - uz * r
		local long = math.abs((qx - lx) * ux + (qz - lz) * uz)
		table.insert(pieces, { from = at, long = long, x = lx, z = lz, ux = ux, uz = uz, vx = 0, vz = 0, radius = 0 })
		at += long
		-- the turn is a quarter of a circle around this middle
		table.insert(pieces, { from = at, long = r * math.pi / 2, x = qx + vx * r, z = qz + vz * r, ux = ux, uz = uz, vx = vx, vz = vz, radius = r })
		at += r * math.pi / 2
		lx, lz = here[1] + vx * r, here[2] + vz * r
	end
	table.insert(routes, { name = plan.name, y = plan.y + TOP, cars = plan.cars, length = at, pieces = pieces, stops = plan.stops })
end

-- which piece of the route is this, and how far into it
function Roads.piece(route: Route, s: number): (Piece, number, number)
	s %= route.length
	local low, high = 1, #route.pieces
	while low < high do
		local middle = (low + high + 1) // 2
		if route.pieces[middle].from <= s then
			low = middle
		else
			high = middle - 1
		end
	end
	return route.pieces[low], s - route.pieces[low].from, low
end

function Roads.at(route: Route, s: number): (number, number)
	local p, t = Roads.piece(route, s)
	if p.radius == 0 then
		return p.x + p.ux * t, p.z + p.uz * t
	end
	local a = t / p.radius
	local c, d = -math.cos(a) * p.radius, math.sin(a) * p.radius
	return p.x + p.vx * c + p.ux * d, p.z + p.vz * c + p.uz * d
end

-- where a car stands: both axles are on the line, so the back cuts the corner a little, like a real car
function Roads.place(route: Route, s: number, axles: number): CFrame
	local ax, az = Roads.at(route, s + axles / 2)
	local bx, bz = Roads.at(route, s - axles / 2)
	local middle = Vector3.new((ax + bx) / 2, route.y, (az + bz) / 2)
	return CFrame.lookAlong(middle, Vector3.new(ax - bx, 0, az - bz))
end

-- a car is: at this time, here, this fast, and it changes its speed this quickly until it has this speed
export type Motion = { t: number, s: number, v: number, a: number, goal: number }
function Roads.motion(m: Motion, now: number): (number, number)
	local t = math.max(0, now - m.t)
	if m.v == m.goal or m.a <= 0 then
		return m.s + m.v * t, m.v
	end
	local a = if m.goal > m.v then m.a else -m.a
	local needed = (m.goal - m.v) / a
	if t < needed then
		return m.s + m.v * t + a * t * t / 2, m.v + a * t
	end
	return m.s + (m.v + m.goal) / 2 * needed + m.goal * (t - needed), m.goal
end
function Roads.write(m: Motion): string
	return string.format("%.3f|%.3f|%.3f|%.3f|%.3f", m.t, m.s, m.v, m.a, m.goal)
end
function Roads.read(text: any): Motion?
	if type(text) ~= "string" then
		return nil
	end
	local list = text:split("|")
	local t, s, v, a, goal = tonumber(list[1]), tonumber(list[2]), tonumber(list[3]), tonumber(list[4]), tonumber(list[5])
	if t and s and v and a and goal then
		return { t = t, s = s, v = v, a = a, goal = goal }
	end
	return nil
end

return Roads
