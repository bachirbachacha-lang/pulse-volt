--!strict
-- DREAM CITY: three small games for the arcade machines. They work with keys, mouse, finger and controller.
-- Nothing can be won or lost for real: the points are only for fun and stay on this device.
local ContextActionService = game:GetService("ContextActionService")
local RunService = game:GetService("RunService")
local UserInputService = game:GetService("UserInputService")
local Paint = require(script.Parent.Paint)
local Sounds = require(game:GetService("ReplicatedStorage"):WaitForChild("DreamCity").Sounds)
local Ui = require(script.Parent.Ui)

local Arcade = {}
type Pad = Paint.Pad
-- what the player is doing right now. side: -1 left, 1 right. x: where the finger or mouse is on the picture, if it is there.
type Input = { side: number, x: number?, hop: boolean }
type Game = { step: (dt: number, input: Input) -> boolean, points: () -> number }
type Info = { name: string, help: string, make: (pad: Pad, beep: (n: number) -> ()) -> Game }

local best: { number } = { 0, 0, 0 }
Arcade.best = best

local function near(a: number, b: number, distance: number): boolean
	return math.abs(a - b) < distance
end

local games: { Info } = {}
Arcade.games = games

-- 1 Star Catch: move the basket, catch the stars, keep away from the rain clouds ------------------------------
games[1] = {
	name = "Star Catch",
	help = "Catch the stars! Grey clouds cost a heart.",
	make = function(pad, beep)
		local w = pad.w
		Paint.box(pad, 0, 0, w, 100, "#10103a", { to = "#3b1c6b" })
		for i = 1, 26 do
			Paint.dot(pad, Paint.chance(i) * w, Paint.chance(i + 40) * 90, 0.7, "#ffffff", { BackgroundTransparency = 0.4 })
		end
		Paint.box(pad, 0, 94, w, 6, "#241552")
		local basket = Paint.group(pad, w / 2, 86, 20, 9, { AnchorPoint = Vector2.new(0.5, 0.5) })
		Paint.box(basket, 0, 2, 20, 7, "#e09f3e", { round = 0.35 })
		Paint.box(basket, 0, 0, 20, 2.6, "#fff3b0", { round = 0.5 })
		local hearts = {}
		for i = 1, 3 do
			hearts[i] = Paint.dot(pad, w - 4 - (i - 1) * 6, 6, 4.6, "#ff4d6d")
		end
		type Thing = { frame: GuiObject, x: number, y: number, kind: string, fall: number }
		local things: { Thing } = {}
		local x, points, lives, clock, due = w / 2, 0, 3, 0, 0
		return {
			points = function()
				return points
			end,
			step = function(dt, input)
				clock += dt
				if input.side ~= 0 then
					x += input.side * 92 * dt
				elseif input.x then
					x += (input.x - x) * math.min(1, 14 * dt)
				end
				x = math.clamp(x, 10, w - 10)
				Paint.move(pad, basket.frame, x, 86)
				due -= dt
				if due <= 0 then
					due = math.max(0.32, 0.95 - clock * 0.011)
					local dice = math.random()
					local kind = if dice < 0.24 then "cloud" elseif dice > 0.92 then "gold" else "star"
					local at = 6 + math.random() * (w - 12)
					local frame: GuiObject
					if kind == "cloud" then
						local cloud = Paint.group(pad, at, -6, 14, 8, { AnchorPoint = Vector2.new(0.5, 0.5) })
						Paint.box(cloud, 0, 3, 14, 5, "#8d99ae", { round = 0.5 })
						Paint.dot(cloud, 5, 4, 6, "#a3aec2")
						Paint.dot(cloud, 9, 3.4, 6.8, "#a3aec2")
						frame = cloud.frame
					else
						local star = Paint.group(pad, at, -6, 8, 8, { AnchorPoint = Vector2.new(0.5, 0.5) })
						local colour = if kind == "gold" then "#ff9f1c" else "#ffe14d"
						Paint.bar(star, 4, 4, 5.6, 5.6, colour)
						Paint.bar(star, 4, 4, 5.6, 5.6, colour, { Rotation = 45 })
						Paint.dot(star, 4, 4, 2.4, "#ffffff")
						frame = star.frame
					end
					table.insert(things, { frame = frame, x = at, y = -6, kind = kind, fall = 26 + clock * 0.55 + math.random() * 14 })
				end
				for i = #things, 1, -1 do
					local thing = things[i]
					thing.y += thing.fall * dt
					Paint.move(pad, thing.frame, thing.x, thing.y)
					local caught = thing.y > 80 and thing.y < 90 and near(thing.x, x, 13)
					if caught or thing.y > 100 then
						if caught and thing.kind == "cloud" then
							lives -= 1
							beep(-10)
							for n, heart in hearts do
								heart.BackgroundColor3 = Paint.hex(if n <= lives then "#ff4d6d" else "#3a3560")
							end
						elseif caught then
							points += if thing.kind == "gold" then 5 else 1
							beep(if thing.kind == "gold" then 16 else 7 + points % 5)
						end
						thing.frame:Destroy()
						table.remove(things, i)
					end
				end
				return lives > 0
			end,
		}
	end,
}

-- 2 Cloud Hop: the little orange ball hops from gap to gap -----------------------------------------------------
games[2] = {
	name = "Cloud Hop",
	help = "Tap, click or press Space to hop. Fly through the gaps!",
	make = function(pad, beep)
		local w = pad.w
		Paint.box(pad, 0, 0, w, 100, "#3aa0e8", { to = "#c9f0ff" })
		Paint.dot(pad, w * 0.84, 16, 14, "#fff3b0")
		Paint.box(pad, 0, 95, w, 5, "#7bc86c")
		type Gate = { top: Frame, bottom: Frame, x: number, gap: number, done: boolean }
		local gates: { Gate } = {}
		local far = math.max(46, w * 0.42)
		for i = 1, math.ceil(w / far) + 1 do
			gates[i] = {
				top = Paint.box(pad, 0, -20, 13, 40, "#ffffff", { round = 0.35 }),
				bottom = Paint.box(pad, 0, 60, 13, 60, "#ffffff", { round = 0.35 }),
				x = w + 12 + (i - 1) * far,
				gap = 34 + math.random() * 30,
				done = false,
			}
		end
		local hero = Paint.group(pad, w * 0.26, 45, 9, 9, { AnchorPoint = Vector2.new(0.5, 0.5) })
		Paint.dot(hero, 4.5, 4.5, 9, "#ff7a2f")
		Paint.dot(hero, 6.2, 3.4, 2.6, "#ffffff")
		Paint.dot(hero, 6.7, 3.4, 1.3, "#1b1b1d")
		Paint.oval(hero, 2.6, 5.4, 4, 2.6, "#ffb37a")
		local y, speed, points, clock, flying = 45, 0, 0, 0, false
		return {
			points = function()
				return points
			end,
			step = function(dt, input)
				if input.hop then
					flying = true
					speed = -56
					beep(4)
				end
				-- nothing falls before the first hop
				if not flying then
					clock += dt
					Paint.move(pad, hero.frame, w * 0.26, 45 + math.sin(clock * 3) * 2)
					return true
				end
				clock += dt
				speed += 150 * dt
				y += speed * dt
				Paint.move(pad, hero.frame, w * 0.26, y)
				hero.frame.Rotation = math.clamp(speed * 0.4, -24, 50)
				local wide = math.max(27, 36 - points * 0.35)
				local alive = y < 92 and y > -6
				for _, gate in gates do
					gate.x -= (30 + math.min(18, points * 0.6)) * dt
					if gate.x < -14 then
						gate.x += #gates * far
						gate.gap = 30 + math.random() * 38
						gate.done = false
					end
					Paint.move(pad, gate.top, gate.x, -30)
					Paint.size(pad, gate.top, 13, 30 + gate.gap - wide / 2)
					Paint.move(pad, gate.bottom, gate.x, gate.gap + wide / 2)
					Paint.size(pad, gate.bottom, 13, 130 - gate.gap)
					if near(gate.x + 6.5, w * 0.26, 10) and not near(y, gate.gap, wide / 2 - 4) then
						alive = false
					end
					if not gate.done and gate.x + 13 < w * 0.26 then
						gate.done = true
						points += 1
						beep(12)
					end
				end
				if not alive then
					beep(-12)
				end
				return alive
			end,
		}
	end,
}

-- 3 Block Pop: choose groups of the same colour -------------------------------------------------------------------
local BLOCKS = { "#ff5e7a", "#ffd166", "#4cc9f0", "#80ed99" }
local COLUMNS, ROWS = 8, 7
-- all neighbours with the same colour, starting from one block
function Arcade.group(grid: { { number } }, column: number, row: number): { { number } }
	local colour = grid[column] and grid[column][row] or 0
	local found: { { number } } = {}
	if colour == 0 then
		return found
	end
	local seen: { [number]: boolean } = {}
	local open = { { column, row } }
	while #open > 0 do
		local at = table.remove(open) :: { number }
		local c, r = at[1], at[2]
		local key = c * 100 + r
		if c >= 1 and c <= COLUMNS and r >= 1 and r <= ROWS and not seen[key] and grid[c][r] == colour then
			seen[key] = true
			table.insert(found, at)
			table.insert(open, { c + 1, r })
			table.insert(open, { c - 1, r })
			table.insert(open, { c, r + 1 })
			table.insert(open, { c, r - 1 })
		end
	end
	return found
end
-- blocks fall down (row 1 is the bottom) and empty columns close up
function Arcade.settle(grid: { { number } })
	local columns: { { number } } = {}
	for c = 1, COLUMNS do
		local kept = {}
		for r = 1, ROWS do
			if grid[c][r] ~= 0 then
				table.insert(kept, grid[c][r])
			end
		end
		if #kept > 0 then
			table.insert(columns, kept)
		end
	end
	for c = 1, COLUMNS do
		for r = 1, ROWS do
			grid[c][r] = if columns[c] then columns[c][r] or 0 else 0
		end
	end
end
function Arcade.canPlay(grid: { { number } }): boolean
	for c = 1, COLUMNS do
		for r = 1, ROWS do
			local colour = grid[c][r]
			if colour ~= 0 and (r < ROWS and grid[c][r + 1] == colour or c < COLUMNS and grid[c + 1][r] == colour) then
				return true
			end
		end
	end
	return false
end
function Arcade.newGrid(): { { number } }
	local grid = {}
	for c = 1, COLUMNS do
		grid[c] = {}
		for r = 1, ROWS do
			grid[c][r] = math.random(#BLOCKS)
		end
	end
	return grid
end

games[3] = {
	name = "Block Pop",
	help = "Tap blocks that touch and have the same colour. Big groups give many more points!",
	make = function(pad, beep)
		local w = pad.w
		Paint.box(pad, 0, 0, w, 100, "#1d1030", { to = "#5b1a4a" })
		local s = math.min(100 / ROWS, w / COLUMNS) * 0.92
		local left, bottom = (w - s * COLUMNS) / 2, 50 + s * ROWS / 2
		Paint.box(pad, left - 1.5, bottom - s * ROWS - 1.5, s * COLUMNS + 3, s * ROWS + 3, "#120a20", { round = 0.03 })
		local grid = Arcade.newGrid()
		local points, over = 0, false
		local buttons: { { TextButton } } = {}
		local function show()
			for c = 1, COLUMNS do
				for r = 1, ROWS do
					local colour, button = grid[c][r], buttons[c][r]
					button.Visible = colour ~= 0
					if colour ~= 0 then
						button.BackgroundColor3 = Paint.hex(BLOCKS[colour])
					end
				end
			end
		end
		for c = 1, COLUMNS do
			buttons[c] = {}
			for r = 1, ROWS do
				local button = Instance.new("TextButton")
				button.BorderSizePixel = 0
				button.Text = ""
				button.AutoButtonColor = true
				button.Position = UDim2.fromScale((left + (c - 1) * s + 0.4) / w, (bottom - r * s + 0.4) / 100)
				button.Size = UDim2.fromScale((s - 0.8) / w, (s - 0.8) / 100)
				local corner = Instance.new("UICorner")
				corner.CornerRadius = UDim.new(0.22, 0)
				corner.Parent = button
				button.Activated:Connect(function()
					local group = Arcade.group(grid, c, r)
					if over or #group < 2 then
						beep(-8)
						return
					end
					for _, at in group do
						grid[at[1]][at[2]] = 0
					end
					points += #group * (#group - 1)
					beep(math.min(18, 2 + #group * 2))
					Arcade.settle(grid)
					show()
					if not Arcade.canPlay(grid) then
						-- a clean table is worth a present
						if grid[1][1] == 0 then
							points += 100
						end
						over = true
					end
				end)
				button.Parent = pad.frame
				buttons[c][r] = button
			end
		end
		show()
		return {
			points = function()
				return points
			end,
			step = function()
				return not over
			end,
		}
	end,
}

-- The window around a game ---------------------------------------------------------------------------------------------
local KEYS = "DreamCityArcade"
function Arcade.open(which: number)
	local info = games[which] or games[1]
	local number = if games[which] then which else 1
	local window = Ui.window(info.name, 700, 560, 16)
	local bar = Ui.make("Frame", { BackgroundTransparency = 1, Size = UDim2.new(1, 0, 0, 30) }, window.body)
	local score = Ui.words(bar, "", UDim2.fromScale(0, 0), UDim2.fromScale(0.5, 1), 22, { TextXAlignment = Enum.TextXAlignment.Left, Font = Enum.Font.GothamBold })
	local record = Ui.words(bar, "", UDim2.fromScale(0.5, 0), UDim2.fromScale(0.5, 1), 18, { TextXAlignment = Enum.TextXAlignment.Right, TextColor3 = Ui.look.dim })
	local holder = Ui.make("Frame", { BackgroundTransparency = 1, Position = UDim2.fromOffset(0, 36), Size = UDim2.new(1, 0, 1, -36) }, window.body)
	local pad = Paint.pad(holder, 1.36, "#000000")
	Ui.round(pad.frame, 10)

	local tones = Instance.new("Sound")
	tones.SoundId, tones.Volume = Sounds.note.id, 0.35
	tones.Parent = window.card
	local function beep(n: number)
		tones.PlaybackSpeed = 2 ^ (n / 12)
		tones:Play()
	end

	local input: Input = { side = 0, x = nil, hop = false }
	local left, right = false, false
	local running: Game?
	local shown = 0 -- when the card with the start button came up
	local start: () -> ()
	-- the keys belong to the game now, so the character stays where it is
	local function pressed(_: string, state: Enum.UserInputState, object: InputObject)
		local down = state == Enum.UserInputState.Begin
		local key = object.KeyCode
		if not running then
			-- Space, Enter or A starts a new round, but not in the same moment the last one ended
			if down and os.clock() - shown > 0.7 and (key == Enum.KeyCode.Space or key == Enum.KeyCode.Return or key == Enum.KeyCode.ButtonA) then
				start()
			end
			left, right, input.side = false, false, 0
			return Enum.ContextActionResult.Sink
		end
		if key == Enum.KeyCode.A or key == Enum.KeyCode.Left or key == Enum.KeyCode.DPadLeft then
			left = down
		elseif key == Enum.KeyCode.D or key == Enum.KeyCode.Right or key == Enum.KeyCode.DPadRight then
			right = down
		elseif down and which ~= 3 and (key == Enum.KeyCode.Space or key == Enum.KeyCode.W or key == Enum.KeyCode.Up or key == Enum.KeyCode.ButtonA) then
			input.hop = true
		elseif which == 3 and key == Enum.KeyCode.ButtonA then
			return Enum.ContextActionResult.Pass
		end
		input.side = (if right then 1 else 0) - (if left then 1 else 0)
		return Enum.ContextActionResult.Sink
	end
	ContextActionService:BindActionAtPriority(KEYS, pressed, false, 3000, Enum.KeyCode.A, Enum.KeyCode.D, Enum.KeyCode.W, Enum.KeyCode.S, Enum.KeyCode.Left, Enum.KeyCode.Right, Enum.KeyCode.Up, Enum.KeyCode.Down, Enum.KeyCode.Space, Enum.KeyCode.Return, Enum.KeyCode.DPadLeft, Enum.KeyCode.DPadRight, Enum.KeyCode.ButtonA)

	local links: { RBXScriptConnection } = {}
	local frame: GuiObject = pad.frame
	table.insert(links, frame.InputBegan:Connect(function(object)
		if object.UserInputType == Enum.UserInputType.MouseButton1 or object.UserInputType == Enum.UserInputType.Touch then
			input.hop = true
			input.x = (object.Position.X - frame.AbsolutePosition.X) / math.max(1, frame.AbsoluteSize.X) * pad.w
		end
	end))
	table.insert(links, frame.InputChanged:Connect(function(object)
		if object.UserInputType == Enum.UserInputType.MouseMovement or object.UserInputType == Enum.UserInputType.Touch then
			input.x = (object.Position.X - frame.AbsolutePosition.X) / math.max(1, frame.AbsoluteSize.X) * pad.w
		end
	end))
	frame.Active = true

	local function card(title: string, words: string, button: string)
		shown = os.clock()
		local sheet = Ui.make("Frame", { BackgroundColor3 = Ui.look.card, BackgroundTransparency = 0.12, Size = UDim2.fromScale(1, 1), ZIndex = 30, Active = true }, frame)
		Ui.words(sheet, title, UDim2.fromScale(0.08, 0.16), UDim2.fromScale(0.84, 0.2), 44, { Font = Enum.Font.GothamBold, TextColor3 = Ui.look.gold, ZIndex = 31 })
		Ui.words(sheet, words, UDim2.fromScale(0.1, 0.38), UDim2.fromScale(0.8, 0.22), 22, { ZIndex = 31 })
		local go = Ui.button(sheet, button, UDim2.fromScale(0.3, 0.68), UDim2.fromScale(0.4, 0.15), function()
			start()
		end, { BackgroundColor3 = Color3.fromRGB(63, 145, 92), ZIndex = 31 })
		for _, thing in go:GetChildren() do
			if thing:IsA("GuiObject") then
				thing.ZIndex = 32
			end
		end
		if UserInputService.GamepadEnabled and not UserInputService.MouseEnabled then
			game:GetService("GuiService").SelectedObject = go
		end
	end
	local function label(points: number)
		score.Text = "Points: " .. points
		record.Text = "Best today: " .. math.max(best[number], points)
	end
	start = function()
		for _, thing in frame:GetChildren() do
			if thing:IsA("GuiObject") then
				thing:Destroy()
			end
		end
		input.hop, input.x = false, nil
		label(0)
		running = info.make(pad, beep)
	end
	table.insert(links, RunService.RenderStepped:Connect(function(dt)
		local now = running
		if not now then
			return
		end
		local goes = now.step(math.min(dt, 0.05), input)
		input.hop = false
		local points = now.points()
		label(points)
		if not goes then
			running = nil
			local record_ = points > best[number]
			best[number] = math.max(best[number], points)
			card(if record_ then "New best!" else "Well played!", "You got " .. points .. (if points == 1 then " point." else " points."), "Play again")
		end
	end))
	label(0)
	card(info.name, info.help, "Start")
	window.closed = function()
		running = nil
		for _, link in links do
			link:Disconnect()
		end
		ContextActionService:UnbindAction(KEYS)
	end
end

return Arcade
