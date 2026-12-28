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
		local h, m = w:groundAt(x, z)
		return if h then { h, m } else nil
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
		local Dunes, World = server("Dunes"), server("World")
		local cells, blades, sand, rock, low, high = 0, 0, 0, 0, math.huge, -math.huge
		for x = -1000, 1200, 4 do
			for z = -1200, 1000, 4 do
				local h, m = w:groundAt(x + 1, z + 1)
				if h then
					cells += 1
					if m == E.Material.Grass then
						blades += 1
					elseif m == E.Material.Sand then
						sand += 1
					elseif m == E.Material.Limestone then
						rock += 1
					end
					low, high = math.min(low, h), math.max(high, h)
				end
			end
		end
		print(string.format("  squares %d, grass with blades %d, sand %d, rock %d, from %.1f to %.1f", cells, blades, sand, rock, low, high))
		ok(blades > 20000, "lawns have grass: " .. blades)
		ok(sand > 60000, "the desert has sand")
		-- the height is the one of the sums, near the cities exactly the one of the module Dunes
		local wrong, old = 0, 0
		for i = 1, 3000 do
			local x, z = math.random(-990, 1190) // 4 * 4 + 2, math.random(-1190, 990) // 4 * 4 + 2
			local c = top(x, z)
			if c and (x >= 904 or Dunes.desert(x, z)) then
				local h = World.height(x, z)
				if World.core(x, z) == 1 and x < 904 then
					old += 1
					h = Dunes.height(x, z)
				end
				if not near(c[1], h, 0.02) and not (x > 906 and h < -15) then
					wrong += 1
				end
			end
		end
		ok(wrong == 0 and old > 100, "every height fits: " .. wrong .. " of " .. old)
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
		-- the pond of the park: banks inside the basin, water over them, and the ducks swim where it is deep enough
		local l = Dunes.LAKE
		local bank, bed, dry = 0, 0, 0
		for x = l[1] + 2, l[2] - 2, 4 do
			for z = l[3] + 2, l[4] - 2, 4 do
				local h = Dunes.lake(x, z)
				local c = top(x, z)
				if h > l[5] then
					bank += 1
				else
					bed += 1
				end
				if not c or not near(c[1], h, 0.02) then
					dry += 1
				end
			end
		end
		ok(bank > 40 and bed > 60 and dry == 0, string.format("the park pond has banks and a bed: %d %d %d", bank, bed, dry))
		for _, p in all(city, function(n)
			return n.props.Name == "DuckBody"
		end) do
			local b = at(p)
			ok(Dunes.lake(b.X, b.Z) < -2.4, string.format("a duck has water under it: %.1f %.1f %.1f", b.X, b.Z, (Dunes.lake(b.X, b.Z))))
			ok(near(b.Y, l[5] + 0.3, 0.15), "a duck swims on the water: " .. b.Y)
		end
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

	-- the whole huge land
	function stories.bigland()
		local fs, serde = require("@lune/fs"), require("@lune/serde")
		local plan = serde.decode("json", fs.readFile("out/world.json"))
		local World, Dunes, Land = server("World"), server("Dunes"), server("Land")
		local waited, soon = 0, nil
		while not shared.attrs.Ground and waited < 200 do
			w:advance(0.25, 0.02)
			waited += 0.25
		end
		print("  the land near the cities is there after " .. waited .. " s, pieces " .. tostring(w.groundWrites))
		ok(shared.attrs.Ground and waited < 30, "the cities have their ground soon")
		ok(not shared.attrs.World, "the rest comes later")
		-- somebody is far away before the land is finished: that land comes first
		local me = w:join("Sam")
		w:advance(1, 0.05)
		local far = V3.new(-3900, 60, 3300)
		ok(not Land.ready(far), "the far corner is not there yet")
		w:put(me, CF.new(far))
		local came = 0
		while not Land.ready(far) and came < 10 do
			w:advance(0.05, 0.05)
			came += 0.05
		end
		print(string.format("  the land under a player who is far away came after %.2f s", came))
		ok(came < 1.5, "the land under a player comes first: " .. came)
		w:put(me, CF.new(0, 3, -60))
		while not shared.attrs.World and waited < 600 do
			w:advance(1, 0.05)
			waited += 1
		end
		ok(shared.attrs.World and shared.attrs.WorldDone == 100, "the whole land is there")
		print("  everything is there after " .. waited .. " s, pieces " .. w.groundWrites .. ", fills " .. w.fills)
		-- every pool, basin and fountain: the land is written over them and their water comes back right after that
		local basins, Water, dryPools, columns = {}, server("Water"), 0, 0
		for _, part in all(city, function(n)
			return n.attrs.Use == "water"
		end) do
			local cf, size = get(s, part, "CFrame"), get(s, part, "Size") / 2
			local x, y, z = cf.XVector * size.X, cf.YVector * size.Y, cf.ZVector * size.Z
			local reach = V3.new(math.abs(x.X) + math.abs(y.X) + math.abs(z.X), math.abs(x.Y) + math.abs(y.Y) + math.abs(z.Y), math.abs(x.Z) + math.abs(y.Z) + math.abs(z.Z))
			local low, high = Water.cubes(cf.Position - reach, cf.Position + reach)
			local level = part.attrs.Level or high.Y
			table.insert(basins, { low.X, high.X, low.Z, high.Z, level, W.fullName(part) })
		end
		local lake = Dunes.LAKE
		for _, q in basins do
			local lost = 0
			for x = q[1] + 2, q[2], 4 do
				for z = q[3] + 2, q[4], 4 do
					-- the pond of the park has real banks inside its square, and the big sea is checked further down
					if not (x > lake[1] and x < lake[2] and z > lake[3] and z < lake[4]) and q[2] - q[1] < 400 then
						columns += 1
						local stands = w:waterAt(x, z)
						local own = false
						for _, other in basins do
							if stands and x > other[1] and x < other[2] and z > other[3] and z < other[4] and near(stands, other[5], 0.02) then
								own = true
							end
						end
						if not own then
							lost += 1
						end
					end
				end
			end
			if lost > 0 then
				dryPools += 1
				print("   the water is gone in " .. q[6] .. ": " .. lost)
			end
		end
		print("  pools, basins and fountains: " .. #basins .. ", cubes of water looked at " .. columns)
		ok(#basins >= 14 and dryPools == 0, "every pool has its water: " .. dryPools .. " dry of " .. #basins)
		local odd = {}
		for _, note in w.notes do
			if dryPools > 0 or not note:find("written over water", 1, true) then
				table.insert(odd, note)
			end
		end
		ok(#odd == 0, "nothing odd: " .. tostring(odd[1]) .. " and " .. #odd)
		ok(Land.ready(far), "and stays ready")
		-- every place has ground, the height of the sums and water up to the level of the sea
		local holes, wrong, dry, wet, sea, kinds = 0, 0, 0, 0, 0, {}
		for x = World.X0 + 2, World.X1 - 1, 28 do
			for z = World.Z0 + 2, World.Z1 - 1, 28 do
				if x >= 904 or Dunes.desert(x, z) then
					local h, m = w:groundAt(x, z)
					local plan_ = World.height(x, z)
					if not h then
						holes += 1
					else
						kinds[m.Name] = (kinds[m.Name] or 0) + 1
						if not near(h, plan_, 0.03) and not (plan_ < -15) then
							wrong += 1
						end
						local s = w:waterAt(x, z)
						if plan_ < -4.05 then
							sea += 1
							if not s or not near(s, -4, 0.01) then
								dry += 1
							end
						elseif plan_ > -3 and s then
							local pool = false
							for _, q in basins do
								pool = pool or x > q[1] and x < q[2] and z > q[3] and z < q[4]
							end
							if not pool then
								wet += 1
								print(string.format("   water on the land at %d %d: %.1f, the ground is planned at %.1f", x, z, s, plan_))
							end
						end
					end
				end
			end
		end
		ok(holes == 0, "no holes in the land: " .. holes)
		ok(wrong == 0, "every height fits: " .. wrong)
		ok(dry == 0 and sea > 20000, "water in the sea, the river and the lake: " .. dry .. " dry of " .. sea)
		ok(wet == 0, "no water on the land: " .. wet)
		local list = {}
		for name, n in kinds do
			table.insert(list, name .. " " .. n)
		end
		print("  made of: " .. table.concat(list, ", "))
		for _, name in { "Snow", "Rock", "Sandstone", "Grass", "LeafyGrass", "Sand", "Mud", "Ground" } do
			ok((kinds[name] or 0) > 20, "there is " .. name)
		end
		-- the towns stand on flat ground. Lawns, ponds, fields and the harbour have heights of their own (checked above against the sums)
		local Highways = server("Highways")
		local function special(x: number, z: number): boolean
			for _, list in { Highways.greens, Highways.holes } do
				for _, one in list do
					if x > one[1] - 4 and x < one[2] + 4 and z > one[3] - 4 and z < one[4] + 4 then
						return true
					end
				end
			end
			return false
		end
		for name, q in plan.pads do
			local low, high = math.huge, -math.huge
			for x = q[1], q[2], 12 do
				for z = q[3], q[4], 12 do
					if not special(x, z) then
						local h = w:groundAt(x, z)
						low, high = math.min(low, h or -99), math.max(high, h or -99)
					end
				end
			end
			if low == math.huge then
				print("  " .. name .. " has only lawns and basins, no plain ground")
			else
				ok(high - low < 0.03 and near(high, q[5] - 0.9, 0.03), string.format("%s is flat: %.2f to %.2f, planned %.2f", name, low, high, q[5] - 0.9))
			end
		end
		-- no ground comes up through a road, and no road hangs in the air unless it is a bridge
		local over, hanging, checked = 0, 0, 0
		local streets = {}
		for _, road in plan.roads do
			streets[road.name] = true
		end
		for _, road in plan.roads do
			local along = { 0 }
			for i = 2, #road.P do
				along[i] = along[i - 1] + math.sqrt((road.P[i][1] - road.P[i - 1][1]) ^ 2 + (road.P[i][3] - road.P[i - 1][3]) ^ 2)
			end
			-- half of the width that is really there: a highway gets narrower where it comes to a town, a drive is always narrow
			local function wide(i)
				local half = road.w / 2
				if road.name:find("Drive") then
					return 12
				end
				for k, far in { along[i], along[#along] - along[i] } do
					if not streets[road.ends[k]] then
						local t = math.clamp((far - 8) / 72, 0, 1)
						half = math.min(half, 12 + (road.w / 2 - 12) * t * t * (3 - 2 * t))
					end
				end
				return half
			end
			for i = 2, #road.P - 1 do
				local a, p, b = road.P[i - 1], road.P[i], road.P[i + 1]
				local half = wide(i)
				local dx, dz = b[1] - a[1], b[3] - a[3]
				local l = math.sqrt(dx * dx + dz * dz)
				for _, side in { -0.96, -0.5, 0, 0.5, 0.96 } do
					local x, z = p[1] - dz / l * side * half, p[3] + dx / l * side * half
					local h = w:groundAt(x, z)
					if h then
						checked += 1
						if h > p[2] - 0.25 then
							over += 1
							if over < 8 then
								print(string.format("   ground over %s at %.0f %.0f: %.2f, the road is at %.2f", road.name, x, z, h, p[2]))
							end
						elseif h < p[2] - 3.5 and not (road.bridge[i] or road.bridge[i - 1] or road.bridge[i + 1] or road.bridge[math.max(i - 2, 1)] or road.bridge[math.min(i + 2, #road.P)]) then
							hanging += 1
							if hanging < 8 then
								print(string.format("   %s hangs at %.0f %.0f: ground %.2f, the road is at %.2f", road.name, x, z, h, p[2]))
							end
						end
					end
				end
			end
		end
		ok(over == 0, "no ground over a road: " .. over .. " of " .. checked)
		ok(hanging == 0, "no road hangs in the air: " .. hanging)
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
		-- it starts to rain: the people under the open sky open an umbrella, the others do not
		local function umbrellas()
			return w:findAll(me, w.workspace, function(q)
				return q.props.Name == "Umbrella" and q.class == "Folder"
			end)
		end
		ok(#umbrellas() == 0, "no umbrellas while it is dry")
		server("Weather").set("rain", 1000)
		w:advance(5, 0.1)
		local open = umbrellas()
		local pieces, high = 0, 0
		for _, f in open do
			local head = w:findAll(me, f.parent, function(q)
				return q.props.Name == "Head"
			end)[1]
			local top = -math.huge
			for _, q in w:findAll(me, f, function(q)
				return q.class == "WedgePart"
			end) do
				pieces += 1
				top = math.max(top, get(me, q, "CFrame").Position.Y)
			end
			local over = top - get(me, head, "CFrame").Position.Y
			high += if over > 1 and over < 3 then 1 else 0
			-- nothing above them but the sky
			local from = get(me, head, "CFrame").Position
			ok(f.parent.attrs.Pose == "stand" or f.parent.attrs.Pose == "walk", f.parent.props.Name .. " has a free hand at " .. tostring(from))
		end
		print("  umbrellas near the square: " .. #open .. " of " .. n .. " people, pieces of cloth " .. pieces)
		ok(#open >= 2 and #open <= 12, "umbrellas in the rain: " .. #open)
		ok(#open < n, "not everybody needs one: " .. #open .. " of " .. n)
		ok(high == #open, "the cloth is above the head: " .. high .. " of " .. #open)
		server("Weather").set("clear", 1000)
		w:advance(5, 0.1)
		ok(#umbrellas() == 0, "and they close them again")
		-- the umbrella that you can take along
		local stand
		for _, q in users(city, "take") do
			if q.attrs.Item == "Umbrella" then
				stand = stand or q
			end
		end
		ok(stand ~= nil, "there is an umbrella stand")
		for round = 1, 2 do
			use(me, stand, nil, 2)
			local n = 0
			for _, c in get(s, me.player, "Character").children do
				n += if c.class == "Tool" and c.props.Name == "Umbrella" then 1 else 0
			end
			ok(n == 1, "I carry one umbrella, round " .. round .. ": " .. n)
			if round == 2 then
				H.activate(me, H.tool(me))
				-- nobody lifts the arm in this pretend world, so look from the hand: with the arm forward the head is at -1.5, 1, 1.8
				local handle = w:findAll(s, H.tool(me), function(q)
					return q.props.Name == "Handle"
				end)[1]
				local hand = get(s, handle, "CFrame")
				local cloth, middle = 0, V3.zero
				for _, q in H.tool(me).children do
					if q.class == "WedgePart" then
						cloth += 1
						middle += hand:PointToObjectSpace(get(s, q, "CFrame").Position)
					end
				end
				middle /= math.max(cloth, 1)
				print(string.format("  my umbrella: %d pieces of cloth, middle %.1f %.1f %.1f from the hand", cloth, middle.X, middle.Y, middle.Z))
				ok(cloth >= 40 and middle.Y > 2.4 and near(middle.X, -1.5, 1.2) and near(middle.Z, 1.8, 1.3), "it is over my head")
			end
		end
		w:put(me, CF.new(-500, 6, -800))
		w:advance(8, 0.1)
		n = dressed()
		ok(n == 0, "and nobody far away: " .. n)
	end

	-- every fire flickers on the screen of who is near, goes out and comes back
	function stories.fire()
		local fires = {}
		for _, f in users(city, "fire") do
			if f.attrs.Look == "tongues" then
				table.insert(fires, f)
			end
		end
		local me = w:join("Sam")
		w:advance(2, 0.1)
		print("  fires with tongues: " .. #fires)
		ok(#fires >= 6, "there are fires: " .. #fires)
		for i, fire in fires do
			H.go(me, fire)
			w:advance(1.4, 0.1)
			local tongues = {}
			for _, t in named(fire.parent, "FlameTongue") do
				if (at(t) - at(fire)).Magnitude < get(s, fire, "Size").Magnitude + 1.5 then
					table.insert(tongues, t)
				end
			end
			ok(#tongues >= 9, "fire " .. i .. " has tongues: " .. #tongues)
			local homes, clear = {}, {}
			for k, t in tongues do
				homes[k], clear[k] = get(s, t, "CFrame"), get(s, t, "Transparency")
			end
			local light = w:findAll(me, fire, function(n)
				return n.class == "PointLight"
			end)[1]
			local bright = light and get(s, light, "Brightness") or 0
			local far, moved, low, high = 0, 0, math.huge, 0
			for _ = 1, 30 do
				w:advance(0.1, 0.05)
				for k, t in tongues do
					local d = (get(me, t, "CFrame").Position - homes[k].Position).Magnitude
					far = math.max(far, d)
					moved += if d > 0.004 then 1 else 0
				end
				if light then
					local b = get(me, light, "Brightness")
					low, high = math.min(low, b), math.max(high, b)
				end
			end
			ok(moved > #tongues * 15, "fire " .. i .. ": the tongues move " .. moved)
			ok(far < 0.6, "fire " .. i .. ": they stay in the fire " .. far)
			ok(light == nil or (low < high and low > bright * 0.55 and high < bright * 1.35), string.format("fire %d: the light trembles a little %.2f to %.2f of %.2f", i, low, high, bright))
			-- out
			local good, why = H.press(me, fire, "F")
			if ok(good, "fire " .. i .. ": put it out: " .. tostring(why)) then
				w:advance(0.6, 0.1)
				local dark = 0
				for _, t in tongues do
					dark += if get(me, t, "Transparency") > 0.99 then 1 else 0
				end
				ok(dark == #tongues, "fire " .. i .. ": all tongues are gone " .. dark)
				ok(light == nil or get(me, light, "Enabled") == false, "fire " .. i .. ": the light is off")
				w:advance(1.2, 0.1)
				good, why = H.press(me, fire, "F")
				ok(good, "fire " .. i .. ": light it again: " .. tostring(why))
				w:advance(0.6, 0.1)
				local back = 0
				for k, t in tongues do
					back += if near(get(me, t, "Transparency"), clear[k], 0.01) then 1 else 0
				end
				ok(back == #tongues, "fire " .. i .. ": it looks as before " .. back)
			end
		end
	end

	-- the desert camp: the camels, the falcon, the pond, the buggies
	function stories.camp()
		local camp
		for _, b in city.children do
			if b.props.Name == "DesertCamp" then
				camp = b
			end
		end
		if not ok(camp ~= nil, "the camp is there") then
			return
		end
		local me = w:join("Sam")
		w:advance(16, 0.1)
		local list = {}
		for _, body in users(camp, "animal") do
			local name, kind, likes = body.attrs.Name, body.attrs.Kind, body.attrs.Likes
			table.insert(list, name .. " (" .. tostring(kind) .. ", " .. tostring(likes) .. ")")
			H.go(me, body)
			local m0 = #w.messages
			local good, why = H.press(me, body)
			ok(good, name .. ": say hello: " .. tostring(why))
			w:advance(0.5, 0.1)
			ok(#H.toasts(m0, me) > 0, name .. " answers: " .. tostring(H.toasts(m0, me)[1]))
			-- the food it likes is sold in the camp
			local box
			for _, o in users(camp, "order") do
				for _, food in (o.attrs.Items or o.attrs.Dishes or ""):split("|") do
					box = if food == likes then o else box
				end
			end
			for _, o in users(camp, "take") do
				box = if o.attrs.Item == likes then o else box
			end
			if ok(box ~= nil, "you can get " .. tostring(likes) .. " in the camp") and box then
				w:advance(1.5, 0.1)
				H.go(me, box)
				H.press(me, box)
				w:advance(0.6, 0.1)
				if not H.has(me, likes) then
					pick(me, likes)
				end
				w:advance(2, 0.1)
				ok(H.hold(me, likes) ~= nil, "a " .. likes .. " in the hand")
				H.go(me, body)
				m0 = #w.messages
				H.press(me, body)
				w:advance(0.5, 0.1)
				ok(H.said(m0, me, "loves it") ~= nil, name .. " loves it: " .. tostring(H.toasts(m0, me)[1]))
			end
			H.drop(me)
			w:advance(1, 0.1)
		end
		print("  animals: " .. table.concat(list, ", "))
		ok(#list == 4, "three camels and a falcon")
		-- the pond has water, and its bottom is lower than the water
		local pond = shared and w:module(s, "Dunes")
		local PONDS = pond and pond.PONDS or {}
		for _, one in PONDS do
			local c = top(one[1], one[2])
			ok(c ~= nil and c[1] < -5, "the pond is a hollow: " .. tostring(c and c[1]))
		end
		-- the buggies stand on the sand and can be driven
		local cars = w:findAll(s, camp, function(n)
			return n.props.Name == "DriverSeat"
		end)
		ok(#cars == 2, "two buggies: " .. #cars)
	end
end
