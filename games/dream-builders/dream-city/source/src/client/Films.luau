--!strict
-- DREAM CITY: two short films for the cinema, both made for this city.
local Paint = require(script.Parent.Paint)
local Channels = require(script.Parent.Channels)
local chance, ease, mix = Paint.chance, Paint.ease, Paint.mix
type Pad = Paint.Pad
type Scene = { seconds: number, words: string, draw: (pad: Pad) -> (u: number, t: number) -> () }

local function cat(pad: Pad, s: number): Pad
	local one = Paint.group(pad, 0, 0, 20 * s, 20 * s, { AnchorPoint = Vector2.new(0.5, 1) })
	Paint.oval(one, 10 * s, 15 * s, 13 * s, 11 * s, "#8d96a8")
	Paint.bar(one, 6.4 * s, 4 * s, 4 * s, 4 * s, "#8d96a8", { Rotation = 45 })
	Paint.bar(one, 13.6 * s, 4 * s, 4 * s, 4 * s, "#8d96a8", { Rotation = 45 })
	Paint.dot(one, 10 * s, 7 * s, 11 * s, "#9aa3b5")
	Paint.dot(one, 7.8 * s, 6.6 * s, 2 * s, "#1f2430")
	Paint.dot(one, 12.2 * s, 6.6 * s, 2 * s, "#1f2430")
	Paint.oval(one, 10 * s, 9 * s, 1.8 * s, 1.2 * s, "#ff8fa3")
	return one
end
local function stars(pad: Pad, count: number): (t: number) -> ()
	local all = {}
	for i = 1, count do
		all[i] = Paint.dot(pad, chance(i) * pad.w, chance(i + 40) * 78, 0.6 + chance(i + 9), "#ffffff")
	end
	return function(t)
		for i, star in all do
			star.BackgroundTransparency = 0.25 + 0.4 * math.abs(math.sin(t * (0.5 + chance(i)) + i))
		end
	end
end
local function town(pad: Pad, dark: string, light: string)
	for i = 0, 17 do
		local tall = 16 + chance(i + 3) * 30
		Paint.box(pad, i * pad.w / 18 + 0.4, 88 - tall, pad.w / 18 - 0.8, tall, dark)
		for k = 1, 4 do
			if chance(i * 5 + k) > 0.5 then
				Paint.box(pad, i * pad.w / 18 + 2 + chance(k + i * 2) * 5, 90 - tall + k * 4, 1.4, 1.8, light)
			end
		end
	end
	Paint.box(pad, 0, 88, pad.w, 12, "#0b0f1c")
end
local function titleCard(name: string, by: string, a: string, b: string): (pad: Pad) -> (u: number, t: number) -> ()
	return function(pad)
		Paint.box(pad, 0, 0, pad.w, 100, a, { to = b })
		local twinkle = stars(pad, 40)
		local big = Paint.text(pad, pad.w * 0.1, 30, pad.w * 0.8, 24, name, "#ffe9a8")
		Paint.text(pad, pad.w * 0.2, 60, pad.w * 0.6, 8, by, "#ffffff", { plain = true })
		return function(u, t)
			twinkle(t)
			big.TextTransparency = 1 - ease(u * 5)
		end
	end
end

local lift: { Scene } = {
	{ seconds = 6, words = "", draw = titleCard("THE LAST LIFT", "Starlight Pictures", "#0d1b3e", "#3a1c5a") },
	{
		seconds = 11,
		words = "It was the last lift of the night, and only one passenger was waiting.",
		draw = function(pad)
			local w = pad.w
			Paint.box(pad, 0, 0, w, 100, "#5c4a72", { to = "#2f2745" })
			Paint.box(pad, 0, 82, w, 18, "#8c6f5a")
			Paint.box(pad, w * 0.36, 16, w * 0.28, 66, "#c9a35a")
			Paint.box(pad, w * 0.375, 20, w * 0.25, 62, "#fff0c9")
			local left, right = Paint.box(pad, w * 0.375, 20, w * 0.125, 62, "#9aa4b8"), Paint.box(pad, w * 0.5, 20, w * 0.125, 62, "#8d97ab")
			local number = Paint.text(pad, w * 0.45, 7, w * 0.1, 8, "", "#ffd166")
			local star = cat(pad, 1.1)
			return function(u, t)
				number.Text = tostring(math.max(1, 9 - math.floor(u * 14)))
				local gap = ease((u - 0.62) * 5)
				Paint.size(pad, left, w * 0.125 * (1 - gap), 62)
				Paint.size(pad, right, w * 0.125 * (1 - gap), 62)
				Paint.move(pad, right, w * (0.5 + 0.125 * gap), 20)
				Paint.move(pad, star.frame, mix(w * 0.2, w * 0.5, ease((u - 0.78) * 4.6)), 90 - math.abs(math.sin(t * 8)) * (if u > 0.78 then 2 else 0))
			end
		end,
	},
	{
		seconds = 12,
		words = "Between floor four and floor five the lights went out. \"Meow?\" said the dark.",
		draw = function(pad)
			local w = pad.w
			Paint.box(pad, 0, 0, w, 100, "#0a0d18")
			local cabin = Paint.group(pad, w * 0.35, 12, w * 0.3, 78)
			local wall = Paint.box(cabin, 0, 0, cabin.w, 78, "#fff0c9")
			Paint.box(cabin, 0, 0, cabin.w, 5, "#c9a35a")
			Paint.box(cabin, 0, 73, cabin.w, 5, "#c9a35a")
			local star = cat(pad, 1.2)
			local eyeA, eyeB = Paint.dot(pad, w * 0.485, 75, 2.6, "#d8ff7a"), Paint.dot(pad, w * 0.515, 75, 2.6, "#d8ff7a")
			return function(u, t)
				local dark = u > 0.35 and not (u > 0.4 and u < 0.44)
				wall.BackgroundColor3 = Paint.hex(if dark then "#151a2c" else "#fff0c9")
				Paint.move(pad, cabin.frame, w * 0.35, 12 + (if dark then math.sin(t * 30) * 0.5 * math.max(0, 0.6 - u) else math.sin(t * 3)))
				star.frame.Visible = not dark
				Paint.move(pad, star.frame, w * 0.5, 85)
				local open_ = dark and t % 2.6 > 0.18
				eyeA.Visible, eyeB.Visible = open_, open_
			end
		end,
	},
	{
		seconds = 12,
		words = "But a tiny light came through the roof. It was the moon, and she knew the way up.",
		draw = function(pad)
			local w = pad.w
			Paint.box(pad, 0, 0, w, 100, "#101735", { to = "#2b2f66" })
			local twinkle = stars(pad, 46)
			local moon = Paint.dot(pad, w * 0.5, 30, 26, "#fdf3d0")
			Paint.box(pad, w * 0.4, 70, w * 0.2, 30, "#39415f")
			local beam = Paint.box(pad, w * 0.44, 34, w * 0.12, 60, "#fdf3d0", { BackgroundTransparency = 0.7 })
			local star = cat(pad, 1.1)
			return function(u, t)
				twinkle(t)
				Paint.size(pad, moon, 26 + math.sin(t) * 1.5, 26 + math.sin(t) * 1.5)
				beam.BackgroundTransparency = 0.7 + 0.1 * math.sin(t * 2)
				Paint.move(pad, star.frame, w * 0.5, mix(104, 70, ease(u * 1.6)))
			end
		end,
	},
	{
		seconds = 12,
		words = "From the top of the tower the whole city was blinking at her, like a thousand sleepy eyes.",
		draw = function(pad)
			local w = pad.w
			Paint.box(pad, 0, 0, w, 100, "#1a1f4b", { to = "#6b4a8a" })
			local twinkle = stars(pad, 40)
			Paint.dot(pad, w * 0.82, 20, 16, "#fdf3d0")
			town(pad, "#141a38", "#ffd166")
			Paint.box(pad, w * 0.06, 62, w * 0.3, 40, "#2c3357")
			Paint.box(pad, w * 0.05, 60, w * 0.32, 4, "#c9a35a")
			local star = cat(pad, 1.4)
			return function(u, t)
				twinkle(t)
				Paint.move(pad, star.frame, w * 0.21, 61)
				star.frame.Rotation = math.sin(t * 1.2) * 3
			end
		end,
	},
	{ seconds = 7, words = "The lift was mended in the morning. Button was already asleep in it.", draw = titleCard("THE END", "Thank you for watching. Please take the stairs.", "#2b1b4d", "#7a3b5e") },
}

local spaceCat: { Scene } = {
	{ seconds = 6, words = "", draw = titleCard("CAT IN SPACE", "Starlight Pictures", "#050a24", "#123a63") },
	{
		seconds = 12,
		words = "\"Three ... two ... one ... meow!\"",
		draw = function(pad)
			local w = pad.w
			Paint.box(pad, 0, 0, w, 100, "#ff9e6d", { to = "#ffe0a3" })
			Paint.box(pad, 0, 86, w, 14, "#8a6a4f")
			Paint.box(pad, w * 0.6, 34, 5, 52, "#6d7488")
			Paint.box(pad, w * 0.6 - 9, 42, 10, 2.4, "#6d7488")
			local ship = Paint.group(pad, 0, 0, 18, 46, { AnchorPoint = Vector2.new(0.5, 1) })
			local flame = Paint.oval(ship, 9, 46, 8, 16, "#ff7a2f")
			Paint.box(ship, 0, 27, 18, 14, "#d8432b", { round = 0.3 })
			Paint.oval(ship, 9, 22, 13, 44, "#f6f8fc")
			Paint.dot(ship, 9, 17, 8, "#3f8fd6")
			Paint.dot(ship, 9, 17, 6, "#9aa3b5")
			Paint.dot(ship, 7.8, 16.6, 1.1, "#1f2430")
			Paint.dot(ship, 10.2, 16.6, 1.1, "#1f2430")
			local smoke = {}
			for i = 1, 9 do
				smoke[i] = Paint.dot(pad, w * 0.5 + (i - 5) * 9, 88, 14 + chance(i) * 9, "#fff7ea")
			end
			local count = Paint.text(pad, w * 0.12, 20, w * 0.18, 34, "", "#a43a1f")
			return function(u, t)
				local off = u > 0.5
				count.Text = if off then "" else tostring(3 - math.floor(u * 6))
				Paint.move(pad, ship.frame, w * 0.5 + (if u > 0.35 and u < 0.7 then math.sin(t * 40) * 0.5 else 0), 86 - ease((u - 0.5) * 1.9) ^ 2 * 130)
				flame.Visible = u > 0.42
				Paint.size(ship, flame, 8, 14 + math.sin(t * 34) * 5)
				for i, puff in smoke do
					puff.Visible = u > 0.42
					local s = (14 + chance(i) * 9) * (0.5 + math.min(1.2, (u - 0.42) * 5))
					Paint.size(pad, puff, s, s)
				end
			end
		end,
	},
	{
		seconds = 12,
		words = "Space was very big and very quiet. There was not a single cardboard box to sit in.",
		draw = function(pad)
			local w = pad.w
			Paint.box(pad, 0, 0, w, 100, "#070b26", { to = "#1b1147" })
			local twinkle = stars(pad, 60)
			local earth = Paint.dot(pad, w * 0.14, 78, 46, "#3f8fd6")
			Paint.oval({ frame = earth, w = 46, h = 46 }, 18, 18, 18, 12, "#59b36a")
			Paint.oval({ frame = earth, w = 46, h = 46 }, 31, 30, 14, 9, "#59b36a")
			local star = cat(pad, 1)
			local dome = Paint.dot(star, 10, 7.4, 17, "#cfeeff", { BackgroundTransparency = 0.65 })
			dome.ZIndex = 3
			local mouse = Paint.group(pad, 0, 0, 12, 7, { AnchorPoint = Vector2.new(0.5, 0.5) })
			Paint.oval(mouse, 6, 4, 10, 6, "#f3d9b1")
			Paint.dot(mouse, 9, 1.8, 3, "#f3d9b1")
			Paint.box(mouse, 0, 4, 3, 0.6, "#c98f4e")
			return function(u, t)
				twinkle(t)
				Paint.move(pad, star.frame, w * (0.42 + 0.14 * u), 62 + math.sin(t) * 6)
				star.frame.Rotation = t * 14 % 360
				Paint.move(pad, mouse.frame, w * (0.62 + 0.14 * u), 40 + math.cos(t * 0.9) * 8)
				mouse.frame.Rotation = -t * 22 % 360
			end
		end,
	},
	{
		seconds = 12,
		words = "So she landed on the moon. It was not made of cheese. She checked. Twice.",
		draw = function(pad)
			local w = pad.w
			Paint.box(pad, 0, 0, w, 100, "#0a0f2b", { to = "#2a2350" })
			local twinkle = stars(pad, 50)
			Paint.dot(pad, w * 0.82, 22, 18, "#3f8fd6")
			Paint.oval(pad, w * 0.82 - 2, 20, 8, 5, "#59b36a")
			Paint.oval(pad, w * 0.5, 112, w * 1.2, 70, "#d9dce6")
			for i = 1, 6 do
				Paint.oval(pad, w * (0.1 + 0.15 * i), 84 + chance(i) * 8, 12 + chance(i + 2) * 8, 4, "#b9bdcc")
			end
			Paint.box(pad, w * 0.7, 56, 1, 24, "#eef1f7")
			local flag = Paint.box(pad, w * 0.7 + 1, 56, 16, 9, "#ffb703")
			Paint.text({ frame = flag, w = 16, h = 9 }, 2, 1.6, 12, 6, "MEOW", "#5a2a00")
			local star = cat(pad, 1.1)
			return function(u, t)
				twinkle(t)
				local hop = u * 6 % 1
				Paint.move(pad, star.frame, mix(w * 0.12, w * 0.62, math.min(1, u * 1.3)), 82 - (if u < 0.77 then math.sin(hop * math.pi) * 20 else 0))
				Paint.size(pad, flag, 16 + math.sin(t * 3) * 0.8, 9)
			end
		end,
	},
	{
		seconds = 12,
		words = "She came home under a big red parachute, just in time for dinner.",
		draw = function(pad)
			local w = pad.w
			Paint.box(pad, 0, 0, w, 100, "#ffb4a2", { to = "#ffe5d9" })
			local clouds = { Channels.cloud(pad, 0, 24, 14, "#ffffff"), Channels.cloud(pad, 0, 46, 10, "#ffffff") }
			town(pad, "#b5838d", "#ffe9a8")
			local fall = Paint.group(pad, 0, 0, 44, 50, { AnchorPoint = Vector2.new(0.5, 0.5) })
			Paint.oval(fall, 22, 11, 42, 20, "#e63946")
			Paint.oval(fall, 22, 11, 14, 20, "#ffffff")
			Paint.box(fall, 1, 11, 42, 10, "#e63946", { BackgroundTransparency = 1 })
			Paint.bar(fall, 11, 27, 0.5, 26, "#6d5a5a", { Rotation = -28 })
			Paint.bar(fall, 33, 27, 0.5, 26, "#6d5a5a", { Rotation = 28 })
			local star = cat(fall, 0.9)
			Paint.move(fall, star.frame, 22, 50)
			return function(u, t)
				Paint.move(pad, fall.frame, w * 0.5 + math.sin(t * 0.9) * 14, mix(-26, 62, ease(u * 1.1)))
				fall.frame.Rotation = math.sin(t * 0.9 + 1) * 8
				for i, one in clouds do
					Paint.move(pad, one, (i * w * 0.5 + t * 3 * i) % (w * 1.2) - w * 0.1, i * 22)
				end
			end
		end,
	},
	{ seconds = 7, words = "Dinner was fish. It was the best part of the whole trip.", draw = titleCard("THE END", "No cats were launched for this film.", "#123a63", "#3b1c6b") },
}

local films = { lift, spaceCat }
local Films = { names = { "The Last Lift", "Cat in Space" } }

function Films.seconds(which: number): number
	local total = 0
	for _, scene in films[which] do
		total += scene.seconds
	end
	return total
end

-- plays a film on a pad. t counts from the moment somebody started it, and the film begins again at the end.
function Films.play(pad: Pad, which: number): (t: number) -> ()
	local scenes = films[which]
	local total = Films.seconds(which)
	local now = 0
	local stage: Pad?
	local move: ((u: number, t: number) -> ())?
	local bar = Paint.box(pad, 0, 88, pad.w, 12, "#000000", { BackgroundTransparency = 0.35, ZIndex = 8 })
	local words = Paint.text(pad, pad.w * 0.05, 89.6, pad.w * 0.9, 8.4, "", "#ffffff", { plain = true, ZIndex = 9 })
	local curtain = Paint.box(pad, 0, 0, pad.w, 100, "#000000", { ZIndex = 7 })
	return function(t)
		local at = t % total
		local index = 1
		while at > scenes[index].seconds do
			at -= scenes[index].seconds
			index += 1
		end
		if index ~= now then
			now = index
			if stage then
				stage.frame:Destroy()
			end
			local fresh = Paint.group(pad, 0, 0, pad.w, 100, { ClipsDescendants = true })
			stage = fresh
			move = scenes[index].draw(fresh)
			words.Text = scenes[index].words
			bar.Visible = scenes[index].words ~= ""
		end
		local seconds = scenes[index].seconds
		curtain.BackgroundTransparency = math.clamp(math.min(at, seconds - at) * 1.6, 0, 1)
		if move then
			move(at / seconds, t)
		end
	end
end

return Films
