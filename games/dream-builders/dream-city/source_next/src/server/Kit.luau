--!strict
-- DREAM CITY: helpers that all the server scripts share.
-- The rule everywhere: the server decides. A player's device may only ask, and every question is checked here.
local CollectionService = game:GetService("CollectionService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local city = ReplicatedStorage:WaitForChild("DreamCity")
local Config = require(city.Config)
local Sounds = require(city.Sounds)
local Remotes = city.Remotes

export type Use = {
	action: string?, -- the words on the prompt
	object: string?,
	key: Enum.KeyCode?,
	distance: number?,
	hold: number?,
	wait: number?, -- seconds before the same player can do it again
	high: boolean?, -- it may hang high up, so its sign must come down to hand height
	start: ((part: BasePart) -> ())?, -- runs once when the city opens
	run: ((player: Player, part: BasePart, prompt: ProximityPrompt) -> ())?,
}
export type PromptLook = { key: Enum.KeyCode?, distance: number?, hold: number?, wait: number? }

local Kit = {}
Kit.uses = {} :: { [string]: Use }

-- Players ---------------------------------------------------------------------
function Kit.root(player: Player): BasePart?
	local character = player.Character
	local root = if character then character:FindFirstChild("HumanoidRootPart") else nil
	return if root and root:IsA("BasePart") then root else nil
end

function Kit.humanoid(player: Player): Humanoid?
	local character = player.Character
	local humanoid = if character then character:FindFirstChildOfClass("Humanoid") else nil
	return if humanoid and humanoid.Health > 0 then humanoid else nil
end

function Kit.near(player: Player, place: Vector3, distance: number): boolean
	local root = Kit.root(player)
	return root ~= nil and (root.Position - place).Magnitude <= distance + Config.ServerSlack
end

-- players whose character is close to a place
function Kit.around(place: Vector3, distance: number): { Player }
	local found = {}
	for _, player in Players:GetPlayers() do
		local root = Kit.root(player)
		if root and (root.Position - place).Magnitude <= distance then
			table.insert(found, player)
		end
	end
	return found
end

-- how far away the closest player is
function Kit.howFar(place: Vector3): number
	local best = math.huge
	for _, player in Players:GetPlayers() do
		local root = Kit.root(player)
		if root then
			best = math.min(best, (root.Position - place).Magnitude)
		end
	end
	return best
end

-- one player cannot do the same thing again too quickly
local lastTime: { [Player]: { [any]: number } } = {}
function Kit.ready(player: Player, what: any, seconds: number): boolean
	if player.Parent ~= Players then
		return false
	end
	local mine = lastTime[player]
	if not mine then
		mine = {}
		lastTime[player] = mine
	end
	local now = os.clock()
	if now - (mine[what] or -1e9) < seconds then
		return false
	end
	mine[what] = now
	return true
end

-- Messages to players -----------------------------------------------------------
function Kit.toast(player: Player, text: string)
	Remotes.Toast:FireClient(player, text)
end

-- a short effect (sound, sparkles, a turning globe) that everybody nearby sees
function Kit.fx(effect: string, part: BasePart, data: any?, distance: number?)
	for _, player in Kit.around(part.Position, distance or 140) do
		Remotes.Fx:FireClient(player, effect, part, data)
	end
end

-- opens a window that needs no answer: a book, a letter, a game
function Kit.show(player: Player, window: string, data: { [string]: any })
	Remotes.Show:FireClient(player, window, data)
end

type Question = { token: number, count: number, part: BasePart?, distance: number, stay: boolean, answer: (choice: number) -> () }
local questions: { [Player]: Question } = {}
local lastToken = 0

-- opens a window with choices. Only a whole number from 1 to count, for the newest question, from somebody who is still close, is accepted.
function Kit.ask(player: Player, window: string, data: { [string]: any }, count: number, part: BasePart?, answer: (choice: number) -> (), stay: boolean?)
	lastToken += 1
	local reach = if part then part:GetAttribute("Reach") or 0 else 0
	questions[player] = { token = lastToken, count = count, part = part, distance = math.max(Config.UseDistance, reach) + 6, stay = stay == true, answer = answer }
	data.token = lastToken
	Remotes.Show:FireClient(player, window, data)
end

Remotes.Answer.OnServerEvent:Connect(function(player: Player, token: unknown, choice: unknown)
	if type(token) ~= "number" or type(choice) ~= "number" then
		return
	end
	local question = questions[player]
	if not question or question.token ~= token then
		return
	end
	if choice ~= math.floor(choice) or choice < 1 or choice > question.count or not Kit.ready(player, "answer", 0.15) then
		return
	end
	if question.part and not Kit.near(player, question.part.Position, question.distance) then
		questions[player] = nil
		Kit.toast(player, "You walked too far away.")
		return
	end
	if not question.stay then
		questions[player] = nil
	end
	question.answer(choice)
end)

Players.PlayerRemoving:Connect(function(player)
	lastTime[player] = nil
	questions[player] = nil
end)

-- Prompts -------------------------------------------------------------------------
local function placeOf(thing: BasePart | Attachment): Vector3
	return if thing:IsA("Attachment") then thing.WorldPosition else (thing :: BasePart).Position
end

-- The sign with the words hangs at hand height, also when the thing itself is high up: a curtain rail, a ceiling lamp, a bell.
function Kit.sign(part: BasePart): BasePart | Attachment
	local rays = RaycastParams.new()
	local skip: { Instance } = { part }
	for _ = 1, 12 do
		rays.FilterDescendantsInstances = skip
		local hit = workspace:Raycast(part.Position, Vector3.new(0, -30, 0), rays)
		if not hit then
			return part
		end
		if hit.Instance.Name:sub(-6) == " floor" then
			local high = part.Position.Y - hit.Position.Y
			if high < 6 then
				return part
			end
			local spot = Instance.new("Attachment")
			spot.Name = "Sign"
			spot.Position = part.CFrame:VectorToObjectSpace(Vector3.new(0, 5 - high, 0))
			spot.Parent = part
			return spot
		end
		table.insert(skip, hit.Instance)
	end
	return part
end

function Kit.prompt(parent: BasePart | Attachment, action: string, object: string?, run: (player: Player, prompt: ProximityPrompt) -> (), look: PromptLook?): ProximityPrompt
	local how: PromptLook = look or {}
	local prompt = Instance.new("ProximityPrompt")
	prompt.Name = "UsePrompt"
	prompt.ActionText = action
	prompt.ObjectText = object or ""
	prompt.KeyboardKeyCode = how.key or Enum.KeyCode.E
	prompt.GamepadKeyCode = if how.key == Enum.KeyCode.F then Enum.KeyCode.ButtonY else Enum.KeyCode.ButtonX
	prompt.HoldDuration = how.hold or 0
	prompt.MaxActivationDistance = how.distance or Config.UseDistance
	prompt.RequiresLineOfSight = false
	prompt.Triggered:Connect(function(player)
		if Kit.near(player, placeOf(parent), prompt.MaxActivationDistance) and Kit.ready(player, prompt, how.wait or 0.4) then
			run(player, prompt)
		end
	end)
	prompt.Parent = parent
	-- every device hides the prompts that are behind a wall (see Prompts)
	CollectionService:AddTag(parent, "DreamPrompt")
	return prompt
end

-- gets one usable part going: its start function first, then its prompt
function Kit.begin(part: BasePart)
	local use = Kit.uses[part:GetAttribute("Use") or ""]
	if not use or part:GetAttribute("Begun") then
		return
	end
	part:SetAttribute("Begun", true)
	if use.start then
		use.start(part)
	end
	local run = use.run
	if run then
		Kit.prompt(if use.high then Kit.sign(part) else part, part:GetAttribute("Do") or use.action or "Use", part:GetAttribute("What") or use.object, function(player, prompt)
			run(player, part, prompt)
		end, { key = use.key, distance = part:GetAttribute("Reach") or use.distance, hold = use.hold, wait = use.wait })
	end
end

-- Finding parts -------------------------------------------------------------------
-- the closest part with this name in the same piece of furniture
function Kit.nearest(part: BasePart, name: string): BasePart?
	local best, distance = nil :: BasePart?, math.huge
	local group = part.Parent
	if group then
		for _, other in group:GetChildren() do
			if other.Name == name and other:IsA("BasePart") then
				local d = (other.Position - part.Position).Magnitude
				if d < distance then
					best, distance = other, d
				end
			end
		end
	end
	return best
end

function Kit.all(group: Instance?, name: string): { BasePart }
	local found = {}
	if group then
		for _, other in group:GetDescendants() do
			if other.Name == name and other:IsA("BasePart") then
				table.insert(found, other)
			end
		end
	end
	return found
end

-- the car that stands at a place (a paint box, a petrol pump): its model and its chassis
function Kit.carAt(place: Vector3, distance: number, high: number?): (Model?, BasePart?)
	local best: Model?, base: BasePart?, close = nil, nil, distance
	for _, chassis in CollectionService:GetTagged("DreamCar") do
		local model = chassis.Parent
		if chassis:IsA("BasePart") and model and model:IsA("Model") and chassis:GetAttribute("Boat") ~= true then
			local d = ((chassis.Position - place) * Vector3.new(1, 0, 1)).Magnitude
			if d < close and math.abs(chassis.Position.Y - place.Y) < (high or 8) then
				best, base, close = model, chassis, d
			end
		end
	end
	return best, base
end

-- the building a part belongs to
function Kit.building(part: Instance): Instance?
	local up = part.Parent
	while up and up ~= workspace do
		if up:GetAttribute("Building") then
			return up
		end
		up = up.Parent
	end
	return nil
end

-- Moving parts ----------------------------------------------------------------------
-- Every device draws the smooth movement by itself. The server puts the part in its new place at the end.
local moves: { [BasePart]: number } = setmetatable({}, { __mode = "k" }) :: any
-- even: always the same speed, like a rolling ball. Without it the movement starts and stops softly, like a door.
function Kit.move(part: BasePart, goal: CFrame, seconds: number, size: Vector3?, even: boolean?)
	local this = (moves[part] or 0) + 1
	moves[part] = this
	for _, player in Kit.around(part.Position, 260) do
		Remotes.Move:FireClient(player, part, goal, seconds, size, even)
	end
	task.delay(seconds, function()
		if moves[part] == this and part.Parent then
			if size then
				part.Size = size
			end
			part.CFrame = goal
		end
	end)
end

-- Sitting -----------------------------------------------------------------------------
Kit.standUp = nil :: ((player: Player) -> ())? -- set by Rest, so a sleeping player gets up first

function Kit.sit(player: Player, seat: Seat | VehicleSeat): boolean
	local humanoid = Kit.humanoid(player)
	if not humanoid or seat.Occupant then
		return false
	end
	if Kit.standUp then
		Kit.standUp(player)
	end
	if humanoid.SeatPart then
		humanoid.Sit = false
		task.wait(0.2)
	end
	(seat :: Seat):Sit(humanoid)
	return true
end

function Kit.freeSeat(group: Instance?, name: string): Seat?
	if group then
		for _, seat in group:GetDescendants() do
			if seat.Name == name and seat:IsA("Seat") and not seat.Occupant then
				return seat
			end
		end
	end
	return nil
end

-- Sounds that keep going (a running tap, music) -----------------------------------------
function Kit.loop(part: BasePart, name: string): Sound
	local key = "Loop_" .. name
	local old = part:FindFirstChild(key)
	if old and old:IsA("Sound") then
		return old
	end
	local info = Sounds[name]
	local sound = Instance.new("Sound")
	sound.Name = key
	sound.SoundId = info.id
	sound.Volume = info.volume
	sound.PlaybackSpeed = info.speed
	sound.RollOffMode = Enum.RollOffMode.InverseTapered
	sound.RollOffMinDistance = 6
	sound.RollOffMaxDistance = info.reach
	sound.Looped = true
	sound.Parent = part
	return sound
end

-- Lamps ------------------------------------------------------------------------------------
local OFF = Color3.fromRGB(196, 190, 178)
function Kit.lamp(part: BasePart, on: boolean)
	-- the lamp remembers its own colour
	if not part:GetAttribute("GlowColour") then
		part:SetAttribute("GlowColour", part.Color)
	end
	part.Material = if on then Enum.Material.Neon else Enum.Material.SmoothPlastic
	part.Color = if on then part:GetAttribute("GlowColour") else OFF
	part:SetAttribute("Off", not on)
	for _, light in part:GetChildren() do
		if light:IsA("Light") then
			light.Enabled = on
		end
	end
end

return Kit
