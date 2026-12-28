--!nocheck
-- Stories about Dream Bay. play.luau gives them its tools.
local rb = require("@lune/roblox")
local V3, CF, C3, E = rb.Vector3, rb.CFrame, rb.Color3, rb.Enum
return function(stories, H)
	local w, s, W, ok, get, see, put, city, at = H.w, H.s, H.W, H.ok, H.get, H.see, H.put, H.city, H.at
	local building, all, users, named, signOf, go, press, use = H.building, H.all, H.users, H.named, H.signOf, H.go, H.press, H.use
	local screen, pick, options, toasts, shows, tool, activate, root, humanoid, jump = H.screen, H.pick, H.options, H.toasts, H.shows, H.tool, H.activate, H.root, H.humanoid, H.jump
	local free, floorBelow, Ui = H.free, H.floorBelow, H.Ui

	local function flat(v)
		return V3.new(v.X, 0, v.Z)
	end
	-- waits until something is true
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
	local function said(from, me, words)
		for _, t in toasts(from, me) do
			if t:find(words, 1, true) then
				return t
			end
		end
		return nil
	end
	local function has(me, name)
		for _, from in { get(s, me.player, "Character"), me.player.backpack } do
			for _, c in from.children do
				if c.class == "Tool" and c.props.Name == name then
					return c
				end
			end
		end
		return nil
	end
	-- takes the thing into the hand
	local function hold(me, name)
		local t = has(me, name)
		if t and t.parent ~= get(s, me.player, "Character") then
			local now = tool(me)
			if now then
				W.setParent(w, now, me.player.backpack)
			end
			W.setParent(w, t, get(s, me.player, "Character"))
			w:advance(0.2, 0.1)
		end
		return t
	end
	local function drop(me)
		for _, from in { get(s, me.player, "Character"), me.player.backpack } do
			for _, c in table.clone(from.children) do
				if c.class == "Tool" then
					W.destroy(w, c)
				end
			end
		end
	end

	H.said, H.has, H.hold, H.drop = said, has, hold, drop

	-- Train, plane, helicopter, boat, river, camels -------------------------------------------------------------------------
	local function ticketSigns()
		local signs, count = {}, 0
		for _, b in users(city, "board") do
			local name = b.attrs.Trip
			signs[name] = signs[name] or {}
			table.insert(signs[name], b)
			count += 1
		end
		return signs, count
	end
	local OPEN = { LazyRiver = true, CamelRide = true, SkyDrop = true } -- short rides, no other place is loaded for them
	for _, plan in { { "SkyTrain", 45, 460 }, { "DreamPlane", 170, 400 }, { "SkyTour", 170, 400 }, { "TourBoat", 220, 460 }, { "LazyRiver", 60, 120 }, { "CamelRide", 80, 200 }, { "CableCar", 75, 200 }, { "CableCar2", 75, 200 }, { "PortFerry", 90, 200 }, { "BalloonRide", 118, 200 }, { "FlyingCarpet", 88, 180 }, { "Comet", 70, 180 }, { "SkyDrop", 45, 120 } } do
		local name, ride, most = plan[1], plan[2], plan[3]
		stories["ride" .. name] = function()
			local me = w:join("Sam")
			w:advance(4, 0.1)
			local signs = ticketSigns()
			local function drawn(node)
				return get(me, node, "CFrame")
			end
			local sign = signs[name][1]
			go(me, sign)
			local m0 = #w.messages
			ok(press(me, sign), name .. ": ticket machine")
			w:advance(0.4, 0.1)
			local seat, waited = till(most, function()
				return humanoid(me).seat
			end, 0.5)
			if not ok(seat and seat.props.Name == "TripSeat", name .. ": gets a seat, waited " .. waited .. " s") then
				return
			end
			if waited > 2 then
				ok(shows(m0, me, "waiting") ~= nil, name .. ": the waiting time is on the screen")
			end
			-- the ride itself
			local dt = 1 / 15
			local last, speed, fastest, hardest, low, high, far = drawn(seat).Position, nil, 0, 0, math.huge, -math.huge, 0
			local start = last
			local hits, lost, worst = {}, 0, 0
			for i = 1, ride / dt do
				w:advance(dt, dt)
				local cf = drawn(seat)
				local p = cf.Position
				local v = (p - last) / dt
				if speed then
					hardest = math.max(hardest, (v - speed).Magnitude / dt)
				end
				fastest = math.max(fastest, v.Magnitude)
				speed, last = v, p
				low, high, far = math.min(low, p.Y), math.max(high, p.Y), math.max(far, (p - start).Magnitude)
				-- the head of the passenger must not go through anything of the city
				if i % 4 == 0 then
					local clear, what = free(p + V3.new(0, 1.7, 0))
					if not clear and not what:find("TripCar") then
						hits[what] = (hits[what] or 0) + 1
					end
					if not OPEN[name] then
						local focus = get(s, me.player, "ReplicationFocus")
						if focus then
							worst = math.max(worst, (get(s, focus, "CFrame").Position - p).Magnitude)
						else
							lost += 1
						end
					end
				end
				if humanoid(me).seat ~= seat then
					ok(false, name .. ": fell off after " .. i * dt .. " s")
					break
				end
			end
			print(string.format("  %s: waited %.0f s, up to %.0f studs a second, %.0f studs away, height %.0f to %.0f, hardest push %.0f", name, waited, fastest, far, low, high, hardest))
			for what, n in hits do
				ok(false, name .. ": the passenger goes through " .. what .. " (" .. n .. " times)")
			end
			ok(lost == 0, name .. ": the world is loaded around the passenger, missing " .. lost .. " times")
			ok(worst < 60, name .. ": and at the right place: " .. worst)
			ok(far > 20, name .. ": it really goes somewhere")
			-- off again: on the ground at a stop
			m0 = #w.messages
			jump(me)
			w:advance(1.5, 0.1)
			ok(humanoid(me).seat == nil, name .. ": got off")
			local below = floorBelow(root(me).Position)
			ok(below and below < 5, name .. ": ground under the feet: " .. tostring(below) .. " at " .. tostring(root(me).Position))
			ok(said(m0, me, "You got off") ~= nil or OPEN[name], name .. ": tells where you are")
			local clear, what = free(root(me).Position)
			ok(clear, name .. ": nothing in the way: " .. tostring(what))
			ok(get(s, me.player, "ReplicationFocus") == nil, name .. ": the world is loaded around you again")
			ok(not get(s, me.player.root, "Anchored"), name .. ": can walk")
		end
	end
	-- every ticket machine works, and walking away stops the waiting
	function stories.tickets()
		local me = w:join("Sam")
		w:advance(3, 0.1)
		local signs, count = ticketSigns()
		for name, list in signs do
			for _, sign in list do
				go(me, sign)
				local m0 = #w.messages
				ok(press(me, sign), name .. ": sign at " .. tostring(at(sign)))
				w:advance(0.5, 0.1)
				if not humanoid(me).seat then
					ok(shows(m0, me, "waiting") ~= nil, name .. ": you see how long it takes")
					w:put(me, CF.new(at(sign) + V3.new(60, 0, 60)))
					w:advance(1, 0.1)
					ok(not Ui(me).isOpen(), name .. ": walking away closes the window")
				else
					jump(me)
				end
				w:advance(1.2, 0.1)
				if humanoid(me).seat then
					jump(me)
				end
			end
		end
		print("  ticket machines: " .. count)
		-- two friends on one ride sit on two seats
		local you = w:join("Lina")
		w:advance(3, 0.1)
		local sign = signs.CamelRide[1]
		go(me, sign)
		go(you, sign)
		press(me, sign)
		press(you, sign)
		till(200, function()
			return humanoid(me).seat and humanoid(you).seat
		end, 0.5)
		ok(humanoid(me).seat and humanoid(you).seat and humanoid(me).seat ~= humanoid(you).seat, "two friends on two camels")
	end

	-- Slides and the zip line ------------------------------------------------------------------------------------------------------
	function stories.slides()
		local me, you = w:join("Sam"), w:join("Lina")
		w:advance(3, 0.1)
		local mats = users(city, "slide")
		for _, mat in mats do
			local name = W.fullName(mat):gsub("Workspace.DreamCity.", "")
			go(me, mat)
			go(you, mat, 2)
			ok(press(me, mat), name .. ": sign")
			w:advance(0.1, 0.05)
			ok(me.player.attrs.Pose ~= nil, name .. ": the pose is there for everybody")
			local m0 = #w.messages
			press(you, mat)
			w:advance(0.2, 0.05)
			ok(you.player.attrs.Pose == nil and said(m0, you, "One moment") ~= nil, name .. ": the next one waits a moment")
			local start, last, fastest, seconds, rough = root(me).Position, root(me).Position, 0, 0, 0
			local hits = {}
			-- the pieces of the slide itself: how far above its floor is the person?
			local floors = {}
			for _, part in named(mat.parent.parent, "ChuteFloor") do
				if (at(part) - start).Magnitude < 260 then
					table.insert(floors, { cf = get(s, part, "CFrame"), half = get(s, part, "Size") / 2 })
				end
			end
			local lowest, highest, over = math.huge, -math.huge, 0
			while me.player.attrs.Pose and seconds < 60 do
				w:advance(0.05, 0.05)
				seconds += 0.05
				local p = root(me).Position
				fastest = math.max(fastest, (p - last).Magnitude / 0.05)
				rough = math.max(rough, (p - last).Magnitude)
				last = p
				local near
				for _, piece in floors do
					local q = piece.cf:PointToObjectSpace(p)
					if math.abs(q.X) < piece.half.X and math.abs(q.Z) < piece.half.Z and q.Y > -3 and q.Y < 6 then
						local up = q.Y - piece.half.Y
						near = if near then math.min(near, up) else up
					end
				end
				if near then
					lowest, highest, over = math.min(lowest, near), math.max(highest, near), over + 1
				end
				if math.floor(seconds * 20) % 4 == 0 then
					local clear, what = free(p + V3.new(0, 0.6, 0))
					if not clear and not what:find("Chute") and not what:find("Zip") then
						hits[what] = (hits[what] or 0) + 1
					end
				end
			end
			for what, n in hits do
				ok(n < 3, name .. ": goes through " .. what .. " (" .. n .. " times)")
			end
			local p = root(me).Position
			print(string.format("  %s: %.1f s, up to %.0f studs a second, from height %.0f to %.0f", name, seconds, fastest, start.Y, p.Y) .. (if over > 0 then string.format(", %.1f to %.1f above the slide (%d looks)", lowest, highest, over) else ""))
			if over > 0 then
				ok(lowest > 0.9 and highest < 3.4, string.format("%s: lies on the slide: %.2f to %.2f above it", name, lowest, highest))
			end
			ok(seconds < 40 and start.Y - p.Y > 5, name .. ": comes down")
			ok(fastest < 130, name .. ": not too fast")
			ok(not get(me, me.player.humanoid, "PlatformStand"), name .. ": can walk again")
			-- water or ground at the end
			local below, ground = floorBelow(p)
			local wet = ground and ground.Position.Y < -3 -- the floor of a pool: the water is above it
			ok(below and below < (if wet then 9.5 else 5), name .. ": something under the feet at the end: " .. tostring(below))
			ok(w:find(s, get(s, me.player, "Character"), function(n)
				return n.props.Name == "ZipHandle"
			end) == nil, name .. ": empty hands")
			w:advance(2, 0.1)
		end
		ok(#mats == 7, "seven slides: " .. #mats)
	end

	-- Bay Mall ------------------------------------------------------------------------------------------------------------------------------
	function stories.bowling()
		local me, you = w:join("Sam"), w:join("Lina")
		w:advance(3, 0.1)
		local racks = users(building("BayMall"), "bowl")
		ok(#racks == 6, "six lanes")
		local totals = {}
		for n, rack in racks do
			local group = rack.parent.parent
			local board = named(group, "BowlScreen")[1]
			local ball = named(group, "RollingBall")[1]
			local pins = named(group, "Pin")
			local homes = {}
			for i, pin in pins do
				homes[i] = get(s, pin, "CFrame")
			end
			ok(#pins == 10, "ten pins")
			go(me, rack)
			local m0 = #w.messages
			ok(press(me, rack), "bowling sign")
			w:advance(1, 0.1)
			local throws, most = 0, 0
			while throws < 12 do
				local card = till(8, function()
					return w:find(me, screen(me), function(q)
						return q.props.Name == "Bowling"
					end)
				end, 0.1)
				if not card then
					break
				end
				if n == 1 and throws == 1 then
					-- somebody else cannot take the lane
					go(you, rack)
					local m1 = #w.messages
					press(you, rack)
					w:advance(0.3, 0.1)
					ok(said(m1, you, "Somebody is playing") ~= nil, "one player on one lane")
				end
				-- the arrow swings; press near the middle
				w:advance(0.4, 1 / 30)
				local arrow = w:find(me, w.workspace, function(q)
					return q.props.Name == "AimArrow"
				end)
				ok(arrow ~= nil, "an arrow lies on the lane")
				local lane = named(group, "LaneFloor")[1]
				local wish = if n == 2 then 9 else 0.35
				for _ = 1, 160 do
					local x = get(s, lane, "CFrame"):PointToObjectSpace(get(me, arrow, "CFrame").Position).X
					if math.abs(x) < wish then
						break
					end
					w:advance(1 / 60, 1 / 60)
				end
				ok(pick(me, "Throw!"), "the throw button")
				throws += 1
				local text = board.attrs.Throws
				local seen = till(9, function()
					return board.attrs.Throws ~= text
				end, 0.1)
				ok(seen, "the board writes throw " .. throws)
				most = math.max(most, throws)
			end
			w:advance(2, 0.1)
			local list, sum = {}, 0
			for t in (board.attrs.Throws or ""):gmatch("%d+") do
				table.insert(list, tonumber(t))
				sum += tonumber(t)
			end
			ok(board.attrs.Player == "Sam", "the name is on the board")
			local score = said(m0, me, "Your score: ")
			ok(score ~= nil, "a score at the end")
			totals[#totals + 1] = (score or ""):match("%d+")
			local wrong = 0
			for i, pin in pins do
				if (get(s, pin, "CFrame").Position - homes[i].Position).Magnitude > 0.05 then
					wrong += 1
				end
			end
			ok(wrong == 0, "all pins stand again: " .. wrong)
			ok(get(s, ball, "Transparency") == 1, "the ball is put away")
			if n == 3 then
				break
			end
		end
		print("  scores: " .. table.concat(totals, ", "))
		-- somebody who walks away gives the lane back
		go(me, racks[5])
		press(me, racks[5])
		w:advance(1.5, 0.1)
		w:put(me, CF.new(at(racks[5]) + V3.new(-30, 0, 0)))
		w:advance(3, 0.1)
		go(you, racks[5])
		local m1 = #w.messages
		press(you, racks[5])
		w:advance(1.5, 0.1)
		ok(shows(m1, you, "bowl") ~= nil, "the lane is free again")
		-- and leaving the game does it too
		w:leaveGame(you)
		w:advance(3, 0.1)
		go(me, racks[5])
		m1 = #w.messages
		press(me, racks[5])
		w:advance(1.5, 0.1)
		ok(shows(m1, me, "bowl") ~= nil, "the lane is free after somebody left the game")
	end

	function stories.claw()
		local me, you = w:join("Sam"), w:join("Lina")
		w:advance(3, 0.1)
		local machines = users(building("BayMall"), "claw")
		ok(#machines == 3, "three machines")
		local won, tries = 0, 0
		for n, button in machines do
			local group = button.parent
			local claw, glass = named(group, "Claw")[1], named(group, "ClawGlass")[1]
			local home = get(s, claw, "CFrame")
			go(me, button)
			ok(press(me, button), "claw sign")
			w:advance(0.5, 0.1)
			ok(Ui(me).isOpen(), "the buttons are on the screen")
			local function where_()
				return get(s, glass, "CFrame"):PointToObjectSpace(get(s, claw, "CFrame").Position)
			end
			-- every button moves the claw to the right side, as you see it
			local before = where_()
			local camera = CF.lookAt(at(button) + get(s, glass, "CFrame").LookVector * 8, at(button))
			for _, step in { { "Left", -1, 0 }, { "Right", 1, 0 }, { "Away", 0, 1 }, { "To me", 0, -1 } } do
				local a = get(s, claw, "CFrame").Position
				ok(pick(me, step[1]), "button " .. step[1])
				w:advance(0.3, 0.1)
				local b = get(s, claw, "CFrame").Position
				local d = b - a
				ok(math.abs(d:Dot(camera.RightVector) - step[2] * 0.3) < 0.05 and math.abs(d:Dot(camera.LookVector) - step[3] * 0.3) < 0.05, "the claw goes " .. step[1] .. ": " .. tostring(d))
			end
			ok((where_() - before).Magnitude < 0.02, "and back again")
			-- drive to the closest toy and grab it
			for try = 1, 2 do
				local toy, close = nil, math.huge
				local now = where_()
				for _, t in named(group, "Toy") do
					local p = get(s, glass, "CFrame"):PointToObjectSpace(at(t))
					local d = math.max(math.abs(p.X - now.X), math.abs(p.Z - now.Z))
					if get(s, t, "Transparency") < 1 and d < close then
						toy, close = t, d
					end
				end
				local goal = get(s, glass, "CFrame"):PointToObjectSpace(at(toy))
				for _ = 1, 30 do
					local d = goal - where_()
					if math.abs(d.X) <= 0.16 and math.abs(d.Z) <= 0.16 then
						break
					elseif math.abs(d.X) > 0.16 then
						pick(me, if d.X > 0 then "Left" else "Right")
					else
						pick(me, if d.Z > 0 then "Away" else "To me")
					end
					w:advance(0.25, 0.1)
				end
				drop(me)
				tries += 1
				ok(pick(me, "GRAB"), "the grab button")
				w:advance(5.5, 0.1)
				local got = tool(me) or me.player.backpack.children[1]
				if ok(got ~= nil, "a claw right above a toy always gets it") then
					won += 1
				end
				ok(get(s, toy, "Transparency") == 1, "the toy is out of the box")
				w:advance(1, 0.1)
			end
			-- next to every toy: nothing
			for _ = 1, 14 do
				pick(me, "To me")
				pick(me, "Right")
				w:advance(0.2, 0.1)
			end
			drop(me)
			pick(me, "GRAB")
			w:advance(4, 0.1)
			local far = math.huge
			for _, t in named(group, "Toy") do
				if get(s, t, "Transparency") < 1 then
					far = math.min(far, ((at(t) - at(claw)) * V3.new(1, 0, 1)).Magnitude)
				end
			end
			if far > 0.5 then
				ok(tool(me) == nil and #me.player.backpack.children == 0, "nothing under the claw gives nothing: " .. far)
			end
			-- a friend cannot steer my claw
			if n == 1 then
				local token
				for i = #w.messages, 1, -1 do
					local m = w.messages[i]
					if m.name == "Show" and m.to == me and m.args[1] == "claw" then
						token = m.args[2].token
						break
					end
				end
				go(you, button)
				local a = at(claw)
				see(you, w:find(you, w.services.ReplicatedStorage, function(q)
					return q.props.Name == "Answer" and q.class == "RemoteEvent"
				end)):FireServer(token, 1)
				w:advance(0.4, 0.1)
				ok((at(claw) - a).Magnitude < 0.01, "a friend cannot steer my claw")
				w:put(you, CF.new(0, 3, -68))
			end
			w:put(me, CF.new(at(button) + get(s, glass, "CFrame").LookVector * 30))
			w:advance(1.5, 0.1)
			ok(not Ui(me).isOpen(), "the buttons go away when you walk away")
			ok(math.abs(at(claw).Y - home.Position.Y) < 0.05, "the claw is up again")
		end
		print("  toys won: " .. won .. " of " .. tries)
		-- the toys come back
		w:advance(16, 0.2)
		for _, button in machines do
			for _, t in named(button.parent, "Toy") do
				ok(get(s, t, "Transparency") == 0, "the box is full again")
			end
		end
	end

	function stories.mall()
		local me = w:join("Sam")
		w:advance(3, 0.1)
		-- escalators: each one pushes to the floor it leads to, and you can stand at both ends
		local up, down = 0, 0
		for _, belt in users(city, "escalator") do
			local v = get(s, belt, "AssemblyLinearVelocity")
			local size, cf = get(s, belt, "Size"), get(s, belt, "CFrame")
			local speed = belt.attrs.Speed
			ok(math.abs(v.Magnitude - 7) < 0.1 and v.Y * speed > 0 and math.abs(v.Unit.Y) > 0.4, "escalator pushes " .. (speed > 0 and "up" or "down") .. ": " .. tostring(v))
			if speed > 0 then
				up += 1
			else
				down += 1
			end
			-- ride it: from the start end to the other end, always on the belt
			local long = math.max(size.X, size.Z)
			local half = v.Unit * (long / 2 - 1.2)
			for u = -1, 1, 0.1 do
				local p = cf.Position + half * u + V3.new(0, 3.3 + size.Y / 2, 0)
				local clear, what = free(p)
				ok(clear or what:find("Escalator"), "nothing in the way on the escalator: " .. tostring(what))
				local far, hit = floorBelow(p)
				ok(far and far < 4.6, "the steps are under the feet: " .. tostring(far) .. " " .. tostring(hit and hit.Instance.Name))
			end
		end
		print("  escalators: " .. up .. " up, " .. down .. " down")
		-- ice skates
		local bar = users(building("BayMall"), "skate")[1]
		use(me, bar)
		ok(me.player.attrs.Skates == true, "skates on")
		local ice = all(building("BayMall"), function(n)
			return n.tags.DreamIce
		end)[1]
		local top = at(ice) + V3.new(0, get(s, ice, "Size").Y / 2 + 3, 0)
		w:put(me, CF.lookAt(top, top + V3.new(0, 0, -1)))
		w:advance(0.3, 1 / 30)
		me.steer = V3.new(0, 0, -1)
		w:advance(0.2, 1 / 30)
		local function pace()
			local v = get(me, me.player.humanoid, "MoveDirection")
			return v and v.Magnitude or 0
		end
		local slow = pace()
		w:advance(2.5, 1 / 30)
		local quick = pace()
		me.steer = V3.zero
		w:advance(0.4, 1 / 30)
		local glides = pace()
		w:advance(6, 1 / 30)
		local stands = pace()
		print(string.format("  skating: %.2f, then %.2f, let go %.2f, later %.2f, speed %d", slow, quick, glides, stands, get(me, me.player.humanoid, "WalkSpeed")))
		ok(slow < 0.5 and quick > 0.9 and glides > 0.6 and stands < 0.1, "starts slowly and glides on")
		ok(get(me, me.player.humanoid, "WalkSpeed") == 27, "faster on the ice")
		go(me, bar)
		w:advance(0.3, 1 / 30)
		ok(get(me, me.player.humanoid, "WalkSpeed") == 16, "normal speed on the floor: " .. get(me, me.player.humanoid, "WalkSpeed"))
		w:put(me, CF.new(0, 3, -68))
		w:advance(2, 0.1)
		ok(me.player.attrs.Skates == nil, "the skates stay at the rink")
		-- hair: colour it, and get the own hair back
		local character = get(s, me.player, "Character")
		local hat = W.make(w, "Accessory", character, { Name = "Hair", AccessoryType = E.AccessoryType.Hair })
		local handle = W.make(w, "MeshPart", hat, { Name = "Handle", Color = C3.fromRGB(10, 20, 30), TextureID = "rbxassetid://1" })
		for n, menu in users(building("BayMall"), "hair") do
			use(me, menu)
			local list = options(me)
			ok(#list == 10, "nine colours and the own hair: " .. #list)
			ok(pick(me, list[(n - 1) % 9 + 1]), "takes " .. list[(n - 1) % 9 + 1])
			w:advance(0.6, 0.1)
			ok(get(s, handle, "TextureID") == "" and get(s, handle, "Color") ~= C3.fromRGB(10, 20, 30), "the hair has a new colour")
			w:advance(1, 0.1)
		end
		use(me, users(building("BayMall"), "hair")[1])
		pick(me, "My own hair")
		w:advance(0.6, 0.1)
		ok(get(s, handle, "TextureID") == "rbxassetid://1" and get(s, handle, "Color") == C3.fromRGB(10, 20, 30), "the own hair is back")
		-- without hair: a new style, another one every time
		W.destroy(w, hat)
		local seen = {}
		for _ = 1, 4 do
			use(me, users(building("BayMall"), "hair")[2])
			pick(me, "Candy pink")
			w:advance(1.2, 0.1)
			for _, c in character.children do
				if c.props.Name:find("DreamHat_") then
					seen[c.props.Name] = true
				end
			end
		end
		local n = 0
		for _ in seen do
			n += 1
		end
		ok(n == 4, "four hair styles for people without hair: " .. n)
	end

	-- Airport and hotel ----------------------------------------------------------------------------------------------------------------
	function stories.airport()
		local me, you = w:join("Sam"), w:join("Lina")
		w:advance(3, 0.1)
		local port = building("DreamBayAirport")
		local desks = users(port, "checkin")
		ok(#desks == 4, "four desks")
		for i, desk in desks do
			local case = named(desk.parent, "Suitcase")[1]
			local parts = w:findAll(s, case, function(n)
				return W.isA(n, "BasePart")
			end)
			local homes = {}
			for k, p in parts do
				homes[k] = get(s, p, "CFrame")
			end
			go(me, desk)
			local m0 = #w.messages
			ok(press(me, desk), "check in at desk " .. i)
			w:advance(0.5, 0.1)
			ok(has(me, "Boarding pass") ~= nil, "a boarding pass")
			local news = said(m0, me, "plane")
			ok(news ~= nil, "tells when the plane leaves: " .. tostring(news))
			w:advance(0.2, 0.1)
			local a = at(parts[1], me)
			w:advance(2, 0.1)
			ok((at(parts[1], me) - a).Magnitude > 1, "the suitcase rides along the belt")
			go(you, desk)
			m0 = #w.messages
			press(you, desk)
			w:advance(0.4, 0.1)
			ok(said(m0, you, "One moment") ~= nil, "the next guest waits")
			w:advance(4, 0.1)
			local moved = 0
			for k, p in parts do
				if (get(s, p, "CFrame").Position - homes[k].Position).Magnitude > 0.01 or get(s, p, "Transparency") > 0 then
					moved += 1
				end
			end
			ok(moved == 0, "the desk is ready for the next one: " .. moved)
			drop(me)
			w:advance(1, 0.1)
		end
		-- the scanner: walk through both gates, both ways
		local beeps = 0
		for _, lamp in users(port, "scanner") do
			local floor = named(lamp.parent, "ScanFloor")[1]
			local cf = get(s, floor, "CFrame")
			for turn = 1, 8 do
				local side = if turn % 2 == 0 then 1 else -1
				local m0 = #w.messages
				for z = -6, 6, 0.8 do
					w:put(me, cf * CF.new(0, 3, z * side))
					w:advance(0.05, 0.05)
				end
				w:advance(0.4, 0.1)
				local good, beep = said(m0, me, "All good"), said(m0, me, "Beep!")
				ok(good or beep, "the gate says something")
				if beep then
					beeps += 1
				end
				w:advance(2, 0.1)
			end
			-- walking past it does nothing
			local m0 = #w.messages
			for z = -6, 6, 0.8 do
				w:put(me, cf * CF.new(6, 3, z))
				w:advance(0.05, 0.05)
			end
			w:advance(0.4, 0.1)
			ok(#toasts(m0, me) == 0, "next to the gate it is quiet")
		end
		print("  the gate beeped " .. beeps .. " of 16 times")
		-- the hotel: two guests, two rooms
		local hotel = building("SeaBreezeHotel")
		local bell = users(hotel, "hotel")[1]
		local names = {}
		for _, one in { { me, "Sam" }, { you, "Lina" } } do
			local who = one[1]
			go(who, bell)
			ok(press(who, bell), one[2] .. " rings the bell")
			w:advance(0.5, 0.1)
			local key = has(who, "Room key")
			ok(key ~= nil and type(key.attrs.Room) == "number", one[2] .. " has a key for room " .. tostring(key and key.attrs.Room))
			local door
			for _, sign in named(hotel, "RoomSign") do
				for _, l in w:findAll(s, sign, function(n)
					return n.class == "TextLabel"
				end) do
					if get(s, l, "Text"):find(one[2]) then
						door = sign
					end
				end
			end
			ok(door ~= nil and door.attrs.Room == key.attrs.Room, "the name is on the right door")
			names[one[2]] = door
			ok(pick(who, "Take me to my room"), "goes to the room")
			w:advance(1, 0.1)
			local p = root(who).Position
			ok((p - at(door)).Magnitude < 5, "stands in front of the door: " .. (p - at(door)).Magnitude)
			local below = floorBelow(p)
			ok(below and below > 2.4 and below < 4, "on the floor of the corridor: " .. tostring(below))
			local clear, what = free(p)
			ok(clear, "nothing in the way: " .. tostring(what))
			-- the door next to the sign opens
			local leaf, far = nil, math.huge
			for _, n in all(hotel, function(q)
				return q.attrs.Door ~= nil
			end) do
				local d = (at(n) - at(door)).Magnitude
				if d < far then
					leaf, far = n, d
				end
			end
			ok(far < 5, "a door next to the name: " .. far)
			ok(press(who, leaf), "opens the door")
			w:advance(1, 0.1)
		end
		ok(names.Sam ~= names.Lina, "two guests have two rooms")
		-- leaving
		go(me, bell)
		press(me, bell)
		w:advance(0.5, 0.1)
		ok(pick(me, "I am leaving. Thank you!"), "checks out")
		w:advance(0.5, 0.1)
		ok(has(me, "Room key") == nil, "gives the key back")
		local function names_(word)
			for _, sign in named(hotel, "RoomSign") do
				for _, l in w:findAll(s, sign, function(n)
					return n.class == "TextLabel"
				end) do
					if get(s, l, "Text"):find(word) then
						return true
					end
				end
			end
			return false
		end
		ok(not names_("Sam") and names_("Lina"), "only the other name is still on a door")
		w:leaveGame(you)
		w:advance(0.5, 0.1)
		ok(not names_("Lina"), "a guest who leaves the game gives the room back")
	end

	-- Happy Paws -------------------------------------------------------------------------------------------------------------------------------
	function stories.animals()
		local me, you = w:join("Sam"), w:join("Lina")
		w:advance(3, 0.1)
		local park = building("HappyPaws")
		-- which food box sells what
		local boxes = {}
		for _, box in users(park, "order") do
			for _, food in (box.attrs.Items or box.attrs.Dishes or ""):split("|") do
				boxes[food] = boxes[food] or box
			end
		end
		local kinds, n = {}, 0
		for _, body in users(park, "animal") do
			local name, kind, likes = body.attrs.Name, body.attrs.Kind, body.attrs.Likes
			local places = H.where[H.key(at(body))]
			go(me, body)
			local m0 = #w.messages
			local good, why = press(me, body)
			if not ok(good, name .. " the " .. tostring(kind) .. ": say hello: " .. tostring(why) .. " places " .. tostring(places and #places)) then
				continue
			end
			w:advance(0.5, 0.1)
			ok(#toasts(m0, me) > 0, name .. " answers")
			ok(body.attrs.Act ~= nil, name .. " does something")
			w:advance(1.5, 0.1)
			-- its favourite food can be bought in the park
			local box = boxes[likes]
			if ok(box ~= nil or likes == nil or kind == "Dolphin", name .. " likes " .. tostring(likes) .. " and you can get it here") and box then
				go(me, box)
				press(me, box)
				w:advance(0.5, 0.1)
				if not has(me, likes) then
					pick(me, likes)
				end
				w:advance(2, 0.1)
				ok(hold(me, likes) ~= nil, "a " .. likes .. " in the hand")
				go(me, body)
				m0 = #w.messages
				press(me, body)
				w:advance(0.5, 0.1)
				ok(said(m0, me, "loves it") ~= nil, name .. " loves " .. likes .. ": " .. tostring(toasts(m0, me)[1]))
				ok(has(me, likes) == nil, "the food is eaten")
			end
			drop(me)
			w:advance(1, 0.1)
			kinds[kind] = (kinds[kind] or 0) + 1
			n += 1
		end
		local list = {}
		for k, v in kinds do
			table.insert(list, v .. " " .. k)
		end
		table.sort(list)
		print("  animals: " .. n .. " (" .. table.concat(list, ", ") .. ")")
		-- pets
		local pens = users(park, "pet")
		ok(#pens == 8, "eight pets")
		-- the body itself is an invisible block, so look at the parts of the animal that you can see
		local function seen(body): { [any]: number }
			local list = {}
			for _, part in all(body.parent, function(q)
				return q.class == "Part" or q.class == "WedgePart" or q.class == "MeshPart"
			end) do
				if get(s, part, "Transparency") < 1 then
					list[part] = get(s, part, "Transparency")
				end
			end
			return list
		end
		local function gone(list): boolean
			for part in list do
				if get(s, part, "Transparency") < 1 then
					return false
				end
			end
			return next(list) ~= nil
		end
		local function same(list): boolean
			for part, before in list do
				if get(s, part, "Transparency") ~= before then
					return false
				end
			end
			return next(list) ~= nil
		end
		for _, body in pens do
			local name = body.attrs.Name
			local looks = seen(body)
			ok(next(looks) ~= nil, name .. " can be seen in the pen")
			go(me, body)
			ok(press(me, body), name .. ": sign")
			w:advance(0.4, 0.1)
			ok(pick(me, "Come with me!"), name .. " comes along")
			w:advance(1, 0.1)
			ok(me.player.attrs.Pet == name, name .. " is my pet")
			ok(gone(looks), name .. " is not in the pen any more")
			-- both devices draw it next to me, also after a long walk
			for _, who in { me, you } do
				w:put(you, CF.new(0, 3, -100))
			end
			w:put(me, CF.new(0, 3, -68))
			w:advance(1.5, 1 / 20)
			w:put(me, CF.new(12, 3, -68))
			w:advance(1.5, 1 / 20)
			for _, who in { me, you } do
				local copy
				for _, c in w.workspace.children do
					if c.home == who and c.props.Name == name then
						copy = w:find(who, c, function(q)
							return q.attrs.IsBody == true
						end)
					end
				end
				if ok(copy ~= nil, name .. ": is drawn on the device of " .. who.player.props.Name) then
					local far = (get(who, copy, "CFrame").Position - root(me).Position).Magnitude
					ok(far < 7, name .. ": walks next to its friend: " .. far)
				end
			end
			ok(pick(me, name .. ": go home"), "the button to send it home")
			w:advance(0.6, 0.1)
			ok(me.player.attrs.Pet == nil and same(looks), name .. " is back in the pen")
			w:advance(0.6, 0.1)
		end
		-- one pet for one friend
		local body = pens[1]
		local looks = seen(body)
		go(me, body)
		press(me, body)
		w:advance(0.4, 0.1)
		go(you, body)
		press(you, body)
		w:advance(0.4, 0.1)
		pick(me, "Come with me!")
		w:advance(0.4, 0.1)
		pick(you, "Come with me!")
		w:advance(0.4, 0.1)
		ok(me.player.attrs.Pet ~= nil and you.player.attrs.Pet == nil, "only one friend gets the pet")
		w:leaveGame(me)
		w:advance(0.6, 0.1)
		ok(same(looks) and not body.attrs.Out, "it goes home when its friend leaves the game")
	end

	-- Karts, football and the paint box ---------------------------------------------------------------------------------------------
	function stories.sport()
		local me, you = w:join("Sam"), w:join("Lina")
		w:advance(3, 0.1)
		local karts = all(building("BayKarts"), function(n)
			return n.tags.DreamCar
		end)
		ok(#karts == 8, "eight karts")
		local gates = {}
		for _, g in all(building("BayKarts"), function(n)
			return n.tags.DreamGate
		end) do
			gates[g.attrs.Gate] = g
		end
		ok(#gates == 4, "four gates")
		local board = named(building("BayKarts"), "LapScreen")[1]
		local function sitIn(who, chassis)
			w:put(who, get(s, chassis, "CFrame") * CF.new(get(s, chassis, "Size").X / 2 + 3, 1, 0))
			w:advance(0.4, 0.1)
			ok(press(who, chassis), "gets into the kart")
			w:advance(0.5, 0.1)
			return humanoid(who).seat
		end
		-- drives through a gate, straight across it
		local function through(chassis, gate, pace)
			local cf = get(s, gate, "CFrame")
			local y = at(chassis).Y - at(gate).Y
			for z = 12, -12, -pace do
				W.place(s, chassis, cf * CF.new(0, y, z))
				w:advance(0.1, 0.1)
			end
		end
		local function lap(who, chassis, order, pace)
			for _, k in order do
				through(chassis, gates[k], pace)
				w:advance(1.2, 0.1)
			end
		end
		sitIn(me, karts[1])
		lap(me, karts[1], { 1, 2, 3, 4 }, 3)
		ok(board.attrs.Name1 == nil, "no time before the lap is over")
		ok(karts[1].attrs.LapFrom ~= nil, "the clock runs")
		local m0 = #w.messages
		lap(me, karts[1], { 1 }, 3)
		ok(board.attrs.Name1 == "Sam" and type(board.attrs.Time1) == "number", "the lap is on the board: " .. tostring(board.attrs.Time1))
		ok(said(m0, me, "fastest lap") ~= nil, "tells the time")
		local first = board.attrs.Time1
		-- a shortcut does not count
		m0 = #w.messages
		lap(me, karts[1], { 3, 1, 4, 1 }, 3)
		ok(board.attrs.Time1 == first and said(m0, me, "seconds") == nil, "a shortcut gives no time")
		-- the friend is faster
		sitIn(you, karts[2])
		for _ = 1, 2 do
			for _, k in { 1, 2, 3, 4 } do
				through(karts[2], gates[k], 6)
				w:advance(0.9, 0.1)
			end
		end
		w:advance(0.5, 0.1)
		ok(board.attrs.Name1 == "Lina" and board.attrs.Name2 == "Sam" and board.attrs.Time1 < board.attrs.Time2, "the fastest one is on top: " .. tostring(board.attrs.Name1) .. " " .. tostring(board.attrs.Time1) .. ", " .. tostring(board.attrs.Name2) .. " " .. tostring(board.attrs.Time2))
		-- what the driver sees
		local shown = w:find(you, screen(you), function(n)
			return n.class == "TextLabel" and get(you, n, "Text"):find("Lap") ~= nil or n.class == "TextLabel" and get(you, n, "Text"):find("Best") ~= nil
		end)
		ok(shown ~= nil, "the lap time is on the screen of the driver")
		jump(you)
		w:advance(0.5, 0.1)
		ok(karts[2].attrs.LapFrom == nil, "the clock stops when you get out")
		jump(me)
		w:advance(3, 0.1)
		-- football: five goals win
		local stadium = building("DreamBayStadium")
		local match = named(stadium, "MatchScreen")[1]
		local goals = users(stadium, "goal")
		table.sort(goals, function(a, b)
			return at(a).X < at(b).X
		end)
		ok(#goals == 2, "two goals")
		local balls = users(stadium, "football")
		local ball = balls[1]
		go(me, ball)
		local clear = at(ball)
		ok(press(me, ball), "kicks the ball")
		w:advance(0.2, 0.05)
		ok(ball.attrs.Kicker == "Sam" and get(s, ball, "AssemblyLinearVelocity").Magnitude > 20, "the ball flies")
		for n = 1, 5 do
			W.place(s, ball, get(s, goals[2], "CFrame"))
			w:advance(0.4, 0.1)
			ok(match.attrs.Left == n and match.attrs.Right == 0, "goal " .. n .. " for the left team: " .. tostring(match.attrs.Left) .. ":" .. tostring(match.attrs.Right))
			ok(match.attrs.Scorer == "Sam", "the name of the scorer")
			w:advance(2, 0.1)
			ok((at(ball) - clear).Magnitude < 1, "the ball is back in the middle")
		end
		ok(match.attrs.Winner == "Left", "five goals win")
		w:advance(9, 0.1)
		ok(match.attrs.Left == 0 and match.attrs.Winner == nil, "a new match begins")
		W.place(s, ball, get(s, goals[1], "CFrame"))
		w:advance(0.4, 0.1)
		ok(match.attrs.Right == 1, "the other goal is for the other team")
		-- the paint box
		local drive = building("DreamDrive")
		local panel = users(drive, "paintcar")[1]
		go(me, panel)
		m0 = #w.messages
		press(me, panel)
		w:advance(0.4, 0.1)
		ok(said(m0, me, "Drive a car into the paint box") ~= nil, "without a car there is nothing to paint")
		w:advance(1, 0.1)
		local spot = named(panel.parent, "PaintSpot")[1]
		for _, chassis in all(drive, function(n)
			return n.tags.DreamCar
		end) do
			local home = get(s, chassis, "CFrame")
			local model = chassis.parent
			local body = w:find(s, model, function(n)
				return n.props.Name == "BodyLow"
			end)
			w:put(me, home * CF.new(get(s, chassis, "Size").X / 2 + 3, 1, 0))
			w:advance(0.4, 0.1)
			press(me, chassis)
			w:advance(0.4, 0.1)
			local p = at(spot)
			W.place(s, chassis, CF.new(p.X, at(chassis).Y, p.Z))
			jump(me)
			w:advance(1.5, 0.1)
			local parts, old = 0, get(s, body, "Color")
			go(me, panel)
			ok(press(me, panel), "the panel of the paint box")
			w:advance(0.4, 0.1)
			local list = options(me)
			ok(#list == 12, "twelve colours: " .. #list)
			ok(pick(me, "Candy pink"), "takes pink")
			w:advance(2, 0.1)
			local fresh = get(s, body, "Color")
			ok(fresh ~= old, "the car has a new colour")
			for _, n in w:findAll(s, model, function(q)
				return W.isA(q, "BasePart")
			end) do
				if get(s, n, "Color") == fresh then
					parts += 1
				end
				if n.props.Name:find("^Wheel_") then
					ok(get(s, n, "Color") ~= fresh, "the wheels keep their colour")
				end
			end
			ok(parts >= 2, "the whole body is painted: " .. parts .. " parts")
			w:advance(1, 0.1)
			-- drive it out again
			w:put(me, get(s, chassis, "CFrame") * CF.new(get(s, chassis, "Size").X / 2 + 3, 1, 0))
			w:advance(0.4, 0.1)
			press(me, chassis)
			w:advance(0.4, 0.1)
			W.place(s, chassis, home)
			jump(me)
			w:advance(1.5, 0.1)
		end
	end

	-- Sea ------------------------------------------------------------------------------------------------------------------------------------
	function stories.sea()
		local me, you = w:join("Sam"), w:join("Lina")
		w:advance(3, 0.1)
		-- fishing
		local rods = users(building("ThePier"), "fishing")
		ok(#rods == 4, "four fishing rods")
		local caught = {}
		for n = 1, 10 do
			local rod = rods[(n - 1) % 4 + 1]
			local float = named(rod.parent, "Float")[1]
			local home = at(float)
			go(me, rod)
			local m0 = #w.messages
			ok(press(me, rod), "throws the line out")
			w:advance(0.4, 0.1)
			if n == 1 then
				go(you, rod)
				press(you, rod)
				w:advance(0.4, 0.1)
				ok(said(m0, you, "Somebody is fishing") ~= nil, "one rod for one player")
			end
			local bite = till(9, function()
				return said(m0, me, "Pull now") ~= nil
			end, 0.1)
			ok(bite, "a fish bites")
			w:advance(0.4, 0.1)
			ok(at(float).Y < home.Y - 0.3, "the float goes under water")
			press(me, rod)
			w:advance(0.4, 0.1)
			local got = tool(me)
			ok(got ~= nil, "caught something")
			if got then
				caught[got.props.Name] = (caught[got.props.Name] or 0) + 1
			end
			drop(me)
			w:advance(3.2, 0.1)
			ok((at(float) - home).Magnitude < 0.05, "the float swims again")
		end
		local list = {}
		for k, v in caught do
			table.insert(list, v .. " " .. k)
		end
		print("  caught: " .. table.concat(list, ", "))
		go(me, rods[1])
		local m0 = #w.messages
		press(me, rods[1])
		w:advance(1, 0.1)
		press(me, rods[1])
		w:advance(0.4, 0.1)
		ok(said(m0, me, "Too early") ~= nil and tool(me) == nil, "too early gives no fish")
		w:advance(8, 0.1)
		m0 = #w.messages
		press(me, rods[1])
		w:advance(13, 0.1)
		ok(said(m0, me, "It got away") ~= nil and tool(me) == nil, "too late gives no fish")
		-- the treasure
		local chest = users(building("TreasureIsland"), "chest")[1]
		local lid = get(s, chest, "CFrame")
		go(me, chest)
		press(me, chest)
		w:advance(1.5, 0.1)
		ok(has(me, "Gold coin") ~= nil, "a gold coin")
		ok((get(s, chest, "CFrame").Position - lid.Position).Magnitude > 0.5, "the lid is open")
		drop(me)
		w:advance(3, 0.1)
		press(me, chest)
		w:advance(1.5, 0.1)
		ok(has(me, "Gold coin") == nil, "one coin for every pirate")
		w:advance(9, 0.1)
		ok((get(s, chest, "CFrame").Position - lid.Position).Magnitude < 0.05, "the lid is closed again")
		-- surfing
		local stand
		for _, n in users(building("DreamBay"), "take") do
			if n.attrs.Item == "Surfboard" then
				stand = n
			end
		end
		if ok(stand ~= nil, "a stand with surf boards at the beach") then
			go(me, stand)
			press(me, stand)
			w:advance(0.6, 0.1)
			local board = hold(me, "Surfboard")
			ok(board ~= nil, "a surf board")
			m0 = #w.messages
			activate(me, board)
			ok(me.player.attrs.Pose == nil and said(m0, me, "Swim into the sea") ~= nil, "on the sand it only tells you what to do")
			w:put(me, CF.lookAt(V3.new(1000, -4, -300), V3.new(1100, -4, -300)))
			me.player.humanoid.swims = true
			w:advance(1.2, 0.1)
			board = hold(me, "Surfboard")
			activate(me, board)
			ok(me.player.attrs.Pose == "surf", "stands on the board")
			local start = root(me).Position
			me.steer = V3.new(0, 0, -1)
			local quick, last = 0, start
			for _ = 1, 60 do
				w:advance(0.1, 1 / 30)
				local p = root(me).Position
				quick = math.max(quick, (p - last).Magnitude / 0.1)
				last = p
			end
			me.steer = V3.zero
			print(string.format("  surfing: %.0f studs in 6 s, up to %.0f studs a second, height %.1f", (last - start).Magnitude, quick, last.Y))
			ok((last - start).Magnitude > 60, "the board moves")
			ok(last.Y > -2 and last.Y < 0, "stands on top of the water: " .. last.Y)
			w:key(me, "Space", true)
			w:advance(0.3, 0.05)
			w:key(me, "Space", false)
			w:advance(0.6, 0.1)
			ok(me.player.attrs.Pose == nil, "jumps off")
			ok(w:find(s, get(s, me.player, "Character"), function(n)
				return n.props.Name == "SurfBoard"
			end) == nil, "the board is put away")
			-- towards the beach: the ride ends in shallow water
			w:put(me, CF.lookAt(V3.new(985, -4, -300), V3.new(900, -4, -300)))
			w:advance(1.2, 0.1)
			activate(me, hold(me, "Surfboard"))
			ok(me.player.attrs.Pose == "surf", "surfs again")
			me.steer = V3.new(0, 0, -1)
			local over = till(12, function()
				return me.player.attrs.Pose == nil
			end, 0.1)
			me.steer = V3.zero
			ok(over and root(me).Position.X > 930, "the ride ends at the beach: " .. tostring(root(me).Position))
			me.player.humanoid.swims = nil
		end
		-- telescopes
		local scopes = users(city, "telescope")
		for _, tube in scopes do
			go(me, tube)
			local camera = me.camera
			local before = get(me, camera, "FieldOfView")
			ok(press(me, tube), "telescope at " .. tostring(at(tube)))
			w:advance(1.5, 1 / 30)
			ok(get(me, camera, "FieldOfView") < 30, "it looks closer: " .. get(me, camera, "FieldOfView"))
			local p, look = get(me, camera, "CFrame").Position, get(me, camera, "CFrame").LookVector
			-- nothing right in front of the glass
			local hit = w:raycast(me, p, look * 14, { FilterDescendantsInstances = {} })
			ok(hit == nil or hit.Instance.Transparency > 0.3 or hit.Instance.LocalTransparencyModifier == 1, "a free view at " .. tostring(p) .. ": " .. tostring(hit and hit.Instance:GetFullName()))
			for _, words in { "Left", "Right", "Up", "Down", "Closer" } do
				ok(pick(me, words), "button " .. words)
			end
			w:advance(0.8, 1 / 30)
			ok(get(me, camera, "FieldOfView") < 20, "and even closer")
			ok(pick(me, "Stop"), "stops")
			w:advance(0.4, 1 / 30)
			ok(math.abs(get(me, camera, "FieldOfView") - before) < 0.01, "the normal view is back")
			ok(see(me, get(me, me.player, "Character")).Head.LocalTransparencyModifier == 0, "and so is your own body")
			w:advance(0.8, 0.1)
		end
		print("  telescopes: " .. #scopes)
	end

	-- The boards that show what is going on --------------------------------------------------------------------------------------------
	function stories.boards()
		local me = w:join("Sam")
		w:advance(3, 0.1)
		local function words(part)
			local list = {}
			for _, gui in w:findAll(me, me.player, function(n)
				return n.class == "SurfaceGui" and W.nodeOf[see(me, n).Adornee] == part
			end) do
				for _, l in w:findAll(me, gui, function(n)
					return n.class == "TextLabel"
				end) do
					local t = get(me, l, "Text")
					if t ~= "" then
						table.insert(list, t)
					end
				end
			end
			return list
		end
		local count = {}
		for _, part in all(city, function(n)
			return n.tags.DreamScreen
		end) do
			local kind = part.attrs.Kind
			if ({ trips = 1, flights = 1, radar = 1, bowl = 1, laps = 1, match = 1 })[kind] then
				local cf, size = get(s, part, "CFrame"), get(s, part, "Size")
				local face = part.attrs.Face
				local out = if face == "Right" then cf.RightVector elseif face == "Left" then -cf.RightVector elseif face == "Top" then cf.UpVector else cf.LookVector
				local far = if kind == "match" then 60 else 9
				w:put(me, CF.lookAt(cf.Position + out * far - V3.new(0, 1.5, 0), cf.Position))
				w:advance(1.2, 0.1)
				local list = words(part)
				count[kind] = (count[kind] or 0) + 1
				ok(#list >= 2, kind .. " board at " .. tostring(cf.Position) .. " shows words: " .. table.concat(list, " / "):sub(1, 90))
				-- nothing stands in front of the picture
				local blocked, cover = 0, ""
				for _, u in { -0.4, 0, 0.4 } do
					for _, v in { -0.4, 0, 0.4 } do
						local wide, high = if face == "Left" or face == "Right" then cf.LookVector * size.Z else cf.RightVector * size.X, cf.UpVector * size.Y
						local from = cf.Position + wide * u + high * v + out * 5
						local hit = w:raycast(s, from, -out * 5, { FilterDescendantsInstances = { see(s, get(s, me.player, "Character")) } })
						-- (the chairs in front of the radar screens belong there)
						if hit and hit.Instance ~= see(s, part) and hit.Instance.Transparency < 0.5 and not (kind == "radar" and hit.Instance.Name == "SeatBack") then
							blocked += 1
							cover = hit.Instance:GetFullName()
						end
					end
				end
				ok(blocked == 0, kind .. " board at " .. tostring(cf.Position) .. " can be seen: " .. blocked .. " of 9 spots are covered by " .. cover)
				if kind == "trips" then
					local due = nil
					for _, t in list do
						due = due or t:match("^%d+:%d%d$") or t:match("HERE NOW")
					end
					ok(due ~= nil, "the time until the next one: " .. table.concat(list, " / "))
				end
			end
		end
		local text = {}
		for k, n in count do
			table.insert(text, n .. " " .. k)
		end
		table.sort(text)
		print("  boards: " .. table.concat(text, ", "))
	end

	-- Somebody who sends false messages about the new things ---------------------------------------------------------------------------
	function stories.cheat2()
		local me, you = w:join("Sam"), w:join("Lina")
		w:advance(3, 0.1)
		local function remote(realm, name)
			return see(realm, w:find(realm, w.services.ReplicatedStorage, function(q)
				return q.props.Name == name and q.class == "RemoteEvent"
			end))
		end
		local function tokenOf(who)
			for i = #w.messages, 1, -1 do
				local m = w.messages[i]
				if m.name == "Show" and m.to == who and type(m.args[2]) == "table" and m.args[2].token then
					return m.args[2].token
				end
			end
			return nil
		end
		-- words for things you do not have
		for _, word in { "pet home", "surf end", "pet", "surf", "PET HOME", "" } do
			for _ = 1, 10 do
				remote(me, "Ask"):FireServer(word)
			end
		end
		w:advance(0.5, 0.1)
		ok(#w.errors == 0, "sending home a pet that is not there breaks nothing")
		-- a friend cannot throw my bowling ball, and there are no numbers outside the lane
		local nan, inf = 0 / 0, math.huge
		local rack = users(building("BayMall"), "bowl")[1]
		local board = named(rack.parent.parent, "BowlScreen")[1]
		go(me, rack)
		press(me, rack)
		till(8, function()
			return w:find(me, screen(me), function(q)
				return q.props.Name == "Bowling"
			end)
		end, 0.1)
		local token = tokenOf(me)
		ok(token ~= nil, "a turn at the bowling lane")
		local before = board.attrs.Throws
		go(you, rack)
		remote(you, "Answer"):FireServer(token, 21)
		w:advance(3, 0.1)
		ok(board.attrs.Throws == before, "a friend cannot throw my ball")
		for _, bad in { 0, -1, 42, 1.5, nan, inf, "21", {} } do
			remote(me, "Answer"):FireServer(token, bad)
		end
		w:advance(3, 0.1)
		ok(board.attrs.Throws == before, "a throw that does not exist is not thrown")
		w:put(me, CF.new(0, 500, 5000))
		remote(me, "Answer"):FireServer(token, 21)
		w:advance(3, 0.1)
		ok(board.attrs.Throws == before, "nobody throws from far away")
		-- the claw machine listens only to its player
		local button = users(building("BayMall"), "claw")[1]
		w:advance(20, 0.2)
		go(me, button)
		press(me, button)
		w:advance(0.6, 0.1)
		token = tokenOf(me)
		go(you, button)
		local things = #you.player.backpack.children + (tool(you) and 1 or 0)
		for _ = 1, 30 do
			remote(you, "Answer"):FireServer(token, 5)
		end
		w:advance(8, 0.1)
		ok(#you.player.backpack.children + (tool(you) and 1 or 0) == things, "the claw gives nothing to somebody who only listens")
		for _ = 1, 200 do
			remote(me, "Answer"):FireServer(token, 5)
		end
		w:advance(12, 0.1)
		ok(#me.player.backpack.children + (tool(me) and 1 or 0) <= 1, "two hundred times grab is one grab")
		-- every kind of thing in both cities: pressing its sign from far away does nothing
		w:put(me, CF.new(0, 500, 5000))
		w:put(you, CF.new(40, 500, 5000))
		w:advance(3, 0.1)
		local kinds, count = {}, 0
		local mine = #me.player.backpack.children + (tool(me) and 1 or 0)
		for _, node in all(city, function(q)
			return q.attrs.Use ~= nil or q.tags.DreamCar or q.attrs.Door ~= nil
		end) do
			local kind = node.attrs.Use or (node.tags.DreamCar and "car") or "door"
			local sign = signOf(node) or signOf(node, "F")
			if sign and (kinds[kind] or 0) < 2 then
				kinds[kind] = (kinds[kind] or 0) + 1
				count += 1
				local m0 = #w.messages
				W.fire(s, sign, "Triggered", see(s, me.player))
				w:advance(0.4, 0.1)
				local told = 0
				for i = m0 + 1, #w.messages do
					told += if w.messages[i].to == me then 1 else 0
				end
				ok(told == 0, kind .. ": a sign that is far away answers " .. told .. " times")
				ok(humanoid(me).seat == nil and me.player.attrs.Pose == nil and not me.player.attrs.Resting and me.player.attrs.Pet == nil, kind .. ": nothing happens to a player who is far away")
			end
		end
		ok(#me.player.backpack.children + (tool(me) and 1 or 0) == mine, "and nothing is given")
		local n = 0
		for _ in kinds do
			n += 1
		end
		print("  signs pressed from far away: " .. count .. " of " .. n .. " kinds")
	end

	-- one ride in small steps: where do jumps happen?
	function stories.look()
		for _, plan in { { "CamelRide", 90 }, { "TourBoat", 220 }, { "DreamPlane", 170 }, { "SkyTour", 170 } } do
			local name, ride = plan[1], plan[2]
			local only = require("@lune/process").env.RIDE
			if only and only ~= name then
				continue
			end
			local me = w:join("Sam")
			w:advance(4, 0.1)
			local sign = ticketSigns()[name][1]
			go(me, sign)
			press(me, sign)
			local seat = till(400, function()
				return humanoid(me).seat
			end, 0.2)
			print(name, "seated at", w.time, "server seat", at(seat), "drawn", at(seat, me), "me", root(me).Position)
			local last, speed = at(seat, me), nil
			local dt = 1 / 30
			for i = 1, ride / dt do
				w:advance(dt, dt)
				local p = at(seat, me)
				local v = (p - last) / dt
				if speed and (v - speed).Magnitude / dt > 150 then
					print(string.format("  t=%.2f jump: from %s to %s, speed %.0f -> %.0f", i * dt, tostring(last), tostring(p), speed.Magnitude, v.Magnitude))
				end
				speed, last = v, p
				local clear, what = free(p + V3.new(0, 1.7, 0))
				if not clear and not what:find("TripCar") then
					print("  t=", i * dt, "hits", what, tostring(p))
				end
			end
		end
	end
end
