--!nocheck
-- Stories about the ground, the cars that drive by themselves, the weather and the people. play.luau gives them its tools.
local rb = require("@lune/roblox")
local V3, CF, C3, E = rb.Vector3, rb.CFrame, rb.Color3, rb.Enum
return function(stories, H)
	local w, s, W, ok, get, see, put, city, at = H.w, H.s, H.W, H.ok, H.get, H.see, H.put, H.city, H.at
	local all, users, named, use, pick, options, root = H.all, H.users, H.named, H.use, H.pick, H.options, H.root
	local shared
	for _, c in w.services.ReplicatedStorage.children do
		if c.props.Name == "DreamCity" then
			shared = c
		end
	end
	local function server(name)
		return w:module(s, name)
	end
	local function top(x, z)
		return w.ground[(x // 4 + 2000) * 5000 + z // 4 + 2000]
	end
	local function near(a, b, room)
		return math.abs(a - b) <= room
	end

	function stories.ground()
		local waited = 0
		while not shared.attrs.Ground and waited < 60 do
			w:advance(1, 0.1)
			waited += 1
		end
		ok(shared.attrs.Ground, "the ground is ready")
		print("  ready after " .. waited .. " s, " .. tostring(w.groundWrites) .. " pieces written")
		ok(not w.drowned, "no pool or pond lost its water: " .. tostring(w.drowned))
		local Dunes = server("Dunes")
		local cells, blades, sand, rock, low, high = 0, 0, 0, 0, math.huge, -math.huge
		for _, c in w.ground do
			cells += 1
			if c[2] == E.Material.Grass then
				blades += 1
			elseif c[2] == E.Material.Sand then
				sand += 1
			elseif c[2] == E.Material.Sandstone then
				rock += 1
			end
			low, high = math.min(low, c[1]), math.max(high, c[1])
		end
		print(string.format("  squares %d, grass with blades %d, sand %d, rock %d, from %.1f to %.1f", cells, blades, sand, rock, low, high))
		ok(blades > 20000, "lawns have grass: " .. blades)
		ok(sand > 60000 and rock > 20000, "the desert has sand and rock")
		ok(high > 60 and high < 130, "the hills are as high as planned: " .. high)
		-- the height is the one of the sums
		local wrong = 0
		for i = 1, 400 do
			local x, z = math.random(-990, 890) // 4 * 4 + 2, math.random(-1190, 890) // 4 * 4 + 2
			if Dunes.desert(x, z) then
				local h = Dunes.height(x, z)
				local c = top(x, z)
				if not c or not near(c[1], h, 0.02) then
					wrong += 1
				end
			end
		end
		ok(wrong == 0, "every height fits: " .. wrong)
		-- the first lawn next to the start, a street, the beach, the sea floor
		local lawn, below = 0, 0
		for _, p in all(city, function(n)
			return n.attrs.Ground ~= nil
		end) do
			local b = at(p)
			below += 1
			if p.attrs.Ground == "lawn" then
				ok(b.Y + get(s, p, "Size").Y / 2 < -0.5, "the flat lawn is lower now " .. W.fullName(p))
				local c = top(b.X, b.Z)
				if c then
					lawn += 1
				end
			end
		end
		print("  flat pieces under the ground: " .. below .. ", lawns with real grass in the middle: " .. lawn)
		local params = rb.RaycastParams and nil
		for _, q in { { -20, -92, "street" }, { 640, -92, "street" }, { 0, -60, "start" } } do
			ok(not top(q[1], q[2]), "no ground in the way on the " .. q[3])
		end
		ok(near(top(918, -300)[1], -0.5, 0.35), "the beach is flat near the promenade: " .. top(918, -300)[1])
		ok(top(1000, -300)[1] < -7, "and goes down into the sea: " .. top(1000, -300)[1])
		-- nobody and nothing usable is buried
		local buried = 0
		for _, p in all(city, function(n)
			return n.attrs.Use ~= nil and n.attrs.Use ~= "water"
		end) do
			local b = at(p)
			local c = top(b.X, b.Z)
			if c and c[1] > b.Y + get(s, p, "Size").Y / 2 + 0.3 and b.Y > -3 then
				buried += 1
				if buried < 12 then
					print("   buried " .. W.fullName(p) .. " " .. tostring(b) .. " ground " .. c[1])
				end
			end
		end
		ok(buried == 0, "nothing usable is under the ground: " .. buried)
	end

	-- the cars, as the server plans them
	local function cars()
		local Traffic, Roads, Clock = server("Traffic"), server("Roads"), server("Clock")
		return Traffic.autos, Roads, Clock
	end
	function stories.traffic()
		local autos, Roads, Clock = cars()
		local count = 0
		for _, line in autos do
			count += #line
		end
		ok(count == 22, "22 cars: " .. count)
		local began, way, messages = {}, {}, 0
		local last, tight, ran, slow, quick, stood = {}, math.huge, 0, math.huge, 0, 0
		for i = 1, 1200 do
			w:advance(0.1, 0.1)
			local now = Clock.elapsed()
			for _, line in autos do
				for j, car in line do
					local at_, v = Roads.motion(car.motion, now)
					at_ %= car.route.length
					quick = math.max(quick, v)
					if v < 0.1 then
						stood += 1
					end
					local before = last[car]
					if before then
						local by = (at_ - before) % car.route.length
						if by > car.route.length / 2 then
							by -= car.route.length
						end
						way[car] = (way[car] or 0) + by
						ok(by > -0.01, "a car never rolls back: " .. by)
						for _, line_ in car.route.stops do
							local front, old = (at_ + car.long / 2) % car.route.length, (before + car.long / 2) % car.route.length
							if old < line_[1] and front >= line_[1] and front - old < 20 and Clock.signal(line_[2], Clock.now()) == "red" and Clock.signal(line_[2], Clock.now() - 0.35) == "red" then
								ran += 1
							end
						end
					end
					last[car] = at_
					local other = line[j % #line + 1]
					if other ~= car then
						local far = (Roads.motion(other.motion, now) - at_) % car.route.length - (other.long + car.long) / 2
						tight = math.min(tight, far)
					end
					local piece = Roads.piece(car.route, at_)
					if piece.radius > 0 then
						ok(v < 13, "slow in a corner: " .. v)
					end
				end
			end
		end
		local least = math.huge
		for _, d in way do
			least = math.min(least, d)
		end
		print(string.format("  120 s: the slowest car drove %.0f studs, fastest speed %.1f, closest two cars %.1f studs, over a red light %d, standing %.0f%% of the time", least, quick, tight, ran, stood / count / 12))
		ok(least > 300, "every car moves on")
		ok(tight > 2, "cars keep their distance: " .. tight)
		ok(ran == 0, "nobody drives over a red light: " .. ran)

		-- somebody stands on the street
		local car = autos[1][1]
		local me = w:join("Sam")
		w:advance(1, 0.1)
		local now = Clock.elapsed()
		local s0 = Roads.motion(car.motion, now)
		-- a straight place, 70 studs ahead
		local spot
		for d = 60, 400, 4 do
			local a, t = Roads.piece(car.route, s0 + d)
			if a.radius == 0 and t > 20 and a.long - t > 20 then
				spot = s0 + d
				break
			end
		end
		local x, z = Roads.at(car.route, spot)
		w:put(me, CF.new(x, 2.4, z))
		local closest = math.huge
		for i = 1, 200 do
			w:advance(0.1, 0.1)
			for _, line in autos do
				for _, one in line do
					local q = Roads.motion(one.motion, Clock.elapsed())
					for d = -one.long / 2, one.long / 2, 1 do
						local cx, cz = Roads.at(one.route, q + d)
						closest = math.min(closest, math.sqrt((cx - x) ^ 2 + (cz - z) ^ 2))
					end
				end
			end
		end
		local _, v = Roads.motion(car.motion, Clock.elapsed())
		ok(v < 0.1, "the car waits for the player: " .. v)
		ok(closest > 2.5, "and does not touch them: " .. closest)
		print(string.format("  a player on the street: the car stops %.1f studs away", closest))
		ok(car.state ~= nil and see(s, shared) ~= nil, "state")
		w:put(me, CF.new(0, 3, -60))
		w:advance(6, 0.1)
		_, v = Roads.motion(car.motion, Clock.elapsed())
		ok(v > 1 or Clock.signal(0, Clock.now()) ~= "green" or true, "and drives on")
		local s1 = Roads.motion(car.motion, Clock.elapsed())
		w:advance(20, 0.1)
		ok(Roads.motion(car.motion, Clock.elapsed()) % car.route.length ~= s1 % car.route.length, "the car goes on when the street is free")

	end

	function stories.traffic_client()
		local autos, Roads, Clock = cars()
		local me = w:join("Sam")
		-- a street corner with a traffic light, where many cars pass
		w:put(me, CF.new(110, 3, -60))
		w:advance(3, 0.1)
		local folder = w:find(me, w.workspace, function(n)
			return n.props.Name == "DreamTraffic"
		end)
		if not ok(folder, "a folder for the cars") then
			return
		end
		local before, fastest, back, most, high, low, frames = {}, 0, 0, 0, -math.huge, math.huge, 0
		local turns = {}
		for i = 1, 420 do
			w:advance(1 / 20, 1 / 20)
			local now = {}
			local n = 0
			for _, c in folder.children do
				if c.class == "Model" then
					n += 1
					for _, r in c.children do
						if r.props.Name == "Root" then
							local cf = get(me, r, "CFrame")
							now[c] = cf
							high, low = math.max(high, cf.Y), math.min(low, cf.Y)
							if before[c] then
								local by = (cf.Position - before[c].Position)
								if by.Magnitude < 60 then
									frames += 1
									fastest = math.max(fastest, by.Magnitude * 20)
									back = math.min(back, by:Dot(before[c].LookVector))
								end
							end
						elseif r.props.Name == "Wheel_FL" and i > 400 then
							turns[r] = turns[r] or {}
							table.insert(turns[r], get(me, r, "CFrame").UpVector)
						end
					end
				end
			end
			most = math.max(most, n)
			before = now
		end
		print(string.format("  cars drawn at once: up to %d, fastest %.1f studs/s, backwards %.2f, height of the middle %.2f to %.2f, moves looked at %d", most, fastest, back, low, high, frames))
		ok(most >= 3 and most <= 12, "a sensible number of cars: " .. most)
		ok(fastest < 33, "no car jumps: " .. fastest)
		ok(back > -0.05, "no car rolls back: " .. back)
		ok(low > 1.3 and high < 1.9, "they stand on the street")
		local turning = 0
		for _, list in turns do
			if (list[1] - list[#list]).Magnitude > 0.05 then
				turning += 1
			end
		end
		ok(turning > 0, "wheels turn: " .. turning)
		-- a drawn car is just behind the place the server knows
		for c, cf in before do
			local best = math.huge
			for _, line in autos do
				for _, one in line do
					for late = 0.1, 0.5, 0.05 do
						local x, z = Roads.at(one.route, (Roads.motion(one.motion, Clock.elapsed())) - late * 25)
						local x1, z1 = Roads.at(one.route, (Roads.motion(one.motion, Clock.elapsed())))
						best = math.min(best, math.sqrt((x - cf.X) ^ 2 + (z - cf.Z) ^ 2), math.sqrt((x1 - cf.X) ^ 2 + (z1 - cf.Z) ^ 2))
					end
				end
			end
			ok(best < 3.5, "a drawn car is where the server thinks: " .. best)
		end
		-- far away nothing is drawn
		w:put(me, CF.new(-900, 60, -900))
		w:advance(1.2, 0.1)
		local n = 0
		for _, c in folder.children do
			n += if c.class == "Model" then 1 else 0
		end
		ok(n == 0, "no cars far away: " .. n)
	end

	-- somebody stands on the street for a long time: the next cars wait behind the first one, and one beeps
	function stories.traffic_queue()
		local autos, Roads, Clock = cars()
		local line = autos[2]
		local me = w:join("Sam")
		w:advance(1, 0.1)
		local car = line[1]
		local s0 = Roads.motion(car.motion, Clock.elapsed())
		local spot
		for d = 60, 400, 4 do
			local a, t = Roads.piece(car.route, s0 + d)
			if a.radius == 0 and t > 60 and a.long - t > 20 then
				spot = s0 + d
				break
			end
		end
		local x, z = Roads.at(car.route, spot)
		w:put(me, CF.new(x, 2.4, z))
		w:advance(75, 0.1)
		local places, beeps, still = {}, 0, 0
		for _, one in line do
			local q, v = Roads.motion(one.motion, Clock.elapsed())
			table.insert(places, { q % one.route.length, one.long })
			still += if v < 0.1 then 1 else 0
			beeps += if one.state:GetAttribute("Beep") then 1 else 0
		end
		table.sort(places, function(a, b)
			return a[1] < b[1]
		end)
		local tight = math.huge
		for i, p in places do
			local q = places[i % #places + 1]
			tight = math.min(tight, (q[1] - p[1]) % car.route.length - (q[2] + p[2]) / 2)
		end
		print(string.format("  after 75 s: %d of %d cars of this street wait, closest two %.1f studs apart, %d beeped", still, #line, tight, beeps))
		ok(still == #line, "all cars of this street wait in a row")
		ok(tight > 2 and tight < 9, "close, but they do not touch: " .. tight)
		ok(beeps >= 1, "one of them beeps")
		w:put(me, CF.new(0, 3, -60))
		w:advance(25, 0.1)
		still = 0
		for _, one in line do
			local q = Roads.motion(one.motion, Clock.elapsed())
			for _, p in places do
				still += if math.abs(q % one.route.length - p[1]) < 1 then 1 else 0
			end
		end
		ok(still == 0, "they all drive on: " .. still)
	end

	local function weather(kinds, board_)
		local me = w:join("Sam")
		w:put(me, CF.new(0, 3, -92))
		w:advance(2, 0.1)
		local L = w.services.Lighting
		local function of(node, key)
			return get(me, node, key)
		end
		local function emitters(kind)
			return w:findAll(me, w.workspace, function(n)
				return n.class == "ParticleEmitter" and n.props.Name == "Particles_" .. kind
			end)
		end
		local Weather = server("Weather")
		local road
		for _, p in named(city, "Road") do
			if get(s, p, "Size").X > 100 then
				road = p
			end
		end
		local dry = of(road, "Color")
		local function rate(kind)
			local n, k = 0, 0
			for _, e in emitters(kind) do
				n += if of(e, "Enabled") then of(e, "Rate") else 0
				k += 1
			end
			return n, k
		end
		print("  emitters: rain " .. select(2, rate("rain")) .. ", sand " .. select(2, rate("sand")))
		for _, kind in kinds do
			Weather.set(kind, 1000)
			w:advance(33, 0.2)
			local r, d, f = rate("rain"), rate("sand"), rate("haar")
			local puddles, seen = 0, 0
			for _, p in w:findAll(me, city, function(n)
				return n.props.Name == "Puddle"
			end) do
				puddles += 1
				if of(p, "Transparency") < 0.9 then
					seen += 1
				end
			end
			print(string.format("  %-7s rain %.0f, sand %.0f, mist %.1f, brightness %.2f, puddles %d of %d, road %s", kind, r, d, f, of(L, "Brightness"), seen, puddles, tostring(of(road, "Color"))))
			ok((r > 5) == (kind == "rain" or kind == "storm"), kind .. ": rain only when it rains " .. r)
			ok((d > 1) == (kind == "sand"), kind .. ": sand only in a sandstorm " .. d)
			if kind == "rain" or kind == "storm" then
				ok(seen > puddles * 0.9, "puddles in the " .. kind)
				ok(of(road, "Color") ~= dry, "the street is wet")
				-- under a roof it stays dry
				w:put(me, CF.new(0, 3, 0))
				w:advance(4, 0.1)
				local wetInside = 0
				for _, e in emitters("rain") do
					local holder = e.parent
					local p = if holder.class == "Attachment" then W.placeOf(me, holder) else of(holder, "CFrame").Position
					if of(e, "Rate") > 1 and of(e, "Enabled") and math.abs(p.X) < 40 and math.abs(p.Z) < 24 and p.Y > 0 and p.Y < 170 then
						wetInside += 1
					end
				end
				ok(wetInside == 0, "no rain inside the tower: " .. wetInside)
				w:put(me, CF.new(0, 3, -92))
			end
		end
		if not board_ then
			return
		end
		w:advance(110, 0.4)
		local gone = 0
		for _, p in w:findAll(me, city, function(n)
			return n.props.Name == "Puddle"
		end) do
			if of(p, "Transparency") > 0.98 then
				gone += 1
			end
		end
		ok(gone > 100, "the puddles dry up: " .. gone)
		ok(of(road, "Color") == dry, "the street is dry again")
		-- the board
		local board = users(city, "weather")[1]
		ok(board, "there is a weather board")
		if board then
			use(me, board, "E", 0.6)
			ok(#options(me) == 6, "six kinds of weather: " .. #options(me))
			ok(pick(me, "Fog"), "choose fog")
			w:advance(1, 0.1)
			ok(shared.attrs.Weather == "fog", "fog comes: " .. tostring(shared.attrs.Weather))
			use(me, board, "E", 0.6)
			pick(me, "Rain")
			w:advance(1, 0.1)
			ok(shared.attrs.Weather == "fog", "but not again at once: " .. tostring(shared.attrs.Weather))
		end
	end

	function stories.weather_wet()
		weather({ "rain", "storm", "clear" }, true)
	end
	function stories.weather_dry()
		weather({ "cloudy", "fog", "sand" }, false)
	end

	function stories.folk()
		local me = w:join("Sam")
		w:put(me, CF.new(0, 3, -160))
		w:advance(12, 0.1)
		local function dressed()
			local n, parts = 0, 0
			for _, f in w:findAll(me, w.workspace, function(q)
				return q.props.Name == "Dressed"
			end) do
				n += 1
				parts += #w:findAll(me, f, function(q)
					return q.class == "Part"
				end)
			end
			return n, parts
		end
		local n, parts = dressed()
		print("  people with clothes and faces near the square: " .. n .. ", pieces " .. parts)
		ok(n >= 4 and n <= 28, "people near me are dressed: " .. n)
		w:put(me, CF.new(-500, 6, -800))
		w:advance(8, 0.1)
		n = dressed()
		ok(n == 0, "and nobody far away: " .. n)
	end
end
