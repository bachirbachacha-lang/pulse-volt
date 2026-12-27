--!strict
-- DREAM CITY: games and play. Pool tables, the gym, music, dancing, football, slides, swings and the photo corner.
local CollectionService = game:GetService("CollectionService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local city = ReplicatedStorage:WaitForChild("DreamCity")
local PoolSim = require(city.PoolSim)
local Songs = require(city.Songs)
local Stories = require(city.Stories)
local Particles = require(city.Particles)
local Items = require(script.Parent.Items)
local Kit = require(script.Parent.Kit)
local Rest = require(script.Parent.Rest)
local Remotes = city.Remotes

local uses = Kit.uses
local Fun = {}

-- Pool tables --------------------------------------------------------------------------------
-- The player sends a direction and a power. The server checks them, plays the shot itself and tells everybody what to show.
type Table = { balls: { PoolSim.Ball }, parts: { BasePart }, player: Player?, busy: boolean, potted: number, asked: number }
local tables: { [BasePart]: Table } = {}

local function layOut(felt: BasePart, game_: Table)
	for i, ball in game_.balls do
		local part = game_.parts[i]
		if part then
			part.CFrame = felt.CFrame * CFrame.new(ball.x, felt.Size.Y / 2 + PoolSim.RADIUS, ball.z)
			part.Transparency = if ball.down then 1 else 0
		end
	end
end
local function asList(balls: { PoolSim.Ball }): { number }
	local list = {}
	for _, ball in balls do
		table.insert(list, ball.x)
		table.insert(list, ball.z)
		table.insert(list, if ball.down then 1 else 0)
	end
	return list
end

uses.pool = {
	action = "Play pool",
	object = "Pool table",
	distance = 9,
	start = function(felt)
		local parts = {}
		for i = 0, PoolSim.BALLS - 1 do
			local part = Kit.nearest(felt, string.format("Ball%02d", i))
			if part then
				table.insert(parts, part)
			end
		end
		tables[felt] = { balls = PoolSim.rack(), parts = parts, player = nil, busy = false, potted = 0, asked = 0 }
		layOut(felt, tables[felt])
	end,
	run = function(player, felt)
		local game_ = tables[felt]
		if game_.busy then
			return
		end
		if game_.player and game_.player ~= player and os.clock() - game_.asked < 25 and Kit.near(game_.player, felt.Position, 14) then
			Kit.toast(player, "Wait for your turn. Somebody is taking a shot.")
			return
		end
		game_.player, game_.asked = player, os.clock()
		Kit.show(player, "pool", { felt = felt, balls = asList(game_.balls) })
	end,
}

Remotes.PoolShot.OnServerEvent:Connect(function(player: Player, felt: unknown, dx: unknown, dz: unknown, power: unknown)
	if typeof(felt) ~= "Instance" or type(dx) ~= "number" or type(dz) ~= "number" or type(power) ~= "number" then
		return
	end
	local game_ = tables[felt :: BasePart]
	-- x ~= x is only true for a broken number
	if not game_ or dx ~= dx or dz ~= dz or power ~= power or math.abs(dx) > 1e4 or math.abs(dz) > 1e4 then
		return
	end
	local table_ = felt :: BasePart
	if game_.player ~= player or game_.busy or not Kit.near(player, table_.Position, 14) or not Kit.ready(player, "shot", 0.5) then
		return
	end
	game_.busy = true
	local before = asList(game_.balls)
	local start = PoolSim.copy(game_.balls)
	PoolSim.hit(game_.balls, dx, dz, power)
	local seconds = PoolSim.finish(game_.balls)
	for _, watcher in Kit.around(table_.Position, 120) do
		Remotes.PoolPlay:FireClient(watcher, table_, before, dx, dz, power)
	end
	task.wait(seconds + 0.3)
	local down, white = 0, game_.balls[1]
	for i = 2, #game_.balls do
		if game_.balls[i].down then
			down += 1
			if not start[i].down then
				game_.potted += 1
			end
		end
	end
	local cleared = down == #game_.balls - 1
	if white.down then
		white.down, white.x, white.z = false, -2.2, 0
		if not cleared then
			Kit.toast(player, "Oops, the white ball went in!")
		end
	end
	if cleared then
		Kit.toast(player, "Table cleared! New game.")
		Kit.fx("sparkle", table_, "confetti", 80)
		game_.balls = PoolSim.rack()
	end
	layOut(table_, game_)
	game_.busy = false
	if player.Parent and Kit.near(player, table_.Position, 14) then
		game_.asked = os.clock()
		Kit.show(player, "pool", { felt = table_, balls = asList(game_.balls) })
	end
end)

-- The gym -----------------------------------------------------------------------------------------
local SPEEDS: { { any } } = { { 6, "Walk" }, { 10, "Jog" }, { 14, "Run" }, { 0, "Stop" } }
uses.belt = {
	action = "Walk",
	object = "Treadmill",
	distance = 8,
	run = function(_, belt, prompt)
		local step = (belt:GetAttribute("Step") or 0) % #SPEEDS + 1
		belt:SetAttribute("Step", step)
		belt:SetAttribute("Speed", SPEEDS[step][1])
		belt.AssemblyLinearVelocity = belt.CFrame.LookVector * SPEEDS[step][1]
		local screen = Kit.nearest(belt, "Screen")
		if screen then
			screen:SetAttribute("Speed", SPEEDS[step][1])
			screen:SetAttribute("Since", workspace:GetServerTimeNow())
		end
		prompt.ActionText = SPEEDS[step % #SPEEDS + 1][2]
		Kit.fx("ding", belt, step, 40)
	end,
}

uses.weights = {
	action = "Lift",
	object = "Weight bench",
	distance = 8,
	run = function(player, pad, prompt)
		local root = Kit.root(player)
		if not root or pad:GetAttribute("Busy") then
			return
		end
		pad:SetAttribute("Busy", true)
		prompt.Enabled = false
		local exit = CFrame.new(root.Position) * root.CFrame.Rotation
		local done = false
		local hands: { Instance } = {}
		local function finish()
			done = true
			for _, hand in hands do
				hand:Destroy()
			end
			pad:SetAttribute("Busy", nil)
			prompt.Enabled = true
		end
		if not Rest.down(player, pad.CFrame * CFrame.new(0, pad.Size.Y / 2 + 0.55, -0.2), exit, finish) then
			finish()
			return
		end
		-- both hands follow the bar
		local character, humanoid, bar = player.Character, Kit.humanoid(player), Kit.nearest(pad, "Bar")
		if character and humanoid and bar then
			for _, side in { "Left", "Right" } do
				local hand, arm = character:FindFirstChild(side .. "Hand"), character:FindFirstChild(side .. "UpperArm")
				if hand and arm then
					local grip = Instance.new("Attachment")
					grip.Position = Vector3.new(if side == "Left" then -1 else 1, 0, 0)
					grip.Parent = bar
					local reach = Instance.new("IKControl")
					reach.Type = Enum.IKControlType.Position
					reach.ChainRoot, reach.EndEffector, reach.Target = arm, hand, grip
					reach.Parent = humanoid
					table.insert(hands, grip)
					table.insert(hands, reach)
				end
			end
		end
		Kit.fx("lift", pad, 10, 70)
		task.wait(17)
		if not done then
			Kit.toast(player, "10 lifts! You are strong!")
			Rest.up(player)
		end
	end,
}

uses.sit = {
	action = "Yoga",
	object = "Mat",
	distance = 6,
	run = function(player, mat)
		local seat = Kit.nearest(mat, "MatSeat")
		if seat and seat:IsA("Seat") and Kit.sit(player, seat) then
			Kit.toast(player, "Breathe in ... and slowly out.")
			Kit.fx("sparkle", mat, "sparkle", 40)
		end
	end,
}

-- Music ------------------------------------------------------------------------------------------------
uses.note = {
	start = function(key)
		local click = Instance.new("ClickDetector")
		click.MaxActivationDistance = 12
		click.Parent = key
		click.MouseClick:Connect(function(player)
			if Kit.near(player, key.Position, 12) and Kit.ready(player, "note", 0.03) then
				-- the player who clicked has already heard it on their own device
				for _, other in Kit.around(key.Position, 80) do
					if other ~= player then
						Remotes.Fx:FireClient(other, "note", key, key:GetAttribute("N"))
					end
				end
			end
		end)
	end,
}

uses.song = {
	action = "Play a song",
	object = "Piano",
	distance = 9,
	wait = 1,
	run = function(player, stand, prompt)
		local names = {}
		for i, song in Songs.list do
			names[i] = song.name
		end
		Kit.ask(player, "choose", { title = "Which song?", options = names }, #names, stand, function(choice)
			if stand:GetAttribute("Playing") then
				return
			end
			stand:SetAttribute("Playing", true)
			prompt.Enabled = false
			local _, seconds = Songs.events(choice)
			Kit.fx("song", stand, choice, 110)
			task.wait(seconds + 0.5)
			prompt.Enabled = true
			stand:SetAttribute("Playing", nil)
		end)
	end,
}

uses.drums = {
	action = "Play the drums",
	object = "Drums",
	distance = 8,
	wait = 1,
	run = function(_, skin, prompt)
		prompt.Enabled = false
		Kit.fx("drums", skin, nil, 100)
		task.wait(8.2)
		prompt.Enabled = true
	end,
}

local TRACKS = { "music3", "music4", "music1", "music2" }
uses.music = {
	action = "Play music",
	object = "Music desk",
	distance = 9,
	run = function(_, desk, prompt)
		local track = ((desk:GetAttribute("Track") or 0) + 1) % (#TRACKS + 1)
		desk:SetAttribute("Track", track)
		for i, name in TRACKS do
			local on = i == track
			if on or desk:FindFirstChild("Loop_" .. name) then
				Kit.loop(desk, name).Playing = on
			end
		end
		prompt.ActionText = if track == 0 then "Play music" elseif track == #TRACKS then "Music off" else "Next song"
	end,
}

local DANCES = { "Dance", "Groove", "Party moves", "Wave", "Cheer", "Laugh" }
local EMOTES = { "dance", "dance2", "dance3", "wave", "cheer", "laugh" }
uses.dance = {
	action = "Dance",
	object = "Dance floor",
	distance = 11,
	run = function(player, floor)
		Kit.ask(player, "choose", { title = "Show us your moves!", options = DANCES }, #DANCES, floor, function(choice)
			Kit.show(player, "emote", { name = EMOTES[choice] })
		end)
	end,
}

uses.disco = {
	action = "Disco lights",
	object = "Mirror ball",
	key = Enum.KeyCode.F,
	distance = 14,
	high = true,
	start = function(ball)
		CollectionService:AddTag(ball, "DreamDisco")
	end,
	run = function(_, ball)
		ball:SetAttribute("Disco", ball:GetAttribute("Disco") ~= true)
	end,
}

-- Play --------------------------------------------------------------------------------------------------
local function moverSeat(name: string)
	-- swings and seesaws start when somebody sits down. The devices draw the movement.
	return function(part: BasePart)
		local seat = if part:IsA("Seat") then part else nil
		local seats: { Seat } = {}
		if seat then
			table.insert(seats, seat)
		end
		if not seat then
			for _, found in Kit.all(part.Parent, name) do
				if found:IsA("Seat") then
					table.insert(seats, found)
				end
			end
		end
		for _, one in seats do
			one:GetPropertyChangedSignal("Occupant"):Connect(function()
				local busy = 0
				for _, other in seats do
					busy += if other.Occupant then 1 else 0
				end
				if (busy > 0) ~= (part:GetAttribute("Moving") == true) then
					part:SetAttribute("Since", workspace:GetServerTimeNow())
					part:SetAttribute("Moving", busy > 0)
				end
			end)
		end
	end
end
uses.swing = {
	action = "Swing",
	object = "Swing",
	distance = 6,
	start = moverSeat("SwingSeat"),
	run = function(player, seat)
		if seat:IsA("Seat") then
			Kit.sit(player, seat)
		end
	end,
}
uses.seesaw = {
	action = "Sit",
	object = "Seesaw",
	distance = 8,
	start = moverSeat("SawSeat"),
	run = function(player, plank)
		local seat = Kit.freeSeat(plank.Parent, "SawSeat")
		if seat then
			Kit.sit(player, seat)
		end
	end,
}

-- a roundabout keeps the turn it has and slows down by itself; the same sum runs on every device
uses.spin = {
	action = "Push",
	object = "Roundabout",
	distance = 10,
	start = function(disc)
		disc:SetAttribute("Angle", 0)
		disc:SetAttribute("Speed", 0)
		disc:SetAttribute("Since", workspace:GetServerTimeNow())
	end,
	run = function(_, disc)
		local now = workspace:GetServerTimeNow()
		local slow = math.exp(-(now - disc:GetAttribute("Since")) / 6)
		local speed = disc:GetAttribute("Speed")
		disc:SetAttribute("Angle", (disc:GetAttribute("Angle") + speed * 6 * (1 - slow)) % (2 * math.pi))
		disc:SetAttribute("Speed", math.min(speed * slow + 1.6, 3.2))
		disc:SetAttribute("Since", now)
	end,
}

uses.conveyor = {
	start = function(slide)
		local down = slide.CFrame.LookVector
		if down.Y > 0 then
			down = -down
		end
		slide.CustomPhysicalProperties = PhysicalProperties.new(1, 0.05, 0)
		slide.AssemblyLinearVelocity = down * (slide:GetAttribute("Speed") or 20)
	end,
}

local homes: { [BasePart]: Vector3 } = {}
uses.football = {
	action = "Kick",
	object = "Football",
	distance = 7,
	wait = 0.5,
	start = function(ball)
		homes[ball] = ball.Position
		ball.CustomPhysicalProperties = PhysicalProperties.new(0.25, 0.5, 0.7)
		ball.Anchored = false
		ball.CanCollide = true
		CollectionService:AddTag(ball, "DreamBall")
		task.spawn(function()
			while ball.Parent do
				if (ball.Position - homes[ball]).Magnitude > 85 or ball.Position.Y < homes[ball].Y - 12 then
					ball.AssemblyLinearVelocity, ball.AssemblyAngularVelocity = Vector3.zero, Vector3.zero
					ball.CFrame = CFrame.new(homes[ball])
				end
				task.wait(1)
			end
		end)
	end,
	run = function(player, ball)
		local root = Kit.root(player)
		if root then
			local look = root.CFrame.LookVector
			ball.AssemblyLinearVelocity = Vector3.new(look.X, 0, look.Z).Unit * 48 + Vector3.new(0, 17, 0)
			ball:SetAttribute("Kicker", player.DisplayName)
			Kit.fx("thud", ball, nil, 60)
		end
	end,
}
uses.goal = {
	start = function(goal)
		task.spawn(function()
			local scored = 0
			while goal.Parent do
				for _, ball in CollectionService:GetTagged("DreamBall") do
					local home = if ball:IsA("BasePart") then homes[ball] else nil
					if home and ball:IsA("BasePart") then
						local p = goal.CFrame:PointToObjectSpace(ball.Position)
						local half = goal.Size / 2
						if math.abs(p.X) < half.X and math.abs(p.Y) < half.Y and math.abs(p.Z) < half.Z + 0.6 then
							scored += 1
							goal:SetAttribute("Scorer", ball:GetAttribute("Kicker"))
							goal:SetAttribute("Scored", scored)
							Kit.fx("sparkle", goal, "confetti", 150)
							Kit.fx("ding", goal, 9, 150)
							for _, player in Kit.around(goal.Position, 110) do
								Kit.toast(player, "GOAL! Number " .. scored .. "!")
							end
							task.wait(1.2)
							ball.AssemblyLinearVelocity, ball.AssemblyAngularVelocity = Vector3.zero, Vector3.zero
							ball.CFrame = CFrame.new(home)
						end
					end
				end
				task.wait(0.1)
			end
		end)
	end,
}

uses.arcade = {
	action = "Play",
	object = "Arcade",
	distance = 7,
	wait = 1,
	run = function(player, screen)
		Kit.show(player, "arcade", { game = screen:GetAttribute("Game") or 1 })
	end,
}

uses.photo = {
	action = "Take a photo",
	object = "Photo corner",
	distance = 9,
	wait = 8,
	run = function(player, spot)
		local character = player.Character
		if character and Kit.humanoid(player) then
			character:PivotTo(spot.CFrame * CFrame.new(0, 3, 0))
			Kit.show(player, "photo", { spot = spot })
			task.wait(3.2)
			Kit.fx("flash", spot, nil, 60)
		end
	end,
}

uses.pole = {
	action = "Slide down",
	object = "Fire pole",
	distance = 9,
	wait = 2,
	run = function(player, grip)
		local character = player.Character
		local floor = Kit.nearest(grip, "PoleMat")
		if character and floor and Kit.humanoid(player) then
			-- close to the pole, so nobody rubs along the edge of the hole while turning around it
			character:PivotTo(CFrame.new(grip.Position + Vector3.new(0, 0.5, 0.75)))
			Kit.show(player, "pole", { x = grip.Position.X, z = grip.Position.Z + 0.75, floor = floor.Position.Y + 3.2 })
			Kit.fx("hop", grip, nil, 60)
		end
	end,
}

uses.duck = {
	action = "Quack",
	object = "Duck",
	distance = 14,
	wait = 0.6,
	run = function(player, duck)
		local food = Items.foodOf(player)
		if food then
			local name = food.Name
			food:Destroy()
			Kit.fx("bite", duck, nil, 60)
			Kit.fx("sparkle", duck, "hearts", 80)
			Kit.toast(player, if name == "Oats" then "Quack quack! Oats are the best food for ducks." else "The duck tastes it and shakes its tail. Ducks like oats more.")
		end
		Kit.fx("quack", duck, nil, 60)
	end,
}

uses.fountain = {
	action = "Make a wish",
	object = "Fountain",
	distance = 15,
	wait = 2,
	start = function(top)
		Particles.at(top, "jet", Vector3.new(0, top.Size.Y / 2, 0))
		Kit.loop(top, "water").Playing = true
	end,
	run = function(player, top)
		Kit.fx("splash", top, nil, 60)
		Kit.toast(player, Stories.wishes[math.random(#Stories.wishes)])
	end,
}

local CERTIFICATES = { "Best Desk in the Whole Office", "Fastest Lunch of the Week", "Kindest Neighbour", "Champion of Paper Planes", "Most Creative Idea Before Coffee", "Official Dream Builder" }
uses.print = {
	action = "Print",
	object = "Printer",
	distance = 7,
	wait = 3,
	run = function(player, button, prompt)
		prompt.Enabled = false
		Kit.fx("print", Kit.nearest(button, "PaperTray") or button, nil, 45)
		task.wait(2)
		prompt.Enabled = true
		Kit.show(player, "certificate", { text = CERTIFICATES[math.random(#CERTIFICATES)] })
	end,
}

return Fun
