--!strict
-- DREAM CITY: machines that never stop. Escalators, the lighthouse, the radar, the suitcase belt, the big bucket and the water toys.
-- They only move while you are near enough to see them.
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local city = ReplicatedStorage:WaitForChild("DreamCity")
local Clock = require(city.Clock)
local Particles = require(city.Particles)
local RideMath = require(city.RideMath)
local Fx = require(script.Parent.Fx)
local Rides = require(script.Parent.Rides)
local Trips = require(script.Parent.Trips)

local Machines = {}
local makers = Rides.makers

local function partsOf(group: Instance, name: string): { BasePart }
	local found = {}
	for _, thing in group:GetChildren() do
		if thing.Name == name and thing:IsA("BasePart") then
			table.insert(found, thing)
		end
	end
	return found
end

-- The steps run up (or down) under your feet and come back at the other end.
function makers.escalator(belt, group)
	local rise, run = belt:GetAttribute("Rise"), belt:GetAttribute("Run")
	local count, speed = belt:GetAttribute("Steps"), belt:GetAttribute("Speed")
	local up = belt.CFrame.LookVector
	if up.Y < 0 then
		up = -up
	end
	local long = math.sqrt(rise * rise + run * run)
	local one = up * (long / count) -- from one step to the next
	local flat = Vector3.new(up.X, 0, up.Z).Unit
	local low = belt.Position:Dot(flat) - run / 2
	-- every grey step has a number, its yellow edge has the same one
	local steps: { { at: number, place: number } } = {}
	local parts = partsOf(group, "EscalatorStep")
	local homes: { CFrame } = {}
	local places: { number } = {}
	for i, part in parts do
		homes[i] = Rides.homeOf(part)
		if part.Size.Y > 0.3 then
			table.insert(steps, { at = homes[i].Position:Dot(flat), place = (homes[i].Position:Dot(flat) - low) / (run / count) })
		end
	end
	for i, part in parts do
		local best, distance = 0, math.huge
		for _, step in steps do
			local d = math.abs(homes[i].Position:Dot(flat) - step.at)
			-- an edge sits on the front of its step, a little lower down the slope
			if part.Size.Y <= 0.3 then
				d = math.abs(homes[i].Position:Dot(flat) + 0.5 - step.at)
			end
			if d < distance then
				best, distance = step.place, d
			end
		end
		places[i] = best
	end
	return {
		part = belt,
		reach = 130,
		close = 70,
		move = function(t)
			local shift = t * speed / (long / count) % count
			local goals = table.create(#parts)
			for i, home in homes do
				local now = (places[i] + shift) % count
				goals[i] = home + one * (now - places[i])
			end
			workspace:BulkMoveTo(parts, goals, Enum.BulkMoveMode.FireCFrameChanged)
		end,
	}
end

-- The lamp of the lighthouse turns at night and throws two long beams of light over the sea.
function makers.beam(lens, group)
	local home = Rides.homeOf(lens)
	local centre = CFrame.new(home.Position)
	local glass = partsOf(group, "LensGlass")
	local rays: { { part: Part, along: number, side: number } } = {}
	for _, side in { 1, -1 } do
		for i, wide in { 3.4, 6, 9.5 } do
			local ray = Instance.new("Part")
			ray.Name = "LightBeam"
			ray.Anchored, ray.CanCollide, ray.CanQuery, ray.CanTouch, ray.CastShadow = true, false, false, false, false
			ray.Material = Enum.Material.Neon
			ray.Color = Color3.fromRGB(255, 246, 214)
			ray.Transparency = 0.86 + i * 0.035
			ray.Size = Vector3.new(wide * 0.6, wide * 0.6, 70)
			table.insert(rays, { part = ray, along = 4 + 35 + (i - 1) * 70, side = side })
		end
	end
	local shown = false
	return {
		part = lens,
		reach = 1400,
		close = 700,
		move = function(t)
			local night = Clock.isNight(Clock.hour())
			if night ~= shown then
				shown = night
				for _, ray in rays do
					ray.part.Parent = if night then lens else nil
				end
			end
			if not night then
				return
			end
			local turn = centre * CFrame.Angles(0, RideMath.turn(t, 14), 0)
			for _, plate in glass do
				plate.CFrame = turn * centre:Inverse() * Rides.homeOf(plate)
			end
			for _, ray in rays do
				ray.part.CFrame = turn * CFrame.new(0, 0, ray.side * ray.along)
			end
		end,
	}
end

function makers.radar(dish)
	local home = Rides.homeOf(dish)
	local centre = CFrame.new(home.Position)
	return {
		part = dish,
		reach = 500,
		close = 260,
		move = function(t)
			dish.CFrame = Rides.about(centre, CFrame.Angles(0, RideMath.turn(t, 5), 0)) * home
		end,
	}
end

-- The stairs at the gate go down into the ground before the plane leaves, so its wing can pass, and come up again when it is back.
function makers.airstairs(landing, group)
	local whole = Rides.piece(group)
	local down = landing.Size.Y + 3.8
	local trip: RideMath.Trip?
	local last = 0
	return {
		part = landing,
		reach = 420,
		close = 260,
		move = function(t)
			if not trip then
				trip = Trips.find(landing:GetAttribute("Trip"))
			end
			local stop = if trip then trip.stops[1] else nil
			if not trip or not stop then
				return
			end
			-- up from 1.5 seconds after it has come until 5 seconds before it leaves
			local u = t % trip.period
			local up = math.clamp((u - stop.from - 1.5) / 3, 0, 1) * math.clamp((stop.till - 1.5 - u) / 3, 0, 1)
			local low = down * (1 - up * up * (3 - 2 * up))
			if low ~= last then
				last = low
				Rides.carry(whole, CFrame.new(0, -low, 0))
			end
		end,
	}
end

-- A fire never stands still: every tongue leans and stretches a little, and its light trembles.
function makers.fire(flame, group)
	if flame:GetAttribute("Look") ~= "tongues" then
		return nil
	end
	local parts: { BasePart } = {}
	local feet: { CFrame } = {}
	local rest: { CFrame } = {}
	local reach = flame.Size.Magnitude + 1.5
	for _, part in partsOf(group, "FlameTongue") do
		local home = Rides.homeOf(part)
		if (home.Position - flame.Position).Magnitude < reach then
			-- it turns around its foot
			local foot = home * CFrame.new(0, -part.Size.Y / 2, 0)
			table.insert(parts, part)
			table.insert(feet, foot)
			table.insert(rest, foot:Inverse() * home)
		end
	end
	local light = flame:FindFirstChildWhichIsA("Light")
	local bright = if light then light.Brightness else 0
	local seed = flame.Position.X + flame.Position.Z
	return {
		part = flame,
		reach = 70,
		close = 35,
		still = function()
			return flame:GetAttribute("On") == false
		end,
		move = function(t)
			local places = table.create(#parts)
			for i, foot in feet do
				local lean = 0.09 * math.sin(t * 7.3 + i * 1.7) + 0.05 * math.sin(t * 13.1 + i * 0.9)
				local rise = 0.05 * math.sin(t * 9.7 + i * 2.3)
				places[i] = foot * CFrame.Angles(0.06 * math.sin(t * 6.1 + i * 2.9), 0, lean) * CFrame.new(0, rise, 0) * rest[i]
			end
			workspace:BulkMoveTo(parts, places, Enum.BulkMoveMode.FireCFrameChanged)
			if light then
				light.Brightness = bright * (0.92 + 0.07 * math.sin(t * 11.3 + seed) + 0.05 * math.sin(t * 23.9 + seed * 2))
			end
		end,
	}
end

-- The suitcases go round and round until somebody takes them.
function makers.bagbelt(middle, group)
	-- the belt has two straight sides and two round ends. A bag that goes round an end turns with it.
	local hx, hz = middle:GetAttribute("HX"), middle:GetAttribute("HZ")
	local centre = Rides.homeOf(middle)
	local side, bend = 2 * (hx - hz), math.pi * hz
	local round = 2 * (side + bend)
	local function spot(s: number): CFrame
		local u = s % round
		if u < side then
			return CFrame.new(u - side / 2, 0, -hz)
		elseif u < side + bend then
			local a = (u - side) / hz
			return CFrame.new(side / 2 + hz * math.sin(a), 0, -hz * math.cos(a)) * CFrame.Angles(0, -a, 0)
		elseif u < 2 * side + bend then
			return CFrame.new(side / 2 - (u - side - bend), 0, hz) * CFrame.Angles(0, math.pi, 0)
		end
		local a = (u - 2 * side - bend) / hz
		return CFrame.new(-side / 2 - hz * math.sin(a), 0, hz * math.cos(a)) * CFrame.Angles(0, math.pi - a, 0)
	end
	local bags: { { piece: Rides.Piece, at: number, home: CFrame } } = {}
	for _, thing in group:GetChildren() do
		if thing.Name == "Bag" or thing.Name == "BeltPlate" then
			local one = Rides.piece(thing)
			if one.homes[1] then
				-- where on the round does this bag stand at the start?
				local p = centre:PointToObjectSpace(one.homes[1].Position)
				local best, distance = 0, math.huge
				for i = 0, 400 do
					local s = i / 400 * round
					local d = (spot(s).Position - Vector3.new(p.X, 0, p.Z)).Magnitude
					if d < distance then
						best, distance = s, d
					end
				end
				table.insert(bags, { piece = one, at = best, home = (centre * spot(best)):Inverse() })
			end
		end
	end
	return {
		part = middle,
		reach = 130,
		close = 80,
		move = function(t)
			for _, bag in bags do
				Rides.carry(bag.piece, centre * spot(bag.at + t * 3) * bag.home)
			end
		end,
	}
end

-- The big bucket fills up, tips over, and everybody under it gets wet.
function makers.bucket(pan, group)
	local axle, water = group:FindFirstChild("BucketAxle"), group:FindFirstChild("BucketWater")
	if not axle or not axle:IsA("BasePart") or not water or not water:IsA("BasePart") then
		return nil
	end
	local pivot = CFrame.new(axle.Position)
	local way = (water.Position - axle.Position) * Vector3.new(1, 0, 1)
	local axis = Vector3.yAxis:Cross(way.Unit)
	local whole: { BasePart } = partsOf(group, "BucketPan")
	local homes = {}
	for i, part in whole do
		homes[i] = Rides.homeOf(part)
	end
	local period = pan:GetAttribute("Period") or 18
	local pouring = false
	local function soft(u: number): number
		local x = math.clamp(u, 0, 1)
		return x * x * (3 - 2 * x)
	end
	return {
		part = pan,
		reach = 260,
		close = 200,
		move = function(t)
			local u = t % period
			local tip = period - 5.5
			local angle = 0.05 * math.sin(u * 2.2) * math.min(1, u / tip)
			if u > tip then
				angle = 2.05 * soft((u - tip) / 0.8) * (1 - soft((u - tip - 3) / 1.8))
			end
			local around = Rides.about(pivot, CFrame.fromAxisAngle(axis, angle))
			local places = {}
			for i, home in homes do
				places[i] = around * home
			end
			workspace:BulkMoveTo(whole, places, Enum.BulkMoveMode.FireCFrameChanged)
			local pours = u > tip + 0.55 and u < tip + 3
			if pours ~= pouring then
				pouring = pours
				water.Transparency = if pours then 0.35 else 1
				if pours then
					local ground = water.Position - Vector3.new(0, water.Size.Y / 2 - 0.4, 0)
					Fx.at(ground, "splash", 90)
					task.delay(0.8, Fx.at, ground, "splash", 70)
				end
			end
		end,
	}
end

-- Waterfall, water mushrooms, and jets that shoot up out of the ground, one after the other.
function makers.jet(top, group)
	local kind = top:GetAttribute("Kind") or "jet"
	local turn = top:GetAttribute("Turn") or 0
	local emitters: { ParticleEmitter } = {}
	if kind == "mushroom" then
		-- the water runs down all around the edge of the hat
		for i = 1, 9 do
			local a = i / 9 * 2 * math.pi
			table.insert(emitters, Particles.at(top, "curtain", Vector3.new(3.7 * math.cos(a), -1.9, 3.7 * math.sin(a))))
		end
	elseif kind == "fall" then
		local emitter = Particles.at(top, "fall", Vector3.new(0, 0.4, 0))
		local pool, holder = group:FindFirstChild("FountainWater"), emitter.Parent
		if pool and pool:IsA("BasePart") and holder and holder:IsA("Attachment") then
			-- it jumps over the edge towards the pool
			local way = ((pool.Position - top.Position) * Vector3.new(1, 0, 1)).Unit + Vector3.new(0, 0.35, 0)
			holder.CFrame = top.CFrame:ToObjectSpace(CFrame.lookAt(top.Position, top.Position + way) * CFrame.Angles(-math.pi / 2, 0, 0))
		end
		table.insert(emitters, emitter)
	else
		table.insert(emitters, Particles.at(top, "jet", Vector3.zero))
	end
	return {
		part = top,
		reach = 170,
		move = function(t)
			local on = kind ~= "jet" or (t + turn * 1.7) % 6 < 2.6
			for _, emitter in emitters do
				if emitter.Enabled ~= on then
					emitter.Enabled = on
				end
			end
		end,
	}
end

return Machines
