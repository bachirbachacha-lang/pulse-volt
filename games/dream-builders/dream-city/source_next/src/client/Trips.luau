--!strict
-- DREAM CITY: draws the long rides: train, plane, helicopter, tour boat, swim rings, camels, dolphins, gulls and penguins.
-- Every device works out the same place from the same clock. Passengers sit on real seats, so they come along.
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local city = ReplicatedStorage:WaitForChild("DreamCity")
local Particles = require(city.Particles)
local RideMath = require(city.RideMath)
local Sounds = require(city.Sounds)
local Fx = require(script.Parent.Fx)
local Rides = require(script.Parent.Rides)
local Ui = require(script.Parent.Ui)

local Trips = {}

local SEA = -4 -- the top of the sea

-- soft: how gently it turns. close: until here it moves on every picture. far: from here on it is not moved at all. calm: no sound while it stands.
type Look = { soft: number, close: number, far: number, sound: string?, loud: number?, low: number?, high: number?, calm: boolean? }
local LOOKS: { [string]: Look } = {
	train = { soft = 6, close = 600, far = 1600, sound = "wind", loud = 0.5, low = 0.5, high = 1.1, calm = true },
	plane = { soft = 16, close = 1200, far = 5000, sound = "wind", loud = 1.1, low = 0.55, high = 1.05 },
	heli = { soft = 10, close = 900, far = 2500, sound = "wind", loud = 0.9, low = 1.5, high = 1.8 },
	boat = { soft = 10, close = 500, far = 1800, sound = "water", loud = 0.7, low = 0.6, high = 1, calm = true },
	rings = { soft = 4, close = 160, far = 300 },
	camel = { soft = 5, close = 160, far = 340 },
	animal = { soft = 3, close = 220, far = 600 },
	cable = { soft = 8, close = 700, far = 2600, sound = "wind", loud = 0.35, low = 0.45, high = 0.7, calm = true },
	balloon = { soft = 16, close = 900, far = 3200, sound = "wind", loud = 0.35, low = 0.5, high = 0.6 },
	carpet = { soft = 10, close = 600, far = 1600, sound = "wind", loud = 0.5, low = 0.7, high = 1 },
	coaster = { soft = 4, close = 500, far = 1300, sound = "wind", loud = 1, low = 0.6, high = 1.5, calm = true },
	drop = { soft = 4, close = 400, far = 1300, sound = "wind", loud = 0.8, low = 0.6, high = 1.5, calm = true },
}

-- a part that does something extra on its own: a rotor blade, a wing, a leg
type Extra = { index: number, pivot: CFrame, kind: string, side: number }
type Car = {
	thing: Instance,
	base: BasePart,
	along: number,
	number: number,
	parts: { BasePart },
	homes: { CFrame },
	seats: { BasePart },
	seatHomes: { CFrame },
	extras: { Extra },
	back: CFrame, -- turns the world so that the car stands at 0,0,0 and looks along -Z
	wet: boolean?,
}

local TURNS: { [string]: string } = { Blade = "rotor", RotorHub = "rotor", EngineFan = "fan", TailRotor = "tail", LegA = "legA", LegB = "legB", Flipper = "wing" }

local function flat(v: Vector3): Vector3
	return Vector3.new(v.X, 0, v.Z)
end

-- the direction of a helicopter: a mix of short and long looks along the route, so it turns softly, also while it goes straight up
local function softFlat(trip: RideMath.Trip, studs: number): Vector3
	local way = Vector3.zero
	for _, e in { 10, 20, 30, 45 } do
		way += flat(RideMath.tripAt(trip, studs + e) - RideMath.tripAt(trip, studs - e)) / e
	end
	return if way.Magnitude > 1e-3 then way.Unit else Vector3.new(0, 0, -1)
end

local function carOf(thing: Instance, base: BasePart, vehicle: string): Car
	local car: Car = { thing = thing, base = base, along = 0, number = base:GetAttribute("Car") or 0, parts = {}, homes = {}, seats = {}, seatHomes = {}, extras = {}, back = CFrame.identity }
	for _, part in thing:GetDescendants() do
		if part:IsA("Seat") then
			table.insert(car.seats, part)
			table.insert(car.seatHomes, Rides.homeOf(part))
		elseif part:IsA("BasePart") then
			table.insert(car.parts, part)
			table.insert(car.homes, Rides.homeOf(part))
			local kind = TURNS[part.Name] or (if vehicle == "animal" and part.Name == "Wing" then "wing" else nil)
			if kind then
				table.insert(car.extras, { index = #car.parts, pivot = CFrame.identity, kind = kind, side = 1 })
			end
		end
	end
	return car
end

-- where every extra part turns around, measured in the car's own space
local function hinge(car: Car)
	local hub: Vector3?
	for _, extra in car.extras do
		if car.parts[extra.index].Name == "RotorHub" then
			hub = (car.back * car.homes[extra.index]).Position
		end
	end
	for _, extra in car.extras do
		local at = (car.back * car.homes[extra.index]).Position
		extra.side = if at.X < 0 then -1 else 1
		if extra.kind == "rotor" and hub then
			extra.pivot = CFrame.new(hub)
		elseif extra.kind == "legA" or extra.kind == "legB" then
			-- all pieces of one leg turn around the top of the highest piece
			local top = at
			for _, other in car.extras do
				local spot = (car.back * car.homes[other.index]).Position
				if other.kind == extra.kind and spot.X * at.X > 0 and spot.Z * at.Z > 0 and spot.Y > top.Y then
					top = spot
				end
			end
			extra.pivot = CFrame.new(top)
		elseif extra.kind == "wing" then
			extra.pivot = CFrame.new(0.2 * extra.side, at.Y, 0)
		else
			extra.pivot = CFrame.new(at)
		end
	end
end

local function turnOf(extra: Extra, t: number, car: Car, spin: number, step: number, walk: number): CFrame
	if extra.kind == "rotor" then
		return CFrame.Angles(0, spin, 0)
	elseif extra.kind == "fan" then
		return CFrame.Angles(0, 0, spin)
	elseif extra.kind == "tail" then
		return CFrame.Angles(spin * 1.7, 0, 0)
	elseif extra.kind == "wing" then
		-- a few strong beats, then a glide
		local beat = 0.12 + 0.42 * math.max(0, math.sin(t * 0.7 + car.number * 1.7))
		return CFrame.Angles(0, 0, extra.side * beat * math.sin(t * 8 + car.number))
	end
	return CFrame.Angles((if extra.kind == "legA" then 1 else -1) * 0.42 * walk * math.sin(step), 0, 0)
end

-- the words of the pilot: "3:Welcome aboard!|26:Here we go!"
type Line = { at: number, text: string }
local function linesOf(say: any): { Line }
	local lines = {}
	if type(say) == "string" then
		for _, one in say:split("|") do
			local at, text = one:match("^(%d+):(.+)$")
			if at and text then
				table.insert(lines, { at = tonumber(at) or 0, text = text })
			end
		end
	end
	return lines
end

local routes: { [string]: RideMath.Trip } = {}
function Trips.find(name: any): RideMath.Trip?
	return routes[name]
end

function Rides.makers.trip(part, group)
	local path = part:GetAttribute("Path")
	if type(path) ~= "string" then
		return nil
	end
	local centre = part.CFrame
	local trip = RideMath.trip(path, part:GetAttribute("Loop"), part:GetAttribute("Back"))
	routes[group.Name] = trip
	local vehicle = part:GetAttribute("Vehicle") or "animal"
	local look = LOOKS[vehicle] or LOOKS.animal
	local bank, spread, level = part:GetAttribute("Bank") or 0, part:GetAttribute("Spread") or 0, part:GetAttribute("Flat") == true
	local lines = linesOf(part:GetAttribute("Say"))
	local names: { string } = (part:GetAttribute("Names") or ""):split("|")
	local top = 1
	for _, leg in trip.legs do
		top = math.max(top, leg.speed)
	end

	local function facing(studs: number): Vector3
		return if level then softFlat(trip, studs) else RideMath.tripFlat(trip, studs)
	end

	-- the cars, and where each one belongs on the route
	local cars: { Car } = {}
	local wrong = 0 -- how much the ride is turned at its stop, compared with the route
	local start, ahead = RideMath.tripAt(trip, 0), facing(0)
	for _, thing in group:GetChildren() do
		local base = if thing.Name == "TripCar" then thing:FindFirstChild("TripBase") else nil
		if base and base:IsA("BasePart") then
			local car = carOf(thing, base, vehicle)
			local home = centre:ToObjectSpace(Rides.homeOf(base))
			local place, way = start, ahead
			if spread > 0 then
				car.along = -car.number * spread
				place, way = RideMath.tripAt(trip, car.along), facing(car.along)
			else
				car.along = (home.Position - start):Dot(ahead)
				place = start + ahead * car.along
				if vehicle == "boat" or vehicle == "heli" then
					-- it is parked along the quay, not exactly along the route: turn the difference away slowly after the start
					local nose = flat(home.LookVector)
					if nose.Magnitude > 0.1 then
						nose = nose.Unit
						local real = if level then ahead else flat(RideMath.tripLook(trip, 0, look.soft)).Unit
						wrong = math.atan2(real.Z * nose.X - real.X * nose.Z, real:Dot(nose))
						way = nose
						car.along = 0
						place = start
					end
				end
			end
			car.back = (centre * CFrame.lookAt(place, place + way)):Inverse()
			hinge(car)
			table.insert(cars, car)
		end
	end
	if #cars == 0 then
		return nil
	end
	-- a sound in the middle of it
	local hum: Sound?
	if look.sound then
		local info = Sounds[look.sound]
		local sound = Instance.new("Sound")
		sound.Name = "Hum"
		sound.SoundId, sound.Looped, sound.Volume = info.id, true, 0
		sound.RollOffMode = Enum.RollOffMode.InverseTapered
		sound.RollOffMinDistance, sound.RollOffMaxDistance = 14, 220
		sound.Parent = cars[math.ceil(#cars / 2)].base
		sound:Play()
		hum = sound
	end
	-- white water behind a boat
	local wake: ParticleEmitter?
	if vehicle == "boat" then
		wake = Particles.at(cars[1].base, "foam", cars[1].base.CFrame.LookVector * -18 + Vector3.new(0, 0.4, 0))
	end

	local spin, lastTime, lastStuds = 0, 0, -1
	local toldAt, toldStop, mine, checked = -1, nil :: number?, false, 0
	local yaw: number?

	-- what the passengers hear and read on the way
	local function tell(t: number)
		local u = t % trip.period
		if u < toldAt or u - toldAt > 3 then
			toldAt = u
			toldStop = RideMath.tripStop(trip, t)
			return
		end
		for _, line in lines do
			if line.at > toldAt and line.at <= u then
				Ui.toast(line.text)
			end
		end
		toldAt = u
		if #trip.stops > 1 then
			local stop = RideMath.tripStop(trip, t)
			if stop ~= toldStop then
				toldStop = stop
				if stop then
					Ui.toast((names[stop] or "") .. ". Jump to get off.")
				else
					Ui.toast("Next stop: " .. (names[RideMath.tripNext(trip, t)] or ""))
				end
			end
		end
	end

	-- the camera turns with you, so you keep looking out of the same window
	local function turnCamera(place: CFrame)
		local nose = place.LookVector
		local now = math.atan2(-nose.X, -nose.Z)
		local camera = workspace.CurrentCamera
		if yaw and camera then
			local by = (now - yaw + math.pi) % (2 * math.pi) - math.pi
			if math.abs(by) > 1e-5 and math.abs(by) < 0.5 then
				local focus = CFrame.new(camera.Focus.Position)
				camera.CFrame = focus * CFrame.Angles(0, by, 0) * focus:Inverse() * camera.CFrame
			end
		end
		yaw = now
	end

	local function where(t: number): Vector3
		return centre:PointToWorldSpace(RideMath.tripAt(trip, RideMath.tripStuds(trip, t)))
	end

	return {
		part = part,
		reach = look.far,
		close = look.close,
		where = where,
		move = function(t)
			local studs = RideMath.tripStuds(trip, t)
			local dt = math.clamp(t - lastTime, 0, 0.25)
			lastTime = t
			local gone = math.abs(RideMath.tripStuds(trip, t + 0.05) - studs)
			if trip.loop then
				gone = math.min(gone, trip.length - gone) -- the round trip begins again: that is not a jump
			end
			local pace = gone / 0.05
			local quick = math.min(1, pace / top)
			if t - checked > 0.25 or t < checked then
				checked = t
				local before = mine
				mine = Rides.mine(group)
				if mine then
					if not before then
						yaw = nil
						toldAt = -1
					end
					tell(t)
				end
			end
			if hum then
				hum.Volume = Sounds[look.sound or "wind"].volume * (look.loud or 1) * (if look.calm then quick else 0.35 + 0.65 * quick)
				hum.PlaybackSpeed = (look.low or 1) + ((look.high or 1) - (look.low or 1)) * quick
				if vehicle == "heli" then
					-- the beat of the big blades
					hum.Volume *= 0.65 + 0.35 * math.sin(t * 2 * math.pi * 9)
				end
			end
			if wake then
				wake.Rate = 46 * quick
			end
			-- a train that stands still does not have to be moved
			if vehicle == "train" and studs == lastStuds then
				return
			end
			lastStuds = studs
			spin = (spin + dt * (if vehicle == "heli" then 9 + 14 * math.min(1, quick * 4) else 6 + 22 * quick)) % (2 * math.pi)
			for i, car in cars do
				local d = studs + car.along
				local at = RideMath.tripAt(trip, d)
				local way = if level then facing(d) else RideMath.tripLook(trip, d, look.soft)
				local extra = CFrame.identity
				local pitch, roll = 0, 0
				if bank ~= 0 then
					local a, b = facing(d - 10), facing(d + 10)
					roll = math.clamp(bank * (a.Z * b.X - a.X * b.Z) / 20 * quick * quick, -0.55, 0.55)
				end
				if vehicle == "plane" then
					-- on the ground it stays flat
					roll *= math.clamp((at.Y - 2) / 25, 0, 1)
				elseif vehicle == "heli" then
					pitch = -0.1 * quick
				elseif vehicle == "boat" then
					at += Vector3.new(0, 0.14 * math.sin(t * 1.3), 0)
					pitch, roll = 0.012 * math.sin(t * 0.9), roll + 0.022 * math.sin(t * 1.1)
				elseif vehicle == "rings" then
					at += Vector3.new(0, 0.07 * math.sin(t * 1.6 + i * 1.3), 0)
					extra = CFrame.Angles(0, 0.5 * math.sin(t * 0.31 + i), 0)
				end
				local step = d * 0.62
				if vehicle == "camel" then
					at += Vector3.new(0, 0.16 * quick * math.abs(math.sin(step)), 0)
					roll = 0.03 * quick * math.sin(step)
				end
				if wrong ~= 0 then
					local far = math.clamp(math.min(studs, trip.length - studs) / 45, 0, 1)
					extra = CFrame.Angles(0, wrong * (1 - far * far * (3 - 2 * far)), 0)
				end
				local place = centre * CFrame.lookAt(at, at + way) * extra * CFrame.Angles(pitch, 0, roll)
				local around = place * car.back
				local places = table.create(#car.parts)
				for k, home in car.homes do
					places[k] = around * home
				end
				for _, one in car.extras do
					local turn = turnOf(one, t, car, spin, step, quick)
					places[one.index] = place * one.pivot * turn * one.pivot:Inverse() * car.back * car.homes[one.index]
				end
				workspace:BulkMoveTo(car.parts, places, Enum.BulkMoveMode.FireCFrameChanged)
				for k, seat in car.seats do
					seat.CFrame = around * car.seatHomes[k]
				end
				if mine and i == 1 and vehicle ~= "rings" then
					turnCamera(place)
				end
				-- a dolphin that jumps out of the sea, or dives back in
				if vehicle == "animal" and centre.Position.Y < SEA then
					local wet = place.Position.Y < SEA
					if car.wet ~= nil and car.wet ~= wet then
						Fx.at(Vector3.new(place.Position.X, SEA + 0.3, place.Position.Z), "splash", 26)
					end
					car.wet = wet
				end
			end
		end,
	}
end

return Trips
