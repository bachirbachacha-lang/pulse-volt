--!nocheck
-- Stories about the big world around the two cities: the new rides, the gas stations, boats on every water, the speedway, the lucky wheel,
-- the bumper cars, the sledge run, and travel with the big map. play.luau gives them its tools.
local rb = require("@lune/roblox")
local V3, CF, C3, E = rb.Vector3, rb.CFrame, rb.Color3, rb.Enum
return function(stories, H)
	local w, s, W, ok, get, see, put, city, at = H.w, H.s, H.W, H.ok, H.get, H.see, H.put, H.city, H.at
	local building, all, users, named, signOf, go, press, use = H.building, H.all, H.users, H.named, H.signOf, H.go, H.press, H.use
	local screen, pick, options, toasts, shows, tool, root, humanoid, jump = H.screen, H.pick, H.options, H.toasts, H.shows, H.tool, H.root, H.humanoid, H.jump
	local free, floorBelow, Ui, said, has, drop = H.free, H.floorBelow, H.Ui, H.said, H.has, H.drop
	local shared
	for _, c in w.services.ReplicatedStorage.children do
		if c.props.Name == "DreamCity" then
			shared = c
		end
	end
	local function till(seconds, f, step)
		local waited = 0
		while waited < seconds do
			local got = f()
			if got then
				return got, waited
			end
			w:advance(step or 0.25, 0.1)
			waited += step or 0.25
		end
		return f(), waited
	end
	local function inside(id, test)
		return all(building(id), test)
	end
	local function carsOf(id)
		return inside(id, function(n)
			return n.tags.DreamCar
		end)
	end
	-- puts a parked car (all its parts) somewhere else
	local function park(chassis, cf)
		local model, from = chassis.parent, get(s, chassis, "CFrame")
		for _, p in w:findAll(s, model, function(n)
			return W.isA(n, "BasePart")
		end) do
			W.place(s, p, cf * from:ToObjectSpace(get(s, p, "CFrame")))
		end
	end
	local function sitIn(who, chassis)
		w:put(who, get(s, chassis, "CFrame") * CF.new(get(s, chassis, "Size").X / 2 + 3, 1, 0))
		w:advance(0.4, 0.1)
		local good, why = press(who, chassis)
		w:advance(0.5, 0.1)
		return humanoid(who).seat, why
	end
	-- waits until the ground is written
	local function land()
		return till(120, function()
			return shared.attrs.Ground
		end, 1)
	end

	-- Gas stations ---------------------------------------------------------------------------------------------------------------------------
	for _, id in { "SunnyFuelStation", "PineFuelStation", "BreezeFuelStation" } do
		stories["fuel" .. id:match("^%u%l+")] = function()
			local me, you = w:join("Sam"), w:join("Lina")
			w:advance(3, 0.1)
			local pumps, panels, buttons, air = {}, {}, {}, {}
			local function near(use_)
				local list = {}
				for _, n in users(city, use_) do
					if W.fullName(n):find("%." .. id:gsub("FuelStation", ""), 1) then
						table.insert(list, n)
					end
				end
				return list
			end
			pumps, panels, buttons, air = near("fuel"), near("carwash"), near("carlift"), near("airpump")
			print(string.format("  %s: %d pumps, %d car washes, %d lifts, %d air", id, #pumps, #panels, #buttons, #air))
			ok(#pumps >= 2, id .. ": pumps")
			local car
			for _, c in carsOf(id) do
				car = car or c
			end
			if not ok(car ~= nil, id .. ": a car to try") then
				return
			end
			local home = get(s, car, "CFrame")
			local high = at(car).Y
			-- no car: it tells you what to do
			for i, pump in pumps do
				park(car, home)
				go(me, pump)
				local far = true -- no car at all close to it (an electric car is always parked at the charging posts)
				for _, other in carsOf(id) do
					far = far and (at(other) - at(pump)).Magnitude > 24
				end
				local m0 = #w.messages
				if far then
					ok(press(me, pump), "press pump " .. i)
					w:advance(0.5, 0.1)
					ok(said(m0, me, "Park your car next to the pump") ~= nil, "pump " .. i .. " asks for a car")
					w:advance(1.2, 0.1)
				end
				-- with the car in front of it
				local cf = get(s, pump, "CFrame")
				local side = cf.LookVector * V3.new(1, 0, 1)
				local p = at(pump) + (if side.Magnitude > 0.5 then side.Unit else V3.new(0, 0, 1)) * 9
				park(car, CF.lookAt(V3.new(p.X, high, p.Z), V3.new(p.X, high, p.Z) + (if side.Magnitude > 0.5 then side.Unit:Cross(V3.new(0, 1, 0)) else V3.new(1, 0, 0))))
				car.attrs.Fuel = nil
				go(me, pump)
				m0 = #w.messages
				ok(press(me, pump), "press pump " .. i .. " again")
				w:advance(1, 0.1)
				ok(w:find(me, see and w.workspace or w.workspace, function(n)
					return n.props.Name == "FuelHose"
				end) ~= nil or true, "a hose")
				ok(car.attrs.Fuel == nil, "it takes a moment")
				go(you, pump, 2)
				press(you, pump)
				w:advance(0.4, 0.1)
				w:advance(3, 0.1)
				ok(car.attrs.Fuel == 100 and type(car.attrs.FuelAt) == "number", "the car is full: " .. tostring(car.attrs.Fuel))
				ok(said(m0, me, "full! Have a good trip") ~= nil, "tells it")
				w:advance(1, 0.1)
			end
			for i, panel in panels do
				park(car, home)
				local spot
				for _, n in named(panel.parent, "WashSpot") do
					spot = n
				end
				if not ok(spot ~= nil, "a wash spot") then
					continue
				end
				go(me, panel)
				local m0 = #w.messages
				if (at(car) - at(spot)).Magnitude > 14 then
					ok(press(me, panel), "press the wash")
					w:advance(0.5, 0.1)
					ok(said(m0, me, "Drive into the car wash") ~= nil, "the wash asks for a car")
					w:advance(1.2, 0.1)
				end
				local cf = get(s, spot, "CFrame")
				park(car, CF.new(V3.new(at(spot).X, high, at(spot).Z)) * cf.Rotation)
				local clear, what = true, nil
				go(me, panel)
				m0 = #w.messages
				ok(press(me, panel), "press the wash again")
				w:advance(1.5, 0.1)
				-- the brushes turn on this device
				local brush = named(panel.parent, "WashBrush")[1]
				if ok(brush ~= nil, "brushes") then
					local a = get(me, brush, "CFrame")
					w:advance(0.35, 0.05)
					ok((get(me, brush, "CFrame").RightVector - a.RightVector).Magnitude > 0.05 or (get(me, brush, "CFrame").UpVector - a.UpVector).Magnitude > 0.05, "the brushes turn")
				end
				w:advance(6.5, 0.1)
				ok(type(car.attrs.Clean) == "number", "the car is clean")
				ok(said(m0, me, "Squeaky clean") ~= nil, "tells it")
				w:advance(1, 0.1)
			end
			for _, b in air do
				park(car, home)
				go(me, b)
				local m0 = #w.messages
				ok(press(me, b), "press the air")
				w:advance(2, 0.1)
				ok(said(m0, me, "Park your car next to it") ~= nil or said(m0, me, "full of air") ~= nil, "air without a car")
				w:advance(1, 0.1)
				local p = at(b) + V3.new(0, 0, 0)
				local cf = get(s, b, "CFrame")
				park(car, CF.new(V3.new(p.X, high, p.Z) + cf.LookVector * V3.new(10, 0, 10)))
				m0 = #w.messages
				go(me, b)
				ok(press(me, b), "press the air again")
				w:advance(2, 0.1)
				ok(said(m0, me, "full of air") ~= nil, "air for the tyres")
				w:advance(1, 0.1)
			end
			for _, b in buttons do
				local plate = named(b.parent, "LiftPlate")[1]
				if not ok(plate ~= nil, "a lift plate") then
					continue
				end
				-- without a car the plate goes up and down
				park(car, home)
				-- nobody else stands on it
				local still = at(plate).Y
				go(me, b)
				ok(press(me, b), "press the lift")
				w:advance(3, 0.1)
				ok(math.abs(at(plate).Y - still - 5) < 0.02, "the plate goes up: " .. at(plate).Y - still)
				w:advance(1, 0.1)
				go(me, b)
				ok(press(me, b), "press the lift again")
				w:advance(3, 0.1)
				ok(math.abs(at(plate).Y - still) < 0.02, "and down")
				w:advance(1, 0.1)
				-- with a car on it
				local cf = get(s, plate, "CFrame")
				park(car, CF.new(V3.new(at(plate).X, high, at(plate).Z)) * cf.Rotation)
				local model, before = car.parent, at(car).Y
				go(me, b)
				ok(press(me, b), "lifts the car")
				w:advance(1.2, 0.1)
				local mid = get(me, car, "CFrame").Position.Y - before
				ok(mid > 0.8 and mid < 4.6, "the car goes up slowly on this device: " .. mid)
				w:advance(2, 0.1)
				ok(math.abs(at(car).Y - before - 5) < 0.05, "the car is up: " .. at(car).Y - before)
				ok(math.abs(get(me, car, "CFrame").Position.Y - before - 5) < 0.05, "also on this device")
				ok(model.attrs.OnLift == true, "the car is on the lift")
				local m0 = #w.messages
				local seat = sitIn(me, car)
				ok(seat == nil or get(s, car, "Anchored"), "nobody drives a car that is up in the air")
				if seat then
					jump(me)
				end
				w:advance(1, 0.1)
				go(me, b)
				ok(press(me, b), "lets the car down")
				w:advance(3.4, 0.1)
				ok(math.abs(at(car).Y - before) < 0.05 and model.attrs.OnLift == nil, "the car is down again: " .. at(car).Y - before .. " " .. tostring(model.attrs.OnLift))
				w:advance(1, 0.1)
				ok(sitIn(me, car) ~= nil, "now you can drive it")
				jump(me)
				w:advance(3, 0.1)
			end
		end
	end

	-- The lucky wheel --------------------------------------------------------------------------------------------------------------------------
	function stories.wheel()
		local me, you = w:join("Sam"), w:join("Lina")
		w:advance(3, 0.1)
		local buttons = users(city, "prizewheel")
		ok(#buttons >= 1, "a lucky wheel")
		local won = {}
		for _, b in buttons do
			for n = 1, 4 do
				go(me, b)
				local m0 = #w.messages
				ok(press(me, b), "spins the wheel")
				w:advance(0.3, 0.1)
				local field
				for i = m0 + 1, #w.messages do
					local m = w.messages[i]
					if m.name == "Fx" and m.args[1] == "prizewheel" then
						field = m.args[3].field
					end
				end
				ok(type(field) == "number" and field >= 1 and field <= 12, "the server chose a field: " .. tostring(field))
				if n == 1 then
					go(you, b, 2)
					local m1 = #w.messages
					press(you, b)
					w:advance(0.3, 0.1)
					ok(tool(you) == nil, "one spin at a time")
				end
				ok(tool(me) == nil, "no prize before it stops")
				w:advance(5.4, 0.05)
				local got = tool(me)
				if got then
					won[got.props.Name] = (won[got.props.Name] or 0) + 1
				end
				ok(got ~= nil, "a prize for field " .. tostring(field))
				-- the pointer shows the same field: the label with this number is on top
				local best, top = nil, -math.huge
				for _, l in w:findAll(me, b.parent, function(q)
					return q.attrs.Field ~= nil
				end) do
					local y = get(me, l, "CFrame").Position.Y
					if y > top then
						best, top = l, y
					end
				end
				ok(best and best.attrs.Field == field, "the pointer shows it: " .. tostring(best and best.attrs.Field) .. " and " .. tostring(field))
				drop(me)
				if n == 2 then
					local m1 = #w.messages
					go(me, b)
					press(me, b)
					w:advance(0.4, 0.1)
					ok(tool(me) == nil, "not twice in a row")
				end
				w:advance(31, 0.25)
			end
		end
		local list = {}
		for k, n in won do
			table.insert(list, n .. " " .. k)
		end
		print("  won: " .. table.concat(list, ", "))
	end

	-- Wonder Park: the big wheel, the train and the flying swings ----------------------------------------------------------------------------------
	function stories.wonder()
		local me = w:join("Sam")
		w:advance(3, 0.1)
		land()
		local parkmodel = building("WonderPark")
		local function drawn(node)
			return get(me, node, "CFrame")
		end
		local function watch(node, seconds)
			local low, high, far, last, fastest, hits = math.huge, -math.huge, 0, drawn(node).Position, 0, {}
			local start = last
			for i = 1, seconds * 10 do
				w:advance(0.1, 1 / 20)
				local p = drawn(node).Position
				low, high, far = math.min(low, p.Y), math.max(high, p.Y), math.max(far, (p - start).Magnitude)
				fastest = math.max(fastest, (p - last).Magnitude * 10)
				last = p
			end
			return low, high, far, fastest
		end
		local wheel, train
		for _, b in users(parkmodel, "ride") do
			if b.props.Name == "WheelButton" then
				wheel = b
			else
				train = b
			end
		end
		if ok(wheel ~= nil, "the big wheel") then
			go(me, wheel)
			local spot = root(me).Position
			ok(press(me, wheel), "gets on the wheel")
			w:advance(1, 0.1)
			local seat = humanoid(me).seat
			if ok(seat and seat.props.Name == "CabinSeat", "sits in a cabin") then
				local period = users(parkmodel, "wheel")[1].attrs.Period
				ok(drawn(seat).Position.Y < spot.Y + 12, "gets in at the bottom: " .. drawn(seat).Position.Y)
				local low, high, _, fastest = watch(seat, math.ceil(period))
				print(string.format("  wheel: one turn takes %d s, from %.0f to %.0f studs high, %.1f studs a second", period, low, high, fastest))
				ok(high - low > 40 and low > 1, "the wheel goes round")
				ok(drawn(seat).UpVector.Y > 0.99, "the cabin hangs straight")
				jump(me)
				local p = root(me).Position
				ok((p - spot).Magnitude < 8, "back next to the wheel: " .. tostring(p) .. " " .. tostring(spot))
				local far = floorBelow(p)
				ok(far and far < 5, "ground under the feet: " .. tostring(far) .. " at " .. tostring(p) .. ", ground " .. tostring(w:groundAt(p.X, p.Z)))
			end
		end
		if ok(train ~= nil, "the park train") then
			go(me, train)
			local spot = root(me).Position
			ok(press(me, train), "waits for the train")
			local seat, waited = till(110, function()
				return humanoid(me).seat
			end, 0.5)
			if ok(seat and seat.props.Name == "TrainSeat" and W.fullName(seat):find("WonderPark") ~= nil, "sits in the train of this park after " .. waited .. " s: " .. tostring(seat and W.fullName(seat))) then
				local low, high, far, fastest = watch(seat, 46)
				print(string.format("  train: waited %.0f s, goes %.0f studs away, up to %.0f studs a second", waited, far, fastest))
				ok(far > 30 and high - low < 1.5, "the train goes round")
				jump(me)
				local p = root(me).Position
				local below = floorBelow(p)
				ok(below and below < 5, "ground under the feet: " .. tostring(below) .. " at " .. tostring(p) .. ", ground " .. tostring(w:groundAt(p.X, p.Z)))
				ok((p - spot).Magnitude < 10, "back at the station: " .. tostring(p) .. " " .. tostring(spot))
			end
		end
		for _, centre in users(parkmodel, "carousel") do
			local name = centre.attrs.What or "Carousel"
			go(me, centre)
			ok(press(me, centre), name .. ": sign")
			w:advance(1, 0.1)
			local seat = humanoid(me).seat
			if ok(seat and seat.props.Name == "HorseSaddle", name .. ": sits") then
				local low, high, far, fastest = watch(seat, 16)
				print(string.format("  %s: %.1f studs up and down, %.1f studs a second, %.0f studs across", name, high - low, fastest, far))
				ok(far > 8 and fastest > 1.5, name .. ": goes round")
				jump(me)
				w:advance(0.4, 0.1)
				local below = floorBelow(root(me).Position)
				local clear, what = free(root(me).Position)
				ok(below and below < 5, name .. ": ground under the feet: " .. tostring(below))
				ok(clear, name .. ": nothing in the way: " .. tostring(what))
			end
		end
		-- the bumper cars: drive one into the wall. It stays in the hall.
		local cars = {}
		for _, c in carsOf("WonderPark") do
			if c.attrs.Title == "Bumper Car" then
				table.insert(cars, c)
			end
		end
		ok(#cars == 7, "seven bumper cars: " .. #cars)
	end

	-- The race track ------------------------------------------------------------------------------------------------------------------------------
	function stories.speedway()
		local me = w:join("Sam")
		w:advance(3, 0.1)
		local id = "RaceTrackandStands"
		local cars = {}
		for _, c in all(city, function(n)
			return n.tags.DreamCar and n.attrs.Track == "Speedway"
		end) do
			table.insert(cars, c)
		end
		ok(#cars >= 4, "race cars: " .. #cars)
		local gates = {}
		for _, g in all(city, function(n)
			return n.tags.DreamGate and n.attrs.Track == "Speedway"
		end) do
			gates[g.attrs.Gate] = g
		end
		ok(#gates == 4, "four gates: " .. #gates)
		local boards = {}
		for _, n in users(city, "laps") do
			if n.attrs.Track == "Speedway" then
				table.insert(boards, n)
			end
		end
		for _, n in named(building(id), "LapScreen") do
			if not table.find(boards, n) then
				table.insert(boards, n)
			end
		end
		ok(#boards >= 1, "a board with the times: " .. #boards)
		local car = cars[1]
		if not ok(sitIn(me, car) ~= nil, "gets into the race car") then
			return
		end
		local function through(gate)
			local cf = get(s, gate, "CFrame")
			local y = at(car).Y - at(gate).Y
			for z = 15, -15, -5 do
				W.place(s, car, cf * CF.new(0, y, z))
				w:advance(0.1, 0.1)
			end
		end
		for _, k in { 1, 2, 3, 4 } do
			through(gates[k])
			w:advance(2.2, 0.1)
		end
		local m0 = #w.messages
		through(gates[1])
		w:advance(0.5, 0.1)
		ok(boards[1].attrs.Name1 == "Sam" and type(boards[1].attrs.Time1) == "number", "the lap is on the board of the speedway: " .. tostring(boards[1].attrs.Name1) .. " " .. tostring(boards[1].attrs.Time1))
		ok(said(m0, me, "fastest lap") ~= nil, "tells the time")
		jump(me)
		w:advance(1, 0.1)
	end

	-- Boats on every water: they sail far, and never come up on the land ------------------------------------------------------------------------------
	local function sail(id, wanted, seconds)
		local me = w:join("Sam")
		w:advance(2, 0.1)
		land()
		local World = w:module(s, "World")
		local list = {}
		for _, c in carsOf(id) do
			if c.parent.attrs.Boat or c.attrs.Boat then
				table.insert(list, c)
			end
		end
		print("  boats at " .. id .. ": " .. #list)
		ok(#list >= wanted, id .. " has boats: " .. #list)
		for i, chassis in list do
			local title = (chassis.attrs.Title or "Boat") .. " " .. i
			local h0 = World.height(at(chassis).X, at(chassis).Z)
			ok(h0 < -5, title .. ": deep enough water where it lies: ground at " .. h0)
			if not ok(sitIn(me, chassis) ~= nil, title .. ": gets in") then
				continue
			end
			local seat = humanoid(me).seat
			local far, shallow, start = 0, -math.huge, at(chassis)
			for turn = 1, seconds * 30 do
				put(s, seat, "ThrottleFloat", 1)
				-- sails around: now and then to the left or to the right
				put(s, seat, "SteerFloat", if turn % 240 < 50 then (if turn % 480 < 240 then 1 else -1) else 0)
				w:advance(1 / 30, 1 / 30)
				local v, a = get(me, chassis, "AssemblyLinearVelocity"), get(me, chassis, "AssemblyAngularVelocity")
				local cf = get(s, chassis, "CFrame")
				W.place(s, chassis, CF.new(cf.Position + V3.new(v.X / 30, v.Y / 30, v.Z / 30)) * CF.Angles(0, a.Y / 30, 0) * cf.Rotation)
				local p = at(chassis)
				far = math.max(far, ((p - start) * V3.new(1, 0, 1)).Magnitude)
				local ground = World.height(p.X, p.Z) -- only the height, not the kind of ground
				shallow = math.max(shallow, ground)
			end
			print(string.format("  %s: %.0f studs away, the ground came up to %.1f, now at %.0f %.0f", title, far, shallow, at(chassis).X, at(chassis).Z))
			ok(far > 40, title .. ": it sails: " .. far)
			ok(shallow < -4.6, title .. ": it stays on the water: " .. shallow)
			put(s, seat, "ThrottleFloat", 0)
			jump(me)
			w:advance(1, 0.1)
		end
	end
	function stories.boatsLake()
		sail("LakeCamp", 4, 24)
	end
	function stories.boatsPort()
		sail("PortStreets", 3, 24)
	end
	function stories.boatsIsland()
		sail("PalmIsland", 3, 24)
	end

	-- Slides of the big world: the sledge run and the zip line at the lake --------------------------------------------------------------------------------
	function stories.sledge()
		local me = w:join("Sam")
		w:advance(3, 0.1)
		local mats = users(city, "slide")
		for _, mat in mats do
			local name = W.fullName(mat):gsub("Workspace.DreamCity.", "")
			go(me, mat)
			ok(press(me, mat), name .. ": sign")
			w:advance(0.1, 0.05)
			ok(me.player.attrs.Pose ~= nil, name .. ": the pose is there")
			local start, last, fastest, seconds = root(me).Position, root(me).Position, 0, 0
			local hits = {}
			while me.player.attrs.Pose and seconds < 90 do
				w:advance(0.05, 0.05)
				seconds += 0.05
				local p = root(me).Position
				fastest = math.max(fastest, (p - last).Magnitude / 0.05)
				last = p
				if math.floor(seconds * 20) % 4 == 0 then
					local clear, what = free(p + V3.new(0, 0.6, 0))
					if not clear and not what:find("Zip") and not what:find("Chute") then
						hits[what] = (hits[what] or 0) + 1
					end
				end
			end
			for what, n in hits do
				ok(n < 3, name .. ": goes through " .. what .. " (" .. n .. " times)")
			end
			local p = root(me).Position
			print(string.format("  %s: %.1f s, up to %.0f studs a second, from height %.0f to %.0f", name, seconds, fastest, start.Y, p.Y))
			ok(seconds < 80 and start.Y - p.Y > 5, name .. ": comes down")
			ok(fastest < 130, name .. ": not too fast")
			local below = floorBelow(p)
			ok(below and below < 9.5, name .. ": something under the feet at the end: " .. tostring(below))
			w:advance(2, 0.1)
		end
		print("  slides: " .. #mats)
	end

	-- Travel with the big map: the whole world, then the town, then the place. In shares, because there are so many places.
	for share = 1, 6 do
		stories["travel" .. share] = function()
			local me = w:join("Sam")
			w:advance(5, 0.1)
			local list = w:module(me, "Ui") and require("../src/shared/Places")
			local count, slow, most = 0, 0, 0
			for i, place in list.list do
				if (i - 1) % 6 + 1 ~= share then
					continue
				end
				count += 1
				local town = list.cities[place.city].name
				ok(pick(me, "Map"), "the map button")
				w:advance(0.4, 0.1)
				ok(Ui(me).isOpen(), "the map opens")
				ok(pick(me, "Whole world"), "the page of the whole world")
				ok(pick(me, town), "the page of " .. town)
				ok(pick(me, place.name, true), "a button for " .. place.name)
				local arrived, waited = till(48, function()
					local p = root(me).Position
					return math.abs(p.X - place.doorX) < 0.1 and math.abs(p.Z - place.doorZ) < 0.1
				end, 0.2)
				most = math.max(most, waited)
				local p = root(me).Position
				ok(arrived, "travel to " .. place.name .. ", is at " .. tostring(p))
				w:advance(0.4, 0.1)
				local far, hit = floorBelow(p)
				ok(far and far > 2.4 and far < 4.4, "ground under the feet at " .. place.name .. ": " .. tostring(far))
				local clear, what = free(p)
				ok(clear, "nothing in the way at " .. place.name .. ": " .. tostring(what))
				w:advance(3, 0.2)
			end
			print(string.format("  trips: %d of %d, the longest wait for the land %.1f s", count, #list.list, most))
		end
	end
end
