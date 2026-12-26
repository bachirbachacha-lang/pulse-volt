--!strict
-- DREAM CITY: pool table physics. The server and the players' devices run the same sum, so everybody sees the same shot.
-- The table lies flat: x runs along it, z across it, and 0,0 is the middle. Ball 1 is the white ball.
export type Ball = { x: number, z: number, vx: number, vz: number, down: boolean }

local PoolSim = {}

PoolSim.RADIUS = 0.13
PoolSim.HALF_LENGTH = 3.8
PoolSim.HALF_WIDTH = 1.9
PoolSim.BALLS = 11
PoolSim.TOP_SPEED = 13
PoolSim.STEP = 1 / 180

local R, L, W = PoolSim.RADIUS, PoolSim.HALF_LENGTH, PoolSim.HALF_WIDTH
local FRICTION = 1.7 -- how quickly rolling balls slow down
local CUSHION = 0.78 -- how much speed is left after a cushion
local POCKET = 0.33
local POCKETS = { { -L + 0.1, -W + 0.1 }, { 0, -W + 0.02 }, { L - 0.1, -W + 0.1 }, { -L + 0.1, W - 0.1 }, { 0, W - 0.02 }, { L - 0.1, W - 0.1 } }

-- a fresh table: the white ball on the left and ten balls in a triangle on the right
function PoolSim.rack(): { Ball }
	local balls: { Ball } = { { x = -2.2, z = 0, vx = 0, vz = 0, down = false } }
	for row = 0, 3 do
		for i = 0, row do
			table.insert(balls, { x = 1.7 + row * 0.232, z = (i - row / 2) * 0.268, vx = 0, vz = 0, down = false })
		end
	end
	return balls
end

function PoolSim.copy(balls: { Ball }): { Ball }
	local out: { Ball } = {}
	for i, b in balls do
		out[i] = { x = b.x, z = b.z, vx = b.vx, vz = b.vz, down = b.down }
	end
	return out
end

-- moves everything one small step. Returns true while something is still rolling.
function PoolSim.step(balls: { Ball }): boolean
	local dt = PoolSim.STEP
	local moving = false
	for _, b in balls do
		if not b.down and (b.vx ~= 0 or b.vz ~= 0) then
			local speed = math.sqrt(b.vx * b.vx + b.vz * b.vz)
			local slower = math.max(0, speed - FRICTION * dt)
			if slower < 0.02 then
				b.vx, b.vz = 0, 0
			else
				b.vx, b.vz = b.vx * slower / speed, b.vz * slower / speed
				b.x += b.vx * dt
				b.z += b.vz * dt
				moving = true
			end
			for _, p in POCKETS do
				local dx, dz = b.x - p[1], b.z - p[2]
				if dx * dx + dz * dz < POCKET * POCKET then
					b.down, b.vx, b.vz = true, 0, 0
				end
			end
			if not b.down then
				if b.x < -L + R then
					b.x, b.vx = -L + R, math.abs(b.vx) * CUSHION
				elseif b.x > L - R then
					b.x, b.vx = L - R, -math.abs(b.vx) * CUSHION
				end
				if b.z < -W + R then
					b.z, b.vz = -W + R, math.abs(b.vz) * CUSHION
				elseif b.z > W - R then
					b.z, b.vz = W - R, -math.abs(b.vz) * CUSHION
				end
			end
		end
	end
	for i = 1, #balls - 1 do
		local a = balls[i]
		if not a.down then
			for j = i + 1, #balls do
				local b = balls[j]
				if not b.down then
					local dx, dz = b.x - a.x, b.z - a.z
					local d2 = dx * dx + dz * dz
					if d2 < 4 * R * R and d2 > 1e-9 then
						local d = math.sqrt(d2)
						local nx, nz = dx / d, dz / d
						local push = (2 * R - d) / 2
						a.x -= nx * push
						a.z -= nz * push
						b.x += nx * push
						b.z += nz * push
						local closing = (a.vx - b.vx) * nx + (a.vz - b.vz) * nz
						if closing > 0 then
							local k = closing * 0.97
							a.vx -= k * nx
							a.vz -= k * nz
							b.vx += k * nx
							b.vz += k * nz
							moving = true
						end
					end
				end
			end
		end
	end
	return moving
end

-- hits the white ball. The direction and the power come from a player, so both are cleaned up here.
function PoolSim.hit(balls: { Ball }, dx: number, dz: number, power: number)
	local length = math.sqrt(dx * dx + dz * dz)
	if length < 1e-6 then
		return
	end
	local speed = math.clamp(power, 0.05, 1) * PoolSim.TOP_SPEED
	balls[1].vx, balls[1].vz = dx / length * speed, dz / length * speed
end

-- plays a whole shot at once. Returns how many seconds it takes to watch.
function PoolSim.finish(balls: { Ball }): number
	local steps = 0
	while steps < 180 * 25 and PoolSim.step(balls) do
		steps += 1
	end
	for _, b in balls do
		b.vx, b.vz = 0, 0
	end
	return steps * PoolSim.STEP
end

return PoolSim
