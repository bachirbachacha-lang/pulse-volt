--!nocheck
-- lune run test/play [deferred] <story> ... : longer stories with one or two players. See the list at the bottom.
local fs, serde, process, rb = require("@lune/fs"), require("@lune/serde"), require("@lune/process"), require("@lune/roblox")
local W = require("./roblox")
local get, see, put = W.get, W.see, W.setProp
local V3, CF = rb.Vector3, rb.CFrame
local names = table.clone(process.args)
local deferred = names[1] == "deferred"
if deferred then
	table.remove(names, 1)
end
-- PLACE=out/cut/park.rbxl : only a piece of the game, with the land around its towns
local place, around = process.env.PLACE, nil
if place then
	around = serde.decode("json", fs.readFile("out/cuts_area.json"))[place:match("([%w_]+)%.rbxl$")]
end
if not place and names[1] and names[1]:sub(1, 6) == "travel" then
	-- the whole game: the land near the cities and around every other town, like it is when a player arrives
	around = {}
	for _, list in serde.decode("json", fs.readFile("out/cuts_area.json")) do
		table.move(list, 1, #list, #around + 1, around)
	end
end
local w = W.new(place or "../DreamBuilders_TEST_City.rbxl", { deferred = deferred, reach = if names[1] == "bigland" then 9999 elseif place and around then 0 else nil, around = around })
local spots = serde.decode("json", fs.readFile("out/spots.json"))
for _, s in w.services.ServerScriptService.children do
	w:run(w.server, s)
end
w:advance(0.5)
local s = w.server
local city
for _, f in w.workspace.children do
	if f.props.Name == "DreamCity" then
		city = f
	end
end
local passed, failed = 0, 0
local function ok(yes, what)
	if yes then
		passed += 1
	else
		failed += 1
		if failed < 80 then
			print("  FAIL " .. what)
		end
	end
	return yes
end
local function key(v)
	return math.floor(v.X * 4 + 0.5) .. "," .. math.floor(v.Y * 4 + 0.5) .. "," .. math.floor(v.Z * 4 + 0.5)
end
local where = {}
for _, L in spots do
	for _, o in L do
		where[key(V3.new(o.c[1], o.c[2], o.c[3]))] = o.spots
	end
end
local function at(node, realm)
	return get(realm or s, node, "CFrame").Position
end
local function building(id)
	for _, b in city.children do
		if b.props.Name == id then
			return b
		end
	end
	error("no building " .. id)
end
local function all(from, f)
	return w:findAll(s, from, f)
end
local function users(from, use)
	return all(from, function(n)
		return n.attrs.Use == use
	end)
end
local function named(from, name)
	return all(from, function(n)
		return n.props.Name == name
	end)
end
-- the sign on a thing. which: "E" or "F"
local function signOf(node, which)
	for _, n in w:findAll(s, node, function(q)
		return q.class == "ProximityPrompt" and get(s, q, "KeyboardKeyCode").Name == (which or "E")
	end) do
		return n
	end
	return nil
end
local function go(me, node, nth)
	local places = where[key(at(node))]
	local place = places and places[math.min(nth or 1, #places)]
	local p = at(node)
	local from = place and V3.new(place[1], place[2], place[3]) or p + V3.new(0, 1, 2.5)
	if places and not nth then
		-- the closest place on the same floor from where the sign can be seen
		local sign = signOf(node, "E") or signOf(node, "F")
		local hangs = sign and sign.parent or node
		local goal = W.placeOf(s, hangs)
		local Prompts = w:module(me, "Prompts")
		local best = math.huge
		for _, q in places do
			local v = V3.new(q[1], q[2], q[3])
			local far = (v - goal).Magnitude
			if v.Y - 3 <= goal.Y + 0.5 and far < best and (Prompts.clear(v + V3.new(0, 1.6, 0), see(me, hangs), nil) or Prompts.clear(v, see(me, hangs), nil)) then
				from, best = v, far
			end
		end
	end
	local flat = V3.new(p.X, from.Y, p.Z)
	w:put(me, if (flat - from).Magnitude > 0.1 then CF.lookAt(from, flat) else CF.new(from))
	w:advance(0.45, 0.15)
end
local function press(me, node, which)
	local sign = signOf(node, which)
	if not sign then
		return false, "no sign"
	end
	return w:press(me, sign)
end
local function use(me, node, which, wait)
	go(me, node)
	local good, why = press(me, node, which)
	ok(good, "press " .. (node.attrs.Use or node.props.Name) .. " " .. W.fullName(node) .. ": " .. tostring(why))
	w:advance(wait or 0.6, 0.1)
	return good
end
local function clicker(button)
	for _, c in button.children do
		if c.class == "ClickDetector" then
			return c
		end
	end
	error("no click detector")
end
local function Ui(me)
	return w:module(me, "Ui")
end
local function screen(me)
	return W.nodeOf[Ui(me).screen]
end
-- presses the button with these words
local function pick(me, words, inList)
	local last = nil
	for _, b in w:findAll(me, screen(me), function(n)
		return n.class == "TextButton" and (not inList or n.parent.class == "ScrollingFrame")
	end) do
		for _, l in b.children do
			if l.class == "TextLabel" and get(me, l, "Text") == words then
				local good, why = w:tap(me, b)
				if good then
					w:advance(0.3, 0.1)
					return true
				end
				last = why -- a hidden button with the same words: look for the next one
			end
		end
	end
	return false, last or "no button " .. words
end
local function options(me)
	local list = {}
	for _, b in w:findAll(me, screen(me), function(n)
		return n.class == "TextButton" and n.parent.class == "ScrollingFrame"
	end) do
		for _, l in b.children do
			if l.class == "TextLabel" then
				table.insert(list, get(me, l, "Text"))
			end
		end
	end
	return list
end
local function toasts(from, me)
	local list = {}
	for i = from + 1, #w.messages do
		local m = w.messages[i]
		if m.name == "Toast" and m.to == me then
			table.insert(list, m.args[1])
		end
	end
	return list
end
local function shows(from, me, what)
	for i = from + 1, #w.messages do
		local m = w.messages[i]
		if m.name == "Show" and m.to == me and m.args[1] == what then
			return m.args[2]
		end
	end
	return nil
end
local function tool(me)
	for _, c in get(s, me.player, "Character").children do
		if c.class == "Tool" then
			return c
		end
	end
	return nil
end
local function activate(me, t)
	W.fire(s, t, "Activated")
	w:flush()
	w:advance(0.9, 0.1)
end
local function root(me)
	return get(s, me.player.root, "CFrame")
end
local function humanoid(me)
	return me.player.humanoid
end
local function jump(me)
	w:key(me, "Space", true)
	w:advance(0.1, 0.05)
	w:key(me, "Space", false)
	if humanoid(me).seat then
		w:leave(humanoid(me))
	end
	w:advance(0.6, 0.1)
end
-- is there something solid where the body of a player would be?
local function free(p, skip, wide)
	local bodies = {}
	for _, c in w.clients do
		bodies[get(s, c.player, "Character")] = true
	end
	for _, n in w:inRadius(s, p, wide or 1.1) do
		if n ~= skip and get(s, n, "CanCollide") and get(s, n, "Transparency") < 1 and not n.attrs.Person and n.parent and not n.parent.attrs.Person and not n.parent.humanoidOf and not bodies[n.parent] then
			return false, W.fullName(n)
		end
	end
	return true
end
local function floorBelow(p)
	local bodies = {}
	for _, c in w.clients do
		table.insert(bodies, see(s, get(s, c.player, "Character")))
	end
	local r = w:raycast(s, p, V3.new(0, -8, 0), { FilterDescendantsInstances = bodies })
	return r and r.Position and (p - r.Position).Magnitude or nil, r
end
local stories = {}

-- Beds, baths, clothes and food ---------------------------------------------------------------------------------------------------------------------
function stories.home()
	local me, you = w:join("Sam"), w:join("Lina")
	w:advance(4, 0.1)
	-- a big bed has two sides
	local bed = users(building("PalmVilla"), "bed")[1]
	go(me, bed)
	local before = root(me).Position
	ok(press(me, bed), "bed sign")
	w:advance(1, 0.1)
	ok(me.player.attrs.Resting == true, "asleep")
	ok(get(s, me.player.root, "Anchored"), "lies still")
	ok(math.abs(root(me).UpVector.Y) < 0.2, "lies on the back: " .. tostring(root(me).UpVector))
	ok(root(me).Position.Y > at(bed).Y and root(me).Position.Y < at(bed).Y + 2.6, "on top of the mattress: " .. tostring(root(me).Position - at(bed)))
	go(you, bed)
	press(you, bed)
	w:advance(1, 0.1)
	if you.player.attrs.Resting then
		ok((root(you).Position - root(me).Position).Magnitude > 2, "two people do not lie in each other")
	end
	w:advance(3, 0.1)
	ok(pick(me, "Get up"), "button to get up")
	w:advance(1, 0.1)
	ok(not me.player.attrs.Resting and not get(s, me.player.root, "Anchored"), "got up")
	ok((root(me).Position - before).Magnitude < 4, "stands next to the bed: " .. tostring(root(me).Position - before))
	ok(root(me).UpVector.Y > 0.9, "stands upright")
	w:key(you, "Space", true)
	w:advance(1, 0.1)
	w:key(you, "Space", false)
	ok(not you.player.attrs.Resting, "the space bar also gets you up")
	-- a bath: fill it, get in, get out, empty it
	for _, id in { "PalmVilla", "DreamTower", "CourtyardHouse" } do
		local tap = users(building(id), "bath")[1]
		local seat
		for _, c in tap.parent.children do
			if c.props.Name == "BathSeat" and (not seat or (at(c) - at(tap)).Magnitude < (at(seat) - at(tap)).Magnitude) then
				seat = c
			end
		end
		use(me, tap, "E", 0.5)
		ok(not press(me, seat), id .. ": nobody can get into an empty bath")
		w:advance(9, 0.1)
		go(me, seat)
		ok(press(me, seat), id .. ": get into the bath")
		w:advance(0.8, 0.1)
		ok(humanoid(me).seat == seat, id .. ": sits in the bath")
		jump(me)
		ok(humanoid(me).seat == nil, id .. ": out of the bath")
		use(me, tap, "E", 9)
		ok(not get(s, signOf(seat), "Enabled"), id .. ": the bath is empty again")
	end
	-- every outfit on both players
	local wardrobe = users(building("PalmVilla"), "wardrobe")[1]
	use(me, wardrobe)
	local list = options(me)
	ok(#list >= 6, "outfits: " .. #list)
	for _, name in list do
		use(me, wardrobe)
		ok(pick(me, name), "wear " .. name)
		w:advance(0.6, 0.1)
		ok(get(s, me.player, "Character").attrs.Outfit == name or name == "My own clothes", "wears " .. name .. ": " .. tostring(get(s, me.player, "Character").attrs.Outfit))
	end
	-- everything you can order anywhere, and then use it three times
	local seen, given = {}, 0
	for _, kind in { "order", "fridge", "cook", "take" } do
		for _, node in users(city, kind) do
			local offers = if kind == "take" then { node.attrs.Item } elseif kind == "fridge" then { "Apple", "Milk", "Orange juice", "Yogurt", "Cheese", "Watermelon", "Chocolate", "Water" } elseif kind == "cook" and not node.attrs.Dishes then { "Pasta", "Pancakes", "Soup", "Omelette", "Grilled corn" } else (node.attrs.Items or node.attrs.Dishes or ""):split("|")
			local fresh = {}
			for _, o in offers do
				if not seen[o] then
					seen[o] = true
					table.insert(fresh, o)
				end
			end
			for _, o in fresh do
				go(me, node)
				ok(press(me, node), "press " .. kind .. " " .. W.fullName(node))
				w:advance(0.4, 0.1)
				if Ui(me).isOpen() then
					ok(pick(me, o), kind .. " offers " .. o .. " at " .. W.fullName(node))
				end
				w:advance(if kind == "cook" then 5.2 else 2.2, 0.1)
				local t = tool(me)
				if ok(t and t.props.Name == o, o .. " is in the hand, from " .. W.fullName(node) .. ", got " .. tostring(t and t.props.Name)) then
					given += 1
					for _ = 1, 3 do
						if t.parent and not t.dead then
							activate(me, t)
						end
					end
					if Ui(me).isOpen() then
						Ui(me).close()
					end
				end
				for _, c in table.clone(get(s, me.player, "Character").children) do
					if c.class == "Tool" then
						W.destroy(w, c)
					end
				end
				for _, c in table.clone(me.player.backpack.children) do
					W.destroy(w, c)
				end
				w:advance(1.1, 0.2)
			end
		end
	end
	print("  different things to eat, drink, hold and wear: " .. given)
end

-- Lifts ---------------------------------------------------------------------------------------------------------------------------------------------------
function stories.lifts()
	local me, you = w:join("Sam"), w:join("Lina")
	w:advance(1, 0.1)
	local cabins = {}
	for _, part in all(city, function(n)
		return n.attrs.Lift ~= nil
	end) do
		local a = part.attrs
		local id = a.Bank .. "/" .. a.Shaft .. "/" .. a.Level
		cabins[id] = cabins[id] or { id = id, bank = a.Bank, shaft = a.Shaft, level = a.Level, doors = {}, buttons = {}, calls = {} }
		local c = cabins[id]
		if a.Lift == "door" then
			table.insert(c.doors, part)
		elseif a.Lift == "zone" then
			c.zone = part
		elseif a.Lift == "call" then
			table.insert(c.calls, part)
		elseif a.Lift == "button" then
			c.buttons[a.GoTo] = part
		end
	end
	local list = {}
	for _, c in cabins do
		table.insert(list, c)
		ok(c.zone and #c.doors >= 1 and #c.calls >= 1, "a complete lift " .. c.id)
	end
	table.sort(list, function(a, b)
		return a.id < b.id
	end)
	local rides = 0
	local function opened(c)
		for _, d in c.doors do
			if get(s, d, "CanCollide") then
				return false
			end
		end
		return true
	end
	local function ride(c, to, two)
		local button, goal = c.buttons[to], cabins[c.bank .. "/" .. c.shaft .. "/" .. to]
		if not ok(button and goal, "a button from " .. c.id .. " to " .. to) then
			return
		end
		local zone = get(s, c.zone, "CFrame")
		w:put(me, zone * CF.new(0.8, 3 - get(s, c.zone, "Size").Y / 2, 0.5))
		if two then
			w:put(you, zone * CF.new(-1, 3 - get(s, c.zone, "Size").Y / 2, 0.5))
		end
		w:advance(0.2, 0.1)
		w:click(me, clicker(button))
		w:advance(5.4, 0.1)
		local p = get(s, goal.zone, "CFrame"):PointToObjectSpace(root(me).Position)
		local half = get(s, goal.zone, "Size") / 2
		rides += 1
		ok(math.abs(p.X) < half.X and math.abs(p.Z) < half.Z and math.abs(p.Y) < half.Y + 1, c.id .. " -> " .. to .. " arrives, but is at " .. tostring(p))
		if two then
			local q = get(s, goal.zone, "CFrame"):PointToObjectSpace(root(you).Position)
			ok(math.abs(q.X) < half.X and math.abs(q.Z) < half.Z, "both arrive " .. c.id .. " -> " .. to)
		end
		ok(opened(goal), "the doors open at " .. goal.id)
		local far = floorBelow(root(me).Position)
		ok(far and far > 2 and far < 4, "stands on the floor of the cabin at " .. goal.id .. ": " .. tostring(far))
	end
	for i, c in list do
		-- call it from outside
		go(me, c.calls[1])
		ok(press(me, c.calls[1]), "call the lift at " .. c.id)
		w:advance(1.3, 0.1)
		ok(opened(c), "the doors open after the call at " .. c.id)
		local floors = {}
		for to in c.buttons do
			table.insert(floors, to)
		end
		table.sort(floors)
		local k = table.find(floors, c.level) or 1
		ride(c, floors[k % #floors + 1], i % 5 == 0)
		ride(c, floors[(k + 3) % #floors + 1], false)
	end
	w:advance(10, 0.2)
	for _, c in list do
		ok(not opened(c), "the doors close again at " .. c.id)
	end
	print("  lift trips: " .. rides .. " in " .. #list .. " cabins")
end

-- The map ----------------------------------------------------------------------------------------------------------------------------------------------------
local OPEN_AIR = { ["Sunset Park"] = 1, ["Sunny Fair"] = 1, ["Old Town Square"] = 1, ["Desert Camp"] = 1 }
for _, name in { "Dream Bay Beach", "Boat Harbour", "Lighthouse", "Treasure Island", "Bay Karts", "Splash Bay", "Happy Paws", "Bay Square", "The Pier", "Dream Bay Stadium" } do
	OPEN_AIR[name] = 1
end
function stories.travel()
	local me = w:join("Sam")
	w:advance(5, 0.1)
	local Places
	for _, m in w.services.ReplicatedStorage.children[1].children do
		if m.props.Name == "Places" then
			Places = m
		end
	end
	local list = w:module(me, "Ui") and require("../src/shared/Places")
	for i, place in list.list do
		ok(pick(me, "Map"), "the map button")
		w:advance(0.4, 0.1)
		ok(Ui(me).isOpen(), "the map opens")
		ok(pick(me, list.cities[place.city].name), "the page of " .. list.cities[place.city].name)
		ok(pick(me, place.name), "a button for " .. place.name)
		w:advance(0.6, 0.1)
		local p = root(me).Position
		ok(math.abs(p.X - place.doorX) < 0.1 and math.abs(p.Z - place.doorZ) < 0.1, "travel to " .. place.name .. ", is at " .. tostring(p))
		local far, hit = floorBelow(p)
		ok(far and far > 2.4 and far < 4.2, "ground under the feet at " .. place.name .. ": " .. tostring(far))
		local clear, what = free(p)
		ok(clear, "nothing in the way at " .. place.name .. ": " .. tostring(what))
		-- is there a door or something to use nearby?
		local close = math.huge
		for _, n in all(city, function(q)
			return q.attrs.Door ~= nil
		end) do
			close = math.min(close, (at(n) - p).Magnitude)
		end
		if not OPEN_AIR[place.name] then
			-- Rose Hall has a front garden, so its door is 30 studs from the gate (two seconds of walking)
			ok(close < 35, "a door close to the arrival at " .. place.name .. ": " .. math.floor(close))
		end
		w:advance(3, 0.2)
	end
	-- too quickly: the second trip must wait
	pick(me, "Map")
	pick(me, "Dream Tower")
	w:advance(0.6, 0.1)
	local here = root(me).Position
	pick(me, "Map")
	pick(me, "Sunrise School")
	w:advance(0.6, 0.1)
	ok((root(me).Position - here).Magnitude < 1, "a pause between two trips")
	print("  trips: " .. #list.list)
end

-- School, party, people ------------------------------------------------------------------------------------------------------------------------------------
function stories.school()
	local me = w:join("Sam")
	w:advance(4, 0.1)
	local QUESTIONS = {}
	local right, asked = 0, 0
	-- learn the right answers from the source, then answer 40 questions
	for q, a in fs.readFile("src/server/School.luau"):gmatch('{ ("[^\n]-[^\\]"), ("[^"]-"), "') do
		QUESTIONS[(q:sub(2, -2):gsub('\\"', '"'))] = a:sub(2, -2)
	end
	for _, board in users(city, "quiz") do
		for round = 1, 5 do
			go(me, board)
			local m0 = #w.messages
			ok(press(me, board), "quiz sign at " .. W.fullName(board))
			w:advance(0.4, 0.1)
			local data = shows(m0, me, "quiz")
			if ok(data ~= nil, "a question comes up at " .. W.fullName(board)) then
				local answer = QUESTIONS[data.question]
				ok(answer ~= nil and table.find(data.options, answer), "the right answer is one of the four: " .. data.question)
				ok(data.right == nil and data.answer == nil, "the device does not know the answer")
				local stars = me.player.attrs.Stars or 0
				asked += 1
				if round == 5 then
					local wrong = data.options[1] == answer and data.options[2] or data.options[1]
					ok(pick(me, wrong), "press a wrong answer")
					w:advance(0.4, 0.1)
					ok((me.player.attrs.Stars or 0) == stars, "no star for a wrong answer")
				else
					ok(pick(me, answer), "press the right answer " .. tostring(answer))
					w:advance(0.4, 0.1)
					if ok((me.player.attrs.Stars or 0) == stars + 1, "a star for the right answer to " .. data.question) then
						right += 1
					end
				end
			end
		end
	end
	print("  questions: " .. asked .. ", right: " .. right)
	-- basketball: throw from the free throw line until it goes in
	local hoops = all(city, function(n)
		return n.tags.DreamHoop
	end)
	local swish, throws = 0, 0
	for _, hoop in hoops do
		local cf = get(s, hoop, "CFrame")
		for k = 1, 5 do
			local ball
			for _, t in users(city, "take") do
				if t.attrs.Item == "Basketball" then
					ball = t
				end
			end
			if not tool(me) then
				use(me, ball, "E", 1.2)
			end
			-- stand on the side of the hoop where the court is
			local best, far = nil, 0
			for a = 0, 15 do
				local dir = V3.new(math.sin(a * math.pi / 8), 0, math.cos(a * math.pi / 8))
				local p = V3.new(cf.Position.X, cf.Position.Y - 7, cf.Position.Z) + dir * 14
				local r = w:raycast(s, cf.Position + V3.new(0, -2, 0), dir * 16, nil)
				local d = r and (r.Position - cf.Position).Magnitude or 16
				if d > far then
					best, far = p, d
				end
			end
			w:put(me, CF.lookAt(best, V3.new(cf.Position.X, best.Y, cf.Position.Z)))
			w:advance(1.4, 0.05)
			local t = tool(me)
			if ok(t and t.props.Name == "Basketball", "a ball in the hand") then
				local m0 = #w.messages
				throws += 1
				W.fire(s, t, "Activated")
				w:flush()
				w:advance(3, 1 / 60)
				for _, words in toasts(m0, me) do
					if words:find("Swish") then
						swish += 1
					end
				end
			end
		end
	end
	ok(swish > throws * 0.4, "basketball goes in")
	print("  basketball: " .. swish .. " of " .. throws .. " throws went in, " .. #hoops .. " hoops")
end

function stories.party()
	local me = w:join("Sam")
	local hall = building("RoseHall")
	go(me, users(hall, "style")[1])
	w:advance(5, 0.1)
	for _, name in { "Birthday Party", "Graduation Party", "Wedding Party", "Garden Party" } do
		local board = users(hall, "style")[1]
		use(me, board)
		ok(pick(me, name), "choose " .. name)
		w:advance(4, 0.1)
		local guests = {}
		for _, m in w.workspace.children do
			if m.attrs.Person then
				local r
				for _, c in m.children do
					if c.props.Name == "HumanoidRootPart" then
						r = c
					end
				end
				local p = get(s, r, "CFrame").Position
				if (p - at(board)).Magnitude < 130 and table.find({ "Badr", "Joud", "Wafa", "Teacher Adel", "Sultan", "Amal", "Grandma Mariam" }, m.props.Name) then
					local hit = w:raycast(s, p, V3.new(0, -8, 0), { FilterDescendantsInstances = { see(s, m), see(s, get(s, me.player, "Character")) } })
					local far = hit and (p - hit.Position).Y or -1
					ok(far > 2.7 and far < 3.4, m.props.Name .. " stands on the floor: " .. far)
					table.insert(guests, m.props.Name .. string.format(" (feet %.2f above the floor)", far - 3))
				end
			end
		end
		print("  " .. name .. ": " .. table.concat(guests, ", "))
	end
	use(me, users(hall, "cake")[1], "E", 1)
	ok(tool(me) and tool(me).props.Name == "Party cake", "a slice of cake")
	local m0 = #w.messages
	use(me, users(hall, "photo")[1], "E", 8)
	ok(shows(m0, me, "photo"), "photo")
	ok(get(me, me.camera, "CameraType").Name ~= "Scriptable", "the camera is free again")
	use(me, users(hall, "dance")[1])
	ok(pick(me, "Party moves"), "dance")
	w:advance(1, 0.1)
	-- petals under the flower arch
	local arch = named(hall, "Platform")[1]
	w:put(me, CF.new(at(arch) + V3.new(-5, 3, 0)))
	w:advance(0.5, 0.1)
	local m0 = #w.messages
	local good, why = press(me, arch)
	ok(good, "throw petals: " .. tostring(why))
	w:advance(0.4, 0.1)
	local petals = false
	for i = m0 + 1, #w.messages do
		petals = petals or w.messages[i].name == "Fx" and w.messages[i].args[3] == "petals"
	end
	ok(petals, "petals fly")
end

function stories.people()
	local me = w:join("Sam")
	w:advance(1, 0.1)
	local talked, lines, names_ = 0, 0, {}
	local spots_ = users(city, "npc")
	for _, spot in spots_ do
		local p = at(spot)
		w:put(me, CF.new(p + V3.new(0, 1, 4)))
		w:advance(4, 0.2)
		local model
		for _, m in w.workspace.children do
			if m.attrs.Person and m.props.Name == spot.attrs.Name then
				model = m
			end
		end
		if not model then
			for _, q in w:findAll(s, w.workspace, function(n)
				return n.class == "Seat" and (at(n) - at(spot)).Magnitude < 6
			end) do
				local who = get(s, q, "Occupant")
				print("   seat", (at(q) - at(spot)).Magnitude, who and W.fullName(W.nodeOf[who] or who), get(s, q, "Disabled"))
			end
			for _, m in w.workspace.children do
				if m.attrs.Person then
					print("      person", m.props.Name)
				end
			end
		end
		if ok(model ~= nil, spot.attrs.Name .. " is there") then
			local r
			for _, c in model.children do
				if c.props.Name == "HumanoidRootPart" then
					r = c
				end
			end
			local heard = {}
			for i = 1, #spot.attrs.Lines:split("|") do
				-- stand in front, or where there is room
				local cf = get(s, r, "CFrame")
				local Prompts = w:module(me, "Prompts")
				local place = cf * V3.new(0, 0.3, -3)
				for _, off in { V3.new(0, 0.3, -3), V3.new(0, 0.3, -6), V3.new(3, 0.3, 0), V3.new(-3, 0.3, 0), V3.new(0, 0.3, 3) } do
					if Prompts.clear(cf * off, see(me, r), nil) then
						place = cf * off
						break
					end
				end
				w:put(me, CF.new(place))
				landed(place)
				w:advance(0.3, 0.1)
				local good, why = press(me, r)
				ok(good, "talk to " .. spot.attrs.Name .. ": " .. tostring(why))
				w:advance(0.3, 0.1)
				for _, l in w:findAll(s, model, function(n)
					return n.class == "BillboardGui" and n.props.Name == "Bubble"
				end) do
					local words = get(s, l.children[1], "Text")
					heard[words] = true
					ok(#words < 130, "short enough to read: " .. words)
				end
				w:advance(0.4, 0.1)
			end
			local n = 0
			for _ in heard do
				n += 1
			end
			lines += n
			ok(n == #spot.attrs.Lines:split("|"), spot.attrs.Name .. " says everything: " .. n)
			talked += 1
			-- feet on the floor, not in it
			local q = get(s, r, "CFrame").Position
			if get(s, r, "Anchored") then
				local far = nil
				for _, dx in { 0, 0.4, -0.4 } do
					local hit = w:raycast(s, q + V3.new(dx, 0, 0), V3.new(0, -8, 0), { FilterDescendantsInstances = { see(s, model), see(s, get(s, me.player, "Character")) } })
					if hit then
						far = math.min(far or 99, (q - hit.Position).Y)
					end
				end
				ok(far and far > 2.7 and far < 3.4, spot.attrs.Name .. " stands on the floor: " .. tostring(far))
			end
		end
	end
	print("  people: " .. talked .. " of " .. #spots_ .. ", lines: " .. lines)
end

-- Rides -----------------------------------------------------------------------------------------------------------------------------------------------------------
function stories.rides()
	local me = w:join("Sam")
	w:advance(3, 0.1)
	-- where this device draws a part right now
	local function drawn(node)
		return get(me, node, "CFrame")
	end
	local function watch(node, seconds)
		local low, high, far, last, fastest = math.huge, -math.huge, 0, drawn(node).Position, 0
		local start = last
		for _ = 1, seconds * 10 do
			w:advance(0.1, 1 / 20)
			local p = drawn(node).Position
			low, high, far = math.min(low, p.Y), math.max(high, p.Y), math.max(far, (p - start).Magnitude)
			fastest = math.max(fastest, (p - last).Magnitude * 10)
			last = p
		end
		return low, high, far, fastest
	end
	local function out(name, before, spot)
		jump(me)
		ok(humanoid(me).seat == nil, name .. ": got off")
		local p = root(me).Position
		ok((p - spot).Magnitude < 8, name .. ": back next to the ride, but at " .. tostring(p) .. " instead of " .. tostring(spot))
		local far = floorBelow(p)
		ok(far and far < 5, name .. ": ground under the feet: " .. tostring(far))
	end
	local streets = building("Streets")
	-- the big wheel
	local button, trainButton
	for _, b in users(streets, "ride") do
		if b.props.Name == "WheelButton" then
			button = b
		else
			trainButton = b
		end
	end
	use(me, button, "E", 1)
	local spot = root(me).Position
	go(me, button)
	spot = root(me).Position
	press(me, button)
	w:advance(1, 0.1)
	local seat = humanoid(me).seat
	if ok(seat and seat.props.Name == "CabinSeat", "sits in a cabin of the wheel") then
		local period = users(streets, "wheel")[1].attrs.Period
		ok(drawn(seat).Position.Y < 14, "gets in at the bottom: " .. drawn(seat).Position.Y)
		local low, high, _, fastest = watch(seat, math.ceil(period))
		print(string.format("  wheel: one turn takes %d s, from %.0f to %.0f studs high, %.1f studs a second", period, low, high, fastest))
		ok(high - low > 40 and low > 1, "the wheel goes round")
		ok(drawn(seat).UpVector.Y > 0.99, "the cabin hangs straight")
		out("wheel", nil, spot)
	end
	-- the carousel
	local centre = users(streets, "carousel")[1]
	go(me, centre)
	ok(press(me, centre), "carousel sign")
	w:advance(1, 0.1)
	seat = humanoid(me).seat
	if ok(seat and seat.props.Name == "HorseSaddle", "sits on a horse") then
		local low, high, far, fastest = watch(seat, 24)
		print(string.format("  carousel: %.1f studs up and down, %.1f studs a second", high - low, fastest))
		ok(high - low > 1 and far > 8, "the horse goes round, up and down")
		jump(me)
		local far2 = floorBelow(root(me).Position)
		ok(far2 and far2 < 5 and ((root(me).Position - at(centre)) * V3.new(1, 0, 1)).Magnitude > 14, "carousel: gets off outside")
	end
	-- the train: wait for it, ride one round
	go(me, trainButton)
	spot = root(me).Position
	ok(press(me, trainButton), "train sign")
	local waited = 0
	while not humanoid(me).seat and waited < 80 do
		w:advance(0.5, 0.1)
		waited += 0.5
	end
	seat = humanoid(me).seat
	if ok(seat and seat.props.Name == "TrainSeat", "sits in the train after " .. waited .. " s") then
		local low, high, far, fastest = watch(seat, 46)
		print(string.format("  train: waited %.0f s, goes %.0f studs away, up to %.0f studs a second", waited, far, fastest))
		ok(far > 30 and high - low < 1.5, "the train goes round")
		out("train", nil, spot)
	end
	-- swings, seesaws, roundabouts, ducks
	for _, kind in { "swing", "seesaw", "spin", "duck" } do
		local moved, n = 0, 0
		for _, part in users(city, kind) do
			go(me, part)
			w:advance(1.2, 0.1)
			local still = drawn(part)
			ok(press(me, part), kind .. " sign " .. W.fullName(part))
			w:advance(0.5, 0.1)
			if kind == "swing" or kind == "seesaw" then
				ok(humanoid(me).seat ~= nil, "sits on the " .. kind)
			end
			local most = 0
			for _ = 1, 60 do
				w:advance(0.1, 0.05)
				local now = drawn(part)
				most = math.max(most, (now.Position - still.Position).Magnitude, (now.LookVector - still.LookVector).Magnitude)
			end
			n += 1
			if ok(most > (if kind == "seesaw" then 0.1 else 0.3), kind .. " moves: " .. most) then
				moved += 1
			end
			if humanoid(me).seat then
				jump(me)
				w:advance(5, 0.2)
				ok((drawn(part).Position - still.Position).Magnitude < 0.2, kind .. " stands still again")
				local far = floorBelow(root(me).Position)
				ok(far and far < 6, "off the " .. kind)
			end
		end
		print("  " .. kind .. ": " .. moved .. " of " .. n .. " move")
	end
	-- the little toy train in the toy shop
	for _, part in users(building("ToyRocket"), "train") do
		w:put(me, CF.new(at(part) + V3.new(0, 1, 6)))
		w:advance(1.5, 0.1)
		local toy
		for _, c in part.parent.children do
			if c.props.Name == "TrainCar" then
				toy = c.class == "Model" and c.children[1] or c.class == "Folder" and c.children[1] or c
			end
		end
		local _, _, far = watch(toy, 10)
		ok(far > 0.5, "the toy train runs: " .. far)
	end
	-- treadmills, the fire pole, slides and trampolines
	local belt = users(building("SkylineOffices"), "belt")[1]
	use(me, belt)
	ok(get(s, belt, "AssemblyLinearVelocity").Magnitude > 5, "the treadmill runs")
	local pole = users(building("FireStation"), "pole")[1]
	go(me, pole)
	local high = root(me).Position.Y
	local m0 = #w.messages
	press(me, pole)
	w:advance(0.3, 1 / 30)
	local slide_ = shows(m0, me, "pole")
	if ok(slide_ ~= nil, "the pole works") then
		-- there is no gravity in this pretend world, so look whether the way down is really free
		local top = root(me).Position
		ok(math.abs(top.X - slide_.x) < 0.1 and math.abs(top.Z - slide_.z) < 0.1, "holds the pole: " .. tostring(top))
		ok(slide_.floor < high - 8, "the pole goes down a floor: from " .. high .. " to " .. slide_.floor)
		for y = top.Y, slide_.floor, -0.5 do
			for _, dy in { -1.6, 0, 1.4 } do
				local clear, what = free(V3.new(slide_.x, y + dy, slide_.z))
				ok(clear or what:find("Pole"), "nothing in the way at " .. y + dy .. ": " .. tostring(what))
			end
		end
	end
	w:advance(4, 1 / 30)
	for _, slide in users(city, "conveyor") do
		local v = get(s, slide, "AssemblyLinearVelocity")
		if slide.attrs.Speed < 5 then
			ok(math.abs(v.Y) < 0.01 and v.Magnitude > 2, "the bag belt runs level: " .. tostring(v)) -- at the airport
		else
			ok(v.Y < -3 and v.Magnitude > 8, "the slide pushes down: " .. tostring(v))
		end
	end
	local bounced = 0
	for _, mat in users(city, "bounce") do
		w:put(me, CF.new(at(mat) + V3.new(0, 3.2, 0)))
		w:advance(0.3, 0.1)
		local touched = w:touch(me, mat)
		w:advance(0.2, 0.05)
		local v = get(me, me.player.root, "AssemblyLinearVelocity")
		if ok(v.Y > 30, "the trampoline throws you up: " .. tostring(v) .. " " .. tostring(touched)) then
			bounced += 1
		end
		put(me, me.player.root, "AssemblyLinearVelocity", V3.zero)
	end
	print("  trampolines: " .. bounced)
end

-- Cars -------------------------------------------------------------------------------------------------------------------------------------------------------------
-- all 53 cars, karts and boats, in five parts that can run side by side
-- the huge land is written piece by piece, near the players first. Wait for it here, like the travel map does
function landed(position)
	local Land = w:module(s, "Land")
	for _ = 1, 240 do
		if Land.ready(position) then
			return true
		end
		w:advance(0.5, 0.1)
	end
	return false
end

local function garage(share)
	local me, you = w:join("Sam"), w:join("Lina")
	w:advance(2, 0.1)
	local cars = {}
	for i, chassis in all(city, function(n)
		return n.tags.DreamCar
	end) do
		if i % 5 == share % 5 then
			table.insert(cars, chassis)
		end
	end
	local list = {}
	for _, chassis in cars do
		local boat = chassis.attrs.Boat ~= nil
		local model = chassis.parent
		local title = chassis.attrs.Title or "Car"
		local home = get(s, chassis, "CFrame")
		local size = get(s, chassis, "Size")
		w:put(me, home * CF.new(size.X / 2 + 3, 1, 0))
		w:put(you, home * CF.new(-size.X / 2 - 3, 1, 0))
		ok(landed(home.Position), title .. ": the land is there")
		w:advance(0.5, 0.1)
		ok(press(me, chassis, "E"), title .. ": drive sign")
		w:advance(0.5, 0.1)
		local seat = humanoid(me).seat
		if not ok(seat and seat.class == "VehicleSeat", title .. ": sits behind the wheel") then
			continue
		end
		-- the friend gets in too
		if signOf(chassis, "F") then
			ok(press(you, chassis, "F"), title .. ": ride along")
			w:advance(0.3, 0.1)
			ok(humanoid(you).seat and humanoid(you).seat ~= seat, title .. ": the friend has a seat")
		end
		local anchored, parts = 0, 0
		for _, p in w:findAll(s, model, function(n)
			return W.isA(n, "BasePart")
		end) do
			parts += 1
			if get(s, p, "Anchored") then
				anchored += 1
			end
		end
		ok(anchored == 0, title .. ": nothing holds the car: " .. anchored .. " of " .. parts)
		-- every part hangs on the chassis
		local joined = { [chassis] = true }
		local links = w:findAll(s, model, function(n)
			return n.class == "WeldConstraint" or n.class == "Motor6D"
		end)
		for _ = 1, 4 do
			for _, l in links do
				local a, b = get(s, l, "Part0"), get(s, l, "Part1")
				a, b = a and (W.nodeOf[a] or a), b and (W.nodeOf[b] or b)
				if a and b and (joined[a] or joined[b]) then
					joined[a], joined[b] = true, true
				end
			end
		end
		local loose = 0
		for _, p in w:findAll(s, model, function(n)
			return W.isA(n, "BasePart")
		end) do
			if not joined[p] then
				loose += 1
				if loose < 3 then
					print("    loose: " .. W.fullName(p))
				end
			end
		end
		ok(loose == 0, title .. ": no loose parts: " .. loose)
		-- gas: this device moves the car
		put(s, seat, "ThrottleFloat", 1)
		put(s, seat, "SteerFloat", 0)
		local at0 = at(chassis)
		local fastest = 0
		-- the pretend world has no gravity, so here the car is kept at the same height over the ground, up and down the hills
		local skip = { see(s, model), see(s, get(s, me.player, "Character")), see(s, get(s, you.player, "Character")) }
		local function groundUnder(p)
			local hit = w:raycast(s, p + V3.new(0, 4, 0), V3.new(0, -80, 0), { FilterDescendantsInstances = skip, IgnoreWater = true })
			return if hit and hit.Position then hit.Position.Y else nil
		end
		local under = groundUnder(at0)
		local ride = if under then at0.Y - under else 0
		local function drive(seconds)
			fastest = 0
			for _ = 1, seconds * 30 do
				w:advance(1 / 30, 1 / 30)
				local v, a = get(me, chassis, "AssemblyLinearVelocity"), get(me, chassis, "AssemblyAngularVelocity")
				local cf = get(s, chassis, "CFrame")
				fastest = math.max(fastest, v:Dot(cf.LookVector))
				local rise = if boat then v.Y / 30 else 0
				local floor = if boat then nil else groundUnder(cf.Position)
				if floor then
					rise = math.clamp(floor + ride - cf.Position.Y, -4, 4)
				end
				local to = CF.new(cf.Position + V3.new(v.X / 30, rise, v.Z / 30)) * CF.Angles(0, a.Y / 30, 0) * cf.Rotation
				W.place(s, chassis, to)
			end
		end
		drive(3)
		local look, v = get(s, chassis, "CFrame").LookVector, nil
		ok(fastest > 25, title .. ": drives forward: " .. fastest)
		local turn = 0
		for _, j in w:findAll(me, chassis, function(n)
			return n.class == "Motor6D"
		end) do
			local t = get(me, j, "Transform")
			if t and (t.UpVector - V3.new(0, 1, 0)).Magnitude > 1e-3 or t and (t.LookVector - V3.new(0, 0, -1)).Magnitude > 1e-3 then
				turn += 1
			end
		end
		if boat then
			ok(turn == 0, title .. ": a boat has no wheels")
			local low = at(chassis).Y - get(s, chassis, "Size").Y / 2
			ok(low > -6.5 and low < -4, title .. ": it swims, its bottom is at " .. low)
		else
			ok(turn == 4, title .. ": four wheels turn: " .. turn)
		end
		put(s, seat, "SteerFloat", 1)
		drive(1)
		local look2 = get(s, chassis, "CFrame").LookVector
		local side = look:Cross(look2).Y
		ok(side < -0.02, title .. ": D steers to the right: " .. side)
		put(s, seat, "SteerFloat", 0)
		put(s, seat, "ThrottleFloat", -1)
		drive(4)
		v = get(me, chassis, "AssemblyLinearVelocity")
		look = get(s, chassis, "CFrame").LookVector
		ok(v:Dot(look) < -3, title .. ": brakes and goes backwards: " .. v:Dot(look))
		if boat then
			-- far out there are buoys: the boat cannot leave the sea
			W.place(s, chassis, CF.lookAt(V3.new(1700, at(chassis).Y, 0), V3.new(1800, at(chassis).Y, 0)))
			put(s, seat, "ThrottleFloat", 1)
			drive(6)
			ok(at(chassis).X > 1705 and at(chassis).X < 1742, title .. ": stays inside the buoys: " .. at(chassis).X)
		end
		put(s, seat, "ThrottleFloat", 0)
		-- horn, lights, beacon
		local m0 = #w.messages
		w:key(me, "H", true)
		w:advance(0.4, 0.1)
		local horn = false
		for i = m0 + 1, #w.messages do
			horn = horn or w.messages[i].name == "Fx" and w.messages[i].args[1] == "horn"
		end
		ok(horn, title .. ": horn")
		local lights = model.attrs.Lights
		w:key(me, "L", true)
		w:advance(0.4, 0.1)
		ok(model.attrs.Lights ~= lights, title .. ": lights")
		local beacon = w:find(s, model, function(n)
			return n.props.Name == "Beacon"
		end)
		if beacon then
			w:key(me, "B", true)
			w:advance(0.4, 0.1)
			ok(model.attrs.Beacon == true, title .. ": blue light")
			ok(#w:findAll(me, beacon, function(n)
				return n.class == "PointLight"
			end) > 0, title .. ": the blue light shines")
			w:key(me, "B", true)
			w:advance(0.4, 0.1)
		end
		ok(w:find(me, screen(me), function(n)
			return n.props.Name == "Driving"
		end) ~= nil, title .. ": the speed is on the screen")
		-- the friend cannot use the horn
		m0 = #w.messages
		see(you, w:find(you, w.services.ReplicatedStorage, function(q)
			return q.props.Name == "Car" and q.class == "RemoteEvent"
		end)):FireServer("horn")
		w:advance(0.4, 0.1)
		for i = m0 + 1, #w.messages do
			ok(not (w.messages[i].name == "Fx" and w.messages[i].args[1] == "horn"), title .. ": only the driver has the horn")
		end
		jump(me)
		if humanoid(you).seat then
			jump(you)
		end
		w:advance(7, 0.1)
		ok(get(s, chassis, "Anchored"), title .. ": the car parks itself")
		ok(w:find(me, screen(me), function(n)
			return n.props.Name == "Driving"
		end) == nil, title .. ": the buttons are gone")
		ok(get(s, signOf(chassis, "E"), "Enabled"), title .. ": somebody else can drive now")
		list[title] = (list[title] or 0) + 1
	end
	-- left alone, it goes home
	w:put(me, CF.new(0, 200, 5000))
	w:put(you, CF.new(0, 200, 5000))
	w:advance(175, 0.5)
	local away = 0
	for _, chassis in cars do
		if get(s, chassis, "CFrame").Position.Y < -50 then
			away += 1
		end
	end
	ok(away == 0, "no car fell out of the world")
	for k, n in list do
		print("  " .. n .. " x " .. k)
	end
end
for share = 1, 5 do
	stories["cars" .. share] = function()
		garage(share)
	end
end

-- Pool --------------------------------------------------------------------------------------------------------------------------------------------------------------
function stories.pool()
	local me, you = w:join("Sam"), w:join("Lina")
	w:advance(1, 0.1)
	local Sim = require("../src/shared/PoolSim")
	for _, felt in users(city, "pool") do
		local size = get(s, felt, "Size")
		ok(math.abs(size.X - Sim.HALF_LENGTH * 2) < 0.35 and math.abs(size.Z - Sim.HALF_WIDTH * 2) < 0.35, "the felt fits the game: " .. tostring(size))
		ok(get(s, felt, "CFrame").UpVector.Y > 0.99, "the felt lies flat")
		local balls = {}
		for _, c in felt.parent.children do
			local n = c.props.Name:match("^Ball(%d%d)$")
			if n then
				balls[tonumber(n) + 1] = c
			end
		end
		ok(#balls == Sim.BALLS, "eleven balls: " .. #balls)
		go(me, felt)
		w:put(you, root(me) * CF.new(2, 0, 0))
		w:advance(0.3, 0.1)
		ok(press(me, felt), "pool sign")
		w:advance(0.5, 0.1)
		press(you, felt)
		w:advance(0.4, 0.1)
		local shots, cleared = 0, false
		local m0 = #w.messages
		local random = Random and Random.new(1)
		while shots < 60 and not cleared do
			-- the button SHOOT, after pointing at a ball with the mouse
			local best
			for i = 2, #balls do
				if get(s, balls[i], "Transparency") < 1 then
					best = best or balls[i]
				end
			end
			if not best then
				break
			end
			local cam = get(me, me.camera, "CFrame")
			local view = get(me, me.camera, "ViewportSize")
			local f = math.tan(math.rad(get(me, me.camera, "FieldOfView")) / 2)
			local p = cam:PointToObjectSpace(at(best) + V3.new((math.random() - 0.5) * 0.25, 0, (math.random() - 0.5) * 0.25))
			local x = view.X / 2 + p.X / -p.Z / f * view.Y / 2
			local y = view.Y / 2 - p.Y / -p.Z / f * view.Y / 2 - 58
			w:point(me, x, y, "InputChanged")
			w:advance(0.2 + math.random() * 1.4, 0.05)
			local good, why = pick(me, "SHOOT")
			if not ok(good, "SHOOT " .. shots .. ": " .. tostring(why)) then
				break
			end
			shots += 1
			w:advance(1, 0.1)
			for _ = 1, 30 do
				if w:find(me, screen(me), function(n)
					return n.props.Name == "Pool"
				end) then
					break
				end
				w:advance(1, 0.1)
			end
			for _, words in toasts(m0, me) do
				if words:find("cleared") then
					cleared = true
				end
			end
			-- both sides agree where the balls are
			for i, b in balls do
				local far = (get(me, b, "CFrame").Position - at(b)).Magnitude
				ok(far < 0.05, "ball " .. i .. " is in the same place for everybody: " .. far)
				local q = get(s, felt, "CFrame"):PointToObjectSpace(at(b))
				ok(math.abs(q.X) < Sim.HALF_LENGTH + 0.4 and math.abs(q.Z) < Sim.HALF_WIDTH + 0.4, "ball " .. i .. " is on the table")
			end
		end
		ok(cleared, "the table can be cleared, shots: " .. shots)
		print("  " .. W.fullName(felt):match("DreamCity%.(%w+)") .. ": cleared after " .. shots .. " shots")
		ok(pick(me, "Leave"), "leave the table")
		w:advance(0.5, 0.1)
		ok(get(me, me.camera, "CameraType").Name == "Custom", "the camera is free again")
		w:advance(26, 0.5)
	end
end

-- Cheaters: every message a device can send, with nonsense in it ---------------------------------------------------------------------------------------------
function stories.cheat()
	local me, you = w:join("Sam"), w:join("Lina")
	w:advance(4, 0.1)
	local function remote(realm, name)
		return see(realm, w:find(realm, w.services.ReplicatedStorage, function(q)
			return q.props.Name == name and q.class == "RemoteEvent"
		end))
	end
	local felt = users(building("SkylineOffices"), "pool")[1]
	local nan, inf = 0 / 0, math.huge
	local rubbish = { nan, inf, -inf, 0, -1, 1.5, 1e300, "", "abc", ("x"):rep(5000), true, false, {}, { 1, 2, 3 }, { x = {} }, V3.new(1, 2, 3), CF.new(), see(me, felt), see(me, me.player), see(me, w.workspace) }
	local function count()
		local n = 0
		for _ in w:findAll(s, w.workspace, function()
			return true
		end) do
			n += 1
		end
		return n
	end
	w:put(me, CF.new(0, 3, -68))
	local before, place, sent = count(), root(me).Position, 0
	for _, name in { "Answer", "GetUp", "PoolShot", "Ask", "Car" } do
		local r = remote(me, name)
		r:FireServer()
		for _, a in rubbish do
			r:FireServer(a)
			sent += 1
			for _, b in rubbish do
				r:FireServer(a, b)
				sent += 1
			end
			r:FireServer(a, 1, 1, 1)
			r:FireServer(see(me, felt), a, 1, 1)
			r:FireServer(see(me, felt), 1, a, 1)
			r:FireServer(see(me, felt), 1, 1, a)
			r:FireServer(a, a, a, a, a, a, a)
			sent += 5
		end
		w:advance(0.5, 0.1)
	end
	ok(#w.errors == 0, "nonsense does not break the server")
	ok((root(me).Position - place).Magnitude < 0.1, "nobody was moved")
	ok(math.abs(count() - before) < 400, "nothing was made: " .. before .. " -> " .. count())
	ok(not tool(me) and #me.player.backpack.children == 0, "nothing was given")
	ok(me.player.attrs.Stars == nil, "no stars")
	-- answers to a question that was never asked, or that somebody else got
	local shop = users(building("BeanandDream"), "order")[1]
	use(me, shop)
	local token = shows(0, me, "choose") and nil
	for i = #w.messages, 1, -1 do
		local m = w.messages[i]
		if m.name == "Show" and m.to == me then
			token = m.args[2].token
			break
		end
	end
	go(you, shop)
	remote(you, "Answer"):FireServer(token, 1)
	w:advance(2.5, 0.1)
	ok(not tool(you) and #you.player.backpack.children == 0, "a friend cannot answer for me")
	for _, bad in { 0, -1, 99, 1.5, nan, inf } do
		remote(me, "Answer"):FireServer(token, bad)
		w:advance(0.3, 0.1)
	end
	ok(not tool(me), "a choice that is not on the list gives nothing")
	-- too far away
	w:put(me, CF.new(0, 3, -68))
	remote(me, "Answer"):FireServer(token, 1)
	w:advance(2.5, 0.1)
	ok(not tool(me), "from far away gives nothing")
	-- the same answer many times gives one thing
	use(me, shop)
	for i = #w.messages, 1, -1 do
		local m = w.messages[i]
		if m.name == "Show" and m.to == me then
			token = m.args[2].token
			break
		end
	end
	for _ = 1, 50 do
		remote(me, "Answer"):FireServer(token, 1)
	end
	w:advance(3, 0.1)
	local n = #me.player.backpack.children + (tool(me) and 1 or 0)
	ok(n == 1, "fifty times the same answer gives one thing: " .. n)
	-- pressing signs from far away: the device lies about the distance
	local bed = users(building("PalmVilla"), "bed")[1]
	W.fire(s, signOf(bed), "Triggered", see(s, me.player))
	w:advance(0.5, 0.1)
	ok(not me.player.attrs.Resting, "nobody sleeps in a bed that is far away")
	local chassis = all(city, function(q)
		return q.tags.DreamCar
	end)[1]
	W.fire(s, signOf(chassis), "Triggered", see(s, me.player))
	w:advance(0.5, 0.1)
	ok(humanoid(me).seat == nil, "nobody gets into a car that is far away")
	-- somebody who takes the ball in a pool game without a turn
	go(me, felt)
	press(me, felt)
	w:advance(0.4, 0.1)
	go(you, felt)
	local m0 = #w.messages
	remote(you, "PoolShot"):FireServer(see(you, felt), 1, 0, 1)
	w:advance(0.5, 0.1)
	local played = 0
	for i = m0 + 1, #w.messages do
		if w.messages[i].name == "PoolPlay" then
			played += 1
		end
	end
	ok(played == 0, "only the player whose turn it is can shoot")
	-- a shot with far too much power is only a full shot
	for _ = 1, 20 do
		remote(me, "PoolShot"):FireServer(see(me, felt), 1, 0, 1e9)
	end
	w:advance(20, 0.1)
	-- a flood of messages
	for _ = 1, 2000 do
		remote(me, "Ask"):FireServer("map")
	end
	m0 = #w.messages
	w:advance(1, 0.1)
	local maps = 0
	for i = m0 + 1, #w.messages do
		if w.messages[i].name == "Show" then
			maps += 1
		end
	end
	ok(maps <= 3, "two thousand times the map opens it once: " .. maps)
	print("  nonsense messages sent: " .. sent)
end

-- Two players, leaving and falling -------------------------------------------------------------------------------------------------------------------------------
function stories.two()
	local me, you = w:join("Sam"), w:join("Lina")
	w:advance(3, 0.1)
	local villa = building("PalmVilla")
	local function again(name, act)
		-- one leaves in the middle of it, one falls over in the middle of it
		for _, way in { "leaves", "dies" } do
			local guest = w:join("Guest" .. name:gsub("%W", "") .. way)
			w:advance(1, 0.1)
			local good, why = pcall(act, guest)
			ok(good, name .. ": " .. tostring(why))
			w:advance(0.4, 0.1)
			if way == "leaves" then
				w:leaveGame(guest)
			else
				w:respawn(guest, CF.new(0, 3, -68))
				w:advance(0.5, 0.1)
				ok(not guest.player.attrs.Resting, name .. ": awake after a restart")
				ok(not get(s, guest.player.root, "Anchored"), name .. ": can walk after a restart")
				w:leaveGame(guest)
			end
			w:advance(1, 0.1)
			ok(#w.errors == 0, name .. " and then somebody " .. way .. ": " .. tostring(w.errors[1]))
		end
	end
	local bed = users(villa, "bed")[1]
	again("bed", function(p)
		use(p, bed)
		assert(p.player.attrs.Resting, "not asleep")
	end)
	use(me, bed)
	ok(me.player.attrs.Resting, "the bed is free again")
	pick(me, "Get up")
	w:advance(1.5, 0.1)
	local pad = users(city, "weights")[1]
	again("weights", function(p)
		use(p, pad, "E", 2)
		assert(p.player.attrs.Resting, "not lying down")
	end)
	use(me, pad, "E", 1)
	ok(me.player.attrs.Resting, "the bench is free again")
	w:advance(18, 0.2)
	ok(not me.player.attrs.Resting, "gets up after ten lifts")
	local tub = named(villa, "TubSeat")[1]
	again("hot tub", function(p)
		use(p, tub)
		assert(p.player.humanoid.seat, "not in the tub")
	end)
	use(me, tub)
	ok(humanoid(me).seat == tub, "the seat in the hot tub is free again")
	-- the same seat twice
	go(you, tub)
	press(you, tub)
	w:advance(0.5, 0.1)
	ok(humanoid(you).seat ~= tub, "two people cannot sit in the same place")
	jump(me)
	local chassis = all(city, function(q)
		return q.tags.DreamCar
	end)[1]
	again("car", function(p)
		w:put(p, get(s, chassis, "CFrame") * CF.new(5, 1, 0))
		w:advance(0.4, 0.1)
		press(p, chassis)
		w:advance(0.5, 0.1)
		assert(p.player.humanoid.seat, "not in the car")
	end)
	w:advance(8, 0.1)
	ok(get(s, chassis, "Anchored"), "the car parks when the driver has gone")
	local wheel
	for _, b in users(city, "ride") do
		if b.props.Name == "WheelButton" then
			wheel = b
		end
	end
	again("wheel", function(p)
		use(p, wheel, "E", 1)
		assert(p.player.humanoid.seat, "not on the wheel")
	end)
	local taken = 0
	for _, seat in named(building("Streets"), "CabinSeat") do
		if get(s, seat, "Occupant") then
			taken += 1
		end
	end
	ok(taken == 0, "all the cabins are empty again: " .. taken)
	local felt = users(building("SkylineOffices"), "pool")[1]
	again("pool", function(p)
		use(p, felt)
		pick(p, "SHOOT")
	end)
	w:advance(28, 0.2)
	use(me, felt)
	ok(w:find(me, screen(me), function(n)
		return n.props.Name == "Pool"
	end) ~= nil, "the pool table is free again")
	w:advance(1, 0.1)
	local PoolView = w:module(me, "PoolView")
	PoolView.close()
	again("arcade", function(p)
		use(p, users(building("StarlightCinema"), "arcade")[1])
		assert(w:module(p, "Ui").isOpen(), "no game")
		w:advance(1, 0.1)
		w:key(p, "Space", true)
	end)
	again("film", function(p)
		local screen_ = users(building("StarlightCinema"), "tv")[1]
		go(p, screen_)
		w:advance(3, 0.1)
	end)
	again("quiz", function(p)
		use(p, users(building("SunriseSchool"), "quiz")[1])
	end)
	again("cook", function(p)
		use(p, users(villa, "cook")[1])
		pick(p, "Soup")
		w:advance(1, 0.1)
	end)
	-- some things take their time: a bath fills up, a song plays to the end
	local function whenFree(node, seconds)
		for _ = 1, seconds * 5 do
			if get(s, signOf(node, "E"), "Enabled") then
				return
			end
			w:advance(0.2, 0.1)
		end
		error("still busy after " .. seconds .. " s")
	end
	again("bath", function(p)
		whenFree(users(villa, "bath")[1], 60)
		use(p, users(villa, "bath")[1])
	end)
	again("lift", function(p)
		local zone, button
		for _, part in all(building("DreamTower"), function(n)
			return n.attrs.Lift ~= nil
		end) do
			if part.attrs.Lift == "zone" and not zone then
				zone = part
			end
		end
		for _, part in all(building("DreamTower"), function(n)
			return n.attrs.Lift == "button" and n.attrs.Shaft == zone.attrs.Shaft and n.attrs.Level == zone.attrs.Level and n.attrs.Bank == zone.attrs.Bank
		end) do
			button = part
		end
		w:put(p, get(s, zone, "CFrame"))
		w:advance(0.2, 0.1)
		w:click(p, clicker(button))
		w:advance(1.5, 0.1)
	end)
	again("song", function(p)
		whenFree(users(city, "song")[1], 90)
		use(p, users(city, "song")[1])
		w:advance(0.3, 0.1)
		local list = options(p)
		pick(p, list[1])
		w:advance(2, 0.1)
	end)
	again("photo", function(p)
		use(p, users(city, "photo")[1], "E", 1.5)
	end)
	again("map", function(p)
		pick(p, "Map")
		pick(p, "Sunset Park")
	end)
	-- a tool stays usable after a new start, and things that are given twice do not pile up
	for _ = 1, 9 do
		use(me, users(city, "take")[1], "E", 1.2)
	end
	local n = #me.player.backpack.children + (tool(me) and 1 or 0)
	ok(n <= 6, "never more than six things: " .. n)
	-- the city goes away and comes back on one device
	for _, id in { "PalmVilla", "Streets", "SunriseSchool", "DreamTower" } do
		w:stream(me, building(id), false)
		w:advance(1, 0.1)
		w:stream(me, building(id), true)
		w:advance(1.5, 0.1)
		ok(#w.errors == 0, id .. " comes and goes: " .. tostring(w.errors[1]))
	end
	use(me, users(villa, "tv")[1])
	w:advance(1, 0.1)
end

-- A whole day and night --------------------------------------------------------------------------------------------------------------------------------------------
function stories.day()
	local me = w:join("Sam")
	w:advance(2, 0.1)
	local lighting = w.services.Lighting
	local dark, bright = 0, 0
	local seen = {}
	local tour = { V3.new(0, 3, -68), V3.new(0, 3, -190), V3.new(-196, 3, 60), V3.new(126, 3, 122), V3.new(-75, 3, -460), V3.new(0, 3, 126) }
	for i = 1, 15 * 6 do
		w:put(me, CF.new(tour[i % #tour + 1]))
		w:advance(10, 0.25)
		local hour = get(me, lighting, "ClockTime")
		seen[math.floor(hour)] = true
		local on = 0
		for _, n in w:findAll(me, building("Streets"), function(q)
			return q.class == "PointLight" or q.class == "SpotLight"
		end) do
			if get(me, n, "Enabled") then
				on += 1
			end
		end
		if hour > 20 or hour < 4 then
			dark = math.max(dark, on)
		elseif hour > 9 and hour < 16 then
			bright = math.max(bright, on)
		end
	end
	local hours = 0
	for _ in seen do
		hours += 1
	end
	ok(hours >= 23, "all hours of the day come by: " .. hours)
	ok(dark > 20, "the street lights are on at night: " .. dark)
	ok(bright < dark / 3, "and off in the day: " .. bright)
	print("  street lights at night: " .. dark .. ", in the day: " .. bright)
end

local tools = { w = w, s = s, W = W, ok = ok, get = get, see = see, put = put, city = city, at = at, building = building, all = all, users = users, named = named, signOf = signOf, go = go, press = press, use = use, screen = screen, pick = pick, options = options, toasts = toasts, shows = shows, tool = tool, activate = activate, root = root, humanoid = humanoid, jump = jump, free = free, floorBelow = floorBelow, Ui = Ui, where = where, key = key }
require("./bay")(stories, tools)
require("./world")(stories, tools)
require("./wide")(stories, tools)
for _, name in names do
	local t = os.clock()
	print("== " .. name)
	local good, problem = pcall(stories[name])
	if not good then
		ok(false, name .. " stopped: " .. tostring(problem))
	end
end
print("PASSED " .. passed .. "  FAILED " .. failed)
print("ERRORS " .. #w.errors)
for i, e in w.errors do
	if i <= 20 then
		print("   x" .. w.count[e] .. " " .. e)
	end
end
print("WARNINGS " .. #w.warnings)
for i, e in w.warnings do
	if i <= 20 then
		print("   " .. e)
	end
end
for k in w.old do
	print("OLD " .. k)
end
