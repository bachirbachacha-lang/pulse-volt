--!strict
-- DREAM CITY: everything you see flat on your screen. Messages, lists, books, letters, the quiz and the map.
-- It all works with a mouse, with a finger and with a controller.
local GuiService = game:GetService("GuiService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local TweenService = game:GetService("TweenService")
local city = ReplicatedStorage:WaitForChild("DreamCity")
local Config = require(city.Config)
local Places = require(city.Places)
local Quality = require(script.Parent.Quality)
local Stories = require(city.Stories)
local Remotes = city.Remotes

local me = Players.LocalPlayer
local Ui = {}

-- one place for all colours and letters
local LOOK = {
	card = Color3.fromRGB(17, 23, 39),
	soft = Color3.fromRGB(30, 39, 62),
	line = Color3.fromRGB(58, 71, 104),
	gold = Color3.fromRGB(240, 192, 96),
	text = Color3.fromRGB(244, 246, 252),
	dim = Color3.fromRGB(171, 181, 205),
	paper = Color3.fromRGB(250, 244, 230),
	ink = Color3.fromRGB(60, 46, 36),
}
Ui.look = LOOK
local BOLD, PLAIN = Enum.Font.GothamBold, Enum.Font.GothamMedium

-- makes one thing on the screen from a list of settings
function Ui.make(class: string, settings: { [string]: any }, parent: Instance?): any
	local thing = Instance.new(class) :: any
	if thing:IsA("GuiObject") then
		thing.BorderSizePixel = 0
	end
	for name, value in settings do
		thing[name] = value
	end
	thing.Parent = parent
	return thing
end
local make = Ui.make

function Ui.round(parent: Instance, pixels: number)
	make("UICorner", { CornerRadius = UDim.new(0, pixels) }, parent)
end

function Ui.words(parent: Instance, text: string, place: UDim2, size: UDim2, most: number, settings: { [string]: any }?): TextLabel
	local label = make("TextLabel", {
		BackgroundTransparency = 1,
		Position = place,
		Size = size,
		Text = text,
		TextColor3 = LOOK.text,
		Font = PLAIN,
		TextScaled = true,
		TextWrapped = true,
	}, nil)
	for name, value in settings or ({} :: { [string]: any }) do
		label[name] = value
	end
	make("UITextSizeConstraint", { MaxTextSize = most, MinTextSize = 8 }, label)
	label.Parent = parent
	return label
end
local words = Ui.words

local screen: ScreenGui = make("ScreenGui", { Name = "DreamCityScreen", ResetOnSpawn = false, DisplayOrder = 20, ZIndexBehavior = Enum.ZIndexBehavior.Sibling }, me:WaitForChild("PlayerGui"))
Ui.screen = screen

function Ui.button(parent: Instance, text: string, place: UDim2, size: UDim2, clicked: () -> (), settings: { [string]: any }?): TextButton
	local button = make("TextButton", {
		Position = place,
		Size = size,
		BackgroundColor3 = LOOK.soft,
		AutoButtonColor = true,
		Text = "",
		Selectable = true,
	}, nil)
	Ui.round(button, 10)
	local label = words(button, text, UDim2.fromScale(0.05, 0.12), UDim2.fromScale(0.9, 0.76), 20, { Font = BOLD })
	for name, value in settings or ({} :: { [string]: any }) do
		if name == "TextColor3" then
			label.TextColor3 = value
		else
			button[name] = value
		end
	end
	button.Activated:Connect(clicked)
	button.Parent = parent
	return button
end

-- Small messages at the top ------------------------------------------------------------------
local tray = make("Frame", { Name = "Messages", BackgroundTransparency = 1, AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.new(0.5, 0, 0, 10), Size = UDim2.new(0.9, 0, 0, 200) }, screen)
make("UISizeConstraint", { MaxSize = Vector2.new(520, 200) }, tray)
make("UIListLayout", { Padding = UDim.new(0, 6), HorizontalAlignment = Enum.HorizontalAlignment.Center, SortOrder = Enum.SortOrder.LayoutOrder }, tray)
local shown: { GuiObject } = {}
local lastOrder = 0
function Ui.toast(text: string)
	-- the same message twice is only shown once
	for _, old in shown do
		if old:GetAttribute("Text") == text then
			return
		end
	end
	while #shown >= 3 do
		local first = table.remove(shown, 1)
		if first then
			first:Destroy()
		end
	end
	lastOrder += 1
	local pill = make("CanvasGroup", { BackgroundColor3 = LOOK.card, BackgroundTransparency = 0.08, GroupTransparency = 1, Size = UDim2.new(1, 0, 0, if #text > 52 then 52 else 36), LayoutOrder = lastOrder }, nil)
	pill:SetAttribute("Text", text)
	Ui.round(pill, 12)
	make("Frame", { BackgroundColor3 = LOOK.gold, Size = UDim2.new(0, 5, 1, 0) }, pill)
	words(pill, text, UDim2.new(0, 18, 0.12, 0), UDim2.new(1, -32, 0.76, 0), 18, {})
	pill.Parent = tray
	table.insert(shown, pill)
	TweenService:Create(pill, TweenInfo.new(0.2), { GroupTransparency = 0 }):Play()
	task.delay(math.clamp(1.8 + #text * 0.045, 2.6, 6.5), function()
		if pill.Parent then
			TweenService:Create(pill, TweenInfo.new(0.35), { GroupTransparency = 1 }):Play()
			task.wait(0.4)
			local i = table.find(shown, pill)
			if i then
				table.remove(shown, i)
			end
			pill:Destroy()
		end
	end)
end

-- Windows --------------------------------------------------------------------------------------
-- Only one window is open at a time. Walking away closes it.
type Window = { card: Frame, body: Frame, closed: (() -> ())? }
local open: Window?
local function rootPlace(): Vector3?
	local character = me.Character
	local root = if character then character:FindFirstChild("HumanoidRootPart") else nil
	return if root and root:IsA("BasePart") then root.Position else nil
end

function Ui.close()
	local window = open
	open = nil
	if window then
		window.card:Destroy()
		if window.closed then
			window.closed()
		end
	end
end
function Ui.isOpen(): boolean
	return open ~= nil
end

function Ui.window(title: string, width: number, height: number, leash: number?): Window
	Ui.close()
	local card = make("Frame", { Name = "Window", AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.52), Size = UDim2.fromScale(0.94, 0.86), BackgroundColor3 = LOOK.card, Active = true }, nil)
	make("UISizeConstraint", { MaxSize = Vector2.new(width, height) }, card)
	Ui.round(card, 16)
	make("UIStroke", { Color = LOOK.gold, Transparency = 0.45, Thickness = 1.5 }, card)
	words(card, title, UDim2.new(0, 20, 0, 10), UDim2.new(1, -84, 0, 34), 24, { Font = BOLD, TextXAlignment = Enum.TextXAlignment.Left, TextColor3 = LOOK.gold })
	local cross = Ui.button(card, "X", UDim2.new(1, -50, 0, 8), UDim2.fromOffset(40, 38), Ui.close, {})
	local body = make("Frame", { Name = "Body", BackgroundTransparency = 1, Position = UDim2.new(0, 16, 0, 54), Size = UDim2.new(1, -32, 1, -70) }, card)
	local window: Window = { card = card, body = body, closed = nil }
	open = window
	card.Parent = screen
	if GuiService.SelectedObject or game:GetService("UserInputService").GamepadEnabled and not game:GetService("UserInputService").MouseEnabled then
		GuiService.SelectedObject = cross
	end
	local from = rootPlace()
	if leash and from then
		task.spawn(function()
			while open == window do
				local here = rootPlace()
				if not here or (here - from).Magnitude > leash then
					Ui.close()
				end
				task.wait(0.25)
			end
		end)
	end
	return window
end

-- a list that scrolls when it is long
local function list(parent: Instance, columns: number, height: number, place: UDim2, size: UDim2): ScrollingFrame
	local frame = make("ScrollingFrame", {
		BackgroundTransparency = 1,
		Position = place,
		Size = size,
		CanvasSize = UDim2.new(),
		AutomaticCanvasSize = Enum.AutomaticSize.Y,
		ScrollBarThickness = 5,
		ScrollBarImageColor3 = LOOK.gold,
		ScrollingDirection = Enum.ScrollingDirection.Y,
		ClipsDescendants = true,
	}, parent)
	make("UIGridLayout", { CellSize = UDim2.new(1 / columns, -10, 0, height), CellPadding = UDim2.fromOffset(8, 8), SortOrder = Enum.SortOrder.LayoutOrder }, frame)
	return frame
end

local windows: { [string]: (data: any) -> () } = {}
Ui.windows = windows

function windows.choose(data)
	local options: { string } = data.options
	local columns = if #options > 5 then 2 else 1
	local rows = math.ceil(#options / columns)
	local window = Ui.window(data.title, if columns == 2 then 520 else 380, math.min(470, 78 + rows * 56), 17)
	local frame = list(window.body, columns, 48, UDim2.new(), UDim2.fromScale(1, 1))
	for i, option in options do
		Ui.button(frame, option, UDim2.new(), UDim2.new(), function()
			Remotes.Answer:FireServer(data.token, i)
			Ui.close()
		end, { LayoutOrder = i })
	end
end

function windows.quiz(data)
	local window = Ui.window(data.title, 560, 360, 20)
	words(window.body, data.question, UDim2.new(), UDim2.fromScale(1, 0.4), 26, { Font = BOLD })
	local colours = { Color3.fromRGB(52, 116, 201), Color3.fromRGB(198, 74, 74), Color3.fromRGB(63, 145, 92), Color3.fromRGB(176, 120, 38) }
	for i, option in data.options do
		local x, y = (i - 1) % 2, math.floor((i - 1) / 2)
		Ui.button(window.body, option, UDim2.new(x * 0.51, 0, 0.44 + y * 0.29, 0), UDim2.fromScale(0.49, 0.26), function()
			Remotes.Answer:FireServer(data.token, i)
			Ui.close()
		end, { BackgroundColor3 = colours[i] })
	end
end

-- a sheet of paper for books, letters and certificates
local function sheet(title: string, width: number, height: number): Frame
	local window = Ui.window(title, width, height, 17)
	local paper = make("Frame", { BackgroundColor3 = LOOK.paper, Size = UDim2.fromScale(1, 1) }, window.body)
	Ui.round(paper, 8)
	return paper
end
local SERIF = Enum.Font.Merriweather

function windows.book(data)
	local book = Stories.books[data.index] or Stories.books[1]
	local paper = sheet(book.title, 560, 430)
	local page = 1
	local text = words(paper, "", UDim2.fromScale(0.08, 0.1), UDim2.fromScale(0.84, 0.64), 23, { Font = SERIF, TextColor3 = LOOK.ink })
	local count = words(paper, "", UDim2.fromScale(0.38, 0.84), UDim2.fromScale(0.24, 0.08), 16, { Font = SERIF, TextColor3 = LOOK.ink })
	local function turn(by: number)
		page = math.clamp(page + by, 1, #book.pages)
		text.Text = book.pages[page]
		count.Text = page .. " / " .. #book.pages
	end
	Ui.button(paper, "Back", UDim2.fromScale(0.05, 0.81), UDim2.fromScale(0.26, 0.14), function()
		turn(-1)
	end)
	Ui.button(paper, "Next", UDim2.fromScale(0.69, 0.81), UDim2.fromScale(0.26, 0.14), function()
		if page == #book.pages then
			Ui.close()
		else
			turn(1)
		end
	end)
	turn(0)
end

function windows.letter(data)
	local letter = Stories.letters[data.index] or Stories.letters[1]
	local paper = sheet("You have mail!", 460, 330)
	words(paper, letter, UDim2.fromScale(0.08, 0.1), UDim2.fromScale(0.84, 0.8), 22, { Font = SERIF, TextColor3 = LOOK.ink })
end

function windows.certificate(data)
	local paper = sheet("Fresh from the printer", 520, 350)
	make("UIStroke", { Color = Color3.fromRGB(196, 150, 60), Thickness = 4 }, paper)
	words(paper, "CERTIFICATE", UDim2.fromScale(0.1, 0.08), UDim2.fromScale(0.8, 0.18), 34, { Font = SERIF, TextColor3 = Color3.fromRGB(160, 112, 34) })
	words(paper, me.DisplayName, UDim2.fromScale(0.1, 0.32), UDim2.fromScale(0.8, 0.18), 30, { Font = SERIF, TextColor3 = LOOK.ink })
	words(paper, data.text, UDim2.fromScale(0.1, 0.55), UDim2.fromScale(0.8, 0.18), 22, { Font = SERIF, TextColor3 = LOOK.ink })
	words(paper, "Dream City", UDim2.fromScale(0.1, 0.8), UDim2.fromScale(0.8, 0.1), 16, { Font = SERIF, TextColor3 = Color3.fromRGB(160, 112, 34) })
end

-- "Sky Train: 23": counts down while you wait for a ride. It does not stop you from walking around.
local ticket: Frame?
function windows.waiting(data)
	if ticket then
		ticket:Destroy()
		ticket = nil
	end
	if not data.till then
		return
	end
	local card = make("Frame", { Name = "Waiting", BackgroundColor3 = LOOK.card, BackgroundTransparency = 0.06, AnchorPoint = Vector2.new(0.5, 1), Position = UDim2.new(0.5, 0, 1, -84), Size = UDim2.fromOffset(330, 74) }, screen)
	Ui.round(card, 14)
	make("UIStroke", { Color = LOOK.gold, Transparency = 0.45, Thickness = 1.5 }, card)
	local count = words(card, "", UDim2.fromScale(0.03, 0.12), UDim2.fromScale(0.2, 0.76), 36, { Font = BOLD, TextColor3 = LOOK.gold })
	words(card, data.title, UDim2.fromScale(0.26, 0.12), UDim2.fromScale(0.7, 0.36), 20, { Font = BOLD, TextXAlignment = Enum.TextXAlignment.Left })
	words(card, "Wait here. You get on by yourself.", UDim2.fromScale(0.26, 0.52), UDim2.fromScale(0.7, 0.32), 15, { TextColor3 = LOOK.dim, TextXAlignment = Enum.TextXAlignment.Left })
	ticket = card
	task.spawn(function()
		while card.Parent and workspace:GetServerTimeNow() < data.till + 15 do
			count.Text = tostring(math.max(0, math.ceil(data.till - workspace:GetServerTimeNow())))
			task.wait(0.2)
		end
		card:Destroy()
	end)
end

-- The map -------------------------------------------------------------------------------------------
-- One page for every city. It opens on the page of the city where you are.
local function cityAt(place: Vector3?): number
	if place then
		for i, one in Places.cities do
			local e = one.edge
			if place.X >= e.x0 and place.X <= e.x1 and place.Z >= e.z0 - 40 and place.Z <= e.z1 + 40 then
				return i
			end
		end
		return if place.X > Places.cities[1].edge.x1 then 2 else 1
	end
	return 1
end

-- draws the page of one city. The map lies on its side, so it fits a wide screen: x goes up, z goes to the right.
local function mapPage(body: Frame, which: number, go: (i: number) -> ()): Frame
	local page = make("Frame", { Name = "Page", BackgroundTransparency = 1, Size = UDim2.fromScale(1, 1) }, body)
	local edge = Places.cities[which].edge
	local wide, tall = edge.z1 - edge.z0, edge.x1 - edge.x0
	local holder = make("Frame", { BackgroundTransparency = 1, Size = UDim2.new(0.7, -8, 1, 0) }, page)
	local map = make("Frame", { BackgroundColor3 = Color3.fromRGB(196, 214, 170), AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Size = UDim2.fromScale(1, 1), ClipsDescendants = true }, holder)
	make("UIAspectRatioConstraint", { AspectRatio = wide / tall }, map)
	Ui.round(map, 10)
	local function area(x0: number, x1: number, z0: number, z1: number): (UDim2, UDim2)
		return UDim2.fromScale((z0 - edge.z0) / wide, (edge.x1 - x1) / tall), UDim2.fromScale((z1 - z0) / wide, (x1 - x0) / tall)
	end
	for _, one in Places.ground do
		if one.city == which then
			local place, size = area(one.x0, one.x1, one.z0, one.z1)
			local patch = make("Frame", { BackgroundColor3 = Color3.fromHex(one.colour), Position = place, Size = size }, map)
			if one.round then
				make("UICorner", { CornerRadius = UDim.new(0.2, 0) }, patch)
			end
		end
	end
	local frame = list(page, 1, 40, UDim2.new(0.7, 8, 0, 46), UDim2.new(0.3, -8, 1, -46))
	local dark = Color3.fromRGB(26, 32, 48)
	local count = 0
	for i, one in Places.list do
		if one.city == which then
			count += 1
			local number, turn = tostring(count), 0
			for _, other in Places.list do
				if other ~= one and other.city == which and math.abs(other.x - one.x) < 14 and math.abs(other.z - one.z) < 40 then
					turn = if count % 2 == 0 then 5 else -5
				end
			end
			local colour = Color3.fromHex(one.colour)
			local place, size = area(one.x0, one.x1, one.z0, one.z1)
			local spot = make("TextButton", { BackgroundColor3 = colour, Position = place, Size = size, Text = "", AutoButtonColor = true, ZIndex = 3 }, map)
			make("UICorner", { CornerRadius = UDim.new(0.12, 0) }, spot)
			make("UIStroke", { Color = Color3.fromRGB(40, 48, 66), Transparency = 0.5 }, spot)
			spot.Activated:Connect(function()
				go(i)
			end)
			-- A small place has no room for its name, so it shows a number. The same number stands in the list.
			local label = words(spot, number, UDim2.fromScale(0.5, 0.5), UDim2.fromScale(0.94, 0.8), 15, { AnchorPoint = Vector2.new(0.5, 0.5), Font = BOLD, TextColor3 = dark, ZIndex = 4 })
			local lines = one.short:split(" ")
			local longest = 0
			for _, line in lines do
				longest = math.max(longest, #line)
			end
			local function write()
				local wideBox, tallBox = spot.AbsoluteSize.X, spot.AbsoluteSize.Y
				local fits = longest * 7.5 <= wideBox * 0.94 and #lines * 11 <= tallBox * 0.8
				label.Text = if fits then one.short else number
				label.Size = if fits then UDim2.fromScale(0.94, 0.8) else UDim2.fromOffset(math.max(17, wideBox * 0.94), math.max(13, tallBox * 0.8))
				-- in a row of very narrow shops the numbers stand higher and lower in turns
				label.Position = UDim2.new(0.5, 0, 0.5, if wideBox >= 14 then 0 else turn)
			end
			write()
			spot:GetPropertyChangedSignal("AbsoluteSize"):Connect(write)
			local button = Ui.button(frame, one.name, UDim2.new(), UDim2.new(), function()
				go(i)
			end, { LayoutOrder = i })
			local name = button:FindFirstChildOfClass("TextLabel")
			if name then
				name.Position, name.Size = UDim2.new(0, 42, 0.12, 0), UDim2.new(1, -50, 0.76, 0)
			end
			local badge = make("Frame", { Name = "Number", BackgroundColor3 = colour, AnchorPoint = Vector2.new(0, 0.5), Position = UDim2.new(0, 7, 0.5, 0), Size = UDim2.fromOffset(30, 24) }, button)
			Ui.round(badge, 6)
			words(badge, number, UDim2.fromScale(0.05, 0.1), UDim2.fromScale(0.9, 0.8), 15, { Font = BOLD, TextColor3 = dark })
		end
	end
	local you = make("Frame", { Name = "You", AnchorPoint = Vector2.new(0.5, 0.5), Size = UDim2.fromOffset(14, 14), BackgroundColor3 = Color3.fromRGB(230, 57, 70), ZIndex = 6, Visible = false }, map)
	make("UICorner", { CornerRadius = UDim.new(1, 0) }, you)
	make("UIStroke", { Color = Color3.new(1, 1, 1), Thickness = 2 }, you)
	task.spawn(function()
		while map:IsDescendantOf(game) do
			local here = rootPlace()
			you.Visible = here ~= nil and cityAt(here) == which
			if here then
				you.Position = UDim2.fromScale(math.clamp((here.Z - edge.z0) / wide, 0, 1), math.clamp((edge.x1 - here.X) / tall, 0, 1))
			end
			task.wait(0.2)
		end
	end)
	return page
end

function windows.map(data)
	local window = Ui.window("Where do you want to go?", 980, 640, nil)
	local function go(i: number)
		Remotes.Answer:FireServer(data.token, i)
		Ui.close()
	end
	local tabs: { TextButton } = {}
	local page: Frame?
	local function turnTo(which: number)
		if page then
			page:Destroy()
		end
		for i, tab in tabs do
			tab.BackgroundColor3 = if i == which then Color3.fromRGB(74, 96, 150) else LOOK.soft
		end
		page = mapPage(window.body, which, go)
	end
	for i, one in Places.cities do
		-- the buttons for the cities stand above the list, so the map can use the whole height
		local share = 0.3 / #Places.cities
		tabs[i] = Ui.button(window.body, one.name, UDim2.new(0.7 + (i - 1) * share, 8, 0, 0), UDim2.new(share, -13, 0, 38), function()
			turnTo(i)
		end, { Name = "City" .. i, ZIndex = 5 })
	end
	turnTo(cityAt(rootPlace()))
end

-- The claw machine ------------------------------------------------------------------------------------
-- Small, at the bottom of the screen, so you can see the claw while you steer it.
function windows.claw(data)
	local window = Ui.window("Grab a toy!", 400, 206, 13)
	window.card.AnchorPoint = Vector2.new(0.5, 1)
	window.card.Position = UDim2.new(0.5, 0, 1, -12)
	local body = window.body
	local function press(text: string, x: number, y: number, w: number, h: number, choice: number, settings: { [string]: any }?)
		Ui.button(body, text, UDim2.fromScale(x, y), UDim2.fromScale(w, h), function()
			Remotes.Answer:FireServer(data.token, choice)
		end, settings)
	end
	press("Left", 0, 0.26, 0.21, 0.48, 1)
	press("Right", 0.46, 0.26, 0.21, 0.48, 2)
	press("Away", 0.23, 0, 0.21, 0.47, 3)
	press("To me", 0.23, 0.53, 0.21, 0.47, 4)
	press("GRAB", 0.71, 0.06, 0.29, 0.88, 5, { BackgroundColor3 = Color3.fromRGB(198, 74, 74) })
end

-- Sleeping and photos -----------------------------------------------------------------------------------
function windows.sleep()
	Ui.close()
	local night = make("Frame", { Name = "Sleep", BackgroundColor3 = Color3.fromRGB(8, 10, 24), BackgroundTransparency = 1, Size = UDim2.new(1, 0, 1, 80), Position = UDim2.fromOffset(0, -60), ZIndex = 0 }, screen)
	local label = words(night, "Good night ...", UDim2.fromScale(0.2, 0.28), UDim2.fromScale(0.6, 0.12), 40, { Font = BOLD, TextTransparency = 1 })
	TweenService:Create(night, TweenInfo.new(1.5), { BackgroundTransparency = 0.45 }):Play()
	TweenService:Create(label, TweenInfo.new(1.5), { TextTransparency = 0.1 }):Play()
	local button = Ui.button(night, "Get up", UDim2.fromScale(0.5, 0.72), UDim2.fromOffset(170, 50), function()
		Remotes.GetUp:FireServer()
	end, { AnchorPoint = Vector2.new(0.5, 0) })
	button.BackgroundColor3 = LOOK.card
	task.spawn(function()
		local started = os.clock()
		while me:GetAttribute("Resting") or os.clock() - started < 1.5 do
			task.wait(0.1)
		end
		TweenService:Create(night, TweenInfo.new(0.4), { BackgroundTransparency = 1 }):Play()
		label:Destroy()
		button:Destroy()
		task.wait(0.45)
		night:Destroy()
	end)
end

function windows.photo(data)
	local spot, camera = data.spot, workspace.CurrentCamera
	if not spot or not camera then
		return
	end
	Ui.close()
	local frame = make("Frame", { Name = "Photo", BackgroundTransparency = 1, Size = UDim2.new(1, 0, 1, 60), Position = UDim2.fromOffset(0, -60) }, screen)
	for _, side in { { UDim2.new(), UDim2.fromScale(1, 0.09) }, { UDim2.fromScale(0, 0.84), UDim2.fromScale(1, 0.16) }, { UDim2.new(), UDim2.fromScale(0.05, 1) }, { UDim2.fromScale(0.95, 0), UDim2.fromScale(0.05, 1) } } do
		make("Frame", { BackgroundColor3 = LOOK.paper, Position = side[1], Size = side[2] }, frame)
	end
	local label = words(frame, "3", UDim2.fromScale(0.4, 0.34), UDim2.fromScale(0.2, 0.24), 120, { Font = BOLD, TextStrokeTransparency = 0.5 })
	local caption = words(frame, "Smile!", UDim2.fromScale(0.1, 0.87), UDim2.fromScale(0.8, 0.1), 34, { Font = SERIF, TextColor3 = LOOK.ink })
	local before = camera.CameraType
	camera.CameraType = Enum.CameraType.Scriptable
	local eye = spot.CFrame * CFrame.new(0, 4.4, -10.5)
	camera.CFrame = CFrame.lookAt(eye.Position, spot.Position + Vector3.new(0, 3.4, 0))
	for i = 3, 1, -1 do
		label.Text = tostring(i)
		task.wait(1)
	end
	label:Destroy()
	local flash = make("Frame", { BackgroundColor3 = Color3.new(1, 1, 1), Size = UDim2.fromScale(1, 1), ZIndex = 5 }, frame)
	TweenService:Create(flash, TweenInfo.new(0.7), { BackgroundTransparency = 1 }):Play()
	caption.Text = "A lovely day at Rose Hall"
	task.wait(3.4)
	camera.CameraType = if before == Enum.CameraType.Scriptable then Enum.CameraType.Custom else before
	frame:Destroy()
end

-- Start ------------------------------------------------------------------------------------------------------
function Ui.show(name: string, data: any)
	local window = windows[name]
	if window then
		window(data)
	end
end

function Ui.start()
	Remotes.Toast.OnClientEvent:Connect(Ui.toast)
	if Config.MapButton then
		local button = Ui.button(screen, "Map", UDim2.new(0, 12, 0.5, -24), UDim2.fromOffset(78, 48), function()
			if Ui.isOpen() then
				Ui.close()
			else
				Remotes.Ask:FireServer("map")
			end
		end, { BackgroundColor3 = LOOK.card, TextColor3 = LOOK.gold })
		make("UIStroke", { Color = LOOK.gold, Transparency = 0.4, ApplyStrokeMode = Enum.ApplyStrokeMode.Border }, button)
	end
	if Config.QualityButton then
		-- fewer raindrops, shadows and dressed people for slow phones
		local function level(): string
			return if Quality.full() then "Effects: full" else "Effects: light"
		end
		local button
		button = Ui.button(screen, level(), UDim2.new(0, 12, 0.5, 30), UDim2.fromOffset(78, 26), function()
			Quality.set(not Quality.full())
			button.Text = level()
		end, { BackgroundColor3 = LOOK.card, TextColor3 = LOOK.dim })
	end
	me.CharacterAdded:Connect(Ui.close)
end

return Ui
