--!strict
-- DREAM CITY: ten TV channels. Every programme is drawn by the script and made up for this city.
-- A channel gets a pad to draw on and returns a function that moves the picture. t is the same on every device, so everybody watches the same thing.
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Clock = require(ReplicatedStorage:WaitForChild("DreamCity").Clock)
local Paint = require(script.Parent.Paint)

local chance, loop, ease, mix = Paint.chance, Paint.loop, Paint.ease, Paint.mix
type Pad = Paint.Pad
export type Channel = { name: string, make: (pad: Pad) -> (t: number) -> () }

local function pickFrom<T>(list: { T }, t: number, seconds: number): T
	return list[math.floor(t / seconds) % #list + 1]
end
local function clockWords(): string
	local hour = Clock.hour()
	return string.format("%02d:%02d", math.floor(hour), math.floor(hour % 1 * 60))
end

-- 1 News ------------------------------------------------------------------------------------
local HEADLINES = {
	"Button the cat rides the tower lift for the 100th time",
	"New ice cream flavour at Scoops: Moon Mint",
	"School choir wins the golden star",
	"Lost balloon found on top of the big wheel",
	"Bakery sells out of cinnamon rolls before breakfast",
	"Ducks in Sunset Park ask for more bread, politely",
}
local function news(pad: Pad): (number) -> ()
	local w = pad.w
	Paint.box(pad, 0, 0, w, 70, "#16407a", { to = "#0b2245" })
	for i = 0, 15 do
		local tall = 14 + chance(i) * 30
		Paint.box(pad, i * w / 16 + 0.6, 60 - tall, w / 16 - 1.2, tall + 10, "#1f5294")
		for k = 0, 2 do
			if chance(i * 7 + k) > 0.35 then
				Paint.box(pad, i * w / 16 + 2 + k * 2.6, 63 - tall + chance(i + k * 3) * (tall - 8), 1.5, 2, "#ffe08a")
			end
		end
	end
	Paint.box(pad, w * 0.7, 9, w * 0.25, 30, "#0b2245", { round = 0.08 })
	local picture = Paint.text(pad, w * 0.71, 11, w * 0.23, 26, "", "#ffd166")
	local reader = Paint.person(pad, w * 0.4, 36, 24, { skin = "#e0ac82", hair = "#2a1c14", style = "short", shirt = "#25324d", tie = "#c0392b" })
	Paint.box(pad, 0, 66, w, 12, "#c9ced8", { to = "#8e97a8" })
	Paint.box(pad, 0, 78, w, 14, "#ffffff")
	Paint.box(pad, 0, 78, w * 0.17, 14, "#d62839")
	Paint.text(pad, w * 0.01, 80, w * 0.15, 10, "LIVE", "#ffffff")
	local line = Paint.text(pad, w * 0.19, 79.5, w * 0.79, 11, "", "#17213a", { left = true })
	Paint.box(pad, 0, 92, w, 8, "#0b1730")
	local ticker = Paint.text(pad, 0, 93, w * 2.2, 6, "DREAM NEWS   *   Sunny Fair is open every day   *   The train leaves every 44 seconds   *   Please walk, do not run, in the school corridor", "#ffd166", { plain = true, left = true })
	Paint.box(pad, w * 0.83, 92, w * 0.17, 8, "#d62839")
	local clock = Paint.text(pad, w * 0.84, 92.8, w * 0.15, 6.4, "", "#ffffff")
	return function(t)
		local text = pickFrom(HEADLINES, t, 8)
		line.Text = text
		picture.Text = "DREAM\nNEWS"
		clock.Text = clockWords()
		Paint.move(pad, ticker, mix(w, -w * 2.2, loop(t, 32)), 93)
		reader(t, t % 8 < 6.6)
	end
end

-- 2 Football -----------------------------------------------------------------------------------
local PLACES = { { 0.08, 0.5 }, { 0.24, 0.24 }, { 0.24, 0.76 }, { 0.42, 0.36 }, { 0.42, 0.66 } }
local function football(pad: Pad): (number) -> ()
	local w = pad.w
	for i = 0, 9 do
		Paint.box(pad, i * w / 10, 14, w / 10 + 0.2, 86, if i % 2 == 0 then "#3f9b4a" else "#48a954")
	end
	local white = "#eef7ee"
	Paint.box(pad, 4, 18, w - 8, 0.8, white)
	Paint.box(pad, 4, 95, w - 8, 0.8, white)
	Paint.box(pad, 4, 18, 0.8, 77.8, white)
	Paint.box(pad, w - 4.8, 18, 0.8, 77.8, white)
	Paint.box(pad, w / 2 - 0.4, 18, 0.8, 77, white)
	local ring = Paint.dot(pad, w / 2, 56.5, 22, white, { BackgroundTransparency = 1 })
	local stroke = Instance.new("UIStroke")
	stroke.Color, stroke.Thickness = Paint.hex(white), 2
	stroke.Parent = ring
	for _, x in { 1, w - 4.6 } do
		Paint.box(pad, x, 47, 3.6, 19, white)
	end
	Paint.box(pad, 0, 0, w, 14, "#101a30")
	local score = Paint.text(pad, w * 0.04, 2, w * 0.66, 10, "", "#ffffff", { left = true })
	local timer = Paint.text(pad, w * 0.76, 2.4, w * 0.2, 9, "", "#ffd166")
	local dots = {}
	for i = 1, 10 do
		dots[i] = Paint.dot(pad, 0, 0, 6.4, if i <= 5 then "#d62839" else "#2a6fd6")
		Paint.dot({ frame = dots[i], w = 6.4, h = 6.4 }, 3.2, 3.2, 3, "#f1c9a5")
	end
	local ball = Paint.dot(pad, 0, 0, 3, "#ffffff")
	local cheer = Paint.text(pad, w * 0.2, 38, w * 0.6, 30, "GOAL!", "#ffe14d", { TextStrokeTransparency = 0 })
	local function where(i: number, t: number): (number, number)
		local side = if i <= 5 then 1 else -1
		local p = PLACES[(i - 1) % 5 + 1]
		local x = (if side == 1 then p[1] else 1 - p[1]) + 0.05 * math.sin(t * 0.7 + i * 1.3) + (if (i - 1) % 5 > 2 then side * 0.16 * (0.5 + 0.5 * math.sin(t * 0.21 + i)) else 0)
		return x * w, 18 + 77 * (p[2] + 0.09 * math.cos(t * 0.9 + i * 2.1))
	end
	return function(t)
		local match = t % 180
		local goals = { 0, 0 }
		for g = 0, 4 do
			if match > g * 36 + 33.5 then
				local s = if chance(g + math.floor(t / 180) * 5) > 0.45 then 1 else 2
				goals[s] += 1
			end
		end
		score.Text = "LIONS  " .. goals[1] .. " : " .. goals[2] .. "  FALCONS"
		timer.Text = string.format("%02d:%02d", math.floor(match / 2), math.floor(match * 30 % 60))
		for i = 1, 10 do
			local x, y = where(i, t)
			Paint.move(pad, dots[i], x, y)
		end
		local u = match % 36
		if u > 31.5 then
			-- a shot at the goal
			local g = math.floor(match / 36)
			local right = chance(g + math.floor(t / 180) * 5) > 0.45
			local fromX, fromY = where(if right then 5 else 10, t)
			local go = ease((u - 31.5) / 1.6)
			Paint.move(pad, ball, mix(fromX, if right then w - 3 else 3, go), mix(fromY, 56, go))
		else
			local step = math.floor(match / 1.5)
			local a = math.floor(chance(step) * 10) + 1
			local b = math.floor(chance(step + 1) * 10) + 1
			local ax, ay = where(a, t)
			local bx, by = where(b, t)
			local go = ease((match / 1.5 % 1) * 1.6 - 0.5)
			Paint.move(pad, ball, mix(ax, bx, go) + 3, mix(ay, by, go) + 2)
		end
		cheer.Visible = u > 33.2
		cheer.Rotation = math.sin(t * 9) * 4
	end
end

-- 3 Cooking ----------------------------------------------------------------------------------------
local STEPS = { "Slice the tomatoes", "Into the pan they go", "Stir, stir, stir", "A little basil. Done!" }
local function kitchen(pad: Pad): (number) -> ()
	local w = pad.w
	Paint.box(pad, 0, 0, w, 100, "#f6e3c5")
	for i = 0, 11 do
		for k = 0, 3 do
			if (i + k) % 2 == 0 then
				Paint.box(pad, i * w / 12, k * 14, w / 12, 14, "#f1d8b0")
			end
		end
	end
	Paint.box(pad, w * 0.06, 8, w * 0.3, 2.4, "#a9713f")
	for i, c in { "#d8432b", "#4f9a4a", "#ffb52e", "#7a3f8f" } do
		Paint.box(pad, w * 0.05 + i * 11, -1 + 1, 7, 8.2, c, { round = 0.2 })
	end
	local chef = Paint.person(pad, w * 0.74, 40, 25, { skin = "#c68b5e", hair = "#3a241a", style = "chef", shirt = "#ffffff" })
	Paint.oval(pad, w * 0.74 - 4, 45.4, 9, 3, "#3a241a")
	Paint.oval(pad, w * 0.74 + 4, 45.4, 9, 3, "#3a241a")
	Paint.box(pad, 0, 72, w, 28, "#7c8aa0", { to = "#5b677c" })
	Paint.box(pad, w * 0.12, 70, w * 0.42, 5, "#2b2f38", { round = 0.3 })
	local pieces = {}
	for i = 1, 9 do
		pieces[i] = Paint.dot(pad, 0, 0, 6, if i % 3 == 0 then "#4f9a4a" else "#d8432b")
	end
	local steam = {}
	for i = 1, 6 do
		steam[i] = Paint.dot(pad, 0, 0, 8, "#ffffff", { BackgroundTransparency = 0.6 })
	end
	Paint.box(pad, w * 0.14, 58, w * 0.36, 12, "#33363f", { round = 0.35 })
	Paint.box(pad, w * 0.485, 60, w * 0.12, 3.6, "#1f2127", { round = 0.5 })
	local spoon = Paint.group(pad, w * 0.32, 44, 6, 34, { AnchorPoint = Vector2.new(0.5, 0.5) })
	Paint.box(spoon, 2.2, 0, 1.6, 28, "#c98f4e", { round = 0.5 })
	Paint.oval(spoon, 3, 29, 6, 8, "#c98f4e")
	local label = Paint.box(pad, w * 0.05, 82, w * 0.62, 13, "#ffffff", { round = 0.25 })
	label.ZIndex = 2
	local words = Paint.text(pad, w * 0.07, 84, w * 0.58, 9, "", "#8a3f1f", { left = true, ZIndex = 3 })
	return function(t)
		local u = t % 26
		local step = math.clamp(math.floor(u / 6.5) + 1, 1, 4)
		words.Text = step .. ". " .. STEPS[step]
		for i, piece in pieces do
			local x = w * 0.17 + chance(i) * w * 0.28
			if step == 1 then
				Paint.move(pad, piece, w * 0.18 + i * 5.6, 54 - math.abs(math.sin(t * 5 + i)) * 4)
			elseif step == 2 then
				local fall = ease(math.clamp((u - 6.5) * 1.4 - i * 0.45, 0, 1))
				Paint.move(pad, piece, mix(w * 0.18 + i * 5.6, x, fall), mix(54, 57, fall) - math.sin(fall * math.pi) * 26)
			else
				Paint.move(pad, piece, x + math.sin(t * 3 + i) * 5, 56.5 + math.cos(t * 4 + i * 2) * 1.4)
			end
			piece.Visible = step < 4 or i % 3 == 0
		end
		for i, puff in steam do
			local rise = loop(t + i * 0.55, 3.3)
			Paint.move(pad, puff, w * (0.18 + 0.05 * i) + math.sin(t + i) * 3, 54 - rise * 40)
			puff.BackgroundTransparency = if step > 1 then 0.55 + rise * 0.45 else 1
		end
		spoon.frame.Visible = step == 3
		spoon.frame.Rotation = math.sin(t * 3) * 22
		Paint.move(pad, spoon.frame, w * 0.32 + math.sin(t * 3) * 14, 42)
		chef(t, u % 6.5 < 4)
	end
end

-- 4 Space --------------------------------------------------------------------------------------------
local FACTS = {
	"All the other planets would fit inside Jupiter",
	"A day on Venus is longer than its year",
	"The footprints on the Moon will stay for millions of years",
	"Saturn is so light that it could float in water",
	"Light from the Sun needs 8 minutes to reach us",
}
local function space(pad: Pad): (number) -> ()
	local w = pad.w
	Paint.box(pad, 0, 0, w, 100, "#0a0f2b", { to = "#25164d" })
	local stars = {}
	for i = 1, 46 do
		stars[i] = Paint.dot(pad, 0, 0, 0.7 + chance(i) * 1.1, "#ffffff")
	end
	local planet = Paint.dot(pad, w * 0.76, 36, 34, "#e2a65a", { to = "#a85f3a" })
	for i, y in { 10, 17, 24 } do
		Paint.box({ frame = planet, w = 34, h = 34 }, if i == 2 then 1 else 3.6, y - 1.4, if i == 2 then 32 else 26.8, 2.6, "#f0c07c", { round = 0.5, BackgroundTransparency = 0.4 })
	end
	Paint.oval(pad, w * 0.76, 38, 60, 4.4, "#f6dca8", { BackgroundTransparency = 0.25, Rotation = -14 })
	local moon = Paint.dot(pad, w * 0.2, 24, 11, "#dfe3ee")
	Paint.dot({ frame = moon, w = 11, h = 11 }, 3.6, 4, 2.4, "#c1c7d6")
	Paint.dot({ frame = moon, w = 11, h = 11 }, 7.4, 7, 3, "#c1c7d6")
	local ship = Paint.group(pad, 0, 0, 40, 20, { AnchorPoint = Vector2.new(0.5, 0.5) })
	local flame = Paint.oval(ship, 5, 10, 11, 5.6, "#ff9f2f")
	local inner = Paint.oval(ship, 6.6, 10, 6, 3, "#fff1b8")
	Paint.box(ship, 9, 2.4, 9, 15.2, "#d8432b", { round = 0.3 })
	Paint.oval(ship, 24, 10, 30, 11, "#f6f8fc")
	Paint.dot(ship, 28, 10, 5, "#3f8fd6")
	Paint.dot(ship, 28, 10, 3.4, "#a9dcff")
	Paint.box(pad, w * 0.06, 82, w * 0.88, 13, "#0a0f2b", { round = 0.3, BackgroundTransparency = 0.25 })
	local words = Paint.text(pad, w * 0.09, 84.4, w * 0.82, 8.4, "", "#ffe9a8", { plain = true })
	return function(t)
		for i, star in stars do
			local far = 0.3 + chance(i) * 0.7
			Paint.move(pad, star, (chance(i + 50) * w - t * 6 * far) % w, chance(i + 99) * 100)
		end
		Paint.move(pad, moon, w * 0.2 + math.sin(t * 0.1) * 5, 24 + math.cos(t * 0.13) * 3)
		Paint.move(pad, ship.frame, w * (0.36 + 0.14 * math.sin(t * 0.25)), 54 + math.sin(t * 0.8) * 8)
		ship.frame.Rotation = -8 + math.cos(t * 0.8) * 8
		local puff = 1 + 0.25 * math.sin(t * 31)
		Paint.size(ship, flame, 11 * puff, 5.6)
		Paint.size(ship, inner, 6 * puff, 3)
		words.Text = pickFrom(FACTS, t, 9)
	end
end

-- 5 Racing --------------------------------------------------------------------------------------------
local RACERS = { { "NOVA", "#e63946" }, { "COMET", "#3a86ff" }, { "ZIGZAG", "#ffbe0b" }, { "TURBO TOFU", "#8338ec" } }
local function race(pad: Pad): (number) -> ()
	local w = pad.w
	Paint.box(pad, 0, 0, w, 60, "#7fd0f7", { to = "#fbe7c2" })
	Paint.dot(pad, w * 0.8, 17, 15, "#fff3b0")
	local hills = {}
	for i = 1, 7 do
		hills[i] = Paint.dot(pad, 0, 0, 34 + chance(i) * 20, if i % 2 == 0 then "#8fc27a" else "#79b267")
	end
	local crowd = {}
	for i = 1, 26 do
		crowd[i] = Paint.dot(pad, 0, 0, 4, ({ "#e63946", "#ffbe0b", "#3a86ff", "#fdf0d5", "#8ac926" })[i % 5 + 1])
	end
	Paint.box(pad, 0, 53, w, 5, "#f2f2f2")
	Paint.box(pad, 0, 58, w, 42, "#4d5563")
	local dashes = {}
	for i = 1, 8 do
		dashes[i] = Paint.box(pad, 0, 77.4, 12, 1.6, "#f6f6f6")
	end
	local cars = {}
	for i, racer in RACERS do
		local car = Paint.group(pad, 0, 0, 34, 13, { AnchorPoint = Vector2.new(0.5, 0.5) })
		Paint.box(car, 1, 4.4, 32, 5.4, racer[2], { round = 0.45 })
		Paint.box(car, 10, 1, 12, 5, racer[2], { round = 0.4 })
		Paint.box(car, 12.4, 1.8, 7, 3, "#cfefff", { round = 0.3 })
		Paint.box(car, 0, 0.8, 5, 2, "#22252c")
		Paint.text(car, 21, 4.6, 6, 5, tostring(i), "#ffffff")
		for _, x in { 7, 26 } do
			Paint.dot(car, x, 10, 5.6, "#1c1e24")
			Paint.dot(car, x, 10, 2.4, "#cdd3dd")
		end
		cars[i] = car.frame
	end
	Paint.box(pad, 0, 0, w, 11, "#10182c", { BackgroundTransparency = 0.15 })
	local order = Paint.text(pad, w * 0.02, 2, w * 0.76, 7, "", "#ffffff", { left = true })
	local lap = Paint.text(pad, w * 0.8, 2, w * 0.18, 7, "", "#ffd166")
	return function(t)
		for i, hill in hills do
			Paint.move(pad, hill, (i * w / 5 - t * 7) % (w * 1.4) - w * 0.2, 62)
		end
		for i, head in crowd do
			Paint.move(pad, head, (i * w / 24 - t * 60) % (w * 1.08) - 5, 50.6 - math.abs(math.sin(t * 6 + i)) * 2)
		end
		for i, dash in dashes do
			Paint.move(pad, dash, (i * w / 7 - t * 90) % (w * 1.14) - 14, 77.4)
		end
		local places = {}
		for i, car in cars do
			local x = w * 0.5 + w * 0.3 * math.sin(t * 0.23 * (1 + i * 0.13) + i * 1.9)
			Paint.move(pad, car, x, 57 + i * 9.4 + math.sin(t * 20 + i) * 0.3)
			table.insert(places, { x = x, name = RACERS[i][1] })
		end
		table.sort(places, function(a, b)
			return a.x > b.x
		end)
		order.Text = "1 " .. places[1].name .. "   2 " .. places[2].name .. "   3 " .. places[3].name
		lap.Text = "LAP " .. math.floor(t / 14) % 9 + 1 .. "/9"
	end
end

-- 6 Weather ---------------------------------------------------------------------------------------------------
local function cloud(pad: Pad, x: number, y: number, s: number, colour: string): Frame
	local group = Paint.group(pad, x, y, s * 2, s, { AnchorPoint = Vector2.new(0.5, 0.5) })
	Paint.dot(group, s * 0.5, s * 0.66, s * 0.66, colour)
	Paint.dot(group, s * 1, s * 0.45, s * 0.9, colour)
	Paint.dot(group, s * 1.5, s * 0.62, s * 0.72, colour)
	Paint.box(group, s * 0.5, s * 0.6, s, s * 0.38, colour)
	return group.frame :: Frame
end
local function weather(pad: Pad): (number) -> ()
	local w = pad.w
	local sky = Paint.box(pad, 0, 0, w, 100, "#4aa8e0")
	Paint.text(pad, w * 0.04, 4, w * 0.62, 11, "DREAM CITY WEATHER", "#ffffff", { left = true })
	local clock = Paint.text(pad, w * 0.74, 4, w * 0.22, 11, "", "#fff3b0")
	local cards = {}
	for i, name in { "Old Town", "Palm Lane", "Sunset Park" } do
		local x = w * 0.04 + (i - 1) * w * 0.317
		local card = Paint.group(pad, x, 21, w * 0.29, 58)
		Paint.box(card, 0, 0, card.w, 58, "#ffffff", { round = 0.09, BackgroundTransparency = 0.12 })
		Paint.text(card, 3, 3, card.w - 6, 8, name, "#1d3557")
		cards[i] = { pad = card, words = Paint.text(card, 3, 42, card.w - 6, 13, "", "#1d3557") }
	end
	local one = cards[1].pad
	local rays = {}
	for i = 1, 8 do
		rays[i] = Paint.bar(one, one.w / 2, 26, 2.4, 26, "#ffb703", { round = 0.5 })
	end
	local sun = Paint.dot(one, one.w / 2, 26, 17, "#ffc93b")
	local two = cards[2].pad
	Paint.dot(two, two.w / 2 + 7, 21, 14, "#ffc93b")
	local soft = cloud(two, two.w / 2 - 3, 28, 15, "#dfe7f1")
	local three = cards[3].pad
	local drops = {}
	for i = 1, 9 do
		drops[i] = Paint.box(three, 0, 0, 0.9, 4, "#4aa8e0", { round = 0.5 })
	end
	local dark = cloud(three, three.w / 2, 22, 16, "#9fb0c6")
	Paint.box(pad, 0, 84, w, 16, "#1d3557")
	local words = Paint.text(pad, w * 0.04, 87, w * 0.92, 9, "", "#ffffff", { plain = true })
	return function(t)
		local hour = Clock.hour()
		local night = Clock.isNight(hour)
		sky.BackgroundColor3 = Paint.hex(if night then "#1b2a55" else "#4aa8e0")
		sun.BackgroundColor3 = Paint.hex(if night then "#e9edf7" else "#ffc93b")
		clock.Text = clockWords()
		local warm = math.floor(29 + 8 * math.sin((hour - 9) / 24 * 2 * math.pi))
		cards[1].words.Text = warm .. " C"
		cards[2].words.Text = warm - 2 .. " C"
		cards[3].words.Text = warm - 4 .. " C"
		for i, ray in rays do
			ray.Rotation = i * 22.5 + t * 14
			ray.Visible = not night
		end
		Paint.move(two, soft, two.w / 2 - 3 + math.sin(t * 0.5) * 4, 28)
		Paint.move(three, dark, three.w / 2 + math.sin(t * 0.4) * 2, 22)
		for i, drop in drops do
			Paint.move(three, drop, three.w * 0.24 + i * three.w * 0.055, 28 + loop(t * 1.3 + i * 0.37, 1) * 11)
		end
		words.Text = pickFrom({ "Sunny in Old Town. Bring a hat!", "A small cloud over Palm Lane. It means no harm.", "Light rain in the park. The ducks are happy.", "Tonight: many stars, and one moon." }, t, 7)
	end
end

-- 7 Cartoon ----------------------------------------------------------------------------------------------------
local function cartoon(pad: Pad): (number) -> ()
	local w = pad.w
	Paint.box(pad, 0, 0, w, 100, "#a5e3ff", { to = "#e9fbff" })
	Paint.dot(pad, w * 0.88, 14, 16, "#ffe066")
	local clouds = {}
	for i = 1, 3 do
		clouds[i] = cloud(pad, 0, 12 + i * 7, 10 + i * 2, "#ffffff")
	end
	Paint.oval(pad, w * 0.2, 104, w * 0.9, 80, "#8fd16f")
	Paint.oval(pad, w * 0.85, 106, w * 0.8, 74, "#7cc45d")
	Paint.box(pad, w * 0.08, 42, 24, 26, "#ffcf9f")
	Paint.bar(pad, w * 0.08 + 12, 42, 20, 20, "#e2574c", { Rotation = 45 })
	Paint.box(pad, w * 0.08 + 9, 55, 7, 13, "#8c5a3c", { round = 0.2 })
	Paint.box(pad, 0, 78, w, 22, "#69b34c")
	local flowers = {}
	for i = 1, 9 do
		Paint.box(pad, i * w / 9 - 8, 79, 0.8, 6, "#3f8f3f")
		flowers[i] = Paint.dot(pad, i * w / 9 - 7.6, 79, 4, ({ "#ff70a6", "#ffd670", "#ffffff" })[i % 3 + 1])
	end
	local cat = Paint.group(pad, 0, 0, 34, 26, { AnchorPoint = Vector2.new(0.5, 1) })
	local tail = Paint.box(cat, 0, 3, 3, 13, "#7d8597", { round = 0.5, AnchorPoint = Vector2.new(0.5, 0), Rotation = 24 })
	local legs = {}
	for i, x in { 7, 11, 19, 23 } do
		legs[i] = Paint.box(cat, x, 16, 3, 9, "#6c7486", { round = 0.4 })
	end
	Paint.box(cat, 3, 8, 23, 11, "#8d96a8", { round = 0.5 })
	Paint.bar(cat, 22.4, 4.6, 5, 5, "#8d96a8", { Rotation = 45 })
	Paint.bar(cat, 30.2, 4.6, 5, 5, "#8d96a8", { Rotation = 45 })
	Paint.dot(cat, 26.4, 9, 13, "#9aa3b5")
	Paint.dot(cat, 24, 8.2, 2.4, "#1f2430")
	Paint.dot(cat, 29.4, 8.2, 2.4, "#1f2430")
	Paint.oval(cat, 27, 11, 2, 1.3, "#ff8fa3")
	local fly = Paint.group(pad, 0, 0, 10, 8, { AnchorPoint = Vector2.new(0.5, 0.5) })
	local wingL = Paint.oval(fly, 2.6, 4, 4.6, 7, "#ff70a6")
	local wingR = Paint.oval(fly, 7.4, 4, 4.6, 7, "#ff70a6")
	Paint.box(fly, 4.5, 1, 1, 6.4, "#30343f", { round = 0.5 })
	local bubble = Paint.box(pad, 0, 0, 44, 13, "#ffffff", { round = 0.35 })
	local words = Paint.text({ frame = bubble, w = 44, h = 13 }, 2, 2, 40, 9, "", "#30343f")
	return function(t)
		for i, one in clouds do
			Paint.move(pad, one, (i * w * 0.42 + t * (2 + i)) % (w * 1.3) - w * 0.15, 10 + i * 7)
		end
		local u = t % 24
		local x = mix(-20, w + 20, u / 24)
		local jump = math.max(0, math.sin(u * 1.9)) ^ 1.5 * 20
		Paint.move(pad, cat.frame, x, 88 - jump)
		cat.frame.Rotation = if jump > 1 then -8 else 0
		for i, leg in legs do
			leg.Rotation = if jump > 1 then (if i <= 2 then 30 else -30) else math.sin(t * 14 + i * 1.7) * 26
		end
		tail.Rotation = 24 + math.sin(t * 5) * 14
		local fx, fy = x + 26 + math.sin(t * 2.2) * 9, 50 - jump * 0.6 + math.cos(t * 3.1) * 8
		Paint.move(pad, fly.frame, fx, fy)
		local flap = 1.4 + 3.4 * math.abs(math.sin(t * 13))
		Paint.size(fly, wingL, flap, 7)
		Paint.size(fly, wingR, flap, 7)
		for i, flower in flowers do
			Paint.move(pad, flower, i * w / 9 - 7.6 + math.sin(t * 1.4 + i) * 0.8, 79)
		end
		bubble.Visible = u % 8 > 4.6 and u > 3 and u < 21
		Paint.move(pad, bubble, math.clamp(x - 30, 2, w - 46), 34)
		words.Text = pickFrom({ "Come back! I only want to be friends!", "I nearly had you!", "Fine. Let us share a cookie." }, u, 8)
	end
end

-- 8 Ocean ---------------------------------------------------------------------------------------------------------
type Fish = { pad: Pad, tail: Frame, size: number }
local function makeFish(pad: Pad, size: number, colour: string, stripe: string): Fish
	local fish = Paint.group(pad, 0, 0, size * 1.6, size, { AnchorPoint = Vector2.new(0.5, 0.5) })
	local tail = Paint.bar(fish, size * 0.22, size * 0.5, size * 0.42, size * 0.42, stripe, { Rotation = 45 })
	Paint.oval(fish, size * 0.9, size * 0.5, size * 1.2, size * 0.74, colour)
	Paint.box(fish, size * 0.78, size * 0.17, size * 0.16, size * 0.66, stripe, { round = 0.4 })
	Paint.dot(fish, size * 1.24, size * 0.42, size * 0.17, "#ffffff")
	Paint.dot(fish, size * 1.27, size * 0.42, size * 0.09, "#1b1b1d")
	return { pad = fish, tail = tail, size = size }
end
local FISH = { { "#ff9f1c", "#ffffff" }, { "#ffe066", "#1f78b4" }, { "#ff5d8f", "#ffc2d1" }, { "#2ec4b6", "#cbf3f0" }, { "#9b5de5", "#f15bb5" }, { "#ef476f", "#ffd166" }, { "#06d6a0", "#118ab2" } }

-- fish for the ocean channel and for every aquarium. fed is the moment somebody gave them food.
local function ocean(pad: Pad, tank: boolean?): (t: number, fed: number?) -> ()
	local w = pad.w
	Paint.box(pad, 0, 0, w, 100, "#1f8fc4", { to = "#0b3c6f" })
	for i = 1, 5 do
		Paint.box(pad, i * w / 5 - w * 0.13, -8, 6, 70, "#bfeaff", { BackgroundTransparency = 0.86, Rotation = 12 })
	end
	Paint.box(pad, 0, 88, w, 12, "#e6c98f")
	for i = 1, 8 do
		Paint.dot(pad, chance(i + 3) * w, 90, 5 + chance(i) * 8, if i % 2 == 0 then "#d3b279" else "#8d99ae")
	end
	local weeds = {}
	for i = 1, 14 do
		local x = chance(i + 20) * w
		weeds[i] = { bar = Paint.box(pad, x, 92, 2.2, 14 + chance(i) * 24, if i % 2 == 0 then "#2a9d5c" else "#57cc78", { round = 0.5, AnchorPoint = Vector2.new(0.5, 1) }), phase = i }
	end
	local shoal = {}
	for i = 1, if w > 220 then 12 else 7 do
		local c = FISH[i % #FISH + 1]
		shoal[i] = makeFish(pad, 9 + chance(i) * 8, c[1], c[2])
	end
	local bubbles = {}
	for i = 1, 12 do
		bubbles[i] = Paint.dot(pad, 0, 0, 1 + chance(i) * 2, "#e6f7ff", { BackgroundTransparency = 0.35 })
	end
	local crumbs = {}
	for i = 1, if tank then 10 else 0 do
		crumbs[i] = Paint.dot(pad, 0, 0, 1.8, "#ffb35c")
	end
	return function(t, fed)
		local since = if fed then t - fed else 99
		local lunch = math.clamp(math.min(since * 0.8, (9 - since) * 0.8), 0, 1)
		for i, fish in shoal do
			local speed = 0.12 + chance(i + 7) * 0.16
			local a = t * speed + i * 2.4
			local x = w / 2 + math.sin(a) * w * 0.46
			local y = 14 + chance(i + 31) * 62 + math.sin(t * 0.7 + i) * 4
			local dir = math.cos(a)
			if lunch > 0 then
				local fx = w / 2 + (i - #shoal / 2) * 7 + math.sin(t * 3 + i) * 4
				dir = if lunch < 1 and since < 4 then fx - x else math.cos(t * 3 + i)
				x, y = mix(x, fx, ease(lunch)), mix(y, 20 + since * 5 + math.cos(t * 4 + i) * 5, ease(lunch))
			end
			Paint.move(pad, fish.pad.frame, x, y)
			-- a fish that swims the other way is drawn upside down and turned, which is the same as a mirror
			fish.pad.frame.Rotation = (if dir < 0 then 180 else 0) + math.sin(t * 2 + i) * 5
			fish.tail.Rotation = 45 + math.sin(t * 9 + i) * 16
		end
		for _, weed in weeds do
			weed.bar.Rotation = math.sin(t * 0.9 + weed.phase) * 9
		end
		for i, bubble in bubbles do
			local rise = loop(t + chance(i) * 9, 5 + chance(i + 4) * 4)
			Paint.move(pad, bubble, chance(i + 60) * w + math.sin(t * 2 + i) * 2, 92 - rise * 96)
		end
		for i, crumb in crumbs do
			crumb.Visible = since < 8
			Paint.move(pad, crumb, w / 2 + (i - 5.5) * 6 + math.sin(t * 2 + i) * 1.5, math.min(88, since * (7 + chance(i) * 4)))
		end
	end
end

-- 9 Music ----------------------------------------------------------------------------------------------------------------
local function music(pad: Pad): (number) -> ()
	local w = pad.w
	local back = Paint.box(pad, 0, 0, w, 100, "#2b1055")
	local spots = {}
	for i = 1, 6 do
		spots[i] = Paint.dot(pad, 0, 0, 34, "#ff5c8a", { BackgroundTransparency = 0.75 })
	end
	Paint.box(pad, 0, 80, w, 20, "#170733")
	local bars = {}
	for i = 1, 24 do
		bars[i] = Paint.box(pad, i * w / 26, 80, w / 26 - 1.4, 10, "#ffffff", { AnchorPoint = Vector2.new(0, 1), round = 0.2 })
	end
	local dancers = {}
	for i = 1, 3 do
		local d = Paint.group(pad, w * (0.22 + 0.28 * (i - 1)), 86, 22, 50, { AnchorPoint = Vector2.new(0.5, 1) })
		local dark = "#0d0420"
		local arms = { Paint.box(d, 5.6, 17, 3, 17, dark, { round = 0.5, AnchorPoint = Vector2.new(0.5, 0) }), Paint.box(d, 16.4, 17, 3, 17, dark, { round = 0.5, AnchorPoint = Vector2.new(0.5, 0) }) }
		Paint.dot(d, 11, 9, 11, dark)
		Paint.box(d, 5.4, 15, 11.2, 18, dark, { round = 0.35 })
		local legs = { Paint.box(d, 8, 30, 4, 19, dark, { round = 0.4, AnchorPoint = Vector2.new(0.5, 0) }), Paint.box(d, 14, 30, 4, 19, dark, { round = 0.4, AnchorPoint = Vector2.new(0.5, 0) }) }
		dancers[i] = { pad = d, arms = arms, legs = legs }
	end
	local disc = Paint.dot(pad, w * 0.89, 20, 22, "#111318")
	Paint.dot({ frame = disc, w = 22, h = 22 }, 11, 11, 8, "#ffd166")
	Paint.box({ frame = disc, w = 22, h = 22 }, 10.4, 2, 1.2, 4, "#555b68")
	Paint.text(pad, w * 0.04, 5, w * 0.6, 9, "DREAM BEATS", "#ffffff", { left = true })
	local song = Paint.text(pad, w * 0.04, 15, w * 0.6, 7, "", "#ffd166", { plain = true, left = true })
	return function(t)
		local beat = t * 2
		back.BackgroundColor3 = Color3.fromHSV(loop(t, 24), 0.7, 0.36)
		for i, spot in spots do
			Paint.move(pad, spot, w * (0.5 + 0.45 * math.sin(t * 0.5 + i * 1.7)), 36 + 26 * math.cos(t * 0.7 + i))
			spot.BackgroundColor3 = Color3.fromHSV((loop(t, 11) + i / 6) % 1, 0.75, 1)
		end
		for i, bar in bars do
			local kick = math.max(0, 1 - (beat % 1) * 2) * (if i < 8 then 1 else 0.35)
			local tall = 6 + 26 * math.abs(math.sin(t * (1.7 + chance(i) * 2.6) + i)) * (0.5 + 0.5 * math.sin(i * 0.24)) + 14 * kick
			Paint.size(pad, bar, w / 26 - 1.4, tall)
			bar.BackgroundColor3 = Color3.fromHSV((i / 24 + loop(t, 16)) % 1, 0.65, 1)
		end
		for i, one in dancers do
			local s = math.sin(beat * math.pi + i * 0.8)
			Paint.move(pad, one.pad.frame, w * (0.22 + 0.28 * (i - 1)) + s * 4, 86 - math.abs(math.cos(beat * math.pi)) * 4)
			one.arms[1].Rotation = 140 + s * 40
			one.arms[2].Rotation = -140 + s * 40
			one.legs[1].Rotation = 10 + s * 12
			one.legs[2].Rotation = -10 + s * 12
		end
		disc.Rotation = t * 120 % 360
		song.Text = "Now playing: " .. pickFrom({ "Dream City Sunrise", "Lift Music, but Good", "Ducks on Parade", "Moonlight Letter" }, t, 16)
	end
end

-- 10 Quiz show ---------------------------------------------------------------------------------------------------------------
local ASK = {
	{ "Which animal sleeps standing up?", "Horse", "Cat", "Turtle", "Rabbit" },
	{ "How many colours are in a rainbow?", "Seven", "Five", "Nine", "Three" },
	{ "What is the tallest animal?", "Giraffe", "Elephant", "Camel", "Ostrich" },
	{ "Which one is a fruit?", "Tomato", "Carrot", "Potato", "Onion" },
	{ "What do bees make?", "Honey", "Milk", "Silk", "Jam" },
	{ "How many hearts does an octopus have?", "Three", "One", "Two", "Eight" },
}
local function quiz(pad: Pad): (number) -> ()
	local w = pad.w
	Paint.box(pad, 0, 0, w, 100, "#5a189a", { to = "#240046" })
	local lamps = {}
	for i = 1, 14 do
		lamps[i] = Paint.dot(pad, i * w / 15, 4, 3, "#ffd60a")
	end
	Paint.text(pad, w * 0.25, 8, w * 0.5, 11, "THINK FAST!", "#ffd60a")
	Paint.box(pad, w * 0.2, 22, w * 0.6, 20, "#ffffff", { round = 0.2 })
	local question = Paint.text(pad, w * 0.23, 24, w * 0.54, 16, "", "#240046")
	local answers = {}
	for i = 1, 4 do
		local x, y = w * (0.2 + ((i - 1) % 2) * 0.31), 47 + math.floor((i - 1) / 2) * 15
		local box = Paint.box(pad, x, y, w * 0.29, 12, "#3c096c", { round = 0.3 })
		answers[i] = { box = box, words = Paint.text(pad, x + 2, y + 2, w * 0.29 - 4, 8, "", "#ffffff") }
	end
	local time = Paint.box(pad, w * 0.2, 80, w * 0.6, 3.4, "#ffd60a", { round = 0.5 })
	local left = Paint.person(pad, w * 0.09, 52, 17, { skin = "#e0ac82", hair = "#4a2f1f", style = "long", shirt = "#ef476f" })
	local right = Paint.person(pad, w * 0.91, 52, 17, { skin = "#9c6a45", hair = "#1f1712", style = "short", shirt = "#118ab2" })
	Paint.box(pad, w * 0.01, 76, w * 0.16, 24, "#ef476f", { round = 0.12 })
	Paint.box(pad, w * 0.83, 76, w * 0.16, 24, "#118ab2", { round = 0.12 })
	local points = { Paint.text(pad, w * 0.02, 81, w * 0.14, 14, "", "#ffffff"), Paint.text(pad, w * 0.84, 81, w * 0.14, 14, "", "#ffffff") }
	return function(t)
		local n = math.floor(t / 11)
		local u = t % 11
		local q = ASK[n % #ASK + 1]
		question.Text = q[1]
		local shift = n % 4
		for i, answer in answers do
			local k = (i - 1 + shift) % 4 + 1
			answer.words.Text = q[k + 1]
			answer.box.BackgroundColor3 = Paint.hex(if u > 7.5 then (if k == 1 then "#38b000" else "#2a0a4a") else "#3c096c")
		end
		Paint.size(pad, time, w * 0.6 * math.clamp(1 - u / 7.5, 0, 1), 3.4)
		for i, lamp in lamps do
			lamp.BackgroundTransparency = if (i + math.floor(t * 4)) % 2 == 0 then 0 else 0.6
		end
		-- twelve questions make one show; every question goes to one of the two players
		local show = math.floor(n / 12)
		local won = { 0, 0 }
		for k = 0, n % 12 - (if u > 7.5 then 0 else 1) do
			won[if chance(show * 12 + k) > 0.5 then 1 else 2] += 10
		end
		points[1].Text, points[2].Text = tostring(won[1]), tostring(won[2])
		left(t, u > 7.5)
		right(t, u > 7.5 and u < 9)
	end
end

return {
	list = {
		{ name = "Dream News", make = news },
		{ name = "Football Live", make = football },
		{ name = "Cooking with Marco", make = kitchen },
		{ name = "Space Today", make = space },
		{ name = "Grand Prix", make = race },
		{ name = "Weather", make = weather },
		{ name = "Button the Cat", make = cartoon },
		{ name = "Under the Sea", make = ocean },
		{ name = "Dream Beats", make = music },
		{ name = "Think Fast!", make = quiz },
	} :: { Channel },
	ocean = ocean,
	cloud = cloud,
}
