--!strict
-- DREAM CITY: the boards that tell you what is going on. Trains, flights, the radar, bowling, lap times and the football match.
-- Each one gets the time of the server, so everybody reads the same.
local CollectionService = game:GetService("CollectionService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local city = ReplicatedStorage:WaitForChild("DreamCity")
local BowlMath = require(city.BowlMath)
local Clock = require(city.Clock)
local RideMath = require(city.RideMath)
local Paint = require(script.Parent.Paint)

type Pad = Paint.Pad
type Update = (t: number) -> ()
local Boards: { [string]: (pad: Pad, part: BasePart) -> Update } = {}

-- the long rides: their route is written on a part that is always loaded
type Ride = { trip: RideMath.Trip, centre: CFrame, title: string, names: { string } }
local rides: { [string]: Ride } = {}
local function rideOf(name: any): Ride?
	local known = rides[name]
	if known or type(name) ~= "string" then
		return known
	end
	for _, part in CollectionService:GetTagged("DreamUse") do
		local path = part:GetAttribute("Path")
		if part:IsA("BasePart") and part:GetAttribute("Use") == "trip" and part.Parent and part.Parent.Name == name and type(path) == "string" then
			local ride: Ride = { trip = RideMath.trip(path, part:GetAttribute("Loop"), part:GetAttribute("Back")), centre = part.CFrame, title = part:GetAttribute("Title") or name, names = (part:GetAttribute("Names") or ""):split("|") }
			rides[name] = ride
			return ride
		end
	end
	return nil
end

local function minutes(seconds: number): string
	local s = math.max(0, math.ceil(seconds))
	return string.format("%d:%02d", s // 60, s % 60)
end
local function hour(): string
	local h = Clock.hour()
	return string.format("%02d:%02d", math.floor(h), math.floor(h % 1 * 60))
end

-- "Sky Train   0:24", with a little line that shows where the train is
function Boards.trips(pad, part)
	local w = pad.w
	Paint.box(pad, 0, 0, w, 100, "#0e1a33", { to = "#16294f" })
	local title = Paint.text(pad, 8, 8, w * 0.56, 27, "", "#ffffff", { left = true })
	local due = Paint.text(pad, w * 0.62, 6, w * 0.38 - 8, 32, "", "#ffd166", { TextXAlignment = Enum.TextXAlignment.Right })
	local ride: Ride?
	local dot: Frame?
	return function(t)
		if not ride then
			local found = rideOf(part:GetAttribute("Trip"))
			if not found then
				return
			end
			ride = found
			title.Text = found.title
			local stops, names: { string } = found.trip.stops, found.names
			if #stops > 1 then
				Paint.bar(pad, w / 2, 58, w - 60, 3.4, "#5f7fc0", { round = 0.5 })
				for i, stop in stops do
					local x = 30 + (w - 60) * stop.at / found.trip.length
					local here = i == part:GetAttribute("Stop")
					Paint.dot(pad, x, 58, 12, if here then "#ffd166" else "#ffffff")
					local side = if i == 1 then Enum.TextXAlignment.Left elseif i == #stops then Enum.TextXAlignment.Right else Enum.TextXAlignment.Center
					Paint.text(pad, math.clamp(x - 42, 4, w - 88), 73, 84, 17, names[i] or "", if here then "#ffd166" else "#c9d6f5", { TextXAlignment = side })
				end
			else
				Paint.text(pad, 8, 46, w - 16, 20, "Round trip over the sea", "#c9d6f5", { left = true, plain = true })
				Paint.bar(pad, w / 2, 82, w - 40, 3, "#5f7fc0", { round = 0.5 })
			end
			dot = Paint.bar(pad, 0, 58, 16, 9, "#4ad0b8", { round = 0.4 })
		end
		local now = ride :: Ride
		local wait = RideMath.tripDue(now.trip, part:GetAttribute("Stop") or 1, t)
		due.Text = if wait == 0 then "HERE NOW" else minutes(wait)
		due.TextColor3 = Paint.hex(if wait == 0 and t % 1 < 0.5 then "#80ed99" else "#ffd166")
		if dot then
			local u = RideMath.tripStuds(now.trip, t) / now.trip.length
			if #now.trip.stops > 1 then
				Paint.move(pad, dot, 30 + (w - 60) * u, 58)
			else
				Paint.move(pad, dot, 20 + (w - 40) * u, 82)
			end
		end
	end
end

-- Flights: the first one is the plane that really stands outside
local FLIGHTS: { { string } } = {
	{ "Sky Island", "DC 12", "2" },
	{ "Rainbow Falls", "DC 27", "3" },
	{ "Snow Mountain", "DC 31", "2" },
	{ "Candy Valley", "DC 44", "4" },
	{ "Moon Beach", "DC 58", "3" },
	{ "Pancake Hills", "DC 63", "4" },
	{ "Turtle Bay", "DC 70", "2" },
}
local STATUS: { { string } } = {
	{ "ON TIME", "#80ed99" },
	{ "ON TIME", "#80ed99" },
	{ "BOARDING", "#ffd166" },
	{ "TASTY LUNCH ON BOARD", "#a9dcf5" },
	{ "PILOT LOOKS FOR HAT", "#ff9f6b" },
	{ "A CLOUD IS IN THE WAY", "#ff9f6b" },
}
function Boards.flights(pad, part)
	local w = pad.w
	Paint.box(pad, 0, 0, w, 100, "#10131c")
	Paint.box(pad, 0, 0, w, 17, "#ffd166")
	Paint.text(pad, 5, 2.4, w * 0.6, 12, "DEPARTURES", "#10131c", { left = true })
	local clock = Paint.text(pad, w - 50, 2.4, 45, 12, "", "#10131c", { TextXAlignment = Enum.TextXAlignment.Right })
	local columns = { 0.02, 0.17, 0.46, 0.6, 0.68 }
	local widths = { 0.13, 0.28, 0.13, 0.07, 0.31 }
	local rows: { { TextLabel } } = {}
	local count = 6
	for i = 1, count do
		local y = 20 + (i - 1) * 13.2
		if i % 2 == 1 then
			Paint.box(pad, 0, y - 1, w, 13.2, "#1a2030")
		end
		local row = {}
		for k = 1, 5 do
			row[k] = Paint.text(pad, w * columns[k], y + 1, w * widths[k], 9.4, "", if k == 1 then "#ffd166" else "#f4f6fc", { left = true })
		end
		rows[i] = row
	end
	local ride: Ride?
	return function(t)
		ride = ride or rideOf(part:GetAttribute("Trip"))
		clock.Text = hour()
		local first = rows[1]
		first[1].Text, first[2].Text, first[3].Text, first[4].Text = "NOW", "Over the islands", "DC 1", "1"
		if ride then
			local stop, stays = RideMath.tripStop(ride.trip, t)
			local words, colour
			if stop and stays > 8 then
				words, colour = "GET ON! " .. minutes(stays), if t % 1 < 0.5 then "#80ed99" else "#ffffff"
			elseif stop then
				words, colour = "DOORS CLOSE", "#ff9f6b"
			else
				words, colour = "BACK IN " .. minutes(RideMath.tripDue(ride.trip, 1, t)), "#a9dcf5"
			end
			first[5].Text, first[5].TextColor3 = words, Paint.hex(colour)
		end
		-- the other flights move up one line every half minute
		local n = math.floor(t / 30)
		local h = Clock.hour()
		for i = 2, count do
			local one = FLIGHTS[(n + i) % #FLIGHTS + 1]
			local at = (h + (i - 1) * 0.42) % 24
			local state = if i == 2 then STATUS[3] else STATUS[math.floor(Paint.chance(n + i) * 6) + 1]
			local row = rows[i]
			row[1].Text = string.format("%02d:%02d", math.floor(at), math.floor(at % 1 * 12) * 5)
			row[2].Text, row[3].Text, row[4].Text = one[1], one[2], one[3]
			row[5].Text, row[5].TextColor3 = state[1], Paint.hex(state[2])
		end
	end
end

-- The radar in the control tower: green dots for everything that flies
local REACH = 1150
function Boards.radar(pad, part)
	local w = pad.w
	Paint.box(pad, 0, 0, w, 100, "#04140c")
	local x0, y0, r = 50, 50, 46
	for i = 3, 1, -1 do
		Paint.dot(pad, x0, y0, r * 2 * i / 3, ({ "#0f5132", "#0b3d26", "#08301e" })[i])
	end
	Paint.box(pad, x0 - 0.25, y0 - r, 0.5, r * 2, "#1f7a4d")
	Paint.box(pad, x0 - r, y0 - 0.25, r * 2, 0.5, "#1f7a4d")
	local hand = Paint.group(pad, x0 - r, y0 - r, r * 2, r * 2)
	Paint.box(hand, r - 0.6, 0, 1.2, r, "#7dffb0", { round = 0.5 })
	type Blip = { name: string, dot: Frame, label: TextLabel, seen: number, colour: string }
	local blips: { Blip } = {}
	for i, one in { { "DreamPlane", "Dream Air", "#ffffff" }, { "SkyTour", "Sky Tour", "#ffd166" }, { "Gulls", "Birds", "#7dffb0" } } do
		blips[i] = { name = one[1], dot = Paint.dot(pad, -20, 0, 4.4, one[3]), label = Paint.text(pad, -60, 0, 34, 7, one[2], one[3], { left = true }), seen = 0, colour = one[3] }
	end
	-- the list next to it
	if w > 130 then
		Paint.text(pad, 104, 6, w - 108, 9, "IN THE AIR", "#7dffb0", { left = true })
	end
	local lines: { TextLabel } = {}
	for i = 1, 3 do
		lines[i] = Paint.text(pad, 104, 22 + (i - 1) * 14, w - 108, 8.6, "", "#c9ffdf", { left = true, plain = true })
	end
	return function(t)
		local angle = t % 4 / 4 * 360
		hand.frame.Rotation = angle
		for i, blip in blips do
			local ride = rideOf(blip.name)
			if ride then
				local at = ride.centre:PointToWorldSpace(RideMath.tripAt(ride.trip, RideMath.tripStuds(ride.trip, t)))
				local dx, dz = (at.X - part.Position.X) / REACH * r, (at.Z - part.Position.Z) / REACH * r
				local far = math.sqrt(dx * dx + dz * dz)
				if far > r - 3 then
					dx, dz = dx / far * (r - 3), dz / far * (r - 3)
				end
				-- a dot lights up when the hand goes over it, then it gets darker
				local own = math.deg(math.atan2(dx, -dz)) % 360
				local since = (angle - own) % 360 / 360
				blip.dot.BackgroundTransparency = math.min(0.85, since)
				blip.label.TextTransparency = math.min(0.85, since)
				Paint.move(pad, blip.dot, x0 + dx, y0 + dz)
				Paint.move(pad, blip.label, x0 + dx + 4, y0 + dz - 3.4)
				local high = math.max(0, at.Y - 4)
				lines[i].Text = blip.label.Text .. (if high < 6 then "  on the ground" else string.format("  %d high", high // 5 * 5))
			end
		end
	end
end

-- Bowling scores -----------------------------------------------------------------------------------------------
local function throwsOf(part: BasePart): { number }
	local list = {}
	local text = part:GetAttribute("Throws")
	if type(text) == "string" then
		for word in text:gmatch("%d+") do
			table.insert(list, tonumber(word) or 0)
		end
	end
	return list
end
local function marks(balls: { number }): string
	local text = ""
	for i, n in balls do
		local spare = i > 1 and balls[i - 1] ~= 10 and balls[i - 1] + n == 10 and (i ~= 3 or balls[1] == 10)
		text ..= (if i > 1 then " " else "") .. (if spare then "/" elseif n == 10 then "X" elseif n == 0 then "-" else tostring(n))
	end
	return text
end
function Boards.bowl(pad, part)
	local w = pad.w
	Paint.box(pad, 0, 0, w, 100, "#231447", { to = "#4a1f6e" })
	Paint.box(pad, 5, 5, 40, 22, "#ffd166", { round = 0.2 })
	Paint.text(pad, 7, 7, 36, 18, "LANE " .. (part:GetAttribute("Lane") or 1), "#231447")
	local name = Paint.text(pad, 50, 6, w - 56, 20, "", "#ffffff", { left = true })
	local boxes: { { ball: TextLabel, sum: TextLabel, back: Frame } } = {}
	local wide = (w - 10) / 6
	for i = 1, 6 do
		local x = 5 + (i - 1) * wide
		local back = Paint.box(pad, x + 1, 34, wide - 2, 60, if i == 6 then "#ffd166" else "#efe7ff", { round = 0.08 })
		local ball = Paint.text(pad, x + 3, 37, wide - 6, 22, if i == 6 then "TOTAL" else "", "#4a1f6e")
		boxes[i] = { back = back, ball = ball, sum = Paint.text(pad, x + 3, 62, wide - 6, 28, "", "#231447") }
	end
	local before = ""
	return function(t)
		local player = part:GetAttribute("Player")
		local now = tostring(player) .. ":" .. tostring(part:GetAttribute("Throws"))
		local throws = throwsOf(part)
		if now ~= before then
			before = now
			name.Text = if player then tostring(player) else "Who wants to play?"
			local turns, total = BowlMath.score(throws)
			local sum = 0
			for i = 1, BowlMath.TURNS do
				local turn = turns[i]
				boxes[i].ball.Text = if turn then marks(turn.balls) else ""
				if turn and turn.points then
					sum += turn.points
					boxes[i].sum.Text = tostring(sum)
				else
					boxes[i].sum.Text = ""
				end
			end
			boxes[6].sum.Text = tostring(total)
		end
		-- the box of the turn that is being played blinks softly
		local turn = if player then BowlMath.next(throws) else nil
		for i = 1, BowlMath.TURNS do
			boxes[i].back.BackgroundTransparency = if i == turn then 0.15 + 0.15 * math.sin(t * 5) else 0
		end
	end
end

-- Bay Karts --------------------------------------------------------------------------------------------------------
function Boards.laps(pad, part)
	local w = pad.w
	Paint.box(pad, 0, 0, w, 100, "#1d2230")
	-- a chequered strip
	for i = 0, 15 do
		for k = 0, 1 do
			Paint.box(pad, i * w / 16, k * 4, w / 16, 4, if (i + k) % 2 == 0 then "#ffffff" else "#1d2230")
		end
	end
	Paint.text(pad, 8, 11, w - 16, 14, "FASTEST LAPS TODAY", "#ffd166")
	local rows: { { TextLabel } } = {}
	for i = 1, 5 do
		local y = 28 + (i - 1) * 14
		Paint.box(pad, 6, y, w - 12, 12.4, if i % 2 == 1 then "#2a3145" else "#232a3b", { round = 0.2 })
		Paint.text(pad, 9, y + 1.6, 10, 9.2, tostring(i), ({ "#ffd166", "#d7dee8", "#e0a070", "#8fa0c0", "#8fa0c0" })[i])
		rows[i] = { Paint.text(pad, 24, y + 1.6, w - 76, 9.2, "", "#ffffff", { left = true }), Paint.text(pad, w - 50, y + 1.6, 40, 9.2, "", "#80ed99", { TextXAlignment = Enum.TextXAlignment.Right }) }
	end
	return function()
		for i, row in rows do
			local name, time = part:GetAttribute("Name" .. i), part:GetAttribute("Time" .. i)
			row[1].Text = if name then tostring(name) elseif i == 1 then "Nobody yet. Be the first!" else ""
			row[2].Text = if type(time) == "number" then string.format("%.1f s", time) else ""
		end
	end
end

-- The football match -----------------------------------------------------------------------------------------------------
function Boards.match(pad, part)
	local w = pad.w
	Paint.box(pad, 0, 0, w, 100, "#0c1f3f", { to = "#0a2f2a" })
	Paint.box(pad, 0, 0, w * 0.5, 6, "#5ed0c8")
	Paint.box(pad, w * 0.5, 0, w * 0.5, 6, "#ffb703")
	Paint.text(pad, w * 0.03, 12, w * 0.33, 18, "SEA STARS", "#5ed0c8")
	Paint.text(pad, w * 0.64, 12, w * 0.33, 18, "SUN KINGS", "#ffb703")
	local left = Paint.text(pad, w * 0.06, 31, w * 0.27, 44, "0", "#ffffff")
	local right = Paint.text(pad, w * 0.67, 31, w * 0.27, 44, "0", "#ffffff")
	local clock = Paint.text(pad, w * 0.38, 12, w * 0.24, 17, "", "#c9d6f5")
	Paint.dot(pad, w / 2, 53, 26, "#fafafa")
	Paint.dot(pad, w / 2, 53, 10, "#26303f")
	for i = 0, 4 do
		local a = i / 5 * 2 * math.pi
		Paint.dot(pad, w / 2 + math.sin(a) * 11, 53 - math.cos(a) * 11, 5, "#26303f")
	end
	local line = Paint.text(pad, w * 0.03, 78, w * 0.94, 17, "", "#ffffff")
	return function(t)
		left.Text, right.Text = tostring(part:GetAttribute("Left") or 0), tostring(part:GetAttribute("Right") or 0)
		clock.Text = hour()
		local winner, since = part:GetAttribute("Winner"), t - (part:GetAttribute("GoalAt") or -100)
		if winner then
			line.Text = (if winner == "Left" then "SEA STARS" else "SUN KINGS") .. " WIN THE MATCH!"
			line.TextColor3 = Paint.hex(if t % 0.8 < 0.4 then "#ffd166" else "#ffffff")
		elseif since < 7 then
			local who = part:GetAttribute("Scorer")
			line.Text = "GOAL!" .. (if who then " " .. tostring(who) .. "!" else "")
			line.TextColor3 = Paint.hex(if t % 0.6 < 0.3 then "#80ed99" else "#ffffff")
		else
			line.Text = ({ "KICK THE BALL INTO A GOAL", "FIVE GOALS WIN THE MATCH", "WELCOME TO DREAM BAY STADIUM" })[math.floor(t / 6) % 3 + 1]
			line.TextColor3 = Paint.hex("#c9d6f5")
		end
	end
end

return Boards
