--!strict
-- DREAM CITY: computers, gym screens, school boards, arcade machines and paintings.
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Clock = require(ReplicatedStorage:WaitForChild("DreamCity").Clock)
local Paint = require(script.Parent.Paint)

local chance, loop, ease, mix = Paint.chance, Paint.loop, Paint.ease, Paint.mix
type Pad = Paint.Pad

local Apps = {}

-- Computers ----------------------------------------------------------------------------------
local function desktop(pad: Pad, title: string, back: string): Pad
	local w = pad.w
	Paint.box(pad, 0, 0, w, 100, back, { to = "#1d2b53" })
	Paint.box(pad, 0, 93, w, 7, "#10172e")
	for i, c in { "#4cc9f0", "#f72585", "#ffd166", "#80ed99" } do
		Paint.box(pad, 2 + (i - 1) * 7, 94.4, 4.6, 4.4, c, { round = 0.25 })
	end
	local clock = Paint.text(pad, w - 20, 94.2, 18, 4.6, "", "#ffffff", { plain = true })
	clock:SetAttribute("Clock", true)
	Paint.box(pad, 6, 6, w - 12, 82, "#ffffff", { round = 0.03 })
	Paint.box(pad, 6, 6, w - 12, 8, "#dfe4ee", { round = 0.25 })
	for i, c in { "#ff5f57", "#febc2e", "#28c840" } do
		Paint.dot(pad, 6 + i * 4.4, 10, 2.8, c)
	end
	Paint.text(pad, w * 0.25, 7.6, w * 0.5, 4.8, title, "#38435c")
	return pad
end

local apps: { (pad: Pad) -> (t: number) -> () } = {}
apps[1] = function(pad)
	desktop(pad, "Mail", "#4361ee")
	local w = pad.w
	Paint.box(pad, 6, 14, w * 0.36, 74, "#f3f5fb")
	local rows = {}
	for i, mail in { { "Grandma", "Sunday lunch?" }, { "Bean and Dream", "Your free cookie" }, { "Sunrise School", "Sports day is here" }, { "The Lift", "I miss you" }, { "Button", "Meow." } } do
		local y = 16 + (i - 1) * 13.6
		rows[i] = Paint.box(pad, 7.4, y, w * 0.36 - 2.8, 12.4, "#ffffff", { round = 0.12 })
		Paint.dot(pad, 14, y + 6.2, 7, ({ "#ff9f1c", "#8d5b3e", "#ffd166", "#4cc9f0", "#8d96a8" })[i])
		Paint.text(pad, 19.6, y + 1.6, w * 0.36 - 16, 4.6, mail[1], "#27304a", { left = true })
		Paint.text(pad, 19.6, y + 6.8, w * 0.36 - 16, 3.8, mail[2], "#66718c", { plain = true, left = true })
	end
	local x = w * 0.36 + 11
	local head = Paint.text(pad, x, 18, w - x - 10, 7, "", "#27304a", { left = true })
	local body = Paint.text(pad, x, 29, w - x - 10, 44, "", "#4b566f", { plain = true, left = true, TextYAlignment = Enum.TextYAlignment.Top })
	Paint.box(pad, x, 77, 26, 8, "#4361ee", { round = 0.3 })
	Paint.text(pad, x + 2, 78.6, 22, 4.8, "Reply", "#ffffff")
	local letters = {
		{ "Sunday lunch?", "My dear, I am making the big pot of kabsa. Bring your friends. Bring all of them. There is always too much rice." },
		{ "Your free cookie", "You bought ten coffees! The next cookie is on us. Come before the Baker Ben eats it." },
		{ "Sports day is here", "Please bring sports shoes and a bottle of water. The teachers will run too. Do not laugh." },
		{ "I miss you", "You took the stairs today. Was it something I said? Ding. Your lift." },
		{ "Meow.", "Meow meow. Meow? Meow. (Translation: the fish shop is open.)" },
	}
	return function(t)
		local n = math.floor(t / 7) % 5 + 1
		for i, row in rows do
			row.BackgroundColor3 = Paint.hex(if i == n then "#dbe4ff" else "#ffffff")
		end
		head.Text, body.Text = letters[n][1], letters[n][2]
	end
end
local CODE: { { { any } } } = {
	{ { 0, "local", 11, "#ff79c6" }, { 13, "city = Dream.new()", 38, "#f8f8f2" } },
	{ { 0, "city:build(\"tower\")", 38, "#8be9fd" } },
	{ { 0, "for", 7, "#ff79c6" }, { 9, "floor = 1, 10 do", 32, "#f8f8f2" } },
	{ { 6, "lift:goTo(floor)", 34, "#8be9fd" } },
	{ { 6, "print(\"Ding!\")", 30, "#50fa7b" } },
	{ { 0, "end", 7, "#ff79c6" } },
	{ { 0, "-- TODO: feed the cat", 44, "#6272a4" } },
	{ { 0, "city:open(\"9:00\")", 36, "#ffb86c" } },
}
apps[2] = function(pad)
	desktop(pad, "Code", "#7b2cbf")
	local w = pad.w
	Paint.box(pad, 6, 14, w - 12, 74, "#282a36")
	Paint.box(pad, 6, 14, 9, 74, "#21222c")
	local pieces = {}
	local long = 0
	for i, line in CODE do
		Paint.text(pad, 8, 17 + (i - 1) * 8.6, 5, 5, tostring(i), "#6272a4", { plain = true })
		for _, bit in line do
			local label = Paint.text(pad, 19 + bit[1], 16.6 + (i - 1) * 8.6, bit[3], 6, bit[2], bit[4], { left = true, Font = Enum.Font.Code })
			table.insert(pieces, { label = label, from = long, count = #(bit[2]) })
			long += #(bit[2])
		end
	end
	local cursor = Paint.box(pad, 19, 16.6, 0.8, 6, "#f8f8f2")
	return function(t)
		local typed = math.floor(t * 9) % (long + 60)
		for _, piece in pieces do
			piece.label.MaxVisibleGraphemes = math.clamp(typed - piece.from, 0, piece.count)
			if typed >= piece.from and typed <= piece.from + piece.count then
				cursor.Position = piece.label.Position + UDim2.fromScale(piece.label.Size.X.Scale * (typed - piece.from) / piece.count * 0.95, 0)
			end
		end
		cursor.Visible = t % 1 < 0.6
	end
end
apps[3] = function(pad)
	desktop(pad, "Numbers", "#2a9d8f")
	local w = pad.w
	local tiles = {}
	for i, name in { "Visitors", "Happy", "Cookies" } do
		local x = 10 + (i - 1) * (w - 20) / 3
		Paint.box(pad, x, 18, (w - 20) / 3 - 3, 19, ({ "#e0fbfc", "#fff3bf", "#ffe3e3" })[i], { round = 0.12 })
		Paint.text(pad, x + 3, 20, (w - 20) / 3 - 9, 4.8, name, "#5b6780", { plain = true, left = true })
		tiles[i] = Paint.text(pad, x + 3, 25.6, (w - 20) / 3 - 9, 9.6, "", "#1d3557", { left = true })
	end
	for i = 0, 4 do
		Paint.box(pad, 12, 44 + i * 9.6, w - 24, 0.4, "#dfe4ee")
	end
	local bars = {}
	for i = 1, 12 do
		bars[i] = Paint.box(pad, 13 + (i - 1) * (w - 26) / 12, 83, (w - 26) / 12 - 2.6, 10, if i % 2 == 0 then "#2a9d8f" else "#52b69a", { AnchorPoint = Vector2.new(0, 1), round = 0.12 })
	end
	return function(t)
		local n = math.floor(t / 6)
		local u = ease((t % 6) / 1.4)
		for i, bar in bars do
			local a, b = 8 + chance(i + n * 13) * 30, 8 + chance(i + (n + 1) * 13) * 30
			Paint.size(pad, bar, (w - 26) / 12 - 2.6, mix(a, b, u))
		end
		tiles[1].Text = tostring(1200 + math.floor(t) % 900)
		tiles[2].Text = 97 + math.floor(t / 5) % 3 .. "%"
		tiles[3].Text = tostring(340 + math.floor(t / 3) % 160)
	end
end
apps[4] = function(pad)
	desktop(pad, "House Designer", "#f4a261")
	local w = pad.w
	Paint.box(pad, 6, 14, w - 12, 74, "#eaf4ff")
	for i = 1, 14 do
		Paint.box(pad, 6 + i * (w - 12) / 15, 14, 0.25, 74, "#cfe0f5")
	end
	for i = 1, 7 do
		Paint.box(pad, 6, 14 + i * 9.2, w - 12, 0.25, "#cfe0f5")
	end
	local c = w / 2
	-- the house grows piece by piece, again and again
	local pieces = {
		Paint.box(pad, c - 48, 78, 96, 3, "#8ac926"),
		Paint.box(pad, c - 30, 50, 60, 28, "#fff1e0"),
		Paint.box(pad, c - 6, 62, 11, 16, "#9c6644", { round = 0.08 }),
		Paint.box(pad, c - 25, 56, 13, 11, "#8ecae6"),
		Paint.box(pad, c + 12, 56, 13, 11, "#8ecae6"),
		Paint.box(pad, c - 35, 43, 70, 7, "#e76f51", { round = 0.2 }),
		Paint.box(pad, c - 28, 36, 56, 7, "#e76f51", { round = 0.2 }),
		Paint.box(pad, c - 20, 29, 40, 7, "#e76f51", { round = 0.2 }),
		Paint.box(pad, c + 14, 22, 6, 12, "#b5523b"),
		Paint.box(pad, c + 40, 60, 3, 18, "#7f5539"),
		Paint.dot(pad, c + 41.5, 54, 17, "#52b788"),
		Paint.dot(pad, c - 42, 74, 9, "#52b788"),
	}
	local hand = Paint.bar(pad, c, 50, 3.4, 3.4, "#22223b", { Rotation = 45 })
	return function(t)
		local u = t % 20
		local n = math.floor(u / 1.1) + 1
		for i, piece in pieces do
			piece.Visible = i <= n
		end
		local now = pieces[math.clamp(n, 1, #pieces)]
		hand.Position = now.Position + UDim2.fromScale(now.Size.X.Scale * loop(u, 1.1) * 0.8, now.Size.Y.Scale * 0.6)
	end
end
apps[5] = function(pad)
	desktop(pad, "Team call", "#264653")
	local w = pad.w
	Paint.box(pad, 6, 14, w - 12, 74, "#1b1f2b")
	local people = {
		{ skin = "#f6d3b3", hair = "#6b4129", style = "long", shirt = "#e76f51" },
		{ skin = "#9c6a45", hair = "#1f1712", style = "short", shirt = "#2a9d8f" },
		{ skin = "#e0ac82", hair = "#8a6f9e", style = "hijab", shirt = "#5f4b8b" },
		{ skin = "#c68b5e", hair = "#2a1c14", style = "short", shirt = "#e9c46a" },
	}
	local tiles = {}
	local cw, ch = (w - 18) / 2, 32.6
	for i, person in people do
		local x, y = 8 + ((i - 1) % 2) * (cw + 2), 16 + math.floor((i - 1) / 2) * (ch + 2)
		local tile = Paint.group(pad, x, y, cw, ch, { ClipsDescendants = true })
		local ring = Paint.box(tile, 0, 0, cw, ch, "#ffd166")
		Paint.box(tile, 0.9, 0.9, cw - 1.8, ch - 1.8, ({ "#5a7fa8", "#8f7a5c", "#6f8f72", "#8a6a8f" })[i])
		tiles[i] = { ring = ring, move = Paint.person(tile, cw / 2, ch * 0.47, 13, person) }
	end
	Paint.dot(pad, w / 2, 84, 6, "#e63946")
	return function(t)
		local speaker = math.floor(chance(math.floor(t / 4)) * 4) + 1
		for i, tile in tiles do
			tile.ring.BackgroundColor3 = Paint.hex(if i == speaker then "#ffd166" else "#1b1f2b")
			tile.move(t, i == speaker)
		end
	end
end
Apps.pc = apps

-- Gym screens -------------------------------------------------------------------------------------
function Apps.gym(pad: Pad, part: BasePart): (t: number) -> ()
	local w = pad.w
	Paint.box(pad, 0, 0, w, 100, "#0c1424")
	Paint.text(pad, 6, 7, w * 0.5, 14, "DREAM GYM", "#ffd166", { left = true })
	local speed = Paint.text(pad, 6, 24, w * 0.4, 44, "", "#ffffff", { left = true })
	Paint.text(pad, 6, 70, w * 0.4, 12, "studs a second", "#8fa0c4", { plain = true, left = true })
	local time = Paint.text(pad, w * 0.5, 24, w * 0.46, 18, "", "#80ed99", { left = true })
	local far = Paint.text(pad, w * 0.5, 45, w * 0.46, 18, "", "#4cc9f0", { left = true })
	local hills = {}
	for i = 1, 14 do
		hills[i] = Paint.box(pad, 4 + (i - 1) * (w - 8) / 14, 97, (w - 8) / 14 - 1.4, 8, "#f72585", { AnchorPoint = Vector2.new(0, 1) })
	end
	return function(t)
		local s = part:GetAttribute("Speed") or 0
		local since = if s > 0 then t - (part:GetAttribute("Since") or t) else 0
		speed.Text = if s > 0 then tostring(s) else "GO!"
		time.Text = string.format("%02d:%02d", math.floor(since / 60), math.floor(since % 60))
		far.Text = math.floor(since * s) .. " studs"
		for i, hill in hills do
			Paint.size(pad, hill, (w - 8) / 14 - 1.4, 3 + 12 * chance(i + math.floor(since * s / 40)))
		end
	end
end

-- School boards ---------------------------------------------------------------------------------------
local DOODLES = { Maths = "3 + 4 = 7     9 x 9 = 81     1/2 + 1/4 = 3/4", English = "a  e  i  o  u     noun - verb - adjective", Science = "Sun > plant > rabbit > fox     H2O = water", History = "3000 BC . . . . 100 . . . . 1500 . . . . today", Music = "do  re  mi  fa  so  la  ti  do", Computers = "0 1 1 0   if > then > else   loop, loop, loop", Space = "Mercury  Venus  Earth  Mars  Jupiter  Saturn  Uranus  Neptune" }
function Apps.board(pad: Pad, part: BasePart): (t: number) -> ()
	local w = pad.w
	Paint.box(pad, 0, 0, w, 100, "#fdfdfb")
	Paint.box(pad, 0, 0, w, 17, "#1f3a5f")
	local subject = part:GetAttribute("Subject") or "School"
	Paint.text(pad, w * 0.03, 3, w * 0.6, 11, subject, "#ffffff", { left = true })
	local clock = Paint.text(pad, w * 0.8, 4, w * 0.17, 9, "", "#ffd166")
	local question = Paint.text(pad, w * 0.05, 24, w * 0.9, 44, "", "#1f3a5f")
	Paint.text(pad, w * 0.05, 78, w * 0.9, 9, DOODLES[subject] or "", "#d1495b", { plain = true })
	for i = 0, 7 do
		Paint.dot(pad, w * 0.05 + i * 5, 93, 3, ({ "#d1495b", "#edae49", "#00798c", "#30638e" })[i % 4 + 1])
	end
	return function()
		question.Text = part:GetAttribute("Question") or ""
		local hour = Clock.hour()
		clock.Text = string.format("%02d:%02d", math.floor(hour), math.floor(hour % 1 * 60))
	end
end

-- Arcade machines --------------------------------------------------------------------------------------
Apps.games = { "STAR CATCH", "CLOUD HOP", "BLOCK POP" }
function Apps.arcade(pad: Pad, part: BasePart): (t: number) -> ()
	local w = pad.w
	local which = part:GetAttribute("Game") or 1
	Paint.box(pad, 0, 0, w, 100, ({ "#10103a", "#3aa0e8", "#1d1030" })[which] or "#10103a", { to = ({ "#3b1c6b", "#c9f0ff", "#5b1a4a" })[which] or "#3b1c6b" })
	local things = {}
	for i = 1, 9 do
		if which == 1 then
			things[i] = Paint.bar(pad, 0, 0, 6, 6, "#ffe14d", { Rotation = 45 })
		elseif which == 2 then
			things[i] = Paint.box(pad, 0, 0, 22, 6, "#ffffff", { round = 0.5, AnchorPoint = Vector2.new(0.5, 0.5) })
		else
			things[i] = Paint.box(pad, 0, 0, 12, 12, ({ "#ff5e7a", "#ffd166", "#4cc9f0", "#80ed99" })[i % 4 + 1], { round = 0.2, AnchorPoint = Vector2.new(0.5, 0.5) })
		end
	end
	local hero = if which == 2 then Paint.dot(pad, 0, 0, 13, "#ff7a2f") else Paint.box(pad, 0, 0, 24, 8, "#ffffff", { round = 0.4, AnchorPoint = Vector2.new(0.5, 0.5) })
	hero.Visible = which ~= 3
	Paint.text(pad, 5, 9, w - 10, 20, Apps.games[which] or "PLAY", "#ffffff", { TextStrokeTransparency = 0.3 })
	local press = Paint.text(pad, 12, 82, w - 24, 11, "PRESS E", "#ffe14d", { TextStrokeTransparency = 0.3 })
	return function(t)
		for i, thing in things do
			local x = chance(i + 5) * (w - 16) + 8
			if which == 1 then
				Paint.move(pad, thing, x, 30 + loop(t + i * 1.3, 4 + chance(i) * 3) * 48)
			elseif which == 2 then
				Paint.move(pad, thing, x, 34 + (i * 9 + t * 8) % 46)
			else
				Paint.move(pad, thing, w / 2 + ((i - 1) % 3 - 1) * 14, 42 + math.floor((i - 1) / 3) * 14 + (if i == math.floor(t * 1.5) % 9 + 1 then -2 else 0))
				thing.BackgroundTransparency = if i == math.floor(t * 1.5) % 9 + 1 then 0.4 else 0
			end
		end
		Paint.move(pad, hero, w / 2 + math.sin(t * 1.1) * w * 0.3, if which == 2 then 66 - math.abs(math.sin(t * 2.6)) * 18 else 76)
		press.Visible = t % 1.2 < 0.8
	end
end

-- Paintings: twelve kinds of pictures, and every number gives other colours and shapes ------------------------------------
local function sunset(pad: Pad, c: (n: number) -> number): { GuiObject }
	local w = pad.w
	local all: { GuiObject } = { Paint.box(pad, 0, 0, w, 100, "#ff7b54", { to = "#ffd56b" }), Paint.dot(pad, w * (0.3 + 0.4 * c(1)), 48, 26, "#fff1b8") }
	table.insert(all, Paint.box(pad, 0, 58, w, 42, "#2a6f97", { to = "#12355b" }))
	for i = 1, 7 do
		table.insert(all, Paint.box(pad, w * (0.3 + 0.4 * c(1)) - 12 + c(i) * 10, 60 + i * 4.6, 8 + c(i + 3) * 12, 1.4, "#ffd56b", { round = 0.5 }))
	end
	table.insert(all, Paint.box(pad, w * (0.1 + 0.5 * c(4)), 66, 16, 4, "#5b2a1c", { round = 0.4 }))
	table.insert(all, Paint.box(pad, w * (0.1 + 0.5 * c(4)) + 7, 52, 1, 14, "#5b2a1c"))
	table.insert(all, Paint.box(pad, w * (0.1 + 0.5 * c(4)) + 8.4, 53, 7, 10, "#fffaf0", { round = 0.2 }))
	return all
end
local function mountains(pad: Pad, c: (n: number) -> number): { GuiObject }
	local w = pad.w
	local all: { GuiObject } = { Paint.box(pad, 0, 0, w, 100, "#bde0fe", { to = "#fefae0" }), Paint.dot(pad, w * 0.8, 18, 13, "#ffb703") }
	for i = 1, 4 do
		local x, s = w * (0.05 + 0.28 * (i - 1)) + c(i) * 8, 34 + c(i + 5) * 14
		table.insert(all, Paint.bar(pad, x, 70, s, s, if i % 2 == 0 then "#5c7c8a" else "#6f93a3", { Rotation = 45 }))
		table.insert(all, Paint.bar(pad, x, 70 - s * 0.53, s * 0.24, s * 0.24, "#ffffff", { Rotation = 45 }))
	end
	table.insert(all, Paint.box(pad, 0, 68, w, 32, "#74a57f"))
	for i = 1, 8 do
		local x = c(i + 20) * w * 0.94
		table.insert(all, Paint.box(pad, x + 2, 82 + c(i) * 8, 1.4, 6, "#6b4a2f"))
		table.insert(all, Paint.dot(pad, x + 2.7, 80 + c(i) * 8, 8, "#3a7d44"))
	end
	return all
end
local function vase(pad: Pad, c: (n: number) -> number): { GuiObject }
	local w = pad.w
	local tone = { "#cdb4db", "#ffc8dd", "#a2d2ff", "#d8f3dc" }
	local all: { GuiObject } = { Paint.box(pad, 0, 0, w, 100, tone[math.floor(c(9) * 4) + 1]), Paint.box(pad, 0, 80, w, 20, "#b08968") }
	for i = 1, 7 do
		local x, y = w / 2 + (i - 4) * w * 0.075, 26 + math.abs(i - 4) * 5 + c(i) * 8
		table.insert(all, Paint.box(pad, x - 0.5, y, 1, 62 - y, "#2d6a4f"))
		local petal = ({ "#ef476f", "#ffd166", "#ffffff", "#7b2cbf", "#ff9f1c" })[math.floor(c(i + 7) * 5) + 1]
		for k = 0, 4 do
			local a = k / 5 * 2 * math.pi
			table.insert(all, Paint.dot(pad, x + math.cos(a) * 3, y + math.sin(a) * 3, 4.6, petal))
		end
		table.insert(all, Paint.dot(pad, x, y, 3.4, "#7f4f24"))
	end
	table.insert(all, Paint.box(pad, w / 2 - 10, 58, 20, 27, "#457b9d", { round = 0.3 }))
	table.insert(all, Paint.box(pad, w / 2 - 10, 68, 20, 3, "#f1faee"))
	return all
end
local function skyline(pad: Pad, c: (n: number) -> number): { GuiObject }
	local w = pad.w
	local all: { GuiObject } = { Paint.box(pad, 0, 0, w, 100, "#1d2671", { to = "#c33764" }), Paint.dot(pad, w * 0.75, 20, 14, "#fdf0d5") }
	for i = 0, 7 do
		local tall = 24 + c(i) * 46
		table.insert(all, Paint.box(pad, i * w / 8 + 0.6, 100 - tall, w / 8 - 1.2, tall, if i % 2 == 0 then "#14213d" else "#22305c"))
		for k = 1, 5 do
			if c(i * 9 + k) > 0.4 then
				table.insert(all, Paint.box(pad, i * w / 8 + 2 + c(k + i) * (w / 8 - 6), 100 - tall + 3 + k * 5, 2, 2.4, "#ffd166"))
			end
		end
	end
	return all
end
local function shapes(pad: Pad, c: (n: number) -> number): { GuiObject }
	local w = pad.w
	local all: { GuiObject } = { Paint.box(pad, 0, 0, w, 100, "#fffaf0") }
	local tone = { "#e63946", "#f4a261", "#2a9d8f", "#264653", "#e9c46a", "#457b9d" }
	for i = 1, 10 do
		local s = 12 + c(i) * 26
		local x, y = s / 2 + c(i + 11) * (w - s), s / 2 + c(i + 23) * (100 - s)
		if c(i + 31) > 0.5 then
			table.insert(all, Paint.dot(pad, x, y, s, tone[i % 6 + 1], { BackgroundTransparency = 0.12 }))
		else
			table.insert(all, Paint.bar(pad, x, y, s, s * 0.62, tone[i % 6 + 1], { BackgroundTransparency = 0.12 }))
		end
	end
	return all
end
local function balloonDay(pad: Pad, c: (n: number) -> number): { GuiObject }
	local w = pad.w
	local all: { GuiObject } = { Paint.box(pad, 0, 0, w, 100, "#8ecae6", { to = "#e8f8ff" }), Paint.oval(pad, w / 2, 104, w * 1.3, 40, "#90be6d") }
	for i = 1, 3 do
		local x, y, s = w * (0.2 + 0.3 * (i - 1)), 26 + c(i) * 26, 18 + c(i + 4) * 10
		local tone = ({ "#e63946", "#ffb703", "#9b5de5", "#06d6a0" })[math.floor(c(i + 8) * 4) + 1]
		table.insert(all, Paint.dot(pad, x, y, s, tone))
		table.insert(all, Paint.oval(pad, x, y, s * 0.36, s, "#ffffff", { BackgroundTransparency = 0.35 }))
		table.insert(all, Paint.box(pad, x - s * 0.13, y + s * 0.62, s * 0.26, s * 0.2, "#7f5539", { round = 0.2 }))
	end
	return all
end
local function catPicture(pad: Pad, c: (n: number) -> number): { GuiObject }
	local w = pad.w
	local fur = ({ "#8d96a8", "#e09f3e", "#33343a", "#f0e4d0" })[math.floor(c(1) * 4) + 1]
	local x = w / 2
	return {
		Paint.box(pad, 0, 0, w, 100, ({ "#ffadad", "#caffbf", "#a0c4ff", "#fdffb6" })[math.floor(c(2) * 4) + 1]),
		Paint.bar(pad, x - 15, 32, 16, 16, fur, { Rotation = 45 }),
		Paint.bar(pad, x + 15, 32, 16, 16, fur, { Rotation = 45 }),
		Paint.oval(pad, x, 92, 50, 60, fur),
		Paint.oval(pad, x, 50, 48, 42, fur),
		Paint.dot(pad, x - 10, 47, 10, "#ffffff"),
		Paint.dot(pad, x + 10, 47, 10, "#ffffff"),
		Paint.dot(pad, x - 9, 47, 5.4, "#1b1b1d"),
		Paint.dot(pad, x + 9, 47, 5.4, "#1b1b1d"),
		Paint.oval(pad, x, 57, 6, 4, "#ff8fa3"),
		Paint.box(pad, x - 26, 58, 16, 0.7, "#ffffff"),
		Paint.box(pad, x + 10, 58, 16, 0.7, "#ffffff"),
		Paint.box(pad, x - 25, 62, 15, 0.7, "#ffffff"),
		Paint.box(pad, x + 10, 62, 15, 0.7, "#ffffff"),
		Paint.oval(pad, x, 65, 8, 2, "#7a3b3b"),
	}
end
local PICTURES = { sunset, vase, skyline, mountains, catPicture, shapes, balloonDay }
function Apps.canvas(pad: Pad, part: BasePart): (t: number) -> ()
	local seed = -1
	local pieces: { GuiObject } = {}
	return function(t)
		local now = part:GetAttribute("Seed") or 1
		if now ~= seed then
			seed = now
			for _, piece in pieces do
				piece:Destroy()
			end
			pieces = PICTURES[(now * 3 + math.floor(now / 7)) % #PICTURES + 1](pad, function(n)
				return chance(n + now * 17)
			end)
		end
		-- a new picture appears stroke by stroke
		local since = part:GetAttribute("Since")
		local ready = if since then math.floor((t - since) * 7) else 999
		for i, piece in pieces do
			piece.Visible = i <= ready
		end
	end
end

Apps.name = Players.LocalPlayer.DisplayName
return Apps
