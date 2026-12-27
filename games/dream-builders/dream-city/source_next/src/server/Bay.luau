--!strict
-- DREAM CITY: Dream Bay outdoors. Water slides, the zip line, telescopes, fishing, the treasure chest and surfing.
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local city = ReplicatedStorage:WaitForChild("DreamCity")
local RideMath = require(city.RideMath)
local Items = require(script.Parent.Items)
local Kit = require(script.Parent.Kit)
local Remotes = city.Remotes

local uses = Kit.uses
local Bay = {}

-- Slides and the zip line ----------------------------------------------------------------------------------
-- The player's own device moves them down the slide. The server only starts it, one after the other, and knows how long it takes.
local seconds: { [BasePart]: number } = {}
local free: { [BasePart]: number } = {}

-- a pose is something the whole city can see: sitting on a slide, hanging, skating, surfing (see Poses)
local function pose(player: Player, name: string?)
	player:SetAttribute("Pose", name)
end

-- a small wooden sledge under somebody who sits
local function sledge(character: Model, root: BasePart): Part
	local function piece(name: string, size: Vector3, offset: CFrame, colour: string, to: BasePart): Part
		local part = Instance.new("Part")
		part.Name, part.Size = name, size
		part.Color, part.Material = Color3.fromHex(colour), Enum.Material.Wood
		part.CanCollide, part.CanQuery, part.CanTouch, part.Massless = false, false, false, true
		local weld = Instance.new("Weld")
		weld.Part0, weld.Part1, weld.C0 = to, part, offset
		weld.Parent = part
		part.Parent = if to == root then character else to
		return part
	end
	local board = piece("Sledge", Vector3.new(1.9, 0.14, 4.4), CFrame.new(0, -1.15, -0.9), "#c39f70", root)
	for _, side in { -1, 1 } do
		piece("Runner", Vector3.new(0.16, 0.3, 4.6), CFrame.new(side * 0.78, -0.22, 0), "#c0392b", board)
		piece("Runner", Vector3.new(0.16, 0.3, 1), CFrame.new(side * 0.78, 0.02, -2.6) * CFrame.Angles(math.rad(35), 0, 0), "#c0392b", board)
	end
	return board
end

uses.slide = {
	action = "Slide down",
	object = "Slide",
	distance = 8,
	wait = 1,
	start = function(mat)
		local path = mat:GetAttribute("Path")
		if type(path) ~= "string" then
			return
		end
		local way = RideMath.way(path, mat:GetAttribute("Speed") or 40)
		local studs, speed, t = 0, 14, 0
		while studs < way.trip.length and t < 60 do
			studs, speed = RideMath.slideStep(way, studs, speed, 1 / 60)
			t += 1 / 60
		end
		seconds[mat] = t
	end,
	run = function(player, mat)
		local humanoid, character = Kit.humanoid(player), player.Character
		local long = seconds[mat]
		if not humanoid or not character or not long or player:GetAttribute("Pose") then
			return
		end
		if os.clock() < (free[mat] or 0) then
			Kit.toast(player, "One moment, somebody is still on it.")
			return
		end
		free[mat] = os.clock() + 1.6
		if Kit.standUp then
			Kit.standUp(player)
		end
		if humanoid.SeatPart then
			humanoid.Sit = false
			task.wait(0.2)
		end
		local hang = mat:GetAttribute("Hang") == true
		local name = if hang then "hang" else "slide"
		pose(player, name)
		-- something to hold on to
		local root = Kit.root(player)
		local bar: Part?
		if hang and root then
			local grip = Instance.new("Part")
			grip.Name = "ZipHandle"
			grip.Size = Vector3.new(2.6, 0.22, 0.22)
			grip.Color, grip.Material = Color3.fromHex("#ff7a6b"), Enum.Material.SmoothPlastic
			grip.CanCollide, grip.CanQuery, grip.CanTouch, grip.Massless = false, false, false, true
			local weld = Instance.new("Weld")
			weld.Part0, weld.Part1, weld.C0 = root, grip, CFrame.new(0, 3.15, 0)
			weld.Parent = grip
			grip.Parent = character
			bar = grip
		elseif root and mat:GetAttribute("Sled") == true then
			bar = sledge(character, root)
		end
		Kit.show(player, "slide", { mat = mat })
		Kit.fx("hop", mat, nil, 60)
		task.wait(long + 0.5)
		if player:GetAttribute("Pose") == name then
			pose(player, nil)
		end
		if bar then
			bar:Destroy()
		end
	end,
}

-- Telescopes ------------------------------------------------------------------------------------------------
uses.telescope = {
	action = "Look through",
	object = "Telescope",
	distance = 7,
	wait = 1,
	run = function(player, tube)
		Kit.show(player, "telescope", { tube = tube })
	end,
}

-- Fishing -----------------------------------------------------------------------------------------------------
type Rod = { player: Player?, bite: number, token: number }
local rods: { [BasePart]: Rod } = {}
local CATCH: { { any } } = {
	{ "Fresh fish", "A big shiny fish!" },
	{ "Fresh fish", "Splash! A silver one!" },
	{ "Fresh fish", "It is a striped fish. It looks surprised." },
	{ "Toy star", "A star fish! It waves at you." },
	{ "Cap", "You caught ... a cap. Somebody is looking for it." },
	{ "Adventure book", "A bottle with a story inside!" },
	{ "Gold coin", "A gold coin from the sea!" },
}
uses.fishing = {
	action = "Fish",
	object = "Fishing rod",
	distance = 9,
	wait = 0.3,
	start = function(rod)
		rods[rod] = { player = nil, bite = 0, token = 0 }
	end,
	run = function(player, rod, prompt)
		local spot, float = rods[rod], Kit.nearest(rod, "Float")
		if not spot or not float then
			return
		end
		if spot.player then
			if spot.player ~= player then
				Kit.toast(player, "Somebody is fishing here. Take the next rod.")
			elseif spot.bite > 0 and os.clock() - spot.bite < 2.6 then
				-- got it
				local prize = CATCH[math.random(#CATCH)]
				spot.player, spot.bite = nil, 0
				spot.token += 1
				prompt.ActionText = "Fish"
				Kit.fx("splash", float, nil, 90)
				Kit.fx("sparkle", rod, "sparkle", 60)
				Kit.toast(player, prize[2])
				Items.give(player, prize[1])
			else
				spot.player, spot.bite = nil, 0
				spot.token += 1
				prompt.ActionText = "Fish"
				Kit.toast(player, "Too early! The fish swims away and laughs.")
			end
			return
		end
		spot.player, spot.bite = player, 0
		spot.token += 1
		local this = spot.token
		prompt.ActionText = "Pull!"
		Kit.fx("splash", float, nil, 90)
		Kit.toast(player, "Watch the red float. When it goes under water: pull!")
		task.delay(math.random(30, 70) / 10, function()
			if spot.token ~= this then
				return
			end
			local home = float.CFrame
			spot.bite = os.clock()
			Kit.move(float, home * CFrame.new(0, -0.7, 0), 0.15)
			Kit.fx("quack", float, nil, 60)
			if player.Parent then
				Kit.toast(player, "A fish! Pull now!")
			end
			task.wait(2.6)
			Kit.move(float, home, 0.4)
			if spot.token == this then
				spot.player, spot.bite = nil, 0
				spot.token += 1
				prompt.ActionText = "Fish"
				if player.Parent then
					Kit.toast(player, "It got away. Try again!")
				end
			end
		end)
	end,
}

-- The treasure chest ---------------------------------------------------------------------------------------------
local open: { [BasePart]: boolean } = {}
uses.chest = {
	action = "Open",
	object = "Treasure chest",
	distance = 9,
	wait = 3,
	run = function(player, lid)
		if not open[lid] then
			open[lid] = true
			local home = lid.CFrame
			local hinge = home * CFrame.new(0, -lid.Size.Y / 2, lid.Size.Z / 2)
			local wide = hinge * CFrame.Angles(math.rad(100), 0, 0) * CFrame.new(0, lid.Size.Y / 2, -lid.Size.Z / 2)
			Kit.fx("door", lid, true, 60)
			Kit.move(lid, wide, 0.9)
			task.wait(0.9)
			Kit.fx("sparkle", lid, "confetti", 90)
			task.delay(6, function()
				Kit.move(lid, home, 0.7)
				task.wait(0.7)
				Kit.fx("thud", lid, nil, 60)
				open[lid] = nil
			end)
		end
		if Kit.ready(player, "treasure", 20) then
			Items.give(player, "Gold coin")
			Kit.toast(player, "Treasure! You found a gold coin.")
		else
			Kit.toast(player, "One coin for every pirate. Come back a little later.")
		end
	end,
}

-- Surfing ----------------------------------------------------------------------------------------------------------
local boards: { [Player]: Part } = {}
local function getOff(player: Player)
	local board = boards[player]
	boards[player] = nil
	if board then
		board:Destroy()
		if player:GetAttribute("Pose") == "surf" then
			pose(player, nil)
		end
	end
end

Items.surf = function(player: Player)
	local humanoid, root, character = Kit.humanoid(player), Kit.root(player), player.Character
	if not humanoid or not root or not character or not Kit.ready(player, "surf", 1) then
		return
	end
	if humanoid:GetState() ~= Enum.HumanoidStateType.Swimming or player:GetAttribute("Pose") then
		Kit.toast(player, "Swim into the sea first, then click again to stand on your board.")
		return
	end
	humanoid:UnequipTools()
	local board = Instance.new("Part")
	board.Name = "SurfBoard"
	board.Size = Vector3.new(1.7, 0.22, 6.4)
	board.Color, board.Material = Color3.fromHex("#5ed0c8"), Enum.Material.SmoothPlastic
	board.CanCollide, board.CanQuery, board.CanTouch, board.Massless = false, false, false, true
	local stripe = Instance.new("Part")
	stripe.Name = "SurfStripe"
	stripe.Size = Vector3.new(0.3, 0.26, 6)
	stripe.Color, stripe.Material = Color3.fromHex("#fff4d6"), Enum.Material.SmoothPlastic
	stripe.CanCollide, stripe.CanQuery, stripe.CanTouch, stripe.Massless = false, false, false, true
	for part, on in { [board] = root, [stripe] = board } :: { [Part]: BasePart } do
		local weld = Instance.new("Weld")
		weld.Part0, weld.Part1 = on, part
		weld.C0 = if part == board then CFrame.new(0, -3.05, 0) * CFrame.Angles(0, math.rad(90), 0) else CFrame.identity
		weld.Parent = part
	end
	stripe.Parent = board
	board.Parent = character
	boards[player] = board
	pose(player, "surf")
	Kit.show(player, "surf", {})
	Kit.toast(player, "You are surfing! Jump to get off.")
	-- the board goes away with its rider
	humanoid.Died:Once(function()
		getOff(player)
	end)
end

Remotes.Ask.OnServerEvent:Connect(function(player: Player, what: unknown)
	if what == "surf end" then
		getOff(player)
	end
end)
local function watch(player: Player)
	player.CharacterRemoving:Connect(function()
		boards[player] = nil
		pose(player, nil)
	end)
end
Players.PlayerAdded:Connect(watch)
for _, player in Players:GetPlayers() do
	watch(player)
end
Players.PlayerRemoving:Connect(function(player)
	boards[player] = nil
end)

return Bay
