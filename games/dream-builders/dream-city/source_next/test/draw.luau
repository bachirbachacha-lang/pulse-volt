--!nocheck
-- lune run test/draw <what> : draws every channel, film, game and window and writes them down, so test/draw.py can make pictures of them
local fs, serde, process, rb = require("@lune/fs"), require("@lune/serde"), require("@lune/process"), require("@lune/roblox")
local W = require("./roblox")
local get, see, nodeOf = W.get, W.see, W.nodeOf
local E = rb.Enum
local what = process.args[1]
if what == "phone" then -- the same windows on a small phone
	W.view[1], W.view[2] = 844, 390
end
local w = W.new("../DreamBuilders_TEST_City.rbxl")
for _, s in w.services.ServerScriptService.children do
	w:run(w.server, s)
end
w:advance(0.5, 0.1)
local me = w:join("Sam")
w:advance(1, 0.1)
local function hex(c)
	return { math.floor(c.R * 255 + 0.5), math.floor(c.G * 255 + 0.5), math.floor(c.B * 255 + 0.5) }
end
local function round(n)
	return math.floor(n * 100 + 0.5) / 100
end
local function tree(node)
	local x, y, wide, high = W.layout(me, node)
	local o = { x = round(x), y = round(y), w = round(wide), h = round(high), n = node.props.Name, k = {} }
	if W.isA(node, "GuiObject") then
		if not get(me, node, "Visible") then
			return nil
		end
		o.bg, o.bt = hex(get(me, node, "BackgroundColor3")), get(me, node, "BackgroundTransparency")
		o.r = get(me, node, "Rotation")
		o.clip = get(me, node, "ClipsDescendants") or nil
		o.z = get(me, node, "ZIndex")
		if W.isA(node, "TextLabel") or W.isA(node, "TextButton") or W.isA(node, "TextBox") then
			o.text, o.tc, o.tt = get(me, node, "Text"), hex(get(me, node, "TextColor3")), get(me, node, "TextTransparency")
			local font = get(me, node, "Font")
			o.font = if font then font.Name else "Legacy"
			o.scaled, o.wrap, o.size = get(me, node, "TextScaled"), get(me, node, "TextWrapped"), get(me, node, "TextSize")
			o.ax, o.ay = get(me, node, "TextXAlignment").Name, get(me, node, "TextYAlignment").Name
			o.most = 100
		end
	end
	for _, c in W.kids(me, node) do
		if c.class == "UICorner" then
			local r = get(me, c, "CornerRadius")
			o.round = round(r.Scale * math.min(wide, high) + r.Offset)
		elseif c.class == "UIGradient" and get(me, c, "Enabled") then
			local keys = {}
			for _, k in get(me, c, "Color").Keypoints do
				table.insert(keys, { k.Time, hex(k.Value) })
			end
			local tr = {}
			local seq = get(me, c, "Transparency")
			if typeof(seq) == "NumberSequence" then
				for _, k in seq.Keypoints do
					table.insert(tr, { k.Time, k.Value })
				end
			end
			o.grad = { keys = keys, tr = tr, r = get(me, c, "Rotation") }
		elseif c.class == "UIStroke" and get(me, c, "Enabled") then
			o.stroke = { get(me, c, "Thickness"), hex(get(me, c, "Color")), get(me, c, "Transparency"), get(me, c, "ApplyStrokeMode") and get(me, c, "ApplyStrokeMode").Name }
		elseif c.class == "UITextSizeConstraint" then
			o.most = get(me, c, "MaxTextSize")
			o.least = get(me, c, "MinTextSize")
		elseif W.isA(c, "GuiObject") then
			local t = tree(c)
			if t then
				table.insert(o.k, t)
			end
		end
	end
	return o
end
local pictures = {}
local function save(name, node)
	local x, y, wide, high = W.layout(me, node)
	table.insert(pictures, { name = name, x = x, y = y, w = wide, h = high, tree = tree(node) })
end
local gui = nil
local function screen(wide, high)
	-- the same way Screens does it
	local part = w:find(me, w.workspace, function(n)
		return n.attrs.Kind == "tv"
	end)
	local env = { Instance = nil }
	local g = me.make("SurfaceGui")
	g.SizingMode = E.SurfaceGuiSizingMode.FixedSize
	g.CanvasSize = rb.Vector2.new(wide, high)
	g.Parent = see(me, me.player):FindFirstChild("PlayerGui")
	return g
end
local Paint, Channels, Apps, Films, Arcade, Ui = w:module(me, "Paint"), w:module(me, "Channels"), w:module(me, "Apps"), w:module(me, "Films"), w:module(me, "Arcade"), w:module(me, "Ui")
local function fail(name, e)
	print("PROBLEM in " .. name .. ": " .. tostring(e):sub(1, 400))
end
if what == "tv" then
	for i, channel in Channels.list do
		for _, t in { 4, 21, 47.5 } do
			local g = screen(560, 315)
			local ok, e = pcall(function()
				local pad = Paint.pad(g, 16 / 9, "#000000")
				local update = channel.make(pad)
				if update then
					for k = 0, 40 do
						update(t - 2 + k * 0.05)
					end
				end
				save(i .. " " .. channel.name .. " " .. t .. "s", nodeOf[g])
			end)
			if not ok then
				fail(channel.name, e)
			end
			g:Destroy()
		end
	end
elseif what == "film" then
	for which = 1, #Films.names do
		local long = Films.seconds(which)
		for k = 0, 11 do
			local g = screen(800, 365)
			local ok, e = pcall(function()
				local pad = Paint.pad(g, 2.19, "#000000")
				local play = Films.play(pad, which)
				local t = long * (k + 0.5) / 12
				play(t - 0.5)
				play(t)
				save(which .. " " .. Films.names[which] .. " " .. math.floor(t) .. "s", nodeOf[g])
			end)
			if not ok then
				fail(Films.names[which], e)
			end
			g:Destroy()
		end
	end
elseif what == "pc" then
	for i, app in Apps.pc do
		for _, t in { 3, 33 } do
			local g = screen(420, 280)
			local ok, e = pcall(function()
				local pad = Paint.pad(g, 1.5, "#000000")
				local update = app(pad)
				for k = 0, 40 do
					if update then
						update(t - 2 + k * 0.05)
					end
				end
				save("pc " .. i .. " " .. t .. "s", nodeOf[g])
			end)
			if not ok then
				fail("pc " .. i, e)
			end
			g:Destroy()
		end
	end
	local done = {}
	for _, n in w:findAll(me, w.workspace, function(q)
		return q.attrs.Kind and q.attrs.Kind ~= "tv" and q.attrs.Kind ~= "pc" and q.attrs.Kind ~= "cinema"
	end) do
		local kind = n.attrs.Kind
		done[kind] = (done[kind] or 0) + 1
		local most = if kind == "canvas" then 26 else 5
		if done[kind] <= most then
			local size = get(me, n, "Size")
			local high = if n.attrs.Face == "Top" then size.Z else size.Y
			local shape = ({ gym = 2.2, board = 2, arcade = 1 })[kind] or size.X / high
			local g = screen(420, math.floor(420 / shape))
			local ok, e = pcall(function()
				local pad = Paint.pad(g, shape, "#000000")
				local update
				if kind == "fish" then
					local swim = Channels.ocean(pad, true)
					update = function(t) swim(t, nil) end
				else
					update = Apps[kind](pad, see(me, n))
				end
				for k = 0, 20 do
					if update then
						update(w.time + 1.75e9 + k * 0.05)
					end
				end
				save(kind .. " " .. done[kind] .. " " .. tostring(n.attrs.Seed or n.attrs.Game or ""), nodeOf[g])
			end)
			if not ok then
				fail(kind, e)
			end
			g:Destroy()
		end
	end
elseif what == "game" then
	for which = 1, 3 do
		local ok, e = pcall(function()
			Arcade.open(which)
		end)
		if not ok then
			fail(which, e)
		end
		w:advance(0.9, 1 / 30)
		save("game " .. which .. " start", Ui.screen and nodeOf[Ui.screen])
		w:key(me, "Space", true)
		w:key(me, "Space", false)
		for k = 1, 5 do
			for _, key in if which == 1 then { "Left", "Right", "Right", "A", "D" } else { "Space", "Space", "Space" } do
				w:key(me, key, true)
				w:advance(if which == 1 then 0.4 else 0.55, 1 / 30)
				w:key(me, key, false)
			end
			if which == 3 then
				-- pop the biggest groups
				for _, b in w:findAll(me, nodeOf[Ui.screen], function(n)
					return n.class == "TextButton" and get(me, n, "Text") == "" and get(me, n, "Visible") and #n.children == 1
				end) do
					w:tap(me, b)
					break
				end
			end
			if k == 1 or k == 5 then
				save("game " .. which .. " " .. k, nodeOf[Ui.screen])
			end
		end
		pcall(Ui.close)
		w:advance(0.5, 0.1)
	end
elseif what == "bay" then
	-- the boards of Dream Bay
	local Boards = w:module(me, "Boards")
	local done = {}
	for _, n in w:findAll(me, w.workspace, function(q)
		return ({ trips = 1, flights = 1, radar = 1, bowl = 1, laps = 1, match = 1 })[q.attrs.Kind or ""] ~= nil
	end) do
		local kind = n.attrs.Kind
		done[kind] = (done[kind] or 0) + 1
		if done[kind] <= (if kind == "trips" then 6 elseif kind == "flights" then 3 else 1) then
			local size = get(me, n, "Size")
			local wide = if n.attrs.Face == "Left" or n.attrs.Face == "Right" then size.Z else size.X
			local shape = wide / size.Y
			local part = see(me, n)
			if kind == "bowl" then
				part:SetAttribute("Player", "Sam")
				part:SetAttribute("Throws", "7,3,10,9,0,4")
			elseif kind == "laps" then
				for i, row in { { "Sam", 21.4 }, { "Lina", 22.9 }, { "Omar", 24.1 } } do
					part:SetAttribute("Name" .. i, row[1])
					part:SetAttribute("Time" .. i, row[2])
				end
			elseif kind == "match" then
				part:SetAttribute("Left", 3)
				part:SetAttribute("Right", 2)
			end
			local g = screen(420, math.floor(420 / shape))
			local ok, e = pcall(function()
				local pad = Paint.pad(g, shape, "#000000")
				local update = Boards[kind](pad, part)
				for k = 0, 20 do
					update(w.time + 1.75e9 + k * 0.05)
				end
				save(kind .. " " .. done[kind], nodeOf[g])
			end)
			if not ok then
				fail(kind, e)
			end
			g:Destroy()
		end
	end
	-- both pages of the map
	pcall(Ui.show, "map", { token = 1 })
	w:advance(0.6, 0.05)
	save("map 1", nodeOf[Ui.screen])
	for _, b in w:findAll(me, nodeOf[Ui.screen], function(n)
		return n.class == "TextButton"
	end) do
		for _, l in b.children do
			if l.class == "TextLabel" and get(me, l, "Text") == "Dream Bay" then
				w:tap(me, b)
			end
		end
	end
	w:advance(0.6, 0.05)
	save("map 2", nodeOf[Ui.screen])
	pcall(Ui.close)
	w:advance(0.4, 0.1)
	-- the windows of the bowling lane, the claw machine and the telescope
	local city = w:find(w.server, w.workspace, function(n)
		return n.props.Name == "DreamCity"
	end)
	local function first(use)
		return w:find(w.server, city, function(n)
			return n.attrs.Use == use
		end)
	end
	for _, use in { "bowl", "claw", "telescope" } do
		local node = first(use)
		local cf = get(w.server, node, "CFrame")
		for _, out in { rb.Vector3.new(4, 0, 0), rb.Vector3.new(-4, 0, 0), rb.Vector3.new(0, 0, 4), rb.Vector3.new(0, 0, -4) } do
			w:put(me, rb.CFrame.new(cf.Position + out))
			w:advance(1, 0.1)
			local prompt = w:find(w.server, node, function(n)
				return n.class == "ProximityPrompt"
			end)
			if prompt and w:press(me, prompt) then
				w:advance(1.4, 0.05)
				if #w:findAll(me, nodeOf[Ui.screen], function(n)
					return ({ Bowling = 1, Telescope = 1 })[n.props.Name or ""] ~= nil or (n.class == "TextLabel" and n.props.Text == "Grab a toy!")
				end) > 0 then
					save("window " .. use, nodeOf[Ui.screen])
					break
				end
			end
		end
		w:advance(4, 0.1)
	end
elseif what == "ui" or what == "phone" then
	local Stories = w:module(me, "Stories")
	local function show(name, data, label)
		local ok, e = pcall(Ui.show, name, data)
		if not ok then
			fail(name, e)
		end
		w:advance(0.6, 0.05)
		save("ui " .. (label or name), nodeOf[Ui.screen])
		pcall(Ui.close)
		w:advance(0.4, 0.1)
	end
	Ui.toast("Welcome to Dream City! Walk up to anything and press the button that pops up.")
	w:advance(0.6, 0.05)
	save("ui start", nodeOf[Ui.screen])
	show("choose", { token = 1, title = "What would you like to drink?", options = { "Orange juice", "Mango juice", "Lemonade", "Hot chocolate", "Water", "Tea with mint" } })
	show("choose", { token = 1, title = "Which party shall we have today?", options = { "Garden Party", "Birthday Party", "Graduation Party", "Wedding Party" } }, "party")
	for _, m in w.messages do
		if m.name == "Show" then
			print(m.args[1])
		end
	end
	show("map", { token = 1 })
	-- the page of the other city
	pcall(Ui.show, "map", { token = 1 })
	w:advance(0.5, 0.05)
	for _, b in w:findAll(me, nodeOf[Ui.screen], function(n)
		return n.class == "TextButton" and n.props.Name == "City2"
	end) do
		w:tap(me, b)
	end
	w:advance(0.5, 0.05)
	save("ui map 2", nodeOf[Ui.screen])
	pcall(Ui.close)
	w:advance(0.4, 0.1)
	show("claw", { token = 1 })
	show("sleep", {})
	if what == "phone" then
		local longest = 1
		for i, book in Stories.books do
			for _, text in book.pages do
				if #text > #Stories.books[longest].pages[1] and text == book.pages[1] then
					longest = i
				end
			end
		end
		show("book", { index = longest })
		show("letter", { index = 1 })
		show("quiz", { token = 1, title = "Science", question = "Which planet is the closest one to the Sun?", options = { "Mercury", "The planet Venus", "Mars", "Jupiter" } })
		show("certificate", { text = "for being kind to everybody in the office" })
		show("waiting", { title = "Sky Train", till = w.time + 1.75e9 + 23 })
		for which = 1, 3 do
			pcall(Arcade.open, which)
			w:advance(0.9, 1 / 30)
			save("game " .. which, nodeOf[Ui.screen])
			w:key(me, "Space", true)
			w:key(me, "Space", false)
			w:advance(1.2, 1 / 30)
			save("game " .. which .. " play", nodeOf[Ui.screen])
			pcall(Ui.close)
			w:advance(0.5, 0.1)
		end
	end
end
fs.writeFile("out/test/draw_" .. what .. ".json", serde.encode("json", pictures))
print("pictures", #pictures, "errors", #w.errors)
for _, e in w.errors do
	print("ERROR", e)
end
for _, e in w.warnings do
	print("WARN", e)
end
