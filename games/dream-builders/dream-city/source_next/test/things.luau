--!nocheck
-- lune run test/things <building> [1/4] : a player walks to everything that can be used (or every fourth thing) and uses it
local fs, serde, process, rb = require("@lune/fs"), require("@lune/serde"), require("@lune/process"), require("@lune/roblox")
local W = require("./roblox")
local get, see = W.get, W.see
local V3, CF = rb.Vector3, rb.CFrame
local names = table.clone(process.args)
local share, shares = 1, 1
if #names > 1 and names[#names]:find("/") then
	local a, b = names[#names]:match("(%d+)/(%d+)")
	share, shares = tonumber(a), tonumber(b)
	table.remove(names)
end
-- PLACE=out/cut/park.rbxl : only a piece of the game, with the land around its towns
local place, around = process.env.PLACE, nil
if place then
	around = serde.decode("json", fs.readFile("out/cuts_area.json"))[place:match("([%w_]+)%.rbxl$")]
end
local w = W.new(place or "../DreamBuilders_TEST_City.rbxl", { deferred = names[1] == "deferred", reach = if around then 0 else nil, around = around })
if names[1] == "deferred" then
	table.remove(names, 1)
end
local spots = serde.decode("json", fs.readFile("out/spots.json"))
for _, s in w.services.ServerScriptService.children do
	w:run(w.server, s)
end
w:advance(0.5)
local me = w:join("Sam")
w:advance(1)
if process.env.PROFILE then
	w.prof = {}
end
local Prompts = w:module(me, "Prompts")
local s = w.server
-- what changes on the server while something is used
local log
do
	local realPut, realAttr = W.put, W.setAttribute
end
local function key(v)
	return math.floor(v.X * 4 + 0.5) .. "," .. math.floor(v.Y * 4 + 0.5) .. "," .. math.floor(v.Z * 4 + 0.5)
end
local building = { ["Dream Tower"] = "DreamTower" }
local out = {}
local function note(use, what)
	out[use] = out[use] or { n = 0, effects = {} }
	out[use].effects[what] = (out[use].effects[what] or 0) + 1
end
local character = get(s, me.player, "Character")
-- a picture of everything that can change in one piece of furniture
local function snap(node)
	local list = {}
	local function add(n, prefix)
		for _, k in { "CFrame", "Transparency", "Color", "Material", "Enabled", "Playing", "Size", "Text", "Occupant", "ActionText", "CanCollide" } do
			local v = n.props[k]
			if v ~= nil then
				list[n.id .. "." .. k] = { v, prefix .. n.props.Name:gsub("%d+", "") .. "." .. k }
			end
		end
		for k, v in n.attrs do
			list[n.id .. "@" .. k] = { v, prefix .. n.props.Name:gsub("%d+", "") .. "@" .. k }
		end
		for _, c in n.children do
			add(c, prefix)
		end
	end
	add(node, "")
	return list
end
local function differ(a, b)
	local found = {}
	for k, v in b do
		if not a[k] then
			found["+" .. v[2]] = true
		elseif a[k][1] ~= v[1] then
			found[v[2]] = true
		end
	end
	return found
end
local tried, unreachable, dead, lines = 0, {}, {}, {}
for _, id in names do
	local list
	local node
	for name, L in spots do
		if name:gsub(" ", "") == id then
			list = L
		end
	end
	for _, folder in w.workspace.children do
		if folder.props.Name == "DreamCity" then
			for _, b in folder.children do
				if b.props.Name == id then
					node = b
				end
			end
		end
	end
	assert(list and node, id)
	local where = {}
	for _, o in list do
		where[key(V3.new(o.c[1], o.c[2], o.c[3]))] = o
	end
	local things = w:findAll(s, node, function(n)
		return n.class == "ProximityPrompt" or n.class == "ClickDetector"
	end)
	for index, prompt in things do
		if prompt.dead or not prompt.live or index % shares ~= share - 1 then
			continue
		end
		local sign = prompt.parent
		local part = if sign.class == "Attachment" then sign.parent else sign
		local at = W.placeOf(s, sign)
		local o = where[key(get(s, part, "CFrame").Position)]
		if not o and part.props.Name == "Chassis" then
			-- a car or a boat: the places next to its seats
			o = { spots = {} }
			for _, seat in w:findAll(s, part.parent, function(q)
				return q.class == "Seat" or q.class == "VehicleSeat"
			end) do
				local there = where[key(get(s, seat, "CFrame").Position)]
				for _, p in if there then there.spots else {} do
					table.insert(o.spots, p)
				end
			end
		end
		local use = (part.attrs.Use or part.attrs.Door or part.attrs.Lift or part.props.Name) .. (if prompt.class == "ClickDetector" then "*" else "") .. (if get(s, prompt, "KeyboardKeyCode") and prompt.class == "ProximityPrompt" and get(s, prompt, "KeyboardKeyCode").Name == "F" then " F" else "")
		if part.attrs.Name then
			continue
		end
		tried += 1
		out[use] = out[use] or { n = 0, effects = {} }
		out[use].n += 1
		local reach = get(s, prompt, "MaxActivationDistance")
		-- the first place where the sign can be seen
		local found, why = nil, "no floor near it"
		local places = {}
		for _, p in if o then o.spots else {} do
			table.insert(places, V3.new(p[1], p[2], p[3]))
		end
		table.sort(places, function(a, b)
			return (a - at).Magnitude < (b - at).Magnitude
		end)
		for _, from in places do
			local far = (from - at).Magnitude
			if far > reach then
				if not found and why == "no floor near it" then
					why = string.format("too far away: %.1f of %.1f", far, reach)
				end
				break
			end
			if prompt.class == "ClickDetector" or Prompts.clear(from + V3.new(0, 1.6, 0), see(me, sign), nil) or Prompts.clear(from, see(me, sign), nil) then
				found = from
				break
			end
			why = "behind a wall from " .. tostring(from)
		end
		if not found then
			table.insert(unreachable, use .. " | " .. W.fullName(part) .. " | " .. tostring(at) .. " | " .. why)
			-- still try it from close by
			found = at + V3.new(0, 0, 2)
		end
		if part.props.Name == "BathSeat" and not get(s, prompt, "Enabled") then
			-- nobody can get into an empty bath, so the water comes first
			local tap, close = nil, 12
			for _, q in w:findAll(s, node, function(x)
				return x.attrs.Use == "bath"
			end) do
				local far = (get(s, q, "CFrame").Position - at).Magnitude
				if far < close then
					tap, close = q, far
				end
			end
			local sign_ = tap and w:findAll(s, tap, function(x)
				return x.class == "ProximityPrompt"
			end)[1]
			if sign_ then
				w:put(me, CF.new(get(s, tap, "CFrame").Position + V3.new(0, 1.5, 0.5)))
				w:advance(0.45, 0.15)
				w:press(me, sign_)
				w:advance(6, 0.2)
			end
		end
		local flat = V3.new(at.X, found.Y, at.Z)
		w:put(me, if (flat - found).Magnitude > 0.1 then CF.lookAt(found, flat) else CF.new(found))
		w:advance(0.45, 0.15)
		local group = part.parent
		local before = snap(group)
		local errors, m0 = #w.errors, #w.messages
		local played = #(w.played or {})
		local ok, reason = true, nil
		if prompt.class == "ClickDetector" then
			w:click(me, prompt)
		else
			ok, reason = w:press(me, prompt)
		end
		if not ok then
			note(use, "PRESS FAILED: " .. reason:gsub("[%d%.]+", "#"))
			if #lines < 60 then
				table.insert(lines, "press failed " .. use .. " " .. W.fullName(part) .. " " .. tostring(at) .. " " .. reason)
			end
		end
		w:advance(1.2, 0.1)
		local change = differ(before, snap(group))
		local n = 0
		for k in change do
			note(use, k)
			n += 1
		end
		for i = m0 + 1, #w.messages do
			local m = w.messages[i]
			if m.to == me then
				local what = m.name .. ":" .. (if m.name == "Fx" or m.name == "Show" then tostring(m.args[1]) else "")
				if m.name == "Toast" then
					what = "Toast"
				end
				note(use, what)
				n += 1
			end
		end
		for _, c in character.children do
			if c.class == "Tool" then
				note(use, "TOOL " .. c.props.Name)
				n += 1
				W.destroy(w, c)
			end
		end
		for _, c in table.clone(me.player.backpack.children) do
			W.destroy(w, c)
		end
		if me.player.humanoid.seat then
			note(use, "SEATED")
			n += 1
		end
		if get(s, me.player, "Resting") == nil and me.player.attrs.Resting then
			note(use, "RESTING")
		end
		if n == 0 then
			table.insert(dead, use .. " | " .. W.fullName(part) .. " | " .. tostring(at))
		end
		if #w.errors > errors then
			table.insert(lines, "ERROR at " .. use .. " " .. W.fullName(part))
		end
		-- tidy up: close windows, get up
		local Ui = w:module(me, "Ui")
		if Ui.isOpen() then
			Ui.close()
		end
		local PoolView = w:module(me, "PoolView")
		pcall(PoolView.close)
		if me.player.humanoid.seat then
			-- a ride puts you back at its sign a moment after you get off
			w:leave(me.player.humanoid)
			w:advance(0.6, 0.1)
		end
		local slid = 0
		while me.player.attrs.Pose and slid < 60 do
			w:advance(1, 0.1)
			slid += 1
		end
		if slid > 0 then
			note(use, "SLID")
			w:advance(1, 0.1)
		end
		if me.player.attrs.Resting then
			local r = w:find(me, w.services.ReplicatedStorage, function(q) return q.props.Name == "GetUp" end)
			see(me, r):FireServer()
			w:advance(0.2, 0.1)
		end
	end
end
print(table.concat(process.args, " ") .. ": tried " .. tried .. ", rays " .. (w.rays or 0) .. ", seconds " .. math.floor(os.clock()))
for use, o in out do
	local e = {}
	for k, n in o.effects do
		table.insert(e, k .. "=" .. n)
	end
	table.sort(e)
	print(string.format("  %-14s %4d  %s", use, o.n, table.concat(e, " "):sub(1, 900)))
end
print("NOT REACHABLE " .. #unreachable)
for i, u in unreachable do
	if i <= 60 then
		print("   " .. u)
	end
end
print("NO EFFECT " .. #dead)
for i, u in dead do
	if i <= 40 then
		print("   " .. u)
	end
end
for _, l in lines do
	print("   ", l)
end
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
local seen = {}
for _, e in w.notes do
	local k = e:gsub("%d+", "#")
	seen[k] = (seen[k] or 0) + 1
end
print("NOTES")
for k, n in seen do
	print("   x" .. n .. " " .. k)
end
for k in w.old do
	print("OLD " .. k)
end
for k in w.guessed do
	print("GUESSED " .. k)
end

if w.prof then
	local list = {}
	for k, v in w.prof do
		table.insert(list, { v, k })
	end
	table.sort(list, function(a, b)
		return a[1] > b[1]
	end)
	for i = 1, math.min(14, #list) do
		print("TIME", math.floor(list[i][1] * 100) / 100, list[i][2])
	end
end
