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

return RideMath
